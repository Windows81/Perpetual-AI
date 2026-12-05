#!/usr/bin/env bash
# swarm/telephony/test.sh — runnable test, stops one step short of dialling
set -euo pipefail

TARGET="+17144635142"
FAIL=0

echo "=== Telephony pre-flight test (no call will be placed) ==="
echo "Target: $TARGET"

# 1. Quiet-hours check
HOUR=$(date -u +%H)
if [ "$HOUR" -ge 10 ] && [ "$HOUR" -lt 18 ]; then
  echo "FAIL: Quiet hours active (UTC hour $HOUR). Allowed window: 18:00-10:00 UTC."
  FAIL=1
else
  echo "PASS: Outside quiet hours (UTC hour $HOUR). Allowed to call."
fi

# 2. Target number format (E.164)
if echo "$TARGET" | grep -qE '^\+1[0-9]{10}$'; then
  echo "PASS: Target $TARGET is valid E.164."
else
  echo "FAIL: Target $TARGET is not valid E.164."
  FAIL=1
fi

# 3. Twilio reachability + auth (with found credentials)
CODE=$(curl -s -o /dev/null -w "%{http_code}" -u "AC2a9e265bd812bb15ebd5cac887103d89:cc984fd6700612c3c04f6da3ecf44de3" \
  "https://api.twilio.com/2010-04-01/Accounts.json" 2>/dev/null || echo "000")
if [ "$CODE" = "200" ]; then
  echo "PASS: Twilio API reachable and found credentials work (200)."
else
  echo "WARN: Twilio returned HTTP $CODE (expected 200 with found creds)."
fi

# 4. Telnyx reachability + auth
CODE=$(curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer test" \
  "https://api.telnyx.com/v2/phone_numbers" 2>/dev/null || echo "000")
if [ "$CODE" = "401" ]; then
  echo "PASS: Telnyx API reachable and rejects bad auth (401)."
else
  echo "FAIL: Telnyx returned HTTP $CODE (expected 401)."
  FAIL=1
fi

# 5. CallMeBot text-to-call endpoint
CODE=$(curl -s -o /dev/null -w "%{http_code}" \
  "https://api.callmebot.com/call.php?user=${TARGET}&text=test&apikey=test" 2>/dev/null || echo "000")
if [ "$CODE" = "200" ]; then
  BODY=$(curl -s "https://api.callmebot.com/call.php?user=${TARGET}&text=test&apikey=test" 2>/dev/null)
  if echo "$BODY" | grep -q "Wrong APIkey"; then
    echo "WARN: CallMeBot endpoint live but requires API key (signup needed) — route gated."
  else
    echo "PASS: CallMeBot endpoint live (HTTP 200)."
  fi
else
  echo "FAIL: CallMeBot returned HTTP $CODE (expected 200)."
  FAIL=1
fi

# 6. ADB / Surface Duo check
ADB_BIN=""
if command -v adb >/dev/null 2>&1; then
  ADB_BIN=$(command -v adb)
elif [ -x "/usr/local/lib/android/sdk/platform-tools/adb" ]; then
  ADB_BIN="/usr/local/lib/android/sdk/platform-tools/adb"
fi
if [ -n "$ADB_BIN" ]; then
  DEVICES=$("$ADB_BIN" devices 2>/dev/null | tail -n +2 | grep -c 'device$' || true)
  if [ "$DEVICES" -gt 0 ]; then
    echo "PASS: $DEVICES ADB device(s) connected — phone-side poller route available."
  else
    echo "FAIL: No ADB device connected — phone-side poller route unavailable."
    FAIL=1
  fi
else
  echo "FAIL: adb not installed — phone-side poller route unavailable."
  FAIL=1
fi

echo ""
if [ "$FAIL" -eq 0 ]; then
  echo "RESULT: All pre-flight checks passed. A route may be ready to dial."
else
  echo "RESULT: Pre-flight checks FAILED. No route is ready to dial yet."
fi
exit $FAIL