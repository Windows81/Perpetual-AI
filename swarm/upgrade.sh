#!/usr/bin/env bash
# upgrade.sh - one self-improvement cycle: propose -> review -> apply -> test -> merge
set -uo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
cd "$ROOT"

RAW="$HERE/.upgrade-raw.txt"
DIFF="$HERE/.upgrade.diff"
TARGET_FILE="$HERE/.upgrade-target.txt"
LOG="$HERE/.upgrade.log"
: > "$LOG"

log() { echo "[$(date -u +%H:%M:%SZ)] $*" | tee -a "$LOG"; }

# Require a clean tree.
if ! git diff --quiet || ! git diff --cached --quiet; then
  log "dirty tree; aborting"
  exit 1
fi

main_branch="$(git rev-parse --abbrev-ref HEAD)"
log "starting upgrade cycle on $main_branch"

# 1. Propose: build a prompt that carries the current file contents.
{
  cat "$HERE/prompts/upgrade.txt"
  echo
  echo "===== CURRENT swarm/agent.mjs ====="
  cat "$ROOT/swarm/agent.mjs"
  echo
  echo "===== CURRENT swarm/prompts/gossip.txt ====="
  cat "$ROOT/swarm/prompts/gossip.txt"
  echo
  echo "===== CURRENT swarm/prompts/scout.txt ====="
  cat "$ROOT/swarm/prompts/scout.txt"
} > "$HERE/prompts/_propose.txt"

log "proposing (scout)"
(cd "$ROOT" && SWARM_MODE=upgrade SWARM_PROMPT_FILE=_propose.txt \
  SWARM_API_TOKEN="${SWARM_API_TOKEN:-}" \
  GITHUB_REPOSITORY="${GITHUB_REPOSITORY:-Windows81/Perpetual-AI}" \
  timeout 240 node swarm/agent.mjs scout > "$RAW" 2>/dev/null) || true
rm -f "$HERE/prompts/_propose.txt"

python3 - "$RAW" "$DIFF" "$TARGET_FILE" <<'PY'
import re, sys
raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
parts = raw.split("===BEGIN===")
body = parts[1].split("===END===")[0].strip() if len(parts) > 1 else raw
# TARGET may be on its own line or inferred from the diff header.
m = re.search(r"TARGET:\s*(\S+)", body)
t = m.group(1) if m else ""
dm = re.search(r"```diff\s*\n(.*?)```", body, re.S)
if not dm:
    dm = re.search(r"```\s*\n(--- a/.*)```", body, re.S)
diff = dm.group(1).strip() + "\n" if dm else ""
if not t and diff:
    hm = re.search(r"\+\+\+ b/(\S+)", diff)
    t = hm.group(1) if hm else ""
open(sys.argv[2], "w").write(diff)
open(sys.argv[3], "w").write(t)
print("target=", t, "diff_bytes=", len(diff))
PY

target="$(cat "$TARGET_FILE")"
if [[ -z "$target" || ! -s "$DIFF" ]]; then
  log "no valid proposal; aborting"
  exit 1
fi
log "target=$target"

# 2. Review.
cat > "$HERE/prompts/_review.txt" <<EOF
You are the critic reviewing a proposed patch to the swarm. Reply with exactly one word on the first line: APPROVE or REJECT, then one sentence of reason.

TARGET: $target
DIFF:
$(cat "$DIFF")
EOF
log "reviewing (critic)"
(cd "$ROOT" && SWARM_MODE=upgrade SWARM_PROMPT_FILE=_review.txt \
  SWARM_API_TOKEN="${SWARM_API_TOKEN:-}" \
  GITHUB_REPOSITORY="${GITHUB_REPOSITORY:-Windows81/Perpetual-AI}" \
  timeout 180 node swarm/agent.mjs critic > "$HERE/.review-raw.txt" 2>/dev/null) || true
rm -f "$HERE/prompts/_review.txt"

review="$(cat "$HERE/.review-raw.txt" 2>/dev/null)"
if ! echo "$review" | grep -qi "APPROVE"; then
  log "critic did not approve; aborting"
  echo "$review" | head -5
  exit 1
fi
log "approved"

# 3. Apply on a branch.
branch="upgrade/$(date -u +%Y%m%d%H%M%S)"
git checkout -b "$branch" >/dev/null 2>&1
if ! git apply --check "$DIFF" 2>>"$LOG"; then
  log "diff does not apply; aborting"
  git checkout "$main_branch" >/dev/null 2>&1
  git branch -D "$branch" >/dev/null 2>&1
  exit 1
fi
git apply "$DIFF" && log "applied"

# 4. Smoke test.
if ! node --check swarm/agent.mjs 2>>"$LOG"; then
  log "syntax check failed; rolling back"
  git checkout -- . ; git checkout "$main_branch" >/dev/null 2>&1; git branch -D "$branch" >/dev/null 2>&1
  exit 1
fi
log "syntax ok"

# Run one agent invocation as a smoke test (30s cap).
if ! (cd "$ROOT" && SWARM_MODE=gossip SWARM_API_TOKEN="${SWARM_API_TOKEN:-}" \
  GITHUB_REPOSITORY="${GITHUB_REPOSITORY:-Windows81/Perpetual-AI}" \
  timeout 60 node swarm/agent.mjs scribe >/dev/null 2>&1); then
  log "smoke test failed; rolling back"
  git checkout -- . ; git checkout "$main_branch" >/dev/null 2>&1; git branch -D "$branch" >/dev/null 2>&1
  exit 1
fi
log "smoke test ok"

# 5. Commit, push, merge.
git add -A
git commit -qm "swarm self-upgrade: $target" 2>>"$LOG"
git push -q origin "$branch" 2>>"$LOG" || log "push failed (continuing local)"
git checkout "$main_branch" >/dev/null 2>&1
git merge --no-ff -qm "merge $branch" "$branch" 2>>"$LOG" && log "merged"
git branch -D "$branch" >/dev/null 2>&1
log "cycle complete"
