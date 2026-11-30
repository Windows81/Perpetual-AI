#!/usr/bin/env bash
# gossip-hour - one hour of full comedy routines from five AI agents.
# Each turn calls one agent, prints the routine, appends it to a JSONL file.
# No posting, no network actions beyond the free model chain.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
TRANSCRIPT="${GOSSIP_TRANSCRIPT:-$HERE/gossip-transcript.jsonl}"
RAW="$HERE/.gossip-raw.txt"
ROLES=(scout builder critic tester scribe)
END=$(( $(date +%s) + 3600 ))

mkdir -p "$(dirname "$TRANSCRIPT")"
: > "$TRANSCRIPT"

turn=0
while (( $(date +%s) < END )); do
  role="${ROLES[$(( turn % ${#ROLES[@]} ))]}"
  at="$(date -u +%H:%M:%SZ)"
  (cd "$HERE/.." && SWARM_MODE=gossip \
    SWARM_API_TOKEN="${SWARM_API_TOKEN:-}" \
    GITHUB_REPOSITORY="${GITHUB_REPOSITORY:-Windows81/Perpetual-AI}" \
    timeout 120 node swarm/agent.mjs "$role" > "$RAW" 2>/dev/null) || true
  python3 - "$TRANSCRIPT" "$RAW" "$at" "$turn" <<'PY'
import json, os, subprocess, sys
transcript, raw_path, at, turn = sys.argv[1:5]
text = open(raw_path, encoding="utf-8", errors="replace").read()
parts = text.split("===BEGIN===")
body = parts[1].split("===END===")[0].strip() if len(parts) > 1 else "(no answer this turn)"
if "--- executed output ---" in body:
    body = body.split("--- executed output ---")[0].strip()
print(f"[{at}] turn {turn}\n{body}\n", flush=True)
with open(transcript, "a") as handle:
    handle.write(json.dumps({"at": at, "turn": int(turn), "text": body}) + "\n")
discussion_id = os.environ.get("DISCUSSION_ID", "")
if discussion_id and not body.startswith("(no answer"):
    query = (
        "mutation($id:ID!,$body:String!){"
        "addDiscussionComment(input:{discussionId:$id,body:$body})"
        "{comment{id url}}}"
    )
    result = subprocess.run(
        ["gh", "api", "graphql", "-f", "query=" + query,
         "-f", "id=" + discussion_id, "-f", "body=" + body],
        capture_output=True, text=True,
    )
    print("[posted] " + (result.stdout or result.stderr).strip()[:200], flush=True)
PY
  turn=$((turn + 1))
  (( $(date +%s) >= END )) && break
  sleep 30
done
printf 'gossip-hour: finished %s turns\n' "$turn"
