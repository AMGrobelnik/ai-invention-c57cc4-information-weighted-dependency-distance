#!/usr/bin/env python3
"""Generate full, mini, and preview versions of method_out.json."""

import json
from pathlib import Path

# Read the main output
with open("method_out.json", "r") as f:
    data = json.load(f)

# Create full version (same as method_out.json)
full_data = data.copy()
with open("full_method_out.json", "w") as f:
    json.dump(full_data, f, indent=2)

# Create mini version (first 3 examples)
mini_data = data.copy()
if "datasets" in mini_data and len(mini_data["datasets"]) > 0:
    dataset = mini_data["datasets"][0]
    if "examples" in dataset and len(dataset["examples"]) > 3:
        dataset["examples"] = dataset["examples"][:3]
with open("mini_method_out.json", "w") as f:
    json.dump(mini_data, f, indent=2)

# Create preview version (mini + truncated strings)
preview_data = json.loads(json.dumps(mini_data))
def truncate_strings(obj, max_len=200):
    if isinstance(obj, str):
        return obj[:max_len] + "..." if len(obj) > max_len else obj
    elif isinstance(obj, dict):
        return {k: truncate_strings(v, max_len) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [truncate_strings(item, max_len) for item in obj]
    return obj

preview_data = truncate_strings(preview_data, 200)
with open("preview_method_out.json", "w") as f:
    json.dump(preview_data, f, indent=2)

print("Created full_method_out.json, mini_method_out.json, preview_method_out.json")
print(f"Full size: {Path('full_method_out.json').stat().st_size} bytes")
print(f"Mini size: {Path('mini_method_out.json').stat().st_size} bytes")
print(f"Preview size: {Path('preview_method_out.json').stat().st_size} bytes")
