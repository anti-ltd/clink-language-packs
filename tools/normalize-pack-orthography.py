#!/usr/bin/env python3
"""Normalize language-specific legacy dictionary keys and remap their context evidence.

Writes a new pack; never edits an input. Preserve letter-model bytes and every
known optional word table. Aliases retain the strongest observed probability,
not a sum that would invent additional observations.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import unicodedata

_spec = importlib.util.spec_from_file_location(
    "coverage_pack", Path(__file__).with_name("augment-corpus-coverage.py"))
pack = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pack)


def canonical(word, code):
    if code == "fa":
        # Persian dictionary surfaces use Persian Yeh/Kaf. This is pack data
        # normalization only; Arabic packs and authored text are untouched.
        return unicodedata.normalize("NFC", word.translate(str.maketrans({"ي": "ی", "ك": "ک"})))
    if code not in ("az", "tr"):
        raise ValueError("Unsupported language-specific orthography")
    # A default Unicode lowercase of capital İ produced these historical keys.
    return unicodedata.normalize("NFC", word.replace("i\u0307", "i"))


def normalize_predictions(code, source, destination):
    """Keep authority and observed counts while canonicalizing context surfaces.

    Alias followers retain their strongest count. If context keys collide, keep
    the strongest complete row, rather than fabricate a merged observation set.
    """
    original = source.read_bytes()
    if original[:4] not in (b'CPP1', b'CPX1') or not 12 <= len(original) <= 1_048_576:
        raise ValueError('Invalid prediction table')
    count = pack.u32(original, 4)
    blob = 8 + (count + 1) * 4
    if not 0 < count <= 20_000 or blob > len(original):
        raise ValueError('Invalid context count')
    offsets = [pack.u32(original, 8 + i * 4) for i in range(count + 1)]
    if offsets[0] != 0 or offsets[-1] != len(original) - blob:
        raise ValueError('Invalid context offsets')
    rows = {}
    changed = 0
    for i in range(count):
        start, end = blob + offsets[i], blob + offsets[i + 1]
        if not blob <= start < end <= len(original):
            raise ValueError('Invalid context record')
        zero = original.index(b'\0', start, end)
        key = original[start:zero].decode('utf-8')
        normalized = canonical(key, code)
        if zero + 6 > end:
            raise ValueError('Truncated context header')
        total = pack.u32(original, zero + 1)
        followers = original[zero + 5]
        if not 1 <= followers <= 8:
            raise ValueError('Invalid follower count')
        cursor = zero + 6
        values = {}
        original_counts = 0
        for _ in range(followers):
            if cursor >= end:
                raise ValueError('Truncated follower')
            length = original[cursor]; cursor += 1
            if not length or cursor + length + 4 > end:
                raise ValueError('Invalid follower length')
            word = original[cursor:cursor + length].decode('utf-8'); cursor += length
            frequency = pack.u32(original, cursor); cursor += 4
            surface = canonical(word, code)
            changed += surface != word
            original_counts += frequency
            values[surface] = max(values.get(surface, 0), frequency)
        if cursor != end or original_counts > total:
            raise ValueError('Invalid context counts or trailing bytes')
        changed += key != normalized
        row = (total, values)
        previous = rows.get(normalized)
        if previous is None or (total, sum(values.values())) > (previous[0], sum(previous[1].values())):
            rows[normalized] = row
    records = []
    for key, (total, values) in sorted(rows.items(), key=lambda item: item[0].encode('utf-8')):
        record = bytearray(key.encode('utf-8') + b'\0' + struct.pack('<IB', total, len(values)))
        for word, frequency in sorted(values.items(), key=lambda item: (-item[1], item[0].encode('utf-8'))):
            encoded = word.encode('utf-8')
            record += bytes([len(encoded)]) + encoded + struct.pack('<I', frequency)
        records.append(record)
    offsets = [0]
    for record in records:
        offsets.append(offsets[-1] + len(record))
    data = original[:4] + struct.pack('<I', len(records)) + struct.pack(f'<{len(offsets)}I', *offsets) + b''.join(records)
    if destination.resolve() == source.resolve():
        raise ValueError('Output must not overwrite an input')
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    return dict(inputSHA256=hashlib.sha256(original).hexdigest(), outputSHA256=hashlib.sha256(data).hexdigest(),
                format=original[:4].decode('ascii'), oldContexts=count, contexts=len(records), changedSurfaces=changed,
                aliasPolicy='strongest follower count; strongest complete context row')


def normalize(code, lexicon, bigrams, output, predictions=None):
    original, words, frequencies, lengths, letter_model = pack.read_lexicon(lexicon)
    old_bigrams, pairs = pack.read_bigrams(bigrams, words)
    extensions = pack.existing_extensions(original, words)
    aliases = {word: canonical(word, code) for word in words}
    groups = {}
    for word, key in aliases.items():
        groups.setdefault(key, []).append(word)
    ordered = sorted(groups, key=lambda word: word.encode("utf-8"))
    ids = {word: index for index, word in enumerate(ordered)}
    data = bytearray(b"CLEX" + struct.pack("<III", 1, len(ordered), pack.u32(original, 12)))
    data += letter_model
    offset = 0
    for word in ordered:
        data += struct.pack("<I", offset)
        offset += len(word.encode("utf-8"))
    data += struct.pack("<I", offset)
    data += bytes(max(frequencies[alias] for alias in groups[word]) for word in ordered)
    # Keep the generator's character-count table paired with normalized text.
    data += bytes(min(255, len(word)) if any(alias != word for alias in groups[word])
                  else lengths[word] for word in ordered)
    data += "".join(ordered).encode("utf-8")
    for tag, values in extensions.items():
        data += tag + struct.pack("<II", 1, len(ordered))
        # Any trusted alias establishes recognition; coverage-only evidence does
        # not demote an existing trusted word after consolidation.
        combine = min if tag == b"CVOC" else max
        rows = [combine(values[alias] for alias in groups[word]) for word in ordered]
        data += struct.pack(f"<{len(rows)}I", *rows) if tag == b"CBOS" else bytes(rows)
    remapped = {}
    for (previous, following), (probability, rank) in pairs.items():
        key = (aliases[previous], aliases[following])
        old = remapped.get(key)
        if old is None or probability > old[0]:
            remapped[key] = (probability, rank)
    ranked = sorted(remapped.items(), key=lambda item: (ids[item[0][0]], -item[1][0], item[1][1]))
    context = bytearray(b"CNGM" + struct.pack("<II", 1, len(ranked)))
    for column in (0, 1):
        for pair, _ in ranked:
            context += struct.pack("<I", ids[pair[column]])
    context += bytes(value[0] for _, value in ranked)
    output.mkdir(parents=True, exist_ok=True)
    targets = [output / f"{code}.clex", output / f"{code}.cngm"]
    if any(target.resolve() in (lexicon.resolve(), bigrams.resolve()) for target in targets):
        raise ValueError("Output must not overwrite an input")
    targets[0].write_bytes(data)
    targets[1].write_bytes(context)
    sha = lambda value: hashlib.sha256(value).hexdigest()
    receipt = dict(format="pack-orthography-1", language=code,
                inputLexiconSHA256=sha(original), inputBigramsSHA256=sha(old_bigrams),
                outputLexiconSHA256=sha(data), outputBigramsSHA256=sha(context),
                oldWords=len(words), words=len(ordered), oldPairs=len(pairs), pairs=len(ranked),
                changedKeys=[dict(before=word, after=key) for word, key in aliases.items() if word != key],
                extensions=[tag.decode("ascii") for tag in extensions])
    if predictions is not None:
        receipt['predictions'] = normalize_predictions(code, predictions, output / f'{code}.cpred')
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--code", required=True, choices=["az", "tr", "fa"])
    parser.add_argument("--lexicon", required=True, type=Path)
    parser.add_argument("--bigrams", required=True, type=Path)
    parser.add_argument("--predictions", type=Path)
    parser.add_argument("--output-directory", required=True, type=Path)
    parser.add_argument("--receipt", required=True, type=Path)
    args = parser.parse_args()
    receipt = normalize(args.code, args.lexicon, args.bigrams, args.output_directory, args.predictions)
    args.receipt.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(f"{args.code}: normalized {len(receipt['changedKeys'])} legacy keys")
