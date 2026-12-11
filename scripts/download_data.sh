#!/usr/bin/env bash
# Download the Stanford RNA 3D Folding Part 2 competition data into data/.
# Requires the Kaggle CLI, an API token and accepted competition rules.
set -euo pipefail
mkdir -p data/stanford-rna-3d-folding-2
kaggle competitions download -c stanford-rna-3d-folding-2 -p data/stanford-rna-3d-folding-2
unzip -o data/stanford-rna-3d-folding-2/stanford-rna-3d-folding-2.zip -d data/stanford-rna-3d-folding-2
ls data/stanford-rna-3d-folding-2
