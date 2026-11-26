#!/usr/bin/env bash
# Charter360: install the app and run this charter's Maestro flows. Written by Charter360; don't edit by hand.
# Usage: run.sh android|ios   (env: FLOWS, APP_ID, APP_PATH for ios)
set -u
mkdir -p c360-report/media
if [ "$1" = "android" ]; then
  adb install -r app.apk || { echo "adb install failed"; exit 1; }
fi
touch c360-report/.start
maestro test "$FLOWS" -e APP_ID="$APP_ID" --format junit --output c360-report/junit.xml \
  --debug-output c360-report/debug
echo "maestro exit code: $?"
# Screenshots and videos: Maestro saves them in the working folder, the flows folder or ~/.maestro/tests,
# depending on its version. Collect every new one.
find . "$HOME/.maestro/tests" \( -name '*.png' -o -name '*.mp4' \) -newer c360-report/.start \
  -not -path './c360-report/*' -exec cp {} c360-report/media/ \; 2>/dev/null
ls c360-report/media | head -50
exit 0
