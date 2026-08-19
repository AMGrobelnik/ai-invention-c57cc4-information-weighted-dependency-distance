#!/usr/bin/env python3
"""Test UD treebank download with different URL formats."""

import requests

def test_download(url, name):
    """Test downloading from a URL."""
    print(f"\nTesting {name}: {url}")
    try:
        response = requests.get(url, timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 200:
            print(f"  Success! Got {len(response.text)} bytes")
            return response.text
    except Exception as e:
        print(f"  Error: {e}")
    return None

# Test different URL formats for English EWT
lang = "en"
treebank = "ewt"

urls = [
    f"https://github.com/UniversalDependencies/UD_{lang.upper()}-{treebank}/raw/refs/heads/master/{lang.lower()}_{treebank}-ud-train.conllu",
    f"https://raw.githubusercontent.com/UniversalDependencies/UD_{lang.upper()}-{treebank}/master/{lang.lower()}_{treebank}-ud-train.conllu",
    f"https://github.com/UniversalDependencies/UD_{lang.upper()}-{treebank}/blob/master/{lang.lower()}_{treebank}-ud-train.conllu",
    f"https://huggingface.co/datasets/universal_dependencies/{lang}_{treebank}/raw/main/{lang.lower()}_{treebank}-ud-train.conllu",
]

for url in urls:
    test_download(url, f"{lang}_{treebank}")

# Try alternative: Use HuggingFace datasets
print("\n\nTrying HuggingFace datasets...")
try:
    from datasets import load_dataset
    dataset = load_dataset(f"universal_dependencies/{lang}_{treebank}", split="train")
    print(f"  Loaded {len(dataset)} examples from HuggingFace")
    print(f"  First example keys: {dataset[0].keys()}")
except Exception as e:
    print(f"  HuggingFace error: {e}")
