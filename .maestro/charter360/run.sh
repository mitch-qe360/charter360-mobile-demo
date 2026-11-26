#!/usr/bin/env bash
# Charter360: install the app and run this charter's Maestro flows. Written by Charter360; don't edit by hand.
# Usage: run.sh android|ios   (env: FLOWS, APP_ID, APP_PATH for ios)
set -u
mkdir -p c360-report/media
if [ "$1" = "android" ]; then
  adb install -r app.apk || { echo "adb install failed"; exit 1; }
fi
maestro test "$FLOWS" -e APP_ID="$APP_ID" --format junit --output c360-report/junit.xml \
  --debug-output c360-report/debug
echo "maestro exit code: $?"
find . -maxdepth 1 \( -name '*.png' -o -name '*.mp4' \) -exec mv {} c360-report/media/ \; 2>/dev/null
exit 0
