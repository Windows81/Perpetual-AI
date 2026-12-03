#!/usr/bin/env bash
# oc-swarm.sh - one OpenCode instance, five parallel role sessions.
# Starts a local OpenCode server, runs scout/builder/critic/tester/scribe
# concurrently against it, publishes each output, and dumps every thinking
# trace into the public Discussion.
set -uo pipefail

ROLES=(scout builder critic tester scribe)
REPO="${GITHUB_REPOSITORY:-Windows81/Perpetual-AI}"
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
STATE="$ROOT/swarm-state"
mkdir -p "$STATE"
MODEL="${SWARM_OC_MODEL:-kilo/kilo-auto/free}"
PORT="${SWARM_OC_PORT:-4096}"
RUN_ID="$(date -u +%Y%m%d%H%M%S)"

BRIEFING="$(gh api "/repos/$REPO/actions/variables/SWARM_BRIEFING" --jq '.value' 2>/dev/null || true)"

# One OpenCode instance for all five sessions.
opencode serve --hostname 127.0.0.1 --port "$PORT" > "$STATE/.serve.log" 2>&1 &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null || true' EXIT

password=""
for _ in $(seq 1 40); do
  password="$(grep -o 'server password .*' "$STATE/.serve.log" 2>/dev/null | awk '{print $3}' | head -1)"
  [[ -n "$password" ]] && break
  sleep 1
done
if [[ -z "$password" ]]; then
  echo "oc-swarm: server did not start"
  cat "$STATE/.serve.log" | tail -20
  exit 1
fi
SERVER_URL="http://opencode:$password@127.0.0.1:$PORT"
echo "oc-swarm: server ready on $PORT"

run_role() {
  local role="$1"
  local upper trace prompt_file
  upper="$(printf '%s' "$role" | tr '[:lower:]' '[:upper:]')"
  trace="$STATE/$role.trace.jsonl"
  prompt_file="$STATE/.prompt-$role.txt"
  {
    cat "$HERE/prompts/$role.txt" 2>/dev/null || echo "You are the $role agent."
    echo
    echo "Shared briefing from the previous cycle:"
    [[ -n "$BRIEFING" ]] && echo "$BRIEFING" || echo "(none yet)"
    echo
    echo "You are one of five agents running in parallel sessions against the same"
    echo "OpenCode instance. Do not repeat another agent's work; build on the briefing."
    echo "Produce ONE novel, falsifiable claim with a concrete next action and a"
    echo "pass/fail sign. End with an EXECUTE: section containing one fenced bash"
    echo "script that runs locally, uses no network, writes scratch files under"
    echo "\$SWARM_CACHE, and prints a line starting PASS: or FAIL:. Keep it under 60 lines."
  } > "$prompt_file"

  # The session id is fixed per role, so each agent keeps the same session
  # identity between Actions runs and the cached database carries its history.
  opencode run --server "$SERVER_URL" \
    --session "ses_swarm_${role}" \
    --format json --thinking --auto --archived \
    --model "$MODEL" "$(cat "$prompt_file")" > "$trace" 2>"$STATE/$role.err"

  python3 - "$trace" "$STATE/$role.md" "$STATE/$role.sh" <<'PY'
import json, re, sys
trace_path, text_path, script_path = sys.argv[1:4]
texts = []
for line in open(trace_path, encoding="utf-8", errors="replace"):
    line = line.strip()
    if not line.startswith("{"):
        continue
    try:
        event = json.loads(line)
    except Exception:
        continue
    part = event.get("part") or {}
    if event.get("type") == "text" and part.get("text"):
        texts.append(part["text"])
answer = "\n".join(texts).strip()
open(text_path, "w").write(answer + "\n")
m = re.search(r"EXECUTE:\s*```(?:bash|sh)?\n(.*?)```", answer, re.S) \
    or re.search(r"```(?:bash|sh)\n(.*?)```", answer, re.S)
open(script_path, "w").write(m.group(1) if m else "echo 'FAIL: no executable proposal'\n")
print(f"{trace_path}: text_bytes={len(answer)} script={'yes' if m else 'no'}")
PY

  local value
  value="$(head -c 4000 "$STATE/$role.md")"
  gh api -X PATCH "/repos/$REPO/actions/variables/SWARM_OUT_$upper" \
    -f name="SWARM_OUT_$upper" -f value="$value" 2>/dev/null \
    || gh api -X POST "/repos/$REPO/actions/variables" \
         -f name="SWARM_OUT_$upper" -f value="$value" >/dev/null 2>&1
}

role_pids=()
for role in "${ROLES[@]}"; do
  run_role "$role" &
  role_pids+=("$!")
done
for pid in "${role_pids[@]}"; do wait "$pid"; done
echo "oc-swarm: all role sessions finished"

# One combined thinking trace per cycle, so the Discussion stays readable.
trace_files=()
for role in "${ROLES[@]}"; do
  [[ -s "$STATE/$role.trace.jsonl" ]] && trace_files+=("$STATE/$role.trace.jsonl")
done
if [[ "${#trace_files[@]}" -gt 0 ]]; then
  "$HERE/post-trace.sh" "${trace_files[@]}" >/dev/null 2>&1 || true
fi

# The briefing is what the next cycle carries.
python3 - "$STATE" "$REPO" <<'PY'
import subprocess, sys
state, repo = sys.argv[1:3]
roles = ["scout", "builder", "critic", "tester", "scribe"]
lines = []
for role in roles:
    try:
        text = open(f"{state}/{role}.md", encoding="utf-8", errors="replace").read()
    except Exception:
        text = "(none)"
    lines.append(f"{role}: {text[:700]}")
value = "Latest cycle:\n" + "\n".join(lines)
value = value[:4000]
subprocess.run(["gh", "api", "-X", "PATCH",
                f"/repos/{repo}/actions/variables/SWARM_BRIEFING",
                "-f", "name=SWARM_BRIEFING", "-f", f"value={value}"],
               capture_output=True, text=True)
print("briefing_bytes=", len(value))
PY
echo "oc-swarm: done"
