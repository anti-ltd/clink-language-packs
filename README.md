<p align="center">
  <img src="README-assets/clink-icon.png" width="96" alt="Clink app icon">
</p>

<h1 align="center">Clink language packs</h1>

<p align="center">Open language resources for Clink keyboards.</p>

Clink ships English in the app, then downloads the languages you choose. A pack contains its lexicon, prediction data, optional emoji metadata, and where available its neural model or input-method tables. Everything stays on the device once installed.

## Official Clink repositories

[Language packs](https://github.com/anti-ltd/clink-language-packs) · [Layouts](https://github.com/anti-ltd/clink-layouts) · [Profiles](https://github.com/anti-ltd/clink-profiles) · [Themes](https://github.com/anti-ltd/clink-themes) · [Panels](https://github.com/anti-ltd/clink-panels) · [Actions](https://github.com/anti-ltd/clink-actions) · [Fonts](https://github.com/anti-ltd/clink-fonts) · [Sounds](https://github.com/anti-ltd/clink-sounds)

## Included languages

| | | |
|---|---|---|
| 🇿🇦 Afrikaans ★★★★★ | 🇸🇦 Arabic ★★★★★ | 🇦🇲 Armenian ★★★★★ |
| 🇧🇬 Bulgarian ★★★★★ | 🇨🇳 Chinese ★★★★★ | 🇭🇷 Croatian ★★★★★ |
| 🇨🇿 Czech ★★★★★ | 🇳🇱 Dutch ★★★★★ | 🇺🇸 English ★★★★★ |
| 🇪🇪 Estonian ★★★★★ | 🇫🇷 French ★★★★★ | 🇩🇪 German ★★★★★ |
| 🇬🇷 Greek ★★★★★ | 🇮🇳 Hindi ★★★★★ | 🇮🇳 Hinglish (Latin Hindi) ★★★★★ |
| 🇬🇧 Scottish Gaelic ★★★★★ | 🇬🇧 Welsh ★★★★★ |
| 🇮🇩 Indonesian ★★★★★ | 🇮🇹 Italian ★★★★★ | 🇯🇵 Japanese ★★★★★ |
| 🇰🇷 Korean ★★★★★ | 🇱🇺 Luxembourgish ★★★★★ | 🇱🇹 Lithuanian ★★★★★ |
| 🇲🇾 Malay ★★★★★ | 🇲🇽 Mexican Spanish ★★★★★ | 🇳🇵 Nepali ★★★★★ |
| 🇨🇼 Papiamento ★★★★★ | 🇵🇱 Polish ★★★★★ | 🇵🇹 Portuguese ★★★★★ |
| 🇧🇷 Brazilian Portuguese ★★★★★ | 🇷🇴 Romanian ★★★★★ | 🇷🇺 Russian ★★★★★ |
| 🇷🇸 Serbian ★★★★★ | 🇪🇸 Spanish ★★★★★ | 🇹🇷 Turkish ★★★★★ |
| 🇺🇦 Ukrainian ★★★★★ | 🇻🇳 Vietnamese ★★★★★ | 🇦🇱 Albanian ★★★★★ |
| 🇦🇲 Amharic ★★★ | 🇦🇿 Azerbaijani ★★★ | 🇧🇦 Bosnian ★★★ |
| 🇧🇩 Bengali ★★★★★ | 🇧🇾 Belarusian ★★★ | 🇨🇦 Catalan ★★★★★ |
| 🇩🇰 Danish ★★★★★ | 🇪🇸 Basque ★★★★★ | 🇫🇮 Finnish ★★★★★ |
| 🇬🇪 Georgian ★★★ | 🇬🇱 Galician ★★★★★ | 🇬🇹 Gujarati ★★★ |
| 🇮🇱 Hebrew ★★★★★ | 🇮🇳 Kannada ★★★ | 🇮🇳 Marathi ★★★ |
| 🇰🇭 Khmer ★★ | 🇰🇿 Kazakh ★★★ | 🇱🇦 Lao ★★ |
| 🇱🇻 Latvian ★★★★★ | 🇮🇳 Malayalam ★★★ | 🇲🇲 Burmese ★★ |
| 🇲🇰 Macedonian ★★★★★ | 🇳🇴 Norwegian Bokmål ★★★★★ | 🇳🇴 Norwegian Nynorsk ★★★ |
| 🇮🇷 Persian ★★★★★ | 🇮🇳 Punjabi (Gurmukhi) ★★★ | 🇸🇮 Sinhala ★★★ |
| 🇸🇮 Slovenian ★★★★★ | 🇸🇰 Slovak ★★★★★ | 🇸🇪 Swedish ★★★★★ |
| 🇹🇭 Thai ★★★★ | 🇮🇳 Tamil ★★★ | 🇮🇳 Telugu ★★★ |
| 🇵🇭 Tagalog ★★★★★ | 🇹🇿 Swahili ★★★ | 🇵🇰 Urdu ★★★ |
| 🇵🇰 Roman Urdu (Latin Urdu) ★★★★★ |
| 🇵🇭 Filipino | 🇲🇹 Maltese | 🇲🇦 Standard Moroccan Tamazight |

**Pack-depth key:** ★★★★★ dictionary + next-word model + neural model; ★★★★ dictionary + neural model; ★★★ dictionary + next-word model; ★★ dictionary only. Ratings describe shipped on-device assets, not the importance, quality, or fluency of a language.

Emoji metadata is optional for every pack, including the language wave, but recommended because it lets the predictive bar recognize local words and phrases such as animal names, feelings, and country names.

## Make your first pack

You do **not** need to understand machine learning, binary files, or GitHub releases to publish a useful language. Start with the dictionary. It is the only required asset.

1. Fork this repository. Name your copy something clear, such as `toki-pona-clink`.
2. Create `source/tok.txt`. `tok` is the language code used everywhere below. Use short lowercase codes. Regional variants use an underscore, such as `pt_br`.
3. Put one word on each line. This is a complete, valid starting list:

   ```text
   jan
   pona
   suli
   toki
   ```

4. In the repository folder on your Mac, run:

   ```sh
   python3 build-pack.py tok source/tok.txt
   python3 tools/validate-pack.py tok
   ```

   You now have `Lexicons/tok.clex`. That is Clink's compact dictionary. You never write a `.clex` file yourself.
5. On `main`, run `./update.sh` (or `./update.ps1` on Windows) when you are ready to publish. It commits and pushes your changes. Pushing changes to `Lexicons/`, `catalog/`, `source/`, `tools/`, `build-pack.py`, or the release workflow automatically starts a versioned release. GitHub Actions validates the packs, builds the manifest and hashes, then uploads everything to a draft before publishing it. Check the **Publish language packs** workflow for completion: a successful push alone does not mean the download is live. Documentation-only pushes do not publish. Explicit `v*` tags and manual workflow dispatch remain available.
6. In Clink, open **General → Repositories**, add your public GitHub URL, then visit **Languages**. Your language appears under **Community**.

That is enough to ship. Add the optional assets below when you have the data and a reason to use them.

## Which files do I need?

| File | What it gives people | Do I need it? |
|---|---|---|
| `<code>.clex` | Dictionary words, completions, spelling help | Yes |
| `<code>.emoji.json` | Localized emoji aliases and phrase stopwords | Recommended |
| `<code>.cngm` | Better next-word suggestions from real sentences | Recommended when you have a sentence corpus |
| `<code>.bpevocab` + `<code>.mlmodelc` | Neural ranking that uses more of the sentence context | Optional and advanced |
| `<code>.cime` | Reading-to-character conversion, such as Pinyin → Hanzi | Only for an IME language |

Everything lives in `Lexicons/`. The filename must begin with the same code: a Japanese pack uses `ja.clex`, `ja.emoji.json`, `ja.cngm`, and, if applicable, `ja.cime`.

## Language-wave catalogue

`catalog/language-wave.json` is the release authority for the pending language
wave. It records the source URL, licence, required source files, and next action
for every pack and IME. A `blocked` entry and all its assets are excluded from releases, even when
generated training output exists in `Lexicons/`;
it becomes `complete` only after its checked source inputs have been reviewed and
the generated assets pass `tools/validate-pack.py`. Validate the catalogue with:

```sh
python3 tools/validate-catalog.py
```

`tools/prepare-wave.py <code>` records source SHA-256 receipts under `source/`.
Those downloads are ignored because they are reproducible raw inputs, not release
assets. `tools/build-wave.py --train` builds reviewed entries and preserves an
existing neural model unless `FORCE_RETRAIN=1` is set.

Roman Urdu (`ur_latn`) is a separate Latin QWERTY typing pack alongside Urdu
(`ur`), which uses its Urdu-script keyboard. Both work offline after installation. Both iOS and Android use the dictionary, next-word model and available neural ranking.
`make train-roman-urdu` builds the dictionary, observed next-word pairs and matching
BPE neural model from Zareen Sharf's [Roman Urdu Data Set](https://doi.org/10.24432/C58325)
(UCI, 2017), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The download digest is pinned in `tools/prepare-roman-urdu.py`. Clink deduplicates
and normalizes the comments, removes web/contact tokens, and derives dictionary
frequencies from repeated words. It retains observed spelling variants and English
code-switching; it does not borrow Hindi or Urdu-script prediction data. The
source receipt records 18,983 distinct entries, 258,602 tokens and 9,129 dictionary
words. This social-media corpus has a limited domain; its size is not a claim of
native-speaker quality review. Emoji aliases and an input-method table are not
included; Latin letters are typed directly.

Hinglish (`hi_latn`) is intentionally separate from Devanagari Hindi: it uses a
Latin QWERTY layout and requires real Roman Hindi–English data. `make
train-hinglish` derives its local inputs from the pinned CC BY 4.0
[PHINC corpus](https://huggingface.co/datasets/LingoIITGN/PHINC), then builds
the dictionary, next-word model, and neural model. Review its generated source
receipt and model quality before changing the catalogue entry from `blocked` to
`complete` and publishing it.

Scottish Gaelic (`gd`) and Welsh (`cy`) use the existing Latin QWERTY layout.
`make train-celtic` fetches their CC BY 2.0 FR Tatoeba sentence exports and
derives each dictionary, next-word model, and neural model from the same source.

The current wave has 40 completed direct-language packs. Five IME entries remain
intentionally blocked: `zh_hant_pinyin`, `zh_hant_zhuyin`, `zh_hant_wubi`,
`yue_jyutping`, and `ja_romaji`. They require a redistributable reading/code to
candidate source *and* an input-composition recipe that preserves the intended
writing system; a generic word list, Simplified-Chinese table, or neighbouring
language table is not an acceptable substitute. Their exact source and
implementation requirements live in the catalogue. Do not publish a placeholder
`.cime` table simply to make an IME appear available.

## Add emoji metadata

Emoji metadata is language-pack data, not Clink application code. Add it at:

```text
Lexicons/<code>.emoji.json
```

Clink merges the metadata with Unicode emoji names and its built-in CLDR keyword tables. The same file works for bundled development resources and downloaded releases. Adding aliases for a language must not require a Swift change in Clink.

The file uses version 1 of this schema:

```json
{
  "version": 1,
  "aliases": {
    "🐔": ["chicken", "hen"],
    "🐦": ["bird"],
    "🇻🇳": ["việt nam", "vietnam"]
  },
  "stopwords": ["the", "and", "with"]
}
```

### `aliases`

`aliases` maps a neutral emoji glyph to the words users type in that language. Use the actual emoji character as the key. Do not use skin-tone variants or variation-selector variants as separate keys; Clink normalizes those forms to the neutral glyph.

Include common local words first, then useful international synonyms when they are genuinely used by speakers. Multi-word aliases are supported. Keep aliases focused on the emoji's meaning rather than adding broad or ambiguous words that would make the predictive bar noisy.

Country names can be included as aliases for their flag. This is especially useful when the system locale does not provide the localized country name through `Locale`.

### `names` (optional)

`names` maps the same neutral glyphs to their localized spoken names. It lets the
predictive bar distinguish the actual subject from a related search keyword.
Older clients ignore this optional version-1 field; aliases remain available.
Use natural localized names, preserving accents, rather than keyword lists.

Bundled names are generated with `tools/add-emoji-names.py` from the app's
vendored Unicode CLDR annotations and pinned CLDR release 48 annotations.
`emoji-name-provenance.json` records source paths/URLs and SHA-256 hashes.
These third-party names retain the Unicode license in `UNICODE-LICENSE.txt`.
The generator leaves existing aliases and stopwords unchanged.

### `stopwords`

`stopwords` contains language function words that should not trigger emoji suggestions on their own or dominate short phrases. Examples include articles, conjunctions, pronouns, and common prepositions.

These values are normalized for case and diacritics before matching. Store the natural language spelling in the file, including accents or tone marks where appropriate.

### Authoring guidance

Start with a small, high-confidence set:

- smile, laugh, love, fire, and a few common reactions
- dog, cat, bird, chicken, fish, and other everyday animals
- the language's main country or region names
- the most common function words as stopwords

Expand the list from real language usage and review every alias for ambiguity. Do not copy machine-generated translations into a release without checking them with a native speaker or a trusted linguistic source. State the source and licence in the pack's change description when the data comes from a third-party corpus.

Validate the metadata together with the dictionary:

```sh
python3 tools/validate-pack.py vi
```

The validator checks the required `.clex`, optional binary resources, neural-model pairing, JSON encoding, metadata version, alias shape, and stopword shape. Run it once for every language code you add or change.

## Add next-word prediction

### Recover corpus coverage without recalibrating an existing pack

When a frequency source splits apostrophe words into fragments, the dictionary
can omit ordinary contractions and possessives even though the sentence corpus
contains them. `tools/augment-corpus-coverage.py` adds every missing apostrophe
form observed at least 25 times, using a scale measured across frequently
observed words shared with the existing dictionary. It also appends measured
sentence-start counts for **all** dictionary words. This is corpus metadata,
not a spelling replacement list.

Use explicit, immutable base dictionary and next-word files, and a licensed
sentence corpus. For example:

```sh
python3 tools/augment-corpus-coverage.py --code en \
  --base-lexicon /path/to/base/en.clex \
  --base-bigrams /path/to/base/en.cngm \
  --sentences /path/to/en_sentences.tsv \
  --output-directory Lexicons \
  --receipt source/en-corpus-coverage-receipt.json
python3 tools/validate-pack.py en
```

The receipt records all input and output SHA-256 hashes, calibration data, and
the evidence behind added entries and pairs. Keep it with the release sources.
Existing unigram bytes, character lengths, letter-model bytes, and bigram
probabilities remain identical; only word IDs are remapped. Existing follower
cutoffs cannot decrease. At most 32 new observed pairs join an existing follower
block; a new block has at most 64 pairs. The helper never trains a neural model
or publishes a release.

Sentence starts use an optional trailing CLEX1 section: `CBOS`, little-endian
version `1`, word count, then one little-endian UInt32 observed count per word
ID. Older CLEX1 readers ignore the section. Updated Clink readers distinguish
unavailable metadata from a measured zero and read counts from the existing
memory mapping. Legacy and imported packs remain valid without the section.

Vocabulary expansion can use `--coverage-only-additions` with a conservative
`--max-added-logp -6.5`, a multi-domain `--allowed-additions` list and explicit
minimum observation counts. The optional CLEX1 `CVOC` section contains its tag,
little-endian version `1`, word count, then one byte per word ID: `0` retains
ordinary dictionary authority; `1` marks attested coverage. Updated readers
recognize and suggest coverage entries while preserving them as typed, but do
not silently replace another word with one merely because it is a neighbour.
Personal vocabulary and curated choices retain their authority. `CVOC` follows
`CBOS` when both exist; every ID-remapping tool must preserve both sections.
Older readers ignore optional sections, so coverage entries must also retain
conservative priors. A malformed recognized confidence row is rejected.

Model replacements carry `source/<code>.training.json` receipts bound to the exact vocabulary, weights and graph hashes. The release manifest verifies those hashes before using the recorded sentence count and model version. Keep the training sample selection, recipe and source attribution with the receipt; a raw corpus file left beside a replacement is not evidence of its training size.

The multilingual coverage repair is recorded in `source/multilingual-coverage-v2/`: source selection receipts and compressed aggregate word/pair evidence for 19 expanded packs, plus paired-ID normalization and adjacency-repair receipts. HPLT packaging is CC0; underlying website text retains its original rights. Raw web sentences are not redistributed here. Domain-held-out checks are distinct from language fluency review, and these assets do not certify English-level quality in every language.

Updating local assets does not update installed dictionaries. Publish the
verified assets through the normal complete release manifest, and ensure Clink
downloads that version before claiming the corpus-dependent repairs are live.

A dictionary knows individual words. A next-word model learns that after “thank” people often type “you”. It needs real sentences, not a list of isolated words.

1. Create `source/tok.sentences.txt` and put one complete sentence on each line. Punctuation is fine.

   ```text
   jan li toki.
   mi toki e toki pona.
   sina pona.
   ```

2. Run this exact command:

   ```sh
   python3 tools/build-next-word.py tok source/tok.txt source/tok.sentences.txt
   python3 tools/validate-pack.py tok
   ```

It makes `Lexicons/tok.cngm`. The tool only includes pairs made from words already in `source/tok.txt`, which keeps the model matched to its dictionary. Use a corpus you are allowed to redistribute or process. More varied, natural sentences make better suggestions.

## Add an input method table

Use this only when people type a phonetic reading and choose a different written form. Japanese kana-to-Kanji and Chinese Pinyin-to-Hanzi are the common examples. It is not needed for ordinary alphabetic languages.

1. Create `source/ja-ime.tsv`. Each line is a reading, followed by one or more choices. Press the **Tab** key between columns, not spaces. Put the most likely choice first.

   ```text
   とうきょう	東京
   かんじ	漢字	感じ
   ```

2. Build it:

   ```sh
   python3 tools/build-ime-table.py ja source/ja-ime.tsv
   python3 tools/validate-pack.py ja
   ```

This makes `Lexicons/ja.cime`. Clink shows at most the first 16 choices per reading, in the order you give them.

### Simplified Chinese (`zh`) is different

Clink converts Pinyin with a word model built into the app, not with a table, so
a `zh.cime` table does not replace it. From a community repository, a table in
the format above **adds** rows on top of that model:

- Your choices for a reading come first, in your order, followed by the model's
  own suggestions. Phrases the person has taught Clink stay ahead of yours.
- Readings match without spaces or apostrophes, so `pin yin`, `pin'yin` and
  `pinyin` are the same row. Write one, not all three.
- The match is for the whole reading. A row for `pinyin` does not change what
  appears while typing `pinyinshurufa`.
- A choice does not need to be in `zh.clex`, and its length does not need to
  match the number of syllables.
- Rows apply to the Simplified QWERTY Pinyin board only, not to Traditional or
  12-key Pinyin.

Only list the readings you want to change. The official pack still carries an
old full `zh.cime` that the app ignores; if you started from a copy of this
repository, delete that file first and build your own from a small TSV, or
every one of its 27,000 rows will sit ahead of the model's suggestions.

A table in an official pack has no effect. To test, publish the pack from your
own repository, add that repository in Clink, and install the pack. The
keyboard reloads on its own after an install; switching away from Clink and back
is enough.

## Add a neural model

This is optional. Do it only after the dictionary, emoji metadata, and `.cngm` model feel good. Training needs a Mac, Xcode command-line tools, Python 3, a large sentence corpus, free disk space, and usually hours of processing. The output is two matching assets: the compiled Core ML model folder and its vocabulary. Never copy a vocabulary from one training run beside a model from another.

1. Put one sentence per line in `source/tok_sentences.tsv`. The filename has an underscore here because it is the neural trainer's convention. The file can be plain sentences; a Tatoeba-style tab-separated export also works because the final column is treated as the sentence.
2. Install the training requirements once:

   ```sh
   python3 -m pip install torch coremltools
   ```

3. Train a small test model first. This checks your setup without waiting for the entire corpus:

   ```sh
   python3 tools/train-neural.py --lang tok --bpe 8000 --epochs 1 --max-lines 10000
   ```

4. When that succeeds, train the real model. `12000` is a sensible choice for a large corpus; `8000` is safer for a small one.

   ```sh
   python3 tools/train-neural.py --lang tok --bpe 12000 --epochs 3
   python3 tools/validate-pack.py tok
   ```

The tool writes `Lexicons/tok.mlmodelc/` and `Lexicons/tok.bpevocab`. Keep both. Do not rename, edit, or mix them. If the training step is too much for your project, skip it: Clink still works with the dictionary, emoji metadata, and next-word model.

## Add your repository to Clink

After the GitHub Action publishes your first release, open **General → Repositories** in Clink and enter `owner/repository`, for example `your-name/toki-pona-clink`. Then open **Languages**. Your packs appear in **Community**, separate from Clink's own packs. Clink never bundles, recommends, or silently adds community repositories.

## Make a language pack with an AI agent

[`PROMPT.md`](PROMPT.md) is a ready-to-use brief for an AI coding agent. Fork the repository, open the fork in your agent, and say:

```text
Read PROMPT.md and create a language pack for [language and locale], starting with this word-list source: [describe or provide it].
```

The prompt starts with a generated dictionary—the only required asset—and adds emoji metadata, prediction, IME, or neural assets only when the requested language and licensed source data warrant them. Review the language data, quality, and licensing before publishing.

## What Clink verifies

Clink only accepts public HTTPS GitHub release manifests. It derives the manifest address from the repository URL, so a repository cannot point the app at an unrelated host. Every download must come from that same GitHub repository's release, use an approved language-pack file type, stay within size limits, match the manifest's byte count, and match its SHA-256 hash.

Files are downloaded into a staging directory. Clink activates a pack only after every file has passed verification and the required `.clex` file exists. If a release fails at any point, the previous verified pack remains active.

Emoji metadata is optional at install time. A pack without `<code>.emoji.json` still works with Unicode names and Clink's built-in CLDR tables; a pack with it adds language-specific aliases and phrase filtering at runtime.

Adding a repository is still a trust decision. Only add repositories run by people or communities you trust to publish language data.

## Publishing is automatic

Keep `Lexicons/`, `tools/`, and `.github/workflows/` in your fork. Build or update a language pack, add or update `<code>.emoji.json` with the same code prefix as the dictionary, run the validation tools, and push to `main`. GitHub Actions includes every `Lexicons/<code>.*` asset in the release manifest, calculates its SHA-256 hash and byte count, and publishes the verified files.

## Platform availability

`platforms.json` sets the default platform for packs in this repository and optional overrides keyed by pack ID (language code or locale for language packs). Use `ios`, `android`, or `both`. The manifest builder writes `platform` on every entry; older entries without it mean `both`. Platform targeting affects repository discovery and downloads, not the portable format of a person’s own exported content.

The next multilingual model update is recorded in `source/multilingual-models-v3/`: 57 selected replacement models, paired asset hashes, source receipts and aggregate dictionary evidence. All 79 language resources were compared on both inference backends and checked through iOS and Android entry paths. The original model is retained where its replacement did not improve the measured results. French retains its original next-word pairs with the expanded dictionary; Serbian retains its original context data. Six documented typo-repair tradeoffs remain, and these checks do not establish native-speaker fluency or English-level parity. These local changes have not been published as a pack release.
