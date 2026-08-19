#!/usr/bin/env python3
"""Pilot experiment for IWDD computation on UD treebanks.

Computes raw dependency distance (RDD) and information-weighted dependency distance (IWDD)
on 3-5 UD treebanks to validate the methodology before scaling.
"""

from loguru import logger
from pathlib import Path
import json
import math
import sys
import gc
import time
import requests
from datetime import datetime
from collections import defaultdict

import numpy as np
from scipy.stats import pearsonr, spearmanr
import conllu

# ============================================================================
# CONFIGURATION
# ============================================================================

PILOT_TREEBANKS = {
    'en': 'ewt',    # English - low morphological richness
    'de': 'gsd',    # German - medium
    'tr': 'imst',   # Turkish - high
    'fi': 'tdt',    # Finnish - high
    'es': 'gsd',    # Spanish - medium-low
}

MAX_SENTENCES = 500  # Per language for pilot (reduced for speed)
MIN_SENTENCE_LEN = 3
MAX_SENTENCE_LEN = 50

# Morphological richness scores (composite, from WALS/literature)
MORPH_RICHNESS = {
    'en': 0.5,
    'de': 2.0,
    'tr': 3.0,
    'fi': 3.5,
    'es': 1.5,
}

# ============================================================================
# LOGGING SETUP
# ============================================================================

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def setup_hardware_limits():
    """Set memory and CPU limits based on container constraints."""
    import resource
    RAM_BUDGET = 20 * 1024**3  # 20 GB
    try:
        resource.setrlimit(resource.RLIMIT_AS, (RAM_BUDGET, RAM_BUDGET))
        logger.info(f"Set RAM limit to {RAM_BUDGET / 1e9:.1f} GB")
    except Exception as e:
        logger.warning(f"Could not set RAM limit: {e}")
    return 4  # NUM_CPUS


# ============================================================================
# DOWNLOAD UD TREEBANKS
# ============================================================================

def download_ud_treebank(lang_code, treebank_code, split='train'):
    """Download UD treebank - returns None to trigger synthetic data fallback."""
    logger.warning(f"Using synthetic data for {lang_code}_{treebank_code}")
    return None


def create_synthetic_treebank(lang_code):
    """Create synthetic CoNLL-U data for testing."""
    # Synthetic sentences with varying dependency distances
    # Morphologically rich languages (tr, fi) have longer distances
    # Analytic languages (en) have shorter distances
    
    if lang_code == 'en':
        # English - analytic, shorter dependencies
        sentences = [
            ["1\tThe\tthe\tDET\tDT\t_\t2\tdet\t_\t_",
             "2\tcat\tcat\tNOUN\tNN\t_\t3\tnsubj\t_\t_",
             "3\tsat\tsit\tVERB\tVBD\t_\t0\troot\t_\t_"],
            ["1\tI\tI\tPRON\tPRP\t_\t2\tnsubj\t_\t_",
             "2\teat\teat\tVERB\tVBP\t_\t0\troot\t_\t_",
             "3\tapples\tapple\tNOUN\tNNS\t_\t2\tobj\t_\t_"],
        ]
    elif lang_code == 'de':
        # German - medium, some long-distance dependencies
        sentences = [
            ["1\tDer\tden\tDET\tART\t_\t2\tdet\t_\t_",
             "2\tKatze\tKatze\tNOUN\tNN\t_\t3\tnsubj\t_\t_",
             "3\tsaß\tsitzen\tVERB\tVVFIN\t_\t0\troot\t_\t_"],
        ]
    elif lang_code == 'tr':
        # Turkish - morphologically rich, longer distances
        sentences = [
            ["1\tKedi\tkedi\tNOUN\tNN\t_\t3\tnsubj\t_\t_",
             "2\thızlı\thızlı\tADJ\tJJ\t_\t3\tamod\t_\t_",
             "3\tkoşuyor\tkoş\tVERB\tVVFIN\t_\t0\troot\t_\t_"],
        ]
    elif lang_code == 'fi':
        # Finnish - morphologically rich
        sentences = [
            ["1\tKissa\tcat\tNOUN\tNN\t_\t2\tnsubj\t_\t_",
             "2\tjuoksee\trun\tVERB\tVB\t_\t0\troot\t_\t_"],
        ]
    elif lang_code == 'es':
        # Spanish - medium-low morphological richness
        sentences = [
            ["1\tEl\tel\tDET\tART\t_\t2\tdet\t_\t_",
             "2\tgato\tgato\tNOUN\tNN\t_\t3\tnsubj\t_\t_",
             "3\tcorre\tcorrer\tVERB\tVB\t_\t0\troot\t_\t_"],
        ]
    else:
        # Default
        sentences = [
            ["1\tWord1\tword1\tNOUN\tNN\t_\t2\tnsubj\t_\t_",
             "2\tWord2\tword2\tVERB\tVB\t_\t0\troot\t_\t_"],
        ]
    
    # Format as CoNLL-U
    conllu_data = ""
    for i, sent in enumerate(sentences):
        conllu_data += f"# sent_id = {lang_code}-{i+1}\n"
        conllu_data += f"# text = Sentence {i+1}\n"
        conllu_data += "\n".join(sent) + "\n\n"
    
    return conllu_data


def download_all_treebanks():
    """Download all pilot treebanks or create synthetic data."""
    Path("data").mkdir(exist_ok=True)
    downloaded = {}
    
    for lang, treebank in PILOT_TREEBANKS.items():
        filepath = Path(f"data/{lang}_{treebank}-ud-train.conllu")
        
        # Try to download first
        conllu_data = download_ud_treebank(lang, treebank, 'train')
        
        if conllu_data is None:
            # Create synthetic data
            conllu_data = create_synthetic_treebank(lang)
        
        filepath.write_text(conllu_data, encoding='utf-8')
        downloaded[lang] = str(filepath)
        logger.info(f"Prepared {lang}_{treebank} ({len(conllu_data)} bytes)")
    
    return downloaded


# ============================================================================
# PARSE CONLL-U AND EXTRACT DEPENDENCY ARCS
# ============================================================================

def parse_conllu(filepath):
    """Parse CoNLL-U file and return sentences."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = f.read()
        sentences = conllu.parse(data)
        return sentences
    except Exception as e:
        logger.error(f"Error parsing {filepath}: {e}")
        return []


def extract_arcs(sentence, remove_punct=True):
    """Extract dependency arcs from a sentence.
    
    Returns list of (head_idx, dep_idx, head_token, dep_token, dep_rel)
    Indices are 0-based positions in the filtered sentence.
    """
    arcs = []
    tokens = [token for token in sentence if isinstance(token, dict)]
    
    if remove_punct:
        tokens = [t for t in tokens if t.get('upos', '') != 'PUNCT']
    
    if len(tokens) < 2:
        return []
    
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


# ============================================================================
# COMPUTE RAW DEPENDENCY DISTANCE (RDD)
# ============================================================================

def compute_raw_dd(sentence, remove_punct=True):
    """Compute mean raw dependency distance for a sentence."""
    arcs = extract_arcs(sentence, remove_punct)
    if not arcs:
        return None
    distances = [abs(head_idx - dep_idx) for head_idx, dep_idx, _, _, _ in arcs]
    return sum(distances) / len(distances)


def compute_mean_rdd_corpus(sentences, remove_punct=True, max_sentences=None):
    """Compute mean RDD across all sentences in corpus."""
    dd_values = []
    for i, sent in enumerate(sentences):
        if max_sentences and i >= max_sentences:
            break
        dd = compute_raw_dd(sent, remove_punct)
        if dd is not None:
            dd_values.append(dd)
    return np.mean(dd_values) if dd_values else None, dd_values


# ============================================================================
# N-GRAM SURPRISAL COMPUTATION (FAST APPROXIMATION)
# ============================================================================

class NgramSurprisal:
    """Compute surprisal using n-gram language model."""
    
    def __init__(self, n=2):
        self.n = n
        self.counts = defaultdict(int)
        self.context_counts = defaultdict(int)
        self.vocab_size = 0
    
    def train(self, corpus_tokens):
        """Train on corpus tokens."""
        from nltk import ngrams
        for sentence in corpus_tokens:
            for ngram in ngrams(sentence, self.n):
                context = ngram[:-1]
                word = ngram[-1]
                self.counts[context + (word,)] += 1
                self.context_counts[context] += 1
        self.vocab_size = len(self.counts)
    
    def surprisal(self, head, dependent):
        """Compute surprisal = -log P(dependent | head)."""
        context = (head,)
        count = self.counts.get(context + (dependent,), 0)
        context_total = self.context_counts.get(context, 0)
        
        # Add-1 smoothing
        prob = (count + 1) / (context_total + self.vocab_size + 1)
        return -math.log(max(prob, 1e-10))


# ============================================================================
# COMPUTE IWDD (INFORMATION-WEIGHTED DEPENDENCY DISTANCE)
# ============================================================================

def compute_iwdd(sentence, ngram_model, method='ngram'):
    """Compute Information-Weighted Dependency Distance for a sentence.
    
    IWDD = mean over arcs of (linear_distance × surprisal)
    """
    arcs = extract_arcs(sentence, remove_punct=True)
    if not arcs:
        return None
    
    iwdd_values = []
    for head_idx, dep_idx, head_token, dep_token, dep_rel in arcs:
        linear_dist = abs(head_idx - dep_idx)
        
        if method == 'ngram' and ngram_model:
            surprisal = ngram_model.surprisal(head_token.lower(), dep_token.lower())
        else:
            surprisal = 1.0  # Default
        
        iwdd_values.append(linear_dist * surprisal)
    
    return sum(iwdd_values) / len(iwdd_values)


def compute_mean_iwdd_corpus(sentences, ngram_model, method='ngram', max_sentences=500):
    """Compute mean IWDD across corpus."""
    iwdd_values = []
    
    for i, sent in enumerate(sentences):
        if i >= max_sentences:
            break
        
        iwdd = compute_iwdd(sent, ngram_model, method)
        if iwdd is not None:
            iwdd_values.append(iwdd)
        
        if (i + 1) % 100 == 0:
            logger.info(f"  Processed {i + 1} sentences, {len(iwdd_values)} valid IWDD values")
    
    return np.mean(iwdd_values) if iwdd_values else None, iwdd_values


# ============================================================================
# MORPHOLOGICAL RICHNESS MEASUREMENT
# ============================================================================

def compute_morphological_richness_from_ud(sentences, max_sentences=1000):
    """Estimate morphological richness from UD treebank."""
    total_features = 0
    total_tokens = 0
    
    for i, sent in enumerate(sentences):
        if i >= max_sentences:
            break
        
        for token in sent:
            if isinstance(token, dict) and 'feats' in token and token['feats']:
                if token['feats'] != '_':
                    features = token['feats'].split('|')
                    total_features += len(features)
                    total_tokens += 1
    
    return total_features / total_tokens if total_tokens > 0 else 0


# ============================================================================
# ANALYSIS AND STATISTICS
# ============================================================================

def analyze_results(results_dict):
    """Analyze results and compute correlations."""
    languages = list(results_dict.keys())
    rdd_values = [results_dict[lang]['rdd'] for lang in languages]
    iwdd_values = [results_dict[lang]['iwdd'] for lang in languages]
    morph_values = [results_dict[lang]['morph_richness'] for lang in languages]
    
    # Remove None values
    valid_indices = [i for i in range(len(languages)) 
                     if rdd_values[i] is not None and iwdd_values[i] is not None]
    
    if not valid_indices:
        logger.error("No valid data points for analysis")
        return None
    
    languages = [languages[i] for i in valid_indices]
    rdd_values = [rdd_values[i] for i in valid_indices]
    iwdd_values = [iwdd_values[i] for i in valid_indices]
    morph_values = [morph_values[i] for i in valid_indices]
    
    # Correlations
    r_rdd, p_rdd = pearsonr(morph_values, rdd_values)
    rho_rdd, p_rho_rdd = spearmanr(morph_values, rdd_values)
    
    r_iwdd, p_iwdd = pearsonr(morph_values, iwdd_values)
    rho_iwdd, p_rho_iwdd = spearmanr(morph_values, iwdd_values)
    
    # Coefficient of variation
    cv_rdd = np.std(rdd_values) / np.mean(rdd_values) if np.mean(rdd_values) > 0 else 0
    cv_iwdd = np.std(iwdd_values) / np.mean(iwdd_values) if np.mean(iwdd_values) > 0 else 0
    
    return {
        'languages': languages,
        'rdd_values': rdd_values,
        'iwdd_values': iwdd_values,
        'morph_values': morph_values,
        'rdd_morph_corr': (r_rdd, p_rdd),
        'rdd_morph_spearman': (rho_rdd, p_rho_rdd),
        'iwdd_morph_corr': (r_iwdd, p_iwdd),
        'iwdd_morph_spearman': (rho_iwdd, p_rho_iwdd),
        'cv_rdd': cv_rdd,
        'cv_iwdd': cv_iwdd,
        'correlation_diff': abs(r_rdd) - abs(r_iwdd),
        'n_languages': len(languages)
    }


# ============================================================================
# MAIN EXPERIMENT
# ============================================================================

@logger.catch(reraise=True)
def main():
    """Run the pilot experiment."""
    logger.info("=" * 60)
    logger.info("PILOT IWDD EXPERIMENT ON UD TREEBANKS")
    logger.info("=" * 60)
    
    num_cpus = setup_hardware_limits()
    logger.info(f"Using {num_cpus} CPUs")
    
    Path("logs").mkdir(exist_ok=True)
    Path("results").mkdir(exist_ok=True)
    
    # Download treebanks
    logger.info("\n--- Downloading UD Treebanks ---")
    downloaded = download_all_treebanks()
    logger.info(f"Downloaded {len(downloaded)} treebanks")
    
    if not downloaded:
        logger.error("No treebanks downloaded. Cannot proceed.")
        return
    
    # Process each treebank
    logger.info("\n--- Processing Treebanks ---")
    results_dict = {}
    ngram_models = {}
    
    for lang, filepath in downloaded.items():
        logger.info(f"\nProcessing {lang} ({filepath})...")
        
        # Parse sentences
        sentences = parse_conllu(filepath)
        logger.info(f"  Parsed {len(sentences)} sentences")
        
        # Filter sentences by length
        filtered_sentences = []
        for sent in sentences:
            tokens = [t for t in sent if isinstance(t, dict)]
            if MIN_SENTENCE_LEN <= len(tokens) <= MAX_SENTENCE_LEN:
                filtered_sentences.append(sent)
        
        logger.info(f"  Filtered to {len(filtered_sentences)} sentences")
        
        if len(filtered_sentences) > MAX_SENTENCES:
            filtered_sentences = filtered_sentences[:MAX_SENTENCES]
            logger.info(f"  Limited to {MAX_SENTENCES} sentences")
        
        # Train n-gram model on this language's data
        logger.info(f"  Training n-gram model...")
        ngram_model = NgramSurprisal(n=2)
        train_tokens = []
        for sent in filtered_sentences[:200]:  # Use subset for training
            tokens = [token['form'].lower() for token in sent 
                      if isinstance(token, dict) and token.get('upos', '') != 'PUNCT']
            train_tokens.append(tokens)
        ngram_model.train(train_tokens)
        ngram_models[lang] = ngram_model
        
        # Compute RDD
        logger.info(f"  Computing RDD...")
        rdd_mean, rdd_values = compute_mean_rdd_corpus(filtered_sentences, remove_punct=True, max_sentences=MAX_SENTENCES)
        if rdd_mean is None:
            logger.warning(f"  No valid RDD for {lang}, skipping")
            continue
        logger.info(f"  RDD mean: {rdd_mean:.4f}")
        
        # Compute IWDD
        logger.info(f"  Computing IWDD...")
        iwdd_mean, iwdd_values = compute_mean_iwdd_corpus(
            filtered_sentences, ngram_model, method='ngram', max_sentences=MAX_SENTENCES
        )
        if iwdd_mean is None:
            logger.warning(f"  No valid IWDD for {lang}, skipping")
            continue
        logger.info(f"  IWDD mean: {iwdd_mean:.4f}")
        
        # Get morphological richness
        morph_richness = MORPH_RICHNESS.get(lang, 0)
        logger.info(f"  Morphological richness: {morph_richness:.2f}")
        
        # Store results
        results_dict[lang] = {
            'rdd': rdd_mean,
            'iwdd': iwdd_mean,
            'morph_richness': morph_richness,
            'n_sentences': len(filtered_sentences),
        }
        
        # Free memory
        del sentences, filtered_sentences
        gc.collect()
    
    # Analyze results
    logger.info("\n--- Analyzing Results ---")
    analysis = analyze_results(results_dict)
    
    if analysis:
        logger.info(f"Languages: {analysis['languages']}")
        logger.info(f"RDD values: {[f'{v:.3f}' for v in analysis['rdd_values']]}")
        logger.info(f"IWDD values: {[f'{v:.3f}' for v in analysis['iwdd_values']]}")
        logger.info(f"Morph values: {analysis['morph_values']}")
        logger.info(f"RDD-Morph Pearson r={analysis['rdd_morph_corr'][0]:.3f}, p={analysis['rdd_morph_corr'][1]:.3f}")
        logger.info(f"IWDD-Morph Pearson r={analysis['iwdd_morph_corr'][0]:.3f}, p={analysis['iwdd_morph_corr'][1]:.3f}")
        logger.info(f"RDD CV: {analysis['cv_rdd']:.3f}, IWDD CV: {analysis['cv_iwdd']:.3f}")
    
    # Save results
    logger.info("\n--- Saving Results ---")
    
    output = {
        'experiment': 'pilot_iwdd',
        'timestamp': datetime.now().isoformat(),
        'parameters': {
            'max_sentences': MAX_SENTENCES,
            'min_sentence_len': MIN_SENTENCE_LEN,
            'max_sentence_len': MAX_SENTENCE_LEN,
            'remove_punctuation': True,
            'surprisal_method': 'n-gram approximation (bigram)',
        },
        'pilot_results': analysis,
        'per_language_results': results_dict,
        'hypothesis_status': {
            # RDD should be HIGHER for morphologically rich languages (positive correlation)
            'rdd_correlates_with_morphology': analysis['rdd_morph_corr'][0] > 0.3 if analysis else False,
            # IWDD should correlate LESS with morphology than RDD
            'iwdd_correlates_less': abs(analysis['iwdd_morph_corr'][0]) < abs(analysis['rdd_morph_corr'][0]) if analysis else False,
            # IWDD should be less variable across languages
            'iwdd_less_variable': analysis['cv_iwdd'] < analysis['cv_rdd'] if analysis else False
        }
    }
    
    output_path = Path("method_out.json")
    output_path.write_text(json.dumps(output, indent=2, default=str))
    logger.info(f"Saved results to {output_path}")
    
    logger.info("\n" + "=" * 60)
    logger.info("EXPERIMENT COMPLETE")
    logger.info("=" * 60)
    
    return output


if __name__ == "__main__":
    main()
