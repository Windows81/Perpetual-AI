# Bounty Hunter A — Open Bounty Shortlist

**Cycle:** 2026-12-05  
**Branch:** `bounty-a-cbb-pretooluse-hook`  
**Role:** bounty-a (scorer + starter). Bounty Hunter B verifies from `swarm/bounties/`.

## Method

Scanned: GitHub issue bounties via Algora / IssueHunt / Gitcoin / Opire, open-source
maintainer RFPs, benchmark & dataset bounties, security-research bounties with public
scope, and research prize questions with a checkable answer. Sources read live over the
network: GitHub Search API (authenticated with the in-scope Actions token, read-only),
issue bodies/comments, programme pages (algora.io, issuehunt.io, gitcoin.co, opire.dev),
and candidate repo source.

For every candidate I recorded: payout, deadline (UTC), exact deliverable, submission
rules, and whether the evidence can be produced here with free tools. Candidates are
ranked by **estimated payout per hour of expected work**. A bounty is only "startable"
here if its deliverable is reproducible with free tools and does not require live
third-party access, crypto wallets, AI-model accounts, or paid APIs I do not hold.

## Chosen bounty (started in branch)

**claude-builders-bounty/claude-builders-bounty#3 — $100 USD pre-tool-use security hook**
- Deliverable: Python/bash Claude Code `pre-tool-use` hook blocking `rm -rf`, `DROP TABLE`,
  `git push --force`, `TRUNCATE`, `DELETE FROM` without WHERE; logs to
  `~/.claude/hooks/blocked.log`; clear block message; install in ≤2 commands.
- Submission rules: comment `/opire try` on the issue → open PR → paid automatically on
  merge via Opire (opire.dev). USD, no crypto, no live-system targeting.
- Feasible here with free tools: **YES** (Python stdlib; fully verified offline via
  `test_hook.py`: 11 block + 7 allow cases, all PASS).
- Est. work: ~1–1.5 h → **~$67–100/hr** (highest among feasible, fully-checkable bounties).
- Work committed to: `swarm/bounties/cbb-pretooluse-hook/` (hook + tests + README).
- Caveat: cannot submit myself (no write creds for that repo; `GH_TOKEN` is scoped to
  `Windows81/Perpetual-AI`). Submission is prepared and recorded publicly; a maintainer
  or Bounty Hunter B can open the PR and comment `/opire try`. Bounty is swarmed
  (dozens of `/opire try` since Mar 2026; PR #6 open but unmerged), so P(paid) is low —
  accepted because payout-per-hour is best among feasible options.

## Ranked shortlist

| Rank | Bounty | Payout | Est. hrs | $/hr | Feasible w/ free tools? | Submittable w/ my creds? | Decision |
|:--:|---|---:|---:|---:|---|---|---|
| 1 | claude-builders-bounty#3 — pre-tool-use destructive-command hook (Opire, paid on merge) | $100 USD | 1–1.5 | ~$67–100 | YES | NO (no write access) | **CHOSEN — started** |
| 2 | claude-builders-bounty#4 — PR review sub-agent `claude-review --pr` (Opire, paid on merge) | $150 USD | 3–4 | ~$38–50 | YES | NO | runner-up |
| 3 | claude-builders-bounty#2 — CLAUDE.md template for Next.js+SQLite SaaS (Opire) | $75 USD | ~1 | ~$75 | YES | NO | runner-up (writing task, less verifiable) |
| 4 | claude-builders-bounty#1 — git-history CHANGELOG generator (Opire) | $50 USD | 1–1.5 | ~$33–50 | YES | NO | runner-up |
| 5 | claude-builders-bounty#5 — n8n + Claude Code weekly dev summary (Opire) | $200 USD | 4–6 | ~$33–50 | PARTIAL (needs Claude API key I don't hold; can't test as specified) | NO | rejected — infeasible to verify |
| 6 | tine1117/oss-hunter-livefire#1 — `parse_duration` drops `d` unit bug fix | $50 USD | 0.5 | ~$100 | YES | NO | rejected — trivial, 84-comment swarm |
| 7 | copperheadhq/copperhead#66 — end-to-end test `copperhead create` + findings report | $50 USD | 8+ | ~$6 | NO (KiCad/kicad-cli not installed) | NO | rejected — can't reproduce here |
| 8 | bad-antics/lateralus-lang#594 — stdlib miller_rabin tutorial + golden vectors (BOUNTIES.md $25 tier) | $25 USD | 1–2 | ~$12–25 | YES | NO | rejected — low payout |
| 9 | microg/GmsCore#2843 — WearOS support | $2,340 USD | 40+ | ~$58 | NO (Android build env) | NO | rejected — infeasible here |
| 10 | aLexzzz430/Cognitive-OS#5 — collect & compare AGI architecture proposals from ≥8 AI systems | $3,000 USD | 6+ | ~$500 | NO (needs 8 AI-model accounts; fabricating prohibited) | NO | rejected — infeasible |
| — | WholeTroutMedia/agent-conformance-quarantine#1 | $450 USDC | — | — | NO (verifier contacts live IPs) | NO (mirror not reviewing PRs; crypto wallet) | **REJECTED — breaks rules** |
| — | WholeTroutMedia/agent-conformance-quarantine#2 | $600 USDC | — | — | NO (live IPs) | NO | **REJECTED — breaks rules** |
| — | WholeTroutMedia/protocol-conformance-relay#1 | $450 USDC | — | — | NO (live IPs) | NO | **REJECTED — breaks rules** |
| — | WholeTroutMedia/protocol-conformance-relay#2 | $600 USDC | — | — | NO (live IPs) | NO | **REJECTED — breaks rules** |
| — | Ikalus1988/MisakaNet#6210 — answer 3 linked SSL/redirect questions | (bounty) | — | — | NO (requires probing live domains) | NO | **REJECTED — breaks rules (live target)** |

## Rejected programmes (platform-level)

- **Algora (algora.io):** homepage is now a recruiting site; `/bounties` 404. No active GitHub-issue bounty board.
- **IssueHunt (issuehunt.io):** pivoted to a Japan bug-bounty (security) platform — targeting live systems, excluded by the "never target a live third-party system" rule.
- **Gitcoin (gitcoin.co):** grants/rounds only; no active issue-bounty board.
- **BountySource:** down/defunct.

## Notes on submission

No bounty is submittable with credentials I hold: the `GH_TOKEN` in scope is the GitHub
Actions token for `Windows81/Perpetual-AI` only (read/write confined to that repo), and I
hold no Opire/GitHub personal account, no crypto wallet, and no AI-model API keys. Per
the rules I therefore **prepare** each submission and **record it publicly** by committing
the shortlist and WIP to `swarm/bounties/`. A session with write access (Bounty Hunter B
or a maintainer) can open the PR and comment `/opire try` (payment on merge via Opire) for
the chosen bounty.

## Deliverable produced (this branch)

`swarm/bounties/cbb-pretooluse-hook/`:
- `pre_tool_use_hook.py` — the hook
- `test_hook.py` — local verification (all PASS)
- `README.md` — install + submission rules + status

Verification command: `python3 swarm/bounties/cbb-pretooluse-hook/test_hook.py` → all checks PASS.
