#!/usr/bin/env bash
set -u

cd "$(dirname "$0")"

export QA_CHROME_BINARY="${QA_CHROME_BINARY:-/usr/bin/google-chrome}"
export QA_CHROMEDRIVER="${QA_CHROMEDRIVER:-/usr/bin/chromedriver}"
BASE_URL="${QA_BASE_URL:-http://127.0.0.1:4174}"

echo "COMMAND: ./mvnw -B -Dtest=SignupSuccessLiveTest -Dqa.baseUrl=$BASE_URL -Dqa.demo=true -Dqa.demoPauseMs=1800 test"
echo "TEST CASE: TC-AUTH-003 — Successful caregiver signup"
echo

./mvnw -B \
  -Dtest=SignupSuccessLiveTest \
  -Dqa.baseUrl="$BASE_URL" \
  -Dqa.demo=true \
  -Dqa.demoPauseMs=1800 \
  test

STATUS=$?
echo
echo "MAVEN EXIT CODE: $STATUS"
if [ "$STATUS" -eq 0 ]; then
  echo "TC-AUTH-003 RESULT: PASS"
else
  echo "TC-AUTH-003 RESULT: FAIL"
fi
echo "$STATUS" > /tmp/tc-auth-003-exit-code
touch /tmp/tc-auth-003-finished
sleep 3
exit "$STATUS"
