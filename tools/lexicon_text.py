"""Shared text identity for dictionary and word-pair generation.

Both assets address the same byte-sorted word IDs. Never normalize or reject a
word in only one builder. Sentence punctuation is not a dictionary letter.
"""
import unicodedata

EDGE_PUNCTUATION = '.,!?;:…—–‽"“”‘’()[]{}«»¿¡。！？।॥።፣፤፥፦፧፨،؛؟۔၊။។៕'


def word(value, code=None):
    value = unicodedata.normalize('NFC', value)
    if code in ('tr', 'az'):
        value = value.replace('İ', 'i').replace('I', 'ı')
    value = unicodedata.normalize('NFC', value.strip().lower().replace('’', "'"))
    if code in ('tr', 'az'):
        value = value.replace('i\u0307', 'i')
    if code == 'fa':
        value = value.translate(str.maketrans({'ي': 'ی', 'ك': 'ک'}))
    # Paired quotation styles are delimiters too. Do not strip every Unicode
    # punctuation character: Burmese ၌/၍/၏ are grammatical symbols, and a
    # slash can delimit phonetic notation. Neither is sentence-edge noise.
    def edge(character):
        return character in EDGE_PUNCTUATION or (character not in "'-" and
                unicodedata.category(character) in {'Ps', 'Pe', 'Pi', 'Pf'})
    while value and edge(value[0]):
        value = value[1:]
    while value and edge(value[-1]):
        value = value[:-1]
    if not value or not any(c.isalpha() for c in value):
        return None
    if any(not (c.isalpha() or unicodedata.category(c).startswith('M')
                or c in "'-\u200c\u200d") for c in value):
        return None
    # A combining mark cannot start a word; internal/terminal virama and joining
    # controls remain part of Indic orthography.
    if not (value[0].isalpha() or value[0] == "'"):
        return None
    return value


def entries(path, code=None):
    for raw in path.read_text(encoding='utf-8').splitlines():
        raw = raw.strip()
        if not raw or raw.startswith('#'):
            continue
        fields = raw.rsplit(maxsplit=1)
        count = 1.0
        if len(fields) == 2:
            try:
                count = float(fields[1])
            except ValueError:
                continue  # multiple words are not a frequency record
            raw = fields[0]
        candidate = word(raw, code)
        if candidate and count > 0 and count < float('inf'):
            yield candidate, count
