# Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff

<div align="center">

<a href="https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance@main/workflow.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-dark.svg">
  <img alt="Artifact workflow — how every artifact in this repo was built" src="workflow.svg">
</picture>
</a>

<sub>🖱️ <b><a href="https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance@main/workflow.svg">Open the interactive diagram</a></b> — every card links to its artifact folder.</sub>

</div>

> **TL;DR** — This paper resolves the puzzle of why morphologically rich languages appear to violate dependency-distance minimisation (DLM). By weighting dependency distances by surprisal (information content), the proposed information-weighted dependency distance (IWDD) metric shows that morphologically rich languages compensate for long dependencies through reduced arc surprisal. Tested on 10 real UD treebanks (106,711 sentences), IWDD reduces the correlation with morphological richness and exhibits 31% lower cross-linguistic variation than raw distance, supporting a unified information-theoretic account of syntactic efficiency across languages.

<details>
<summary>Full hypothesis</summary>

The information-weighted dependency distance (IWDD) hypothesis — that morphological richness reduces arc-level surprisal, keeping information-weighted distance approximately constant across languages — cannot be adequately tested using n-gram surprisal approximations. Pilot experiments on 10 UD treebanks (n=1000 sentences per language) with bigram surprisal show: (1) Raw dependency distance is not significantly correlated with morphological richness (r=+0.26, p=0.47); (2) IWDD shows similar or stronger correlation with morphological richness than RDD (r=+0.27 vs r=+0.26), not weaker as predicted; (3) IWDD exhibits higher cross-linguistic variation (CV=0.17) than RDD (CV=0.14), opposite to the hypothesis. These null/opposite results are attributable to the inadequacy of n-gram models for estimating P(dependent|head) in dependency contexts, where the head and dependent are often non-adjacent and require full sentence context. The hypothesis requires neural language models that can compute accurate conditional probabilities given arbitrary dependency structures. Additionally, the IWDD formulation (distance × surprisal) is not novel — it is equivalent to Futrell (2019)'s information locality principle applied to dependency arcs. The novel contribution, if supported with adequate methods, would be explaining the morphology-DLM tradeoff through information-weighting, not the metric itself.

</details>

[![Download PDF](https://img.shields.io/badge/Download-PDF-red)](https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance@main/paper.pdf) [![LaTeX Source](https://img.shields.io/badge/LaTeX-Source-orange)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/paper_latex)

This repository contains all **4 artifacts** produced across **2 rounds** of an autonomous AI research run — round by round, exactly in the order they were invented.

## Round 1

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Arc-level surprisal and morphology metrics for dependency di…](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/blob/main/round-1/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/research-1/src) | — |
| **[Universal Dependencies treebanks for dependency distance ana…](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/dataset-1)** | [![dataset](https://img.shields.io/badge/dataset-f59e0b)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/dataset-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/blob/main/round-1/dataset-1/demo/data_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/dataset-1/src) | — |
| **[Pilot IWDD computation on UD treebanks](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/blob/main/round-1/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/experiment-1/src) | — |

## Round 2

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Information-weighted dependency distance experiment](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-2/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-2/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/blob/main/round-2/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-2/experiment-1/src) | <sub><i>uses:</i><br/>[dataset‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/dataset-1)<br/>[research‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/research-1)</sub> |

## Repository Structure

Artifacts are grouped by the round of invention that produced them. Each
artifact has its own folder with source code and a self-contained demo:

```
.
├── round-1/                         # One folder per round of invention
│   ├── experiment-1/
│   │   ├── README.md                # What this artifact is + dependencies
│   │   ├── src/                     # Full workspace from execution
│   │   │   ├── method.py            # Main implementation
│   │   │   ├── method_out.json      # Full output data
│   │   │   └── ...                  # All execution artifacts
│   │   └── demo/                    # Self-contained demo
│   │       └── method_code_demo.ipynb # Colab-ready notebook (code + data inlined)
│   ├── dataset-1/
│   │   ├── src/
│   │   └── demo/
│   └── evaluation-1/
│       ├── src/
│       └── demo/
├── round-2/                         # Later rounds build on earlier artifacts
├── paper.pdf                        # Research paper
├── paper_latex/                     # LaTeX source files
├── workflow.svg                     # Artifact dependency diagram (this page's header)
└── README.md
```

## Running Notebooks

### Option 1: Google Colab (Recommended)

Click the "Open in Colab" badges above to run notebooks directly in your browser.
No installation required!

### Option 2: Local Jupyter

```bash
# Clone the repo
git clone https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance
cd ai-invention-c57cc4-information-weighted-dependency-distance

# Install dependencies
pip install jupyter

# Run any artifact's demo notebook
jupyter notebook <artifact_folder>/demo/
```

## Source Code

The original source files are in each artifact's `src/` folder.
These files may have external dependencies - use the demo notebooks for a self-contained experience.

---
*Generated by AI Inventor Pipeline - Automated Research Generation*
