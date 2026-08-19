#!/usr/bin/env python3
"""Prepare UD treebank data for dependency distance analysis experiment.

This script loads UD treebanks from temp/datasets/ and formats them
into the exp_sel_data_out.json schema for use in the experiment pipeline.
"""

from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")

# Selected 10 datasets spanning morphological richness spectrum
SELECTED_DATASETS = [
    'UD_Chinese-GSD',      # Analytic/isolating
    'UD_English-EWT',      # Analytic
    'UD_Vietnamese-VTB',   # Analytic/isolating
    'UD_Indonesian-GSD',   # Analytic/isolating
    'UD_Spanish-AnCora',    # Moderately inflected
    'UD_French-GSD',       # Moderately inflected
    'UD_German-GSD',       # Moderately inflected
    'UD_Italian-ISDT',     # Moderately inflected
    'UD_Finnish-TDT',      # Highly inflected
    'UD_Turkish-IMST',     # Highly inflected
]

@logger.catch(reraise=True)
def main():
    # Load datasets from split files
    data = {'datasets': []}
    for i in range(1, 5):
        part_file = Path(f'full_data_out_{i}.json')
        if part_file.exists():
            part_data = json.loads(part_file.read_text())
            data['datasets'].extend(part_data['datasets'])
    
    logger.info(f"Loaded {len(data['datasets'])} datasets from split files")
    
    total_examples = sum(len(d['examples']) for d in data['datasets'])
    logger.info(f"Total examples: {total_examples}")
    
    # Verify all selected datasets are present
    dataset_names = [d['dataset'] for d in data['datasets']]
    for selected in SELECTED_DATASETS:
        if selected in dataset_names:
            logger.info(f"  ✓ {selected}")
        else:
            logger.warning(f"  ✗ {selected} not found")

if __name__ == "__main__":
    main()
