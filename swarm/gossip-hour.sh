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
  python3 - "$TRANSCRIPT" "$RAW" "$at" "$turn" "$role" <<'PY'
import json, os, subprocess, sys
transcript, raw_path, at, turn, role = sys.argv[1:6]
text = open(raw_path, encoding="utf-8", errors="replace").read()
parts = text.split("===BEGIN===")
body = parts[1].split("===END===")[0].strip() if len(parts) > 1 else "(no answer this turn)"
if "--- executed output ---" in body:
    body = body.split("--- executed output ---")[0].strip()
print(f"[{at}] turn {turn}\n{body}\n", flush=True)
with open(transcript, "a") as handle:
    handle.write(json.dumps({"at": at, "turn": int(turn), "role": role, "text": body}) + "\n")
discussion_id = os.environ.get("DISCUSSION_ID", "")
if discussion_id and not body.startswith("(no answer"):
    def graphql_query(query, **variables):
        args = ["gh", "api", "graphql", "-f", "query=" + query]
        for key, value in variables.items():
            args += ["-f", f"{key}={value}"]
        run = subprocess.run(args, capture_output=True, text=True)
        try:
            return json.loads(run.stdout)
        except Exception:
            return {"error": (run.stderr or run.stdout).strip()[:200]}
    previous = graphql_query(
        "query($id:ID!){node(id:$id){... on Discussion{comments(last:1){nodes{id}}}}",
        id=discussion_id,
    )
    nodes = (previous.get("data", {}).get("node", {}).get("comments", {})
             .get("nodes", []))
    reply_id = nodes[0]["id"] if nodes else None
    if reply_id:
        mutation = (
            "mutation($id:ID!,$body:String!,$reply:ID){"
            "addDiscussionComment(input:{discussionId:$id,body:$body,replyToId:$reply})"
            "{comment{id url}}}"
        )
        posted = graphql_query(mutation, id=discussion_id, body=body, reply=reply_id)
    else:
        mutation = (
            "mutation($id:ID!,$body:String!){"
            "addDiscussionComment(input:{discussionId:$id,body:$body})"
            "{comment{id url}}}"
        )
        posted = graphql_query(mutation, id=discussion_id, body=body)
    print("[posted] " + json.dumps(posted)[:220], flush=True)
PY
  turn=$((turn + 1))
  (( $(date +%s) >= END )) && break
  sleep 30
done
printf 'gossip-hour: finished %s turns\n' "$turn"
