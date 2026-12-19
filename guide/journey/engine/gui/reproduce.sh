#!/usr/bin/env bash
set -euo pipefail
gui=$(cd -- "$(dirname -- "$0")" && pwd)
lab=$(dirname "$gui")
input=$(realpath "${1:?pass a compatible WideTest.usr file}")
before=$(sha256sum "$input")
printf 'Input %s\n' "$before"
python3 "$lab/build.py"
status=0
for mode in arc aru arc-idle aru-idle; do
    code=0
    run=$(bash "$lab/run.sh" "$mode" "$input" gui) || code=$?
    printf '%s exit=%s log=%s\n' "$mode" "$code" "$run/run.log"
    grep -E '^(LOAD|FORK|FINISH|OBITUARY|RESULT|FAIL|LAB OK)' "$run/run.log" || true
    if ((code != 0)); then status=1; fi
done
[[ $(sha256sum "$input") == "$before" ]]
printf 'Input unchanged %s\n' "$before"
exit "$status"
