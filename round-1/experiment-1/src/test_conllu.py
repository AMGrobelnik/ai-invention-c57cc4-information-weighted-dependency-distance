#!/usr/bin/env python3
"""Test CoNLL-U parsing and arc extraction without full method.py import."""

import conllu

# Test CoNLL-U parsing
test_conllu = """# sent_id = test-1
# text = The cat sat.
1   The    the    DET    DT   _   2   det   _   _
2   cat    cat    NOUN   NN   _   3   nsubj _   _
3   sat    sit    VERB   VBD  _   0   root  _   _
"""

sentences = conllu.parse(test_conllu)
print(f'Parsed {len(sentences)} sentences')

# Test arc extraction logic
def extract_arcs(sentence, remove_punct=True):
    arcs = []
    tokens = [token for token in sentence if isinstance(token, dict)]
    
    if remove_punct:
        tokens = [t for t in tokens if t.get('upos', '') != 'PUNCT']
    
    pos_map = {t['id']: idx for idx, t in enumerate(tokens)}
    
    for token in tokens:
        head_id = token['head']
        if head_id != 0:
            if head_id in pos_map and token['id'] in pos_map:
                head_idx = pos_map[head_id]
                dep_idx = pos_map[token['id']]
                head_token = tokens[head_idx]['form']
                dep_token = token['form']
                dep_rel = token['deprel']
                arcs.append((head_idx, dep_idx, head_token, dep_token, dep_rel))
    
    return arcs

arcs = extract_arcs(sentences[0])
print(f'Extracted {len(arcs)} arcs:')
for arc in arcs:
    print(f'  {arc}')

# Test RDD computation
def compute_raw_dd(sentence, remove_punct=True):
    arcs = extract_arcs(sentence, remove_punct)
    if not arcs:
        return None
    distances = [abs(head_idx - dep_idx) for head_idx, dep_idx, _, _, _ in arcs]
    return sum(distances) / len(distances)

rdd = compute_raw_dd(sentences[0])
print(f'RDD: {rdd}')

print('\nBasic tests passed!')
