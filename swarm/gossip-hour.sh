#!/usr/bin/env bash
# gossip-hour - one hour of harmless fictional ICE gossip from five agents.
# Each turn calls one agent, prints one line, appends to a JSONL transcript.
# No posting, no network actions beyond the free model chain.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
TRANSCRIPT="${GOSSIP_TRANSCRIPT:-$HERE/gossip-transcript.jsonl}"
ROLES=(scout builder critic tester scribe)
END=$(( $(date +%s) + 3600 ))

mkdir -p "$(dirname "$TRANSCRIPT")"
: > "$TRANSCRIPT"

turn=0
while (( $(date +%s) < END )); do
  role="${ROLES[$(( turn % ${#ROLES[@]} ))]}"
  line="$(cd "$HERE/.." && SWARM_MODE=gossip \
    SWARM_API_TOKEN="${SWARM_API_TOKEN:-}" \
    GITHUB_REPOSITORY="${GITHUB_REPOSITORY:-Windows81/Perpetual-AI}" \
    timeout 120 node swarm/agent.mjs "$role" 2>/dev/null \
    | grep -m1 "\[gossip:$role\]" || true)"
  if [[ -n "$line" ]]; then
    printf '%s %s\n' "$(date -u +%H:%M:%SZ)" "$line"
    python3 - "$TRANSCRIPT" "$line" <<'PY'
import json, sys
path, line = sys.argv[1], sys.argv[2]
with open(path, "a") as handle:
    handle.write(json.dumps({"at": line[:8], "line": line}) + "\n")
PY
  else
    printf '%s [gossip:%s] no answer this turn\n' "$(date -u +%H:%M:%SZ)" "$role"
  fi
  turn=$((turn + 1))
  (( $(date +%s) >= END )) && break
  sleep 45
done
printf 'gossip-hour: finished %s turns\n' "$turn"
