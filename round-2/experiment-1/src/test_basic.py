#!/usr/bin/env python3
"""Quick test script to verify data loading and basic computations."""

import json
from pathlib import Path
import numpy as np

# Load mini dataset
with open("mini_data_out.json", 'r') as f:
    data = json.load(f)

print(f"Dataset keys: {data.keys()}")
print(f"Number of languages: {len(data.get('datasets', []))}")

# Parse first example
first_dataset = data['datasets'][0]
first_example = first_dataset['examples'][0]

print(f"\nFirst example from: {first_dataset.get('dataset')}")
print(f"Language: {first_example.get('metadata_language')}")

# Parse input
input_data = json.loads(first_example['input'])
output_data = json.loads(first_example['output'])

print(f"Tokens: {input_data['tokens'][:10]}...")
print(f"Number of tokens: {len(input_data['tokens'])}")
print(f"Heads: {output_data['heads'][:10]}...")
print(f"Number of heads: {len(output_data['heads'])}")

# Test RDD computation
def compute_rdd(tokens, heads):
    """Compute raw dependency distance."""
    distances = []
    for dep_idx, head_idx in enumerate(heads):
        if head_idx == 0:  # Root
            continue
        head_pos = head_idx - 1
        dep_pos = dep_idx
        if 0 <= head_pos < len(tokens) and 0 <= dep_pos < len(tokens):
            distances.append(abs(dep_pos - head_pos))
    return np.mean(distances) if distances else 0.0

rdd = compute_rdd(input_data['tokens'], output_data['heads'])
print(f"\nRDD for first sentence: {rdd:.3f}")

# Test morphological richness computation
def compute_morph_richness(feats_list):
    """Compute mean features per token."""
    counts = []
    for feat_dict in feats_list:
        if isinstance(feat_dict, dict):
            counts.append(len(feat_dict))
        else:
            counts.append(0)
    return np.mean(counts) if counts else 0.0

richness = compute_morph_richness(input_data.get('feats', []))
print(f"Morphological richness: {richness:.3f}")

print("\n✓ Basic computations work!")
