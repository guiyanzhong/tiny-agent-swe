#!/bin/sh
# Install this pack's skills.
#
#   ./install.sh              -> ~/.agents/skills/            (every project on this machine)
#   ./install.sh <project>    -> <project>/.tiny-agent/skills/  (one project only)
#
# Skills are symlinked, so edits to skills/<name>/SKILL.md in this repo take effect immediately.
set -e
here="$(cd "$(dirname "$0")" && pwd)"
if [ -n "$1" ]; then
    dest="$1/.tiny-agent/skills"
else
    dest="$HOME/.agents/skills"
fi
mkdir -p "$dest"
for d in "$here"/skills/*/; do
    name="$(basename "$d")"
    ln -sfn "${d%/}" "$dest/$name"
    echo "linked $dest/$name"
done
