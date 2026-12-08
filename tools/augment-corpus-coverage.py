#!/usr/bin/env python3
"""Add attested apostrophe words and sentence-start evidence to an existing pack.

Inputs are explicit frozen CLEX/CNGM files plus a licensed sentence corpus. All
existing unigram bytes, letter-model bytes, and bigram probabilities survive;
word IDs are remapped after adding byte-sorted dictionary entries. No replacement
map, guessed word frequency, model training, or publishing is involved.
"""
import argparse
import collections
import hashlib
import json
import math
import pathlib
import re
import statistics
import struct
import unicodedata


def u32(data, offset):
    return struct.unpack_from("<I", data, offset)[0]


def read_lexicon(path):
    data = path.read_bytes()
    if len(data) < 16 or data[:4] != b"CLEX" or u32(data, 4) != 1:
        raise ValueError("Expected CLEX1 input")
    count, alphabet = u32(data, 8), u32(data, 12)
    offsets_start = 16 + 4 * alphabet + (alphabet + 1) * alphabet
    frequency_start = offsets_start + 4 * (count + 1)
    lengths_start = frequency_start + count
    blob_start = lengths_start + count
    offsets = struct.unpack_from(f"<{count + 1}I", data, offsets_start)
    if blob_start + offsets[-1] > len(data):
        raise ValueError("Truncated CLEX input")
    words = [data[blob_start + offsets[i]:blob_start + offsets[i + 1]].decode("utf-8")
             for i in range(count)]
    return data, words, dict(zip(words, data[frequency_start:frequency_start + count])), \
        dict(zip(words, data[lengths_start:lengths_start + count])), data[16:offsets_start]


def read_bigrams(path, words):
    data = path.read_bytes()
    if len(data) < 12 or data[:4] != b"CNGM" or u32(data, 4) != 1:
        raise ValueError("Expected CNGM1 input")
    count = u32(data, 8)
    if len(data) != 12 + count * 9:
        raise ValueError("Invalid CNGM length")
    result = {}
    for i in range(count):
        a, b = u32(data, 12 + i * 4), u32(data, 12 + count * 4 + i * 4)
        if a >= len(words) or b >= len(words):
            raise ValueError("CNGM word ID is outside the supplied CLEX")
        result[(words[a], words[b])] = (data[12 + count * 8 + i], i)
    return data, result


TOKEN = re.compile(r"[^\W\d_]+(?:['’\-][^\W\d_]+)*", re.UNICODE)


def sentences(path):
    with path.open(encoding="utf-8") as source:
        for raw in source:
            # Tatoeba's final TSV field and a plain one-sentence-per-line file
            # have the same treatment. Quotation marks do not become letters.
            text = raw.rstrip("\r\n").rsplit("\t", 1)[-1]
            yield [unicodedata.normalize("NFC", token.lower().replace("’", "'"))
                   for token in TOKEN.findall(text)]


def whole_words(path, code):
    """Tokens for --all-words: what is between spaces, with its marks.

    TOKEN is built on the regex word class, which leaves out combining marks and
    the zero-width joiners, so it cuts a Hindi word at every vowel sign (two
    thirds of Hindi tokens come out as fragments) and, because lowercasing "İ"
    leaves a combining dot, turns Turkish "İngilizce" into "ngilizce". Fine for
    finding apostrophe words in Latin text, which is all it was asked to do;
    not for adding a language's ordinary vocabulary.
    """
    turkic = code in ("tr", "az")
    inside = lambda ch: ch.isalpha() or unicodedata.category(ch).startswith("M") or ch in "\u200c\u200d"
    with path.open(encoding="utf-8") as source:
        for raw in source:
            text = raw.rstrip("\r\n").rsplit("\t", 1)[-1]
            if turkic: text = text.replace("İ", "i").replace("I", "ı")
            text = unicodedata.normalize("NFC", text.lower().replace("’", "'")).replace("i\u0307", "i")
            words = []
            for raw_word in text.split():
                if raw_word == '<boundary>':
                    words.append(None)
                    continue
                a, b = 0, len(raw_word)
                while a < b and not inside(raw_word[a]): a += 1
                while b > a and not inside(raw_word[b - 1]): b -= 1
                word = raw_word[a:b]
                # Letters and their marks, joined by single apostrophes or hyphens.
                if word and all(inside(ch) or ch in "'-" for ch in word) and inside(word[0]) \
                        and "''" not in word and "--" not in word and "'-" not in word and "-'" not in word:
                    words.append(word)
                else:
                    words.append(None)
            yield words


def script_of(ch):
    """Coarse script of a letter, from its Unicode name ("LATIN SMALL LETTER A")."""
    try:
        return unicodedata.name(ch).split(" ", 1)[0]
    except ValueError:
        return "UNKNOWN"


def pack_script(words):
    """The script most of the pack's own letters are written in."""
    seen = collections.Counter()
    for word in words:
        seen.update(script_of(ch) for ch in word if ch.isalpha())
    return seen.most_common(1)[0][0] if seen else None


def quantize(probability, floor, scale):
    # Swift's positive .rounded() is half-away-from-zero, not Python's bankers rounding.
    return max(0, min(255, math.floor((math.log10(probability) - floor) * scale + 0.5)))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def existing_extensions(data, words):
    """Read bounded optional rows; never discard metadata during ID remapping."""
    alphabet = u32(data, 12)
    offsets_start = 16 + 4 * alphabet + (alphabet + 1) * alphabet
    blob_start = offsets_start + 4 * (len(words) + 1) + 2 * len(words)
    blob_end = blob_start + u32(data, offsets_start + 4 * len(words))
    tail = data[blob_end:]; result = {}
    while tail:
        tag = tail[:4]
        width = {b'CBOS':4, b'CVOC':1, b'CSEG':1}.get(tag)
        if (width is None or tag in result or len(tail) < 12 + width * len(words)
                or u32(tail, 4) != 1 or u32(tail, 8) != len(words)):
            raise ValueError("Cannot preserve an unknown CLEX trailing extension")
        values = (struct.unpack_from(f"<{len(words)}I", tail, 12) if width == 4
                  else tail[12:12+len(words)])
        if tag == b'CVOC' and any(v > 1 for v in values):
            raise ValueError('Invalid vocabulary confidence flag')
        result[tag] = dict(zip(words, values))
        tail = tail[12 + width * len(words):]
    return result


def existing_sentence_starts(data, words):
    return existing_extensions(data, words).get(b'CBOS')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--code", required=True)
    parser.add_argument("--base-lexicon", required=True, type=pathlib.Path)
    parser.add_argument("--base-bigrams", required=True, type=pathlib.Path)
    parser.add_argument("--sentences", required=True, type=pathlib.Path)
    parser.add_argument("--output-directory", required=True, type=pathlib.Path)
    parser.add_argument("--receipt", required=True, type=pathlib.Path)
    parser.add_argument("--preserve-sentence-start-evidence", action="store_true",
                        help="Keep existing CBOS counts/absence instead of adding sentence-start evidence")
    parser.add_argument("--all-words", action="store_true",
                        help="Add every attested word the pack lacks, not only apostrophe words. The packs "
                             "are capped at about 30k words and the sentence corpora attest two to five "
                             "times that; the missing ones are mostly ordinary inflections, which the "
                             "corrector then rewrites into a commoner form")
    parser.add_argument("--cap-added-priors", action="store_true",
                        help="Give an added word at most the prior of the pack's rarest word. The pack kept "
                             "its commonest words from a far larger corpus, so a word it left out is rarer, "
                             "in that corpus, than every word it kept; the sentence corpus counting it a "
                             "thousand times (Tatoeba's \"Tom'un\") says something about the sentence corpus. "
                             "The word becomes known, so it is no longer rewritten, without becoming a "
                             "likely thing to rewrite other words into")
    parser.add_argument("--calibration-count", type=int, default=1000,
                        help="Occurrences a shared word needs to help set the corpus-to-pack scale "
                             "(default 1000). A corpus of a few thousand sentences has too few such "
                             "words; lower it there and say so in the receipt")
    parser.add_argument("--skip-diacritic-variants", action="store_true",
                        help="With --all-words: do not add a word that is another word's spelling "
                             "with its diacritics dropped or changed (\"tambien\" beside "
                             "\"también\", \"nino\" beside \"niño\") when the corpus writes the "
                             "other spelling at least three times as often. Such a word is a "
                             "missing mark, and adding it stops the corrector restoring the mark.")
    parser.add_argument("--min-count", type=int, default=25,
                        help="Occurrences a word needs in the corpus to be added (default 25). A corpus "
                             "typo seldom repeats; an inflection does")
    parser.add_argument("--allowed-additions", type=pathlib.Path,
                        help="Optional externally reviewed or multi-domain-attested vocabulary allowlist")
    parser.add_argument("--allowed-scripts", nargs="+",
                        help="Unicode-name script families used by a mixed-script language; "
                             "defaults to the dictionary's dominant script")
    parser.add_argument("--min-pair-count", type=int, default=25,
                        help="Required genuine adjacent observations for a new pair (default 25)")
    parser.add_argument("--max-added-logp", type=float,
                        help="Additional conservative prior ceiling for vocabulary from a new domain")
    parser.add_argument("--coverage-only-additions", action="store_true",
                        help="Recognize attested additions without authorizing silent replacements into them")
    parser.add_argument("--uncalibrated-coverage", action="store_true",
                        help="For a sparse/incorrectly segmented baseline only: use corpus-relative counts, "
                             "requiring an allowlist, coverage-only additions and a -6.5 or lower ceiling")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:_[a-z0-9]+)*", args.code):
        parser.error("Invalid language code")
    original, words, frequencies, lengths, letter_model = read_lexicon(args.base_lexicon)
    original_bigrams, pairs = read_bigrams(args.base_bigrams, words)
    observations, starts = collections.Counter(), collections.Counter()
    sentence_count = 0
    # One reader for both passes, so words and pairs are counted the same way.
    # A None is a token that is not a word (a number, a URL); it breaks a pair.
    read = (lambda: whole_words(args.sentences, args.code)) if args.all_words else (lambda: sentences(args.sentences))
    for tokens in read():
        observations.update(token for token in tokens if token)
        if tokens and tokens[0]:
            starts[tokens[0]] += 1
        if tokens:
            sentence_count += 1
    # Compare probabilities rather than corpus totals: many high-support shared
    # words calibrate the new corpus to the immutable pack's existing scale.
    ratios = [10 ** (frequencies[word] / 28 - 9) / count
              for word, count in observations.items()
              if count >= args.calibration_count and "'" not in word and word in frequencies]
    if args.uncalibrated_coverage:
        if not (args.coverage_only_additions and args.allowed_additions
                and args.max_added_logp is not None and -9 <= args.max_added_logp <= -6.5):
            parser.error('Uncalibrated coverage requires allowlisted coverage-only additions with ceiling <= -6.5')
        scale = 1 / max(1, sum(observations.values()))
    elif len(ratios) < 25:
        raise ValueError("Insufficient shared observations for corpus calibration")
    else:
        scale = statistics.median(ratios)
    additions = {word: count for word, count in observations.items()
                 if count >= args.min_count and (args.all_words or "'" in word)
                 and len(word) <= 32 and word not in frequencies}
    if args.allowed_additions:
        allowed = set(args.allowed_additions.read_text(encoding="utf-8").splitlines())
        additions = {word: count for word, count in additions.items() if word in allowed}
    skipped_scripts = 0
    if args.all_words:
        # A word in another script is not this pack's word. The Malay corpus mixes
        # Latin with Jawi; a few hundred Jawi words in a Latin pack gave every other
        # Jawi word a neighbour to be rewritten into, and correct-text damage rose.
        # The same rule keeps "abc" out of the Russian pack.
        home = set(args.allowed_scripts or [pack_script(words)])
        kept = {word: count for word, count in additions.items()
                if all(script_of(ch) in home for ch in word if ch.isalpha())}
        skipped_scripts = len(additions) - len(kept)
        additions = kept
    skipped_diacritics = 0
    if args.all_words and args.skip_diacritic_variants:
        # "tambien" attested three times in 440k Spanish sentences is people
        # dropping the accent, not a word; as a pack entry it competes with
        # "también" and the corrector stops restoring the mark. Skip a bare
        # or differently marked spelling when the corpus writes a twin with
        # the same letters under the marks at least three times as often.
        def fold(word):
            return "".join(ch for ch in unicodedata.normalize("NFD", word)
                           if unicodedata.category(ch) != "Mn")
        twins = collections.defaultdict(list)
        for word, count in observations.items():
            twins[fold(word)].append((word, count))
        for word in list(words):
            if word not in observations:
                twins[fold(word)].append((word, 0))
        kept = {}
        for word, count in additions.items():
            rivals = [(twin, twin_count) for twin, twin_count in twins.get(fold(word), [])
                      if twin != word and (twin in frequencies or twin in additions)]
            if any(twin_count >= 3 * count for _twin, twin_count in rivals):
                continue
            kept[word] = count
        skipped_diacritics = len(additions) - len(kept)
        additions = kept
    ceiling = min(frequencies.values()) if args.cap_added_priors else 255
    if args.max_added_logp is not None:
        if not -9 <= args.max_added_logp <= 0:
            parser.error("--max-added-logp must be in -9...0")
        ceiling = min(ceiling, max(0, min(255, round((args.max_added_logp + 9) * 28))))
    for word, count in additions.items():
        frequencies[word] = min(ceiling, quantize(count * scale, -9, 28))
        lengths[word] = min(255, len(word))
    ordered = sorted(frequencies, key=lambda value: value.encode("utf-8"))
    ids = {word: index for index, word in enumerate(ordered)}
    data = bytearray(b"CLEX" + struct.pack("<III", 1, len(ordered), u32(original, 12)))
    data += letter_model
    offset = 0
    for word in ordered:
        data += struct.pack("<I", offset)
        offset += len(word.encode("utf-8"))
    data += struct.pack("<I", offset)
    data += bytes(frequencies[word] for word in ordered)
    data += bytes(lengths[word] for word in ordered)
    for word in ordered:
        data += word.encode("utf-8")
    # A coverage-only repair must not silently change sentence casing or add an
    # all-word table unrelated to swipe. Existing CBOS counts are remapped by
    # word identity when present; absent evidence remains absent. The default
    # retains the historical English generator's corpus-derived CBOS behavior.
    output_starts = (existing_sentence_starts(original, words)
                     if args.preserve_sentence_start_evidence else starts)
    if output_starts is not None:
        data += b"CBOS" + struct.pack("<II", 1, len(ordered))
        for word in ordered:
            data += struct.pack("<I", min(0xFFFFFFFF, output_starts.get(word, 0)))
    coverage = existing_extensions(original, words).get(b'CVOC', {})
    if args.coverage_only_additions or coverage:
        data += b'CVOC' + struct.pack('<II', 1, len(ordered))
        data += bytes(1 if args.coverage_only_additions and word in additions else coverage.get(word, 0)
                      for word in ordered)
    segmentation = existing_extensions(original, words).get(b'CSEG')
    if segmentation is not None:
        data += b'CSEG' + struct.pack('<II', 1, len(ordered))
        data += bytes(segmentation.get(word, 0) for word in ordered)

    new_pairs, previous_totals = collections.Counter(), collections.Counter()
    for tokens in read():
        for a, b in zip(tokens, tokens[1:]):
            if a not in ids or b not in ids:
                continue
            previous_totals[a] += 1
            if a in additions or b in additions:
                new_pairs[(a, b)] += 1
    old_rows = collections.defaultdict(list)
    for (a, b), (probability, rank) in pairs.items():
        old_rows[a].append((probability, rank))
    for row in old_rows.values():
        row.sort(key=lambda value: (-value[0], value[1]))
    eligible = collections.defaultdict(list)
    for pair, count in new_pairs.items():
        if count < args.min_pair_count:
            continue
        a, b = pair
        probability = quantize(count / previous_totals[a], -6, 42)
        row = old_rows.get(a, [])
        # Existing follower cutoffs never fall. For a large existing block a new
        # entry must also belong to its top-64 probability band. At most 32 new
        # entries join an existing block, and a new block has at most 64 entries.
        floor = row[min(63, len(row) - 1)][0] if row else 0
        if probability >= floor:
            eligible[a].append((pair, count, probability))
    accepted_pairs = []
    for a in sorted(eligible, key=lambda value: value.encode("utf-8")):
        ranked = sorted(eligible[a], key=lambda value: (-value[1], value[0][1].encode("utf-8")))
        for pair, count, probability in ranked[:32 if a in old_rows else 64]:
            pairs[pair] = (probability, len(pairs))
            accepted_pairs.append({"previous": pair[0], "next": pair[1], "count": count,
                                   "quantizedProbability": probability})
    ranked = sorted(pairs.items(), key=lambda item: (ids[item[0][0]], -item[1][0], item[1][1]))
    ngram = bytearray(b"CNGM" + struct.pack("<II", 1, len(ranked)))
    for (a, _), _value in ranked:
        ngram += struct.pack("<I", ids[a])
    for (_, b), _value in ranked:
        ngram += struct.pack("<I", ids[b])
    ngram += bytes(value[0] for _pair, value in ranked)
    args.output_directory.mkdir(parents=True, exist_ok=True)
    clex_path = args.output_directory / f"{args.code}.clex"
    cngm_path = args.output_directory / f"{args.code}.cngm"
    clex_path.write_bytes(data)
    cngm_path.write_bytes(ngram)
    receipt = {
        "format": "corpus-coverage-1", "code": args.code,
        "inputs": {"baseLexiconSHA256": sha(original), "baseBigramsSHA256": sha(original_bigrams),
                   "sentenceCorpusSHA256": sha(args.sentences.read_bytes())},
        "sentenceCount": sentence_count, "sharedCalibrationWords": len(ratios),
        "sentenceStartEvidence": "preserved" if args.preserve_sentence_start_evidence else "corpus",
        "probabilityPerCorpusCount": scale,
        "selection": {"allWords": args.all_words, "minimumCount": args.min_count,
                      "addedPriorsCapped": args.cap_added_priors,
                      "calibrationCount": args.calibration_count,
                      "minimumPairCount": args.min_pair_count,
                      "maximumAddedLogP": args.max_added_logp,
                      "coverageOnlyAdditions": args.coverage_only_additions,
                      "uncalibratedCoverage": args.uncalibrated_coverage,
                      "allowedAdditionsSHA256": sha(args.allowed_additions.read_bytes()) if args.allowed_additions else None,
                      "skippedOtherScript": skipped_scripts,
                      "skipDiacriticVariants": args.skip_diacritic_variants,
                      "skippedDiacriticVariants": skipped_diacritics},
        "oldWords": len(words), "addedWords": len(additions), "finalWords": len(ordered),
        "oldPairs": u32(original_bigrams, 8), "addedPairs": len(accepted_pairs), "finalPairs": len(pairs),
        "wordEvidence": [{"word": word, "count": additions[word], "sentenceStarts": starts[word],
                          "quantizedFrequency": frequencies[word]} for word in sorted(additions)],
        "newPairEvidence": accepted_pairs,
        "outputs": {"lexiconSHA256": sha(data), "bigramsSHA256": sha(ngram)},
    }
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{args.code}: preserved {len(words)} word priors and {u32(original_bigrams, 8)} pair probabilities; "
          f"added {len(additions)} words, {len(accepted_pairs)} pairs; "
          f"sentence-start evidence {receipt['sentenceStartEvidence']}")


if __name__ == "__main__":
    main()
