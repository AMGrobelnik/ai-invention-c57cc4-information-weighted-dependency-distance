#!/usr/bin/env python3
"""Quick test of method.py functions."""

import sys
sys.path.insert(0, '.')

from method import extract_arcs, compute_raw_dd, parse_conllu
import conllu

# Create a minimal test CoNLL-U string
test_conllu = """# sent_id = test-1
# text = The cat sat on the mat.
1   The    the    DET    DT   _   2   det   _   _
2   cat    cat    NOUN   NN   _   3   nsubj _   _
3   sat    sit    VERB   VBD  _   0   root  _   _
4   on     on     ADP    IN   _   3   prep  _   _
5   the    the    DET    DT   _   6   det   _   _
6   mat    mat    NOUN   NN   _   4   pobj  _   _
"""

# Parse test sentence
sentences = conllu.parse(test_conllu)
print(f'Parsed {len(sentences)} sentences')

# Test arc extraction
arcs = extract_arcs(sentences[0], remove_punct=True)
print(f'Extracted {len(arcs)} arcs')
for arc in arcs:
    print(f'  {arc}')

# Test RDD computation
rdd = compute_raw_dd(sentences[0], remove_punct=True)
print(f'RDD: {rdd}')

print('\nBasic tests passed!')
