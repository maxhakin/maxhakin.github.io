#!/bin/zsh
# Double-click to run the dev blog editor and open it in the browser.
# A Terminal window stays open while it runs: close it (or press Ctrl+C) to stop.
# Copy this file to the Desktop; it finds the site by its full path.

SITE="$HOME/GitHub/maxhakin.github.io"
URL="http://localhost:8767/dev-blog/legacy/"

cd "$SITE" || { echo "Can't find the site at $SITE"; read -k1 "?Press any key to close."; exit 1; }

# Already running? Just open it.
if lsof -nP -iTCP:8767 -sTCP:LISTEN >/dev/null 2>&1; then
	echo "The editor is already running; opening it."
	open "$URL"
	exit 0
fi

# Open the browser as soon as the editor answers (it builds the pages first).
(
	for i in {1..150}; do
		if curl -s -o /dev/null "$URL"; then open "$URL"; exit 0; fi
		sleep 0.2
	done
	echo "The editor didn't start; see the messages above."
) &

exec python3 _tools/devblog_editor.py
