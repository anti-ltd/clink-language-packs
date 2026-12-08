#!/usr/bin/env python3
"""Attach measured word-boundary priors to a staged CLEX dictionary.

Input sentences must already be segmented by the corpus preparation pipeline.
The eligibility file carries its independent-document/domain coverage gate.
Legacy phrase entries receive no boundary authority just by being in the pack.
"""
import argparse
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import struct

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('coverage', HERE/'augment-corpus-coverage.py')
coverage = importlib.util.module_from_spec(spec); spec.loader.exec_module(coverage)


def attach(lexicon, sentences, eligible, output, minimum_count=25):
    raw, words, _, _, _ = coverage.read_lexicon(lexicon)
    metadata = coverage.existing_extensions(raw, words)
    counts = Counter(sentences.read_text().split())
    allowed = set(eligible.read_text().splitlines())
    total = sum(counts.values())
    if not total:
        raise ValueError('Empty segmentation corpus')
    values = bytes(max(1, coverage.quantize(counts[word]/total, -9, 28))
                   if word in allowed and counts[word] >= minimum_count else 0 for word in words)
    if not any(values):
        raise ValueError('No measured segmentation words intersect the dictionary')
    # Optional extensions have fixed width and ID order. Retain every other row.
    tail_size = sum(12 + len(words)*(4 if tag == b'CBOS' else 1) for tag in metadata)
    data = bytearray(raw[:-tail_size] if tail_size else raw)
    for tag, row in metadata.items():
        if tag == b'CSEG': continue
        data += tag + struct.pack('<II', 1, len(words))
        if tag == b'CBOS':
            data += struct.pack(f'<{len(words)}I', *(row[word] for word in words))
        else:
            data += bytes(row[word] for word in words)
    data += b'CSEG' + struct.pack('<II', 1, len(words)) + values
    output.write_bytes(data)
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    return dict(format=1, words=sum(v > 0 for v in values), minimumCount=minimum_count,
                corpusSHA256=sha(sentences), eligibilitySHA256=sha(eligible),
                inputSHA256=hashlib.sha256(raw).hexdigest(), outputSHA256=sha(output))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ['lexicon', 'sentences', 'eligible', 'output', 'receipt']:
        parser.add_argument('--'+name, required=True, type=Path)
    parser.add_argument('--min-count', type=int, default=25)
    args = parser.parse_args()
    if args.min_count < 1: parser.error('--min-count must be positive')
    result = attach(args.lexicon, args.sentences, args.eligible, args.output, args.min_count)
    args.receipt.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))
