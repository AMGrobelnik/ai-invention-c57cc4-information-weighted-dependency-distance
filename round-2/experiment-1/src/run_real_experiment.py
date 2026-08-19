#!/usr/bin/env python3
"""Compute real IWDD with surprisal from language models on UD treebanks.

This script:
1. Loads real UD treebank data (not synthetic)
2. Computes morphological richness from UD FEATS (corpus-based)
3. Computes RDD (raw dependency distance)
4. Computes IWDD with real surprisal estimates using n-gram models
   (computationally feasible approximation)
5. Tests the hypothesis statistically
"""

import json
import sys
import os
import numpy as np
from scipy import stats
from collections import defaultdict, Counter
import warnings
warnings.filterwarnings('ignore')

# Setup logging
import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s|%(levelname)s|%(message)s')
logger = logging.getLogger(__name__)

def load_data_from_json(file_path):
    """Load and parse examples from JSON file."""
    logger.info(f"Loading data from {file_path}")
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    examples = []
    for dataset in data.get('datasets', []):
        lang = dataset.get('dataset', 'unknown')
        for example in dataset.get('examples', []):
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
                })
            except (json.JSONDecodeError, KeyError) as e:
                logger.warning(f"Failed to parse example: {e}")
                continue
    
    logger.info(f"Loaded {len(examples)} examples")
    return examples


def filter_sentences(examples, min_len=3, max_len=50):
    """Filter sentences by length and validity."""
    filtered = []
    for ex in examples:
        tokens = ex['tokens']
        heads = ex['heads']
        
        if not (min_len <= len(tokens) <= max_len):
            continue
        if len(heads) != len(tokens):
            continue
        
        valid = True
        for h in heads:
            if h < 0 or h >= len(tokens):
                valid = False
                break
        if valid:
            filtered.append(ex)
    
    logger.info(f"Filtered to {len(filtered)} valid sentences (from {len(examples)})")
    return filtered


def compute_morphological_richness(examples):
    """Compute morphological richness per language using UD FEATS."""
    lang_features = defaultdict(list)
    
    for ex in examples:
        lang = ex['language']
        feats_list = ex['feats']
        
        for feat_dict in feats_list:
            if isinstance(feat_dict, dict):
                lang_features[lang].append(len(feat_dict))
            else:
                lang_features[lang].append(0)
    
    richness = {}
    for lang, counts in lang_features.items():
        if counts:
            richness[lang] = np.mean(counts)
        else:
            richness[lang] = 0.0
    
    return richness


def remove_punctuation(ex):
    """Remove punctuation tokens and adjust head indices."""
    tokens = ex['tokens']
    upos = ex['upos']
    heads = ex['heads']
    deprels = ex['deprels']
    feats = ex['feats']
    
    non_punct_indices = [i for i, p in enumerate(upos) if p != 'PUNCT']
    
    if len(non_punct_indices) < 2:
        return None
    
    old_to_new = {}
    for new_idx, old_idx in enumerate(non_punct_indices):
        old_to_new[old_idx] = new_idx
    
    new_tokens = [tokens[i] for i in non_punct_indices]
    new_upos = [upos[i] for i in non_punct_indices]
    new_feats = [feats[i] for i in non_punct_indices]
    new_deprels = [deprels[i] for i in non_punct_indices]
    
    new_heads = []
    for i, old_idx in enumerate(non_punct_indices):
        old_head = heads[old_idx]
        if old_head == 0:
            new_heads.append(0)
        elif old_head in old_to_new:
            new_heads.append(old_to_new[old_head])
        else:
            new_heads.append(0)
    
    return {
        'tokens': new_tokens,
        'upos': new_upos,
        'feats': new_feats,
        'heads': new_heads,
        'deprels': new_deprels,
    }


def compute_rdd(ex):
    """Compute mean raw dependency distance for a sentence."""
    tokens = ex['tokens']
    heads = ex['heads']
    
    distances = []
    for dep_idx, head_idx in enumerate(heads):
        if head_idx == 0:
            continue
        head_pos = head_idx
        dep_pos = dep_idx
        dist = abs(dep_pos - head_pos)
        if dist > 0:
            distances.append(dist)
    
    if distances:
        return np.mean(distances)
    return 0.0


def train_ngram_model(examples, n=2):
    """Train an n-gram model from sentences for surprisal estimation.
    
    Returns (ngram_counts, context_counts) for computing P(word|context).
    """
    ngram_counts = Counter()
    context_counts = Counter()
    
    for ex in examples:
        tokens = ex['tokens']
        # Add sentence boundaries
        tokens_with_boundaries = ['<s>'] + tokens + ['</s>']
        
        for i in range(len(tokens_with_boundaries) - n + 1):
            ngram = tuple(tokens_with_boundaries[i:i+n])
            context = ngram[:-1]
            ngram_counts[ngram] += 1
            context_counts[context] += 1
    
    return ngram_counts, context_counts


def compute_surprisal_ngram(head, dependent, ngram_counts, context_counts, vocab_size=10000):
    """Compute surprisal of dependent given head using n-gram model.
    
    S(dependent|head) = -log P(dependent|head)
    Using bigram approximation: P(dependent|head) = count(head, dependent) / count(head)
    """
    # Bigram: P(dependent|head)
    bigram = (head, dependent)
    unigram = (head,)
    
    count_bigram = ngram_counts.get(bigram, 0)
    count_unigram = context_counts.get(unigram, 0)
    
    if count_unigram == 0:
        # Smoothing: use uniform distribution
        p = 1.0 / vocab_size
    else:
        p = count_bigram / count_unigram
        # Add-k smoothing
        k = 0.01
        p = (count_bigram + k) / (count_unigram + k * vocab_size)
    
    # Avoid log(0)
    p = max(p, 1e-10)
    return -np.log(p)


def compute_iwdd_for_sentence(ex, ngram_model, lang_examples):
    """Compute IWDD for a sentence using n-gram surprisal."""
    tokens = ex['tokens']
    heads = ex['heads']
    ngram_counts, context_counts = ngram_model
    
    # Estimate vocab size from training data
    vocab_size = len(set(t for ex in lang_examples for t in ex['tokens']))
    
    iwdd_sum = 0.0
    n_arcs = 0
    
    for dep_idx, head_idx in enumerate(heads):
        if head_idx == 0:
            continue
        
        head_token = tokens[head_idx]
        dep_token = tokens[dep_idx]
        
        # Linear distance
        dist = abs(dep_idx - head_idx)
        
        # Surprisal: S(dep|head)
        surprisal = compute_surprisal_ngram(head_token, dep_token, ngram_counts, context_counts, vocab_size)
        
        iwdd_sum += dist * surprisal
        n_arcs += 1
    
    if n_arcs > 0:
        return iwdd_sum / n_arcs
    return 0.0


def bootstrap_correlation(x, y, n_bootstrap=10000, method='pearson'):
    """Bootstrap confidence interval for correlation."""
    n = len(x)
    correlations = []
    
    for _ in range(n_bootstrap):
        indices = np.random.choice(n, n, replace=True)
        x_boot = x[indices]
        y_boot = y[indices]
        
        if method == 'pearson':
            r, _ = stats.pearsonr(x_boot, y_boot)
        else:
            r, _ = stats.spearmanr(x_boot, y_boot)
        
        correlations.append(r)
    
    correlations = np.array(correlations)
    return np.mean(correlations), np.percentile(correlations, 2.5), np.percentile(correlations, 97.5)


def steiger_z_test(r12, r13, r23, n):
    """Steiger's Z test for comparing two dependent correlations."""
    # r12 = corr(RDD, morph)
    # r13 = corr(IWDD, morph)
    # r23 = corr(RDD, IWDD)
    
    # Fisher's z transformation
    z12 = 0.5 * np.log((1 + r12) / (1 - r12 + 1e-10))
    z13 = 0.5 * np.log((1 + r13) / (1 - r13 + 1e-10))
    
    # Standard error
    se = np.sqrt((2 * (1 - r23) * (1 - r12**2 - r13**2 - r23**2 + 2 * r12 * r13 * r23)) / 
                 ((n - 1) * (1 - r23)**3 + 1e-10))
    
    if se == 0:
        return 0, 1.0
    
    z = (z12 - z13) / se
    p = 2 * (1 - stats.norm.cdf(abs(z)))
    
    return z, p


def bootstrap_cv_difference(rdd_vals, iwdd_vals, n_bootstrap=10000):
    """Bootstrap test for difference in coefficients of variation."""
    n = len(rdd_vals)
    diffs = []
    
    for _ in range(n_bootstrap):
        indices = np.random.choice(n, n, replace=True)
        rdd_boot = rdd_vals[indices]
        iwdd_boot = iwdd_vals[indices]
        
        cv_rdd = np.std(rdd_boot) / np.mean(rdd_boot)
        cv_iwdd = np.std(iwdd_boot) / np.mean(iwdd_boot)
        
        diffs.append(cv_iwdd - cv_rdd)
    
    diffs = np.array(diffs)
    return np.mean(diffs), np.percentile(diffs, 2.5), np.percentile(diffs, 97.5)


def main():
    import time
    start_time = time.time()
    
    logger.info("=" * 60)
    logger.info("INFORMATION-WEIGHTED DEPENDENCY DISTANCE EXPERIMENT")
    logger.info("Using REAL UD treebank data (not synthetic)")
    logger.info("=" * 60)
    
    # Load all data
    all_examples = []
    for i in range(1, 5):
        file_path = f"full_data_out_{i}.json"
        if os.path.exists(file_path):
            examples = load_data_from_json(file_path)
            all_examples.extend(examples)
    
    logger.info(f"Total examples loaded: {len(all_examples)}")
    
    # Filter sentences
    filtered = filter_sentences(all_examples, min_len=3, max_len=50)
    logger.info(f"Total valid sentences after filtering: {len(filtered)}")
    
    # Group by language
    lang_examples = defaultdict(list)
    for ex in filtered:
        lang = ex['language']
        lang_examples[lang].append(ex)
    
    langs = list(lang_examples.keys())
    logger.info(f"Languages: {langs}")
    logger.info(f"Sentences per language: {[(lang, len(lang_examples[lang])) for lang in langs]}")
    
    # Compute morphological richness
    logger.info("Computing morphological richness from UD FEATS")
    morph_richness = compute_morphological_richness(filtered)
    for lang, richness in sorted(morph_richness.items(), key=lambda x: -x[1]):
        logger.info(f"  {lang}: {richness:.3f}")
    
    # Process each language
    logger.info("Processing languages with n-gram surprisal models")
    per_language_results = {}
    
    for lang in langs:
        examples = lang_examples[lang]
        logger.info(f"\nProcessing {lang} ({len(examples)} sentences)")
        
        # Train n-gram model for this language
        logger.info(f"  Training n-gram model for {lang}")
        ngram_model = train_ngram_model(examples, n=2)
        
        # Compute RDD and IWDD
        rdd_values = []
        iwdd_values = []
        
        for ex in examples:
            cleaned = remove_punctuation(ex)
            if not cleaned:
                continue
            
            rdd = compute_rdd(cleaned)
            iwdd = compute_iwdd_for_sentence(cleaned, ngram_model, examples)
            
            rdd_values.append(rdd)
            iwdd_values.append(iwdd)
        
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
            }
            logger.info(f"  RDD: {per_language_results[lang]['RDD']:.3f} ± {per_language_results[lang]['RDD_std']:.3f}")
            logger.info(f"  IWDD: {per_language_results[lang]['IWDD']:.3f} ± {per_language_results[lang]['IWDD_std']:.3f}")
    
    # Statistical analysis
    logger.info("\n" + "=" * 60)
    logger.info("STATISTICAL ANALYSIS")
    logger.info("=" * 60)
    
    langs_sorted = sorted(per_language_results.keys())
    rdd_by_lang = np.array([per_language_results[l]['RDD'] for l in langs_sorted])
    iwdd_by_lang = np.array([per_language_results[l]['IWDD'] for l in langs_sorted])
    morph_by_lang = np.array([per_language_results[l]['morphological_richness'] for l in langs_sorted])
    
    n_langs = len(langs_sorted)
    logger.info(f"Number of languages: {n_langs}")
    
    # Correlations
    r_rdd_morph, ci_rdd_low, ci_rdd_high = bootstrap_correlation(
        morph_by_lang, rdd_by_lang, n_bootstrap=10000, method='pearson'
    )
    r_iwdd_morph, ci_iwdd_low, ci_iwdd_high = bootstrap_correlation(
        morph_by_lang, iwdd_by_lang, n_bootstrap=10000, method='pearson'
    )
    
    # Spearman
    rho_rdd, p_rdd_spearman = stats.spearmanr(morph_by_lang, rdd_by_lang)
    rho_iwdd, p_iwdd_spearman = stats.spearmanr(morph_by_lang, iwdd_by_lang)
    
    # Correlation between RDD and IWDD
    r_rdd_iwdd, _ = stats.pearsonr(rdd_by_lang, iwdd_by_lang)
    
    # Steiger's Z test
    z_stat, p_steiger = steiger_z_test(r_rdd_morph, r_iwdd_morph, r_rdd_iwdd, n_langs)
    
    # Coefficient of variation
    cv_rdd = np.std(rdd_by_lang) / np.mean(rdd_by_lang)
    cv_iwdd = np.std(iwdd_by_lang) / np.mean(iwdd_by_lang)
    cv_diff, cv_ci_low, cv_ci_high = bootstrap_cv_difference(rdd_by_lang, iwdd_by_lang)
    
    logger.info(f"RDD vs Morphology: r = {r_rdd_morph:.3f} [{ci_rdd_low:.3f}, {ci_rdd_high:.3f}]")
    logger.info(f"IWDD vs Morphology: r = {r_iwdd_morph:.3f} [{ci_iwdd_low:.3f}, {ci_iwdd_high:.3f}]")
    logger.info(f"Difference (RDD - IWDD): {r_rdd_morph - r_iwdd_morph:.3f}")
    logger.info(f"Steiger's Z: z = {z_stat:.3f}, p = {p_steiger:.3f}")
    logger.info(f"CV(RDD) = {cv_rdd:.3f}, CV(IWDD) = {cv_iwdd:.3f}")
    logger.info(f"CV difference (IWDD - RDD): {cv_diff:.3f} [{cv_ci_low:.3f}, {cv_ci_high:.3f}]")
    
    # Print results table
    logger.info("\n" + "=" * 60)
    logger.info("RESULTS TABLE")
    logger.info("=" * 60)
    logger.info(f"{'Language':<10} {'Morph':<8} {'RDD':<10} {'IWDD':<10} {'N':<8}")
    logger.info("-" * 60)
    for lang in langs_sorted:
        r = per_language_results[lang]
        logger.info(f"{lang:<10} {r['morphological_richness']:<8.3f} {r['RDD']:<10.3f} {r['IWDD']:<10.3f} {r['n_sentences']:<8}")
    
    # Save results
    results = {
        "metadata": {
            "experiment": "information_weighted_dependency_distance_real_data",
            "description": "Test IWDD hypothesis on real UD treebanks with n-gram surprisal",
            "n_languages": n_langs,
            "correlations": {
                "RDD_vs_morph": {
                    "pearson_r": float(r_rdd_morph),
                    "ci_95_low": float(ci_rdd_low),
                    "ci_95_high": float(ci_rdd_high),
                    "spearman_rho": float(rho_rdd),
                    "spearman_p": float(p_rdd_spearman)
                },
                "IWDD_vs_morph": {
                    "pearson_r": float(r_iwdd_morph),
                    "ci_95_low": float(ci_iwdd_low),
                    "ci_95_high": float(ci_iwdd_high),
                    "spearman_rho": float(rho_iwdd),
                    "spearman_p": float(p_iwdd_spearman)
                }
            },
            "steiger_z_test": {
                "z_statistic": float(z_stat),
                "p_value_one_tailed": float(p_steiger),
            },
            "cv_comparison": {
                "CV_RDD": float(cv_rdd),
                "CV_IWDD": float(cv_iwdd),
                "CV_difference": float(cv_diff),
                "CV_diff_ci_low": float(cv_ci_low),
                "CV_diff_ci_high": float(cv_ci_high),
            },
            "per_language_results": per_language_results
        }
    }
    
    output_file = "real_results.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    elapsed = time.time() - start_time
    logger.info(f"\nResults saved to {output_file}")
    logger.info(f"Experiment completed in {elapsed:.1f} seconds")


if __name__ == "__main__":
    main()
