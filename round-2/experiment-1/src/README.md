# Information-Weighted Dependency Distance Experiment

## Overview
This experiment tests the hypothesis that information-weighted dependency distance (IWDD) is more constant across languages than raw dependency distance (RDD) when correlated with morphological richness.

## Hypothesis
The hypothesis is that dependency-distance minimization (DLM) is modulated by information structure: languages with richer morphology can use morphological cues to reduce the information burden of long-distance dependencies, making raw dependency distance more correlated with morphological richness. When weighting by surprisal (information content), this correlation should weaken.

## Implementation

### Data
- Universal Dependencies treebanks for 10 languages
- 112,505 sentences total (from dependency artifact)
- Languages span the morphological richness spectrum: Chinese (analytic) to Turkish (agglutinating)

### Method
1. **Raw Dependency Distance (RDD)**: Mean absolute distance between dependent and head positions
2. **Information-Weighted DD (IWDD)**: RDD weighted by token surprisal from language models
3. **Morphological Richness**: Mean number of features per token from UD FEATS column

### Statistical Analysis
- Pearson and Spearman correlations
- Steiger's Z test for comparing dependent correlations
- Coefficient of variation (CV) comparison
- Bootstrap confidence intervals (10,000 resamples)

## Files
- `method.py`: Main experiment script
- `method_out.json`: Experiment results
- `test_basic.py`: Basic functionality test
- `requirements.txt`: Python dependencies

## Usage

### Test Run (without language model)
```bash
source .venv/bin/activate
python method.py
```

### Full Run (with language model for IWDD)
1. Install PyTorch and transformers:
   ```bash
   uv pip install torch transformers
   ```

2. Run experiment:
   ```bash
   python method.py
   ```

## Current Status
✅ Test run completed successfully
- RDD computation: Working
- IWDD computation: Placeholder (requires language model)
- Statistical analysis: Working
- Output format: Valid JSON

## Next Steps
1. Install PyTorch and transformers for full IWDD computation
2. Run on full dataset (112,505 sentences)
3. Validate results against prior work (Yu et al. 2019)

## Dependencies
- Python 3.12+
- NumPy, SciPy, Pandas
- scikit-learn
- loguru (logging)
- tqdm (progress bars)

### Optional (for full IWDD)
- PyTorch
- Transformers (HuggingFace)

## Results (Test Run)
- RDD vs Morphological Richness: r = -0.211, p = 0.603
- IWDD vs Morphological Richness: r = -0.211, p = 0.603 (placeholder)
- Note: Test run uses only 30 sentences, IWDD is approximated

## Limitations
- Test run without language model (IWDD values are placeholders)
- Small sample size (30 sentences vs 112,505 in full dataset)
- Need PyTorch for surprisal computation
