#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
xelatex -interaction=nonstopmode -halt-on-error -output-directory manuscript manuscript/Walsh_Bernard_v1_3.tex > manuscript/build.log
xelatex -interaction=nonstopmode -halt-on-error -output-directory manuscript manuscript/Walsh_Bernard_v1_3.tex >> manuscript/build.log
echo 'Rebuilt manuscript/Walsh_Bernard_v1_3.pdf'
