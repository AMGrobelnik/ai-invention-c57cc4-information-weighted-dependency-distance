#!/usr/bin/env python3
"""Create final method_out.json in correct format."""

import json
from pathlib import Path

# Read the current results
with open("method_out.json", "r") as f:
    data = json.load(f)

# Create output in exp_gen_sol_out format (matching schema exactly)
# Schema requires: datasets array with dataset name and examples
# Each example needs: input, output (required), and optionally metadata_* or predict_* fields

examples = []
for lang, results in data.get("per_language_results", {}).items():
    example = {
        "input": f"Compute RDD and IWDD for language: {lang}",
        "output": f"RDD: {results['rdd']:.4f}, IWDD: {results['iwdd']:.4f}",
        "metadata_language": lang,
        "metadata_morph_richness": str(results['morph_richness']),
        "metadata_n_sentences": str(results['n_sentences']),
        "predict_rdd": str(results['rdd']),
        "predict_iwdd": str(results['iwdd'])
    }
    examples.append(example)

# Exact format matching schema (no additional properties)
exp_output = {
    "datasets": [
        {
            "dataset": "UD_treebanks_pilot",
            "examples": examples
        }
    ]
}

# Write the exp format output
with open("method_out.json", "w") as f:
    json.dump(exp_output, f, indent=2)

print("Created method_out.json in exp_gen_sol_out format")
print(f"Number of examples: {len(examples)}")

# Also save the full results separately
with open("pilot_results_full.json", "w") as f:
    json.dump(data, f, indent=2)

print("Saved full results to pilot_results_full.json")
