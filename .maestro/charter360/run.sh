#!/usr/bin/env bash
# Charter360: install the app and run this charter's Maestro flows. Written by Charter360; don't edit by hand.
# Usage: run.sh android|ios   (env: FLOWS, APP_ID, APP_PATH for ios)
set -u
mkdir -p c360-report/media
if [ "$1" = "android" ]; then
  adb install -r app.apk || { echo "adb install failed"; exit 1; }
fi
touch c360-report/.start
# --test-output-dir: Maestro 2.x saves each takeScreenshot there (takeScreenshot/W1.png), not in the working folder.
maestro test "$FLOWS" -e APP_ID="$APP_ID" --format junit --output c360-report/junit.xml \
  --test-output-dir c360-report/output --debug-output c360-report/debug
echo "maestro exit code: $?"
# What the screen showed when the tests ended (helps when a flow can't find the app at all).
if [ "$1" = "android" ]; then adb exec-out screencap -p > c360-report/media/end-of-run.png 2>/dev/null
else xcrun simctl io booted screenshot c360-report/media/end-of-run.png >/dev/null 2>&1; fi
maestro --version 2>/dev/null | head -1
# Screenshots and videos: Maestro saves them in the working folder, the flows folder or ~/.maestro/tests,
# depending on its version. Collect every new one.
find . "$HOME/.maestro/tests" \( -name '*.png' -o -name '*.mp4' \) -newer c360-report/.start \
  -not -path './c360-report/*' -exec cp {} c360-report/media/ \; 2>/dev/null
ls c360-report/media | head -50
exit 0
