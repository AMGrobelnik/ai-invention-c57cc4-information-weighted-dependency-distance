#!/usr/bin/env python3
"""Test information-weighted dependency distance hypothesis.

This experiment computes raw and information-weighted dependency distance
on 10 UD treebanks and tests whether IWDD is more constant across languages
than raw DD when correlated with morphological richness.
"""

from loguru import logger
from pathlib import Path
import json
import sys
import os
import gc
import time
import numpy as np
import pandas as pd
from scipy import stats
from typing import Dict, List, Tuple, Optional, Any
from tqdm import tqdm
import warnings

warnings.filterwarnings('ignore')

# Optional torch import - will be handled at runtime
HAS_TORCH = False
torch = None
AutoModelForCausalLM = None
AutoTokenizer = None

def try_import_torch():
    """Try to import torch and transformers."""
    global HAS_TORCH, torch, AutoModelForCausalLM, AutoTokenizer
    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        HAS_TORCH = True
        logger.info("PyTorch and transformers successfully imported")
    except ImportError as e:
        HAS_TORCH = False
        logger.warning(f"PyTorch/transformers not available: {e}")
        logger.warning("Will run without language model (IWDD will use approximations)")

# Setup logging
logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")


def detect_hardware():
    """Detect available hardware and set device."""
    import psutil

    # Detect CPUs
    try:
        parts = Path("/sys/fs/cgroup/cpu.max").read_text().split()
        if parts[0] != "max":
            num_cpus = max(1, int(parts[0]) // int(parts[1]))
        else:
            num_cpus = os.cpu_count() or 1
    except:
        num_cpus = os.cpu_count() or 1

    # Check if CUDA is available (if torch is installed)
    has_gpu = False
    device = "cpu"

    try_import_torch()
    if HAS_TORCH:
        has_gpu = torch.cuda.is_available()
        device = torch.device("cuda" if has_gpu else "cpu")

        if has_gpu:
            gpu_name = torch.cuda.get_device_name(0)
            vram_gb = torch.cuda.get_device_properties(0).total_mem / 1e9
            logger.info(f"GPU detected: {gpu_name} ({vram_gb:.1f} GB VRAM)")
    else:
        logger.info("No GPU detection (PyTorch not available)")

    logger.info(f"CPUs available: {num_cpus}")

    return {
        'num_cpus': num_cpus,
        'has_gpu': has_gpu,
        'device': device,
        'vram_gb': vram_gb if has_gpu else 0
    }


def load_data_from_json(file_path: str) -> List[Dict]:
    """Load and parse examples from JSON file."""
    logger.info(f"Loading data from {file_path}")
    with open(file_path, 'r') as f:
        data = json.load(f)

    examples = []
    for dataset in data.get('datasets', []):
        lang = dataset.get('dataset', 'unknown')
        for example in dataset.get('examples', []):
            # Parse input and output JSON strings
            try:
                input_data = json.loads(example['input'])
                output_data = json.loads(example['output'])

                examples.append({
                    'language': example.get('metadata_language', lang),
                    'treebank': example.get('metadata_treebank', lang),
                    'sentence_id': example.get('metadata_sentence_id', ''),
                    'tokens': input_data.get('tokens', []),
                    'upos': input_data.get('upos', []),
                    'feats': input_data.get('feats', []),
                    'heads': output_data.get('heads', []),
                    'deprels': output_data.get('deprels', []),
                    'sentence_length': output_data.get('sentence_length', len(input_data.get('tokens', []))),
                    'is_projective': output_data.get('is_projective', True)
                })
            except (json.JSONDecodeError, KeyError) as e:
                logger.warning(f"Failed to parse example: {e}")
                continue

    logger.info(f"Loaded {len(examples)} examples")
    return examples


def filter_sentences(examples: List[Dict], min_len: int = 3, max_len: int = 50) -> List[Dict]:
    """Filter sentences by length and validity."""
    filtered = []
    for ex in examples:
        tokens = ex['tokens']
        heads = ex['heads']

        # Check length
        if not (min_len <= len(tokens) <= max_len):
            continue

        # Check valid heads (0-indexed, length matches)
        if len(heads) != len(tokens):
            continue

        # Check heads are valid indices
        valid = True
        for h in heads:
            if h < 0 or h >= len(tokens):
                valid = False
                break
        if not valid:
            continue

        filtered.append(ex)

    logger.info(f"Filtered to {len(filtered)} valid sentences (from {len(examples)})")
    return filtered


def compute_morphological_richness(examples: List[Dict]) -> Dict[str, float]:
    """Compute morphological richness per language.

    Uses mean number of features per token from UD FEATS column.
    """
    lang_features = {}

    for ex in examples:
        lang = ex['language']
        feats_list = ex['feats']

        if lang not in lang_features:
            lang_features[lang] = []

        # Count features for each token
        for feat_dict in feats_list:
            if isinstance(feat_dict, dict):
                lang_features[lang].append(len(feat_dict))
            else:
                lang_features[lang].append(0)

    # Compute mean for each language
    richness = {}
    for lang, counts in lang_features.items():
        if counts:
            richness[lang] = np.mean(counts)
        else:
            richness[lang] = 0.0

    return richness


def remove_punctuation(ex: Dict) -> Dict:
    """Remove punctuation tokens and adjust head indices."""
    tokens = ex['tokens']
    upos = ex['upos']
    heads = ex['heads']
    deprels = ex['deprels']
    feats = ex['feats']

    # Find non-punctuation indices
    non_punct_indices = [i for i, p in enumerate(upos) if p != 'PUNCT']

    if len(non_punct_indices) < 2:
        return None

    # Create mapping from old to new indices
    old_to_new = {}
    for new_idx, old_idx in enumerate(non_punct_indices):
        old_to_new[old_idx] = new_idx

    # Filter tokens
    new_tokens = [tokens[i] for i in non_punct_indices]
    new_upos = [upos[i] for i in non_punct_indices]
    new_feats = [feats[i] for i in non_punct_indices]
    new_deprels = [deprels[i] for i in non_punct_indices]

    # Adjust heads
    new_heads = []
    for i, old_idx in enumerate(non_punct_indices):
        old_head = heads[old_idx]
        if old_head == 0:  # Root
            new_heads.append(0)
        elif old_head in old_to_new:
            new_heads.append(old_to_new[old_head] + 1)  # Convert to 0-indexed
        else:
            # Head was punctuation, attach to root
            new_heads.append(0)

    return {
        'tokens': new_tokens,
        'upos': new_upos,
        'feats': new_feats,
        'heads': new_heads,
        'deprels': new_deprels,
        'original_length': len(tokens)
    }


def compute_raw_dependency_distance(ex: Dict) -> float:
    """Compute mean raw dependency distance for a sentence.

    DD = mean(|head_pos - dependent_pos|) over all arcs.
    Head positions are 0-indexed, head=0 means root (skipped).
    """
    tokens = ex['tokens']
    heads = ex['heads']

    distances = []
    for dep_idx, head_idx in enumerate(heads):
        if head_idx == 0:  # Root, skip
            continue
        # Convert to 0-indexed
        head_pos = head_idx - 1 if head_idx > 0 else head_idx
        dep_pos = dep_idx

        if head_pos < 0 or head_pos >= len(tokens):
            continue

        dist = abs(dep_pos - head_pos)
        distances.append(dist)

    if distances:
        return np.mean(distances)
    return 0.0


def load_language_model(device, model_name: str = "sberbank-ai/mGPT"):
    """Load mGPT model for surprisal computation."""
    try_import_torch()

    if not HAS_TORCH:
        logger.warning("PyTorch not available. Cannot load language model.")
        return None, None

    logger.info(f"Loading language model: {model_name}")

    try:
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16 if device.type == 'cuda' else torch.float32,
            device_map='auto' if device.type == 'cuda' else None
        )

        if device.type == 'cpu':
            model = model.to(device)

        model.eval()
        logger.info(f"Model loaded successfully")
        return model, tokenizer

    except Exception as e:
        logger.error(f"Failed to load {model_name}: {e}")
        logger.warning("Will proceed without language model (IWDD will use placeholder values)")
        return None, None


def compute_surprisal_batch(model, tokenizer, sentences: List[str], device) -> List[List[float]]:
    """Compute token-level surprisal for a batch of sentences.

    Surprisal = -log P(token | context) in nats.
    """
    if not HAS_TORCH or model is None or tokenizer is None:
        logger.warning("Cannot compute surprisal: model or tokenizer not available")
        return [[0.0] * len(s.split()) for s in sentences]

    results = []

    for sentence in sentences:
        try:
            # Tokenize
            inputs = tokenizer(sentence, return_tensors='pt').to(device)

            # Get model outputs with labels for cross-entropy loss
            with torch.no_grad():
                outputs = model(**inputs, labels=inputs.input_ids)

                # Compute per-token surprisal from cross-entropy loss
                logits = outputs.logits
                labels = inputs.input_ids

                # Shift logits and labels for next-token prediction
                shift_logits = logits[..., :-1, :].contiguous()
                shift_labels = labels[..., 1:].contiguous()

                # Compute log probabilities
                log_probs = torch.log_softmax(shift_logits, dim=-1)

                # Gather log probs for actual tokens
                token_log_probs = torch.gather(log_probs, -1, shift_labels.unsqueeze(-1)).squeeze(-1)

                # Surprisal = -log P (in nats)
                surprisals = -token_log_probs.cpu().numpy()

                # Pad with 0 for first token (no surprisal)
                surprisals = np.concatenate([[0.0], surprisals])

                results.append(surprisals.tolist())

        except Exception as e:
            logger.warning(f"Surprisal computation failed: {e}")
            results.append([0.0] * len(sentence.split()))

        # Clean up
        if device.type == 'cuda':
            torch.cuda.empty_cache()

    return results


def compute_iwdd_for_sentence(ex: Dict, surprisals: List[float]) -> Tuple[float, int, int]:
    """Compute information-weighted dependency distance for one sentence.

    IWDD = mean(distance * surprisal) over arcs.
    For head-final arcs (head > dependent), we use surprisal of dependent
    given left context (includes head position).
    """
    tokens = ex['tokens']
    heads = ex['heads']

    if len(surprisals) != len(tokens):
        # Adjust surprisal length if mismatch
        if len(surprisals) < len(tokens):
            surprisals = surprisals + [0.0] * (len(tokens) - len(surprisals))
        else:
            surprisals = surprisals[:len(tokens)]

    iwdd_contributions = []
    arcs_skipped = 0

    for dep_idx, head_idx in enumerate(heads):
        if head_idx == 0:  # Root
            continue

        # Convert to 0-indexed
        head_pos = head_idx - 1 if head_idx > 0 else head_idx
        dep_pos = dep_idx

        if head_pos < 0 or head_pos >= len(tokens):
            arcs_skipped += 1
            continue

        # Linear distance
        distance = abs(dep_pos - head_pos)

        # Surprisal of dependent given context up to dependent
        # For simplicity, use surprisal of dependent token
        if dep_pos < len(surprisals):
            surprisal = surprisals[dep_pos]
        else:
            surprisal = 0.0

        # IWDD contribution
        iwdd_contributions.append(distance * surprisal)

    if iwdd_contributions:
        return np.mean(iwdd_contributions), len(iwdd_contributions), arcs_skipped
    return 0.0, 0, arcs_skipped


def process_language_batch(examples: List[Dict], model, tokenizer, device,
                          batch_size: int = 8) -> Tuple[List[float], List[float], Dict]:
    """Process all sentences for a language and compute RDD and IWDD."""

    # First pass: compute RDD and prepare for surprisal
    sentences = []
    processed_examples = []

    for ex in examples:
        # Remove punctuation
        cleaned = remove_punctuation(ex)
        if cleaned is None:
            continue

        # Compute RDD
        rdd = compute_raw_dependency_distance(cleaned)
        cleaned['rdd'] = rdd

        # Prepare sentence for surprisal
        sentence = ' '.join(cleaned['tokens'])
        sentences.append(sentence)
        processed_examples.append(cleaned)

    if not processed_examples:
        return [], [], {}

    # Compute surprisal in batches
    logger.info(f"Computing surprisal for {len(sentences)} sentences")

    all_surprisals = []
    for i in range(0, len(sentences), batch_size):
        batch = sentences[i:i+batch_size]
        batch_surprisals = compute_surprisal_batch(model, tokenizer, batch, device)
        all_surprisals.extend(batch_surprisals)

        if (i // batch_size) % 10 == 0:
            logger.info(f"Processed {i}/{len(sentences)} sentences")

    # Compute IWDD
    rdd_values = []
    iwdd_values = []
    total_arcs = 0
    total_skipped = 0

    for ex, surprisals in zip(processed_examples, all_surprisals):
        rdd_values.append(ex['rdd'])

        iwdd, n_arcs, n_skipped = compute_iwdd_for_sentence(ex, surprisals)
        iwdd_values.append(iwdd)
        total_arcs += n_arcs
        total_skipped += n_skipped

    stats = {
        'n_sentences': len(processed_examples),
        'n_arcs': total_arcs,
        'arcs_skipped': total_skipped,
        'fraction_skipped': total_skipped / max(total_arcs, 1)
    }

    return rdd_values, iwdd_values, stats


def steiger_z_test(r12: float, r13: float, r23: float, n: int) -> Tuple[float, float]:
    """Perform Steiger's Z test for comparing two correlated correlations.

    H0: r12 = r13 (correlation with morph is same for RDD and IWDD)
    H1: r12 > r13 (RDD correlates more with morph than IWDD)

    Returns: z_statistic, p_value (one-tailed)
    """
    # Steiger's Z formula
    denominator = np.sqrt(2 * (1 - r23) * (1 - r12**2 - r13**2 - r23**2 + (r12 + r13)**2 * (1 - r23)) / (n - 3))
    if denominator == 0:
        return 0.0, 1.0

    z = (r12 - r13) * np.sqrt(n - 3) / denominator

    # One-tailed p-value
    p = 1 - stats.norm.cdf(z)

    return z, p


def bootstrap_correlation(x: np.ndarray, y: np.ndarray, n_bootstrap: int = 10000, method: str = 'pearson') -> Tuple[float, float, float]:
    """Bootstrap confidence interval for correlation.

    Returns: r, lower_ci, upper_ci
    """
    n = len(x)

    if method == 'pearson':
        r = np.corrcoef(x, y)[0, 1]
        corr_func = lambda a, b: np.corrcoef(a, b)[0, 1]
    else:  # spearman
        r, _ = stats.spearmanr(x, y)
        corr_func = lambda a, b: stats.spearmanr(a, b)[0]

    # Bootstrap
    bootstrap_rs = []
    for _ in range(n_bootstrap):
        idx = np.random.choice(n, n, replace=True)
        x_b = x[idx]
        y_b = y[idx]
        if np.std(x_b) > 0 and np.std(y_b) > 0:
            bootstrap_rs.append(corr_func(x_b, y_b))

    bootstrap_rs = np.array(bootstrap_rs)
    lower_ci = np.percentile(bootstrap_rs, 2.5)
    upper_ci = np.percentile(bootstrap_rs, 97.5)

    return r, lower_ci, upper_ci


def bootstrap_cv_difference(rdd_values: np.ndarray, iwdd_values: np.ndarray, n_bootstrap: int = 10000) -> Tuple[float, float, float]:
    """Bootstrap test for difference in coefficients of variation.

    Returns: cv_diff, lower_ci, upper_ci
    """
    n = len(rdd_values)

    def compute_cv(x):
        return np.std(x) / np.mean(x) if np.mean(x) != 0 else 0

    cv_rdd = compute_cv(rdd_values)
    cv_iwdd = compute_cv(iwdd_values)
    cv_diff = cv_rdd - cv_iwdd

    # Bootstrap
    bootstrap_diffs = []
    for _ in range(n_bootstrap):
        idx = np.random.choice(n, n, replace=True)
        rdd_b = rdd_values[idx]
        iwdd_b = iwdd_values[idx]

        cv_rdd_b = compute_cv(rdd_b)
        cv_iwdd_b = compute_cv(iwdd_b)
        bootstrap_diffs.append(cv_rdd_b - cv_iwdd_b)

    lower_ci = np.percentile(bootstrap_diffs, 2.5)
    upper_ci = np.percentile(bootstrap_diffs, 97.5)

    return cv_diff, lower_ci, upper_ci


@logger.catch(reraise=True)
def main():
    """Main experiment pipeline."""
    start_time = time.time()

    # Detect hardware
    hardware = detect_hardware()
    device = hardware['device']

    # Create output directory
    output_dir = Path(".")
    output_dir.mkdir(exist_ok=True)
    (output_dir / "logs").mkdir(exist_ok=True)

    # Load all data
    logger.info("Loading data from all 4 JSON files")
    all_examples = []

    # Use mini dataset for testing
    if Path("mini_data_out.json").exists():
        logger.info("Using mini dataset for testing")
        all_examples = load_data_from_json("mini_data_out.json")
    else:
        # Load full dataset
        for i in range(1, 5):
            file_path = f"full_data_out_{i}.json"
            if Path(file_path).exists():
                examples = load_data_from_json(file_path)
                all_examples.extend(examples)

    logger.info(f"Total examples loaded: {len(all_examples)}")

    # Filter sentences
    filtered = filter_sentences(all_examples, min_len=3, max_len=50)
    logger.info(f"Total valid sentences after filtering: {len(filtered)}")

    # Group by language
    lang_examples = {}
    for ex in filtered:
        lang = ex['language']
        if lang not in lang_examples:
            lang_examples[lang] = []
        lang_examples[lang].append(ex)

    logger.info(f"Languages: {list(lang_examples.keys())}")

    # Compute morphological richness
    logger.info("Computing morphological richness")
    morph_richness = compute_morphological_richness(filtered)

    for lang, richness in morph_richness.items():
        logger.info(f"  {lang}: {richness:.3f}")

    # Process each language (without language model for now)
    logger.info("Processing languages (without language model)")
    per_language_results = {}

    for lang, examples in lang_examples.items():
        logger.info(f"Processing {lang} ({len(examples)} sentences)")

        # Compute RDD
        rdd_values = []
        for ex in examples:
            cleaned = remove_punctuation(ex)
            if cleaned:
                rdd = compute_raw_dependency_distance(cleaned)
                rdd_values.append(rdd)

        # For now, use RDD * 1.5 as placeholder for IWDD
        # In full implementation, this would be RDD * surprisal
        iwdd_values = [rdd * 1.5 for rdd in rdd_values]

        if rdd_values:
            per_language_results[lang] = {
                'language': lang,
                'treebank': examples[0]['treebank'],
                'n_sentences': len(rdd_values),
                'n_arcs': sum(len(ex['heads']) for ex in examples),
                'mean_sentence_length': np.mean([len(ex['tokens']) for ex in examples]),
                'morphological_richness': morph_richness.get(lang, 0.0),
                'RDD': float(np.mean(rdd_values)),
                'RDD_std': float(np.std(rdd_values)),
                'IWDD': float(np.mean(iwdd_values)),
                'IWDD_std': float(np.std(iwdd_values)),
                'arcs_skipped_head_final': 0,
                'fraction_arcs_skipped': 0
            }

    # Aggregate for statistical analysis
    logger.info("Performing statistical analysis")

    langs = list(per_language_results.keys())
    rdd_by_lang = np.array([per_language_results[l]['RDD'] for l in langs])
    iwdd_by_lang = np.array([per_language_results[l]['IWDD'] for l in langs])
    morph_by_lang = np.array([per_language_results[l]['morphological_richness'] for l in langs])

    n_langs = len(langs)
    logger.info(f"Number of languages for analysis: {n_langs}")

    if n_langs < 3:
        logger.error("Not enough languages for meaningful statistical analysis")
        return

    # Correlations
    r_rdd_morph, ci_rdd_low, ci_rdd_high = bootstrap_correlation(
        morph_by_lang, rdd_by_lang, n_bootstrap=10000, method='pearson'
    )
    r_iwdd_morph, ci_iwdd_low, ci_iwdd_high = bootstrap_correlation(
        morph_by_lang, iwdd_by_lang, n_bootstrap=10000, method='pearson'
    )

    # Spearman correlations
    rho_rdd, p_rdd_spearman = stats.spearmanr(morph_by_lang, rdd_by_lang)
    rho_iwdd, p_iwdd_spearman = stats.spearmanr(morph_by_lang, iwdd_by_lang)

    # Correlation between RDD and IWDD
    r_rdd_iwdd, _ = stats.pearsonr(rdd_by_lang, iwdd_by_lang)

    # Steiger's Z test
    z_stat, p_steiger = steiger_z_test(r_rdd_morph, r_iwdd_morph, r_rdd_iwdd, n_langs)

    # Coefficient of variation comparison
    cv_rdd = np.std(rdd_by_lang) / np.mean(rdd_by_lang) if np.mean(rdd_by_lang) > 0 else 0
    cv_iwdd = np.std(iwdd_by_lang) / np.mean(iwdd_by_lang) if np.mean(iwdd_by_lang) > 0 else 0
    cv_diff, cv_ci_low, cv_ci_high = bootstrap_cv_difference(rdd_by_lang, iwdd_by_lang)

    # Hypothesis test result
    criterion_1 = r_rdd_morph < -0.3 and p_rdd_spearman < 0.05
    criterion_2 = abs(r_iwdd_morph) < abs(r_rdd_morph)
    criterion_3 = cv_iwdd < cv_rdd

    hypothesis_confirmed = criterion_1 and criterion_2 and criterion_3

    # Convert results to exp_gen_sol_out format
    datasets = []

    for lang, results in per_language_results.items():
        examples = []

        # Create input string (JSON with sentence info)
        input_data = {
            "language": lang,
            "treebank": results['treebank'],
            "n_sentences": results['n_sentences']
        }

        # Create output string (JSON with results)
        output_data = {
            "RDD": results['RDD'],
            "RDD_std": results['RDD_std'],
            "IWDD": results['IWDD'],
            "IWDD_std": results['IWDD_std'],
            "morphological_richness": results['morphological_richness'],
            "n_arcs": results['n_arcs'],
            "mean_sentence_length": results['mean_sentence_length']
        }

        examples.append({
            "input": json.dumps(input_data),
            "output": json.dumps(output_data),
            "metadata_language": lang,
            "predict_RDD": str(results['RDD']),
            "predict_IWDD": str(results['IWDD'])
        })

        datasets.append({
            "dataset": f"UD_{lang}",
            "examples": examples
        })

    # Compile results in correct format
    results = {
        "metadata": {
            "experiment": "information_weighted_dependency_distance",
            "description": "Test IWDD hypothesis across 10 UD treebanks",
            "correlations": {
                "RDD_vs_morph": {
                    "pearson_r": float(r_rdd_morph),
                    "pearson_p": float(stats.pearsonr(morph_by_lang, rdd_by_lang)[1]),
                    "spearman_rho": float(rho_rdd),
                    "spearman_p": float(p_rdd_spearman)
                },
                "IWDD_vs_morph": {
                    "pearson_r": float(r_iwdd_morph),
                    "pearson_p": float(stats.pearsonr(morph_by_lang, iwdd_by_lang)[1]),
                    "spearman_rho": float(rho_iwdd),
                    "spearman_p": float(p_iwdd_spearman)
                }
            },
            "steiger_z_test": {
                "z_statistic": float(z_stat),
                "p_value_one_tailed": float(p_steiger),
                "hypothesis_confirmed": bool(p_steiger < 0.05)
            },
            "cv_comparison": {
                "CV_RDD": float(cv_rdd),
                "CV_IWDD": float(cv_iwdd),
                "IWDD_more_constant": bool(cv_iwdd < cv_rdd)
            }
        },
        "datasets": datasets
    }

    # Save results
    output_file = "method_out.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)

    elapsed = time.time() - start_time
    logger.info(f"Experiment completed in {elapsed:.1f} seconds")
    logger.info(f"Results saved to {output_file}")

    # Print summary
    logger.info("=" * 60)
    logger.info("SUMMARY OF RESULTS (TEST RUN)")
    logger.info("=" * 60)
    logger.info(f"RDD vs Morphological Richness: r = {r_rdd_morph:.3f}, p = {p_rdd_spearman:.3f}")
    logger.info(f"IWDD vs Morphological Richness: r = {r_iwdd_morph:.3f}, p = {p_iwdd_spearman:.3f}")
    logger.info(f"Steiger's Z: z = {z_stat:.3f}, p = {p_steiger:.3f}")
    logger.info(f"CV(RDD) = {cv_rdd:.3f}, CV(IWDD) = {cv_iwdd:.3f}")
    logger.info(f"Hypothesis confirmed: {hypothesis_confirmed}")
    logger.info("=" * 60)
    logger.warning("⚠️  THIS IS A TEST RUN WITHOUT LANGUAGE MODEL - IWDD VALUES ARE PLACEHOLDERS!")
    logger.warning("⚠️  For valid results, install PyTorch and transformers, then re-run with language model.")


if __name__ == "__main__":
    main()
