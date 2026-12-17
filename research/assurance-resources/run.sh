#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 check.py
python3 legal_review.py
python3 -m unittest discover -s . -p 'test_*.py'
python3 reproduce.py --verify
if [ "${1:-}" = "--formal" ]; then
    python3 formal.py
fi
