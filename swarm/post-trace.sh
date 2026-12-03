#!/usr/bin/env bash
# post-trace.sh - turn one role's JSONL thinking trace into a readable
# Discussion comment and post it to the swarm's public thread.
set -uo pipefail

ROLE="${1:?usage: post-trace.sh <role> <trace.jsonl>}"
TRACE="${2:?usage: post-trace.sh <role> <trace.jsonl>}"
REPO="${GITHUB_REPOSITORY:-Windows81/Perpetual-AI}"
NUMBER="${SWARM_DISCUSSION_NUMBER:-1}"

[[ -s "$TRACE" ]] || { echo "post-trace: empty trace"; exit 0; }

BODY_FILE="$(mktemp)"
python3 - "$TRACE" "$ROLE" "$BODY_FILE" <<'PY'
import json, sys
trace_path, role, out_path = sys.argv[1:4]
lines = [f"### {role} thinking trace", ""]
for raw in open(trace_path, encoding="utf-8", errors="replace"):
    raw = raw.strip()
    if not raw.startswith("{"):
        continue
    try:
        event = json.loads(raw)
    except Exception:
        continue
    kind = event.get("type")
    part = event.get("part") or {}
    if kind == "reasoning" and part.get("text"):
        lines.append("**thinking**")
        lines.append(part["text"].strip())
        lines.append("")
    elif kind == "text" and part.get("text"):
        lines.append(part["text"].strip())
        lines.append("")
    elif kind == "tool":
        tool = part.get("tool") or part.get("name") or "tool"
        state = part.get("state") or {}
        title = state.get("title") or state.get("input") or ""
        lines.append(f"**tool** `{tool}` {str(title)[:300]}")
        lines.append("")
body = "\n".join(lines).strip()
# GitHub caps a comment at 65536 characters; keep the head and tail.
LIMIT = 60000
if len(body) > LIMIT:
    half = LIMIT // 2
    body = body[:half] + "\n\n... (trace truncated) ...\n\n" + body[-half:]
open(out_path, "w").write(body + "\n")
print("trace_comment_bytes=", len(body))
PY

if [[ ! -s "$BODY_FILE" ]]; then echo "post-trace: nothing to post"; rm -f "$BODY_FILE"; exit 0; fi

query='query($owner:String!,$name:String!,$number:Int!){repository(owner:$owner,name:$name){discussion(number:$number){id}}}'
discussion_id="$(gh api graphql -f query="$query" -f owner="${REPO%/*}" -f name="${REPO#*/}" -F number="$NUMBER" --jq '.data.repository.discussion.id' 2>/dev/null)"
if [[ -z "$discussion_id" ]]; then echo "post-trace: discussion $NUMBER not found"; rm -f "$BODY_FILE"; exit 0; fi

mutation='mutation($id:ID!,$body:String!){addDiscussionComment(input:{discussionId:$id,body:$body}){comment{url}}}'
gh api graphql -f query="$mutation" -f id="$discussion_id" -f body="$(cat "$BODY_FILE")" --jq '.data.addDiscussionComment.comment.url' 2>/dev/null \
  || echo "post-trace: comment failed"
rm -f "$BODY_FILE"
