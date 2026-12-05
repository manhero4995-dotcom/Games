#!/bin/sh
# Rebuild index.html from fragments (order matters) and (re)inject Play Lab blocks.
set -e
cd "$(dirname "$0")"
python3 tools/inject_playlab.py
cat _part00a.html _part00b.html _part01-overview.html _part02-system.html \
    _part03-games-intro.html _part03b-playlab.html _part03c-realtest.html _part03d-reallife.html \
    _part04-game1.html _part05-game2.html _part06-game3.html _part07-game4.html \
    _part08-game5.html _part09-game6.html _part10-game7.html _part11-game8.html \
    _part12-build.html _part13-pilot.html _part14-references.html _part15-footer.html \
    > index.html
echo "Built index.html ($(wc -c < index.html) bytes)"
