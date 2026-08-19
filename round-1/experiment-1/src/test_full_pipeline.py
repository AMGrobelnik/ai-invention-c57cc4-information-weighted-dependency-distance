#!/usr/bin/env python3
"""Test the full pipeline with a tiny sample."""

import sys
sys.path.insert(0, '.')

from method import (download_ud_treebank, parse_conllu, extract_arcs, 
                    compute_raw_dd, SurprisalComputer, compute_iwdd)
import conllu

# Create a simple test sentence
test_conllu = """# sent_id = test-1
# text = The cat sat on the mat.
1   The    the    DET    DT   _   2   det   _   _
2   cat    cat    NOUN   NN   _   3   nsubj _   _
3   sat    sit    VERB   VBD  _   0   root  _   _
4   on     on     ADP    IN   _   3   prep  _   _
5   the    the    DET    DT   _   6   det   _   _
6   mat    mat    NOUN   NN   _   4   pobj  _   _
"""

print("Testing CoNLL-U parsing...")
sentences = conllu.parse(test_conllu)
print(f"  Parsed {len(sentences)} sentences")

print("\nTesting arc extraction...")
arcs = extract_arcs(sentences[0], remove_punct=True)
print(f"  Extracted {len(arcs)} arcs")

print("\nTesting RDD computation...")
rdd = compute_raw_dd(sentences[0], remove_punct=True)
print(f"  RDD: {rdd:.4f}")

print("\nTesting surprisal computation (loading model - this takes ~30s)...")
try:
    sc = SurprisalComputer(model_name="xlm-roberta-base")
    print("  Model loaded successfully")
    
    print("\nTesting IWDD computation...")
    iwdd = compute_iwdd(sentences[0], sc, method='bidirectional')
    print(f"  IWDD: {iwdd:.4f}")
    
    print("\nAll tests passed!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
