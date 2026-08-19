#!/usr/bin/env python3
"""Download UD treebanks using conllu library for proper parsing."""

from loguru import logger
from pathlib import Path
import json
import sys
import requests
from conllu import parse

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")

# Expanded list for 15-20 languages
TREEBANKS = [
    # Analytic/Isolating (low morphological richness)
    ("en", "UD_English-EWT", "UniversalDependencies/UD_English-EWT", "en_ewt"),
    ("zh", "UD_Chinese-GSD", "UniversalDependencies/UD_Chinese-GSD", "zh_gsd"),
    ("vi", "UD_Vietnamese-VTB", "UniversalDependencies/UD_Vietnamese-VTB", "vi_vtb"),
    ("id", "UD_Indonesian-GSD", "UniversalDependencies/UD_Indonesian-GSD", "id_gsd"),
    
    # Moderately inflected
    ("es", "UD_Spanish-AnCora", "UniversalDependencies/UD_Spanish-AnCora", "es_ancora"),
    ("fr", "UD_French-GSD", "UniversalDependencies/UD_French-GSD", "fr_gsd"),
    ("de", "UD_German-GSD", "UniversalDependencies/UD_German-GSD", "de_gsd"),
    ("it", "UD_Italian-ISDT", "UniversalDependencies/UD_Italian-ISDT", "it_isdt"),
    ("pt", "UD_Portuguese-Bosque", "UniversalDependencies/UD_Portuguese-Bosque", "pt_bosque"),
    ("nl", "UD_Dutch-Alpino", "UniversalDependencies/UD_Dutch-Alpino", "nl_alpino"),
    
    # Highly inflected (high morphological richness)
    ("fi", "UD_Finnish-TDT", "UniversalDependencies/UD_Finnish-TDT", "fi_tdt"),
    ("hu", "UD_Hungarian-Szeged", "UniversalDependencies/UD_Hungarian-Szeged", "hu_szeged"),
    ("tr", "UD_Turkish-IMST", "UniversalDependencies/UD_Turkish-IMST", "tr_imst"),
    ("ru", "UD_Russian-GSD", "UniversalDependencies/UD_Russian-GSD", "ru_gsd"),
    ("ar", "UD_Arabic-PADT", "UniversalDependencies/UD_Arabic-PADT", "ar_padt"),
    ("cs", "UD_Czech-PDT", "UniversalDependencies/UD_Czech-PDT", "cs_pdt"),
    ("pl", "UD_Polish-PDB", "UniversalDependencies/UD_Polish-PDB", "pl_pdb"),
    ("el", "UD_Greek-GDT", "UniversalDependencies/UD_Greek-GDT", "el_gdt"),
    ("he", "UD_Hebrew-HTB", "UniversalDependencies/UD_Hebrew-HTB", "he_htb"),
]

def download_and_parse(repo, prefix, split):
    """Download and parse one CoNLL-U file."""
    url = f"https://raw.githubusercontent.com/{repo}/master/{prefix}-ud-{split}.conllu"
    try:
        r = requests.get(url, timeout=30)
        if r.status_code == 200:
            return parse(r.text)
    except:
        pass
    return []

def process_treebank(lang, treebank, repo, prefix):
    """Process one treebank: download, parse, extract features."""
    results = []
    for split in ["train", "dev", "test"]:
        sentences = download_and_parse(repo, prefix, split)
        for sent in sentences:
            if len(sent) < 3:
                continue
            forms = [t['form'] for t in sent if t['id'] is not None]  # Skip MWT
            upos = [t['upos'] for t in sent if t['id'] is not None]
            heads = [0 if (t['head'] is None or t['head'] == 0) else t['head'] - 1 for t in sent if t['id'] is not None]
            deprels = [t['deprel'] for t in sent if t['id'] is not None]
            feats = [t['feats'] if t['feats'] else {} for t in sent if t['id'] is not None]
            sent_id = sent.metadata.get('sent_id', f"{lang}_{len(results)}")
            
            if len(forms) < 3:
                continue
                
            results.append({
                "language": lang,
                "treebank": treebank,
                "sentence_id": sent_id,
                "tokens": forms,
                "upos": upos,
                "heads": heads,
                "deprels": deprels,
                "feats": feats,
                "sentence_length": len(forms),
                "is_projective": True  # Simplified for now
            })
    logger.info(f"{treebank}: {len(results)} sentences")
    return results

def main():
    output_dir = Path("temp/datasets")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    all_sentences = []
    for lang, treebank, repo, prefix in TREEBANKS:
        sentences = process_treebank(lang, treebank, repo, prefix)
        all_sentences.extend(sentences)
    
    # Save
    Path("temp/datasets/full_dataset.json").write_text(json.dumps(all_sentences, indent=2))
    logger.info(f"Total: {len(all_sentences)} sentences from {len(TREEBANKS)} treebanks")

if __name__ == "__main__":
    main()
