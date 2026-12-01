#!/usr/bin/env bash
set -eu
base=http://localhost:8000
student="demo-$(date +%s%N)"
for score in 6 10; do
    curl -fsS "$base/grades" -H 'Content-Type: application/json' -d "{\"student\":\"$student\",\"subject\":\"Math\",\"score\":$score}"
done
curl -fsS "$base/students/$student/average" | python3 -c 'import json,sys; assert json.load(sys.stdin)=={"average":8,"count":2}'
