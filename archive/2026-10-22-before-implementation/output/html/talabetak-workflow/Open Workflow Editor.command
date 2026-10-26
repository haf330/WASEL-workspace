#!/bin/zsh
cd -- "$(dirname -- "$0")" || exit 1
python3 editor_server.py --port 8766 --open-browser
