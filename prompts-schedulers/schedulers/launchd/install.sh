#!/bin/zsh
# Install (or reinstall) all launchd jobs in this folder.
# Usage: ./schedulers/launchd/install.sh          install
#        ./schedulers/launchd/install.sh remove   uninstall
set -e
DIR="${0:A:h}"
DEST="$HOME/Library/LaunchAgents"
mkdir -p "$DEST"

for plist in "$DIR"/*.plist; do
  name="${plist:t}"
  launchctl unload "$DEST/$name" 2>/dev/null || true
  if [[ "$1" == "remove" ]]; then
    rm -f "$DEST/$name"
    echo "Removed $name"
  else
    cp "$plist" "$DEST/$name"
    launchctl load "$DEST/$name"
    echo "Installed $name"
  fi
done
