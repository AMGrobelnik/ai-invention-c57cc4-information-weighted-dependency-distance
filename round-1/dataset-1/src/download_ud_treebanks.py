#!/usr/bin/env python3
"""Download and parse Universal Dependencies treebanks from GitHub."""

from loguru import logger
from pathlib import Path
import json
import sys
import requests
from typing import List, Dict, Any

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

# Target treebanks: (language_code, treebank_name, github_repo, file_prefix)
TREEBANKS = [
    # Analytic/Isolating (low morphological richness)
    ("en", "UD_English-EWT", "UniversalDependencies/UD_English-EWT", "en_ewt"),
    ("en", "UD_English-GUM", "UniversalDependencies/UD_English-GUM", "en_gum"),
    ("zh", "UD_Chinese-GSD", "UniversalDependencies/UD_Chinese-GSD", "zh_gsd"),
    ("vi", "UD_Vietnamese-VTB", "UniversalDependencies/UD_Vietnamese-VTB", "vi_vtb"),
    ("id", "UD_Indonesian-GSD", "UniversalDependencies/UD_Indonesian-GSD", "id_gsd"),
    
    # Moderately inflected
    ("es", "UD_Spanish-AnCora", "UniversalDependencies/UD_Spanish-AnCora", "es_ancora"),
    ("es", "UD_Spanish-GSD", "UniversalDependencies/UD_Spanish-GSD", "es_gsd"),
    ("fr", "UD_French-GSD", "UniversalDependencies/UD_French-GSD", "fr_gsd"),
    ("fr", "UD_French-Sequoia", "UniversalDependencies/UD_French-Sequoia", "fr_sequoia"),
    ("de", "UD_German-GSD", "UniversalDependencies/UD_German-GSD", "de_gsd"),
    ("it", "UD_Italian-ISDT", "UniversalDependencies/UD_Italian-ISDT", "it_isdt"),
    ("pt", "UD_Portuguese-Bosque", "UniversalDependencies/UD_Portuguese-Bosque", "pt_bosque"),
    ("nl", "UD_Dutch-Alpino", "UniversalDependencies/UD_Dutch-Alpino", "nl_alpino"),
    ("nl", "UD_Dutch-LassySmall", "UniversalDependencies/UD_Dutch-LassySmall", "nl_lassysmall"),
    
    # Highly inflected (high morphological richness)
    ("fi", "UD_Finnish-TDT", "UniversalDependencies/UD_Finnish-TDT", "fi_tdt"),
    ("hu", "UD_Hungarian-Szeged", "UniversalDependencies/UD_Hungarian-Szeged", "hu_szeged"),
    ("tr", "UD_Turkish-IMST", "UniversalDependencies/UD_Turkish-IMST", "tr_imst"),
    ("ru", "UD_Russian-SynTagRus", "UniversalDependencies/UD_Russian-SynTagRus", "ru_syntagrus"),
    ("ru", "UD_Russian-GSD", "UniversalDependencies/UD_Russian-GSD", "ru_gsd"),
    ("ar", "UD_Arabic-PADT", "UniversalDependencies/UD_Arabic-PADT", "ar_padt"),
    ("cs", "UD_Czech-PDT", "UniversalDependencies/UD_Czech-PDT", "cs_pdt"),
    ("pl", "UD_Polish-PDB", "UniversalDependencies/UD_Polish-PDB", "pl_pdb"),
    ("el", "UD_Greek-GDT", "UniversalDependencies/UD_Greek-GDT", "el_gdt"),
    ("he", "UD_Hebrew-HTB", "UniversalDependencies/UD_Hebrew-HTB", "he_htb"),
    ("bg", "UD_Bulgarian-BTB", "UniversalDependencies/UD_Bulgarian-BTB", "bg_btb"),
    ("sv", "UD_Swedish-Talbanken", "UniversalDependencies/UD_Swedish-Talbanken", "sv_talbanken"),
    ("da", "UD_Danish-DDT", "UniversalDependencies/UD_Danish-DDT", "da_ddt"),
    ("no", "UD_Norwegian-Bokmaal", "UniversalDependencies/UD_Norwegian-Bokmaal", "no_bokmaal"),
]

def download_conllu_file(repo: str, file_prefix: str, split: str) -> str:
    """Download a CoNLL-U file from GitHub using correct naming pattern."""
    filename = f"{file_prefix}-ud-{split}.conllu"
    url = f"https://raw.githubusercontent.com/{repo}/master/{filename}"
    logger.info(f"Downloading {url}")
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.text
    except Exception as e:
        logger.warning(f"Failed to download {url}: {e}")
        return ""

def parse_conllu(conllu_text: str) -> List[Dict[str, Any]]:
    """Parse CoNLL-U format text into list of sentences."""
    sentences = []
    current_sentence = []
    sentence_id = ""
    
    for line in conllu_text.split('\n'):
        line = line.strip()
        if not line:
            if current_sentence:
                sentences.append({
                    "sentence_id": sentence_id,
                    "tokens": current_sentence
                })
                current_sentence = []
            continue
        
        if line.startswith('#'):
            if line.startswith('# sent_id ='):
                sentence_id = line.split('=', 1)[1].strip()
            continue
        
        parts = line.split('\t')
        if len(parts) >= 10:
            try:
                token_id = int(parts[0])
                form = parts[1]
                lemma = parts[2]
                upos = parts[3]
                xpos = parts[4]
                feats = parts[5]
                head = int(parts[6]) if parts[6] != '_' else -1
                deprel = parts[7]
                deps = parts[8]
                misc = parts[9]
                
                current_sentence.append({
                    "id": token_id,
                    "form": form,
                    "lemma": lemma,
                    "upos": upos,
                    "xpos": xpos,
                    "feats": feats,
                    "head": head,
                    "deprel": deprel,
                    "deps": deps,
                    "misc": misc
                })
            except (ValueError, IndexError) as e:
                logger.warning(f"Failed to parse line: {line}: {e}")
                continue
    
    if current_sentence:
        sentences.append({
            "sentence_id": sentence_id,
            "tokens": current_sentence
        })
    
    return sentences

def process_treebank(lang: str, treebank: str, repo: str, file_prefix: str) -> List[Dict[str, Any]]:
    """Download and process a treebank."""
    results = []
    
    # Try to download train, dev, test splits
    splits = ["train", "dev", "test"]
    
    for split in splits:
        conllu_text = download_conllu_file(repo, file_prefix, split)
        
        if not conllu_text:
            continue
            
        sentences = parse_conllu(conllu_text)
        for sent in sentences:
            tokens = sent["tokens"]
            if len(tokens) < 3:  # Skip very short sentences
                continue
            
            # Extract fields
            forms = [t["form"] for t in tokens]
            upos = [t["upos"] for t in tokens]
            heads = [t["head"] for t in tokens]
            deprels = [t["deprel"] for t in tokens]
            feats = [t["feats"] for t in tokens]
            
            # Convert heads to 0-indexed (ROOT=0)
            heads_0idx = [0 if h == 0 else h - 1 for h in heads]
            
            # Check projectivity
            is_projective = check_projectivity(heads_0idx, len(tokens))
            
            results.append({
                "language": lang,
                "treebank": treebank,
                "sentence_id": sent["sentence_id"],
                "tokens": forms,
                "upos": upos,
                "heads": heads_0idx,
                "deprels": deprels,
                "feats": feats,
                "sentence_length": len(tokens),
                "is_projective": is_projective
            })
    
    logger.info(f"Processed {treebank}: {len(results)} sentences")
    return results

def check_projectivity(heads: List[int], n: int) -> bool:
    """Check if a dependency tree is projective."""
    for i in range(n):
        h = heads[i]
        if h == 0:  # ROOT
            continue
        # Check if all nodes between i and h have heads in [min(i,h), max(i,h)]
        lo = min(i, h)
        hi = max(i, h)
        for j in range(lo + 1, hi):
            if j == i or j == h:
                continue
            j_head = heads[j]
            if j_head == 0:
                continue
            if j_head < lo or j_head > hi:
                return False
    return True

@logger.catch(reraise=True)
def main():
    output_dir = Path("temp/datasets")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    all_sentences = []
    
    for lang, treebank, repo, file_prefix in TREEBANKS:
        try:
            sentences = process_treebank(lang, treebank, repo, file_prefix)
            all_sentences.extend(sentences)
        except Exception as e:
            logger.error(f"Failed to process {treebank}: {e}")
            continue
    
    # Save full dataset
    full_path = output_dir / "full_dataset.json"
    full_path.write_text(json.dumps(all_sentences, indent=2))
    logger.info(f"Saved {len(all_sentences)} sentences to {full_path}")
    
    # Save mini dataset (3 per language)
    mini_sentences = []
    lang_counts = {}
    for sent in all_sentences:
        lang = sent["language"]
        if lang_counts.get(lang, 0) < 3:
            mini_sentences.append(sent)
            lang_counts[lang] = lang_counts.get(lang, 0) + 1
    
    mini_path = output_dir / "mini_dataset.json"
    mini_path.write_text(json.dumps(mini_sentences, indent=2))
    logger.info(f"Saved {len(mini_sentences)} sentences to {mini_path}")
    
    # Print summary
    lang_summary = {}
    for sent in all_sentences:
        lang = sent["language"]
        lang_summary[lang] = lang_summary.get(lang, 0) + 1
    
    logger.info(f"Languages: {len(lang_summary)}")
    for lang, count in sorted(lang_summary.items()):
        logger.info(f"  {lang}: {count} sentences")

if __name__ == "__main__":
    main()
