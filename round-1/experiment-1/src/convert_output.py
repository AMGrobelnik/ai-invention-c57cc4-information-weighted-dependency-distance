#!/usr/bin/env python3
"""Convert method_out.json to exp_gen_sol_out format."""

import json
from pathlib import Path

# Read current output
with open("method_out.json", "r") as f:
    data = json.load(f)

# Convert to exp_gen_sol_out format
# Schema requires: {datasets: [{dataset: str, examples: [{input: str, output: str, ...}]}]}

examples = []
for lang, results in data.get("per_language_results", {}).items():
    example = {
        "input": f"Language: {lang}, Morphological richness: {results['morph_richness']}",
        "output": f"RDD: {results['rdd']:.4f}, IWDD: {results['iwdd']:.4f}",
        "metadata_language": lang,
        "metadata_n_sentences": results['n_sentences'],
        "predict_rdd": str(results['rdd']),
        "predict_iwdd": str(results['iwdd'])
    }
    examples.append(example)

exp_format = {
    "datasets": [
        {
            "dataset": "UD_treebanks_pilot",
            "examples": examples
        }
    ]
}

# Save in exp format
with open("method_out_exp_format.json", "w") as f:
    json.dump(exp_format, f, indent=2)

print("Created method_out_exp_format.json")
print(f"Number of examples: {len(examples)}")

# Also create a simpler method_out.json that's just the results
simple_output = {
    "experiment": data["experiment"],
    "timestamp": data["timestamp"],
    "results": data["pilot_results"],
    "per_language": data["per_language_results"],
    "hypothesis_status": data["hypothesis_status"]
}

with open("method_out.json", "w") as f:
    json.dump(simple_output, f, indent=2)

print("Updated method_out.json with simplified format")
