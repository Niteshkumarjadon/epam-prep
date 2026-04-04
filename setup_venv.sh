#!/usr/bin/env bash
# Run from epam-prep: bash setup_venv.sh
set -euo pipefail
cd "$(dirname "$0")"
python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install -U pip
pip install -r requirements.txt
python -m ipykernel install --user --name epam-prep --display-name "Python (epam-prep)" 2>/dev/null || true
echo ""
echo "Done. For every session:"
echo "  cd $(pwd) && source .venv/bin/activate"
echo "Jupyter: jupyter notebook notebooks/interactive_prep.ipynb"
echo "In VS Code/Cursor: pick interpreter .venv/bin/python, then open the notebook."
