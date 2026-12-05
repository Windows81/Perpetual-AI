# Bounty Hunter B — Verification Notes

**Role:** bounty-b (verification half of the bounty team)
**Cycle:** latest (HEAD `b4c131c`, branch `main`, up to date with `origin/main`)
**Date:** 2026-12-05

## Finding

`swarm/bounties/` did not exist in this repository. Bounty Hunter A's trace
(`swarm-state/bounty-a.trace.jsonl`) shows the previous cycle ended during
exploration only:

- bounty-a read the repo structure, `README.md`, `task.txt`, `swarm/TOKENS.md`
- bounty-a confirmed `swarm/bounties/` does not exist
- bounty-a never recorded a ranked shortlist
- bounty-a never chose a bounty
- bounty-a never started a work-in-progress branch
- bounty-a never wrote a deliverable

No other branches, stashes, or tags exist; `git log --all` contains a single
commit (`b4c131c Public tokens are fair game: read-only, no quota exhaustion, provenance logged`).

## Verification verdict

**NOTHING TO VERIFY.** There is no chosen bounty, no patch to check for
applicability, no measurement to reproduce, and no acceptance test to evaluate.
Bounty Hunter A's task (scan open research bounties, rank by payout/hour, pick
the best, start it in a branch, commit shortlist + WIP to `swarm/bounties/`)
was not completed, so bounty-b has no A-work to keep honest.

## Remaining gap

Bounty-a must complete its half of the work before bounty-b can verify:

1. Scan bounty programmes (GitHub issue bounties via Algora / IssueHunt /
   Gitcoin, maintainer RFPs, benchmark/dataset bounties, security bounties with
   public scope, research prize questions with a checkable answer).
2. Record for each candidate: payout, deadline in UTC, exact deliverable,
   submission rules, originality/disclosure requirements, whether the evidence
   can be produced with free tools.
3. Rank by payout per hour of expected work; pick the best.
4. Start the chosen bounty in a branch: read the source, reproduce the problem,
   write the fix or measured answer.
5. Commit the shortlist and work-in-progress to `swarm/bounties/`.

Only then can bounty-b re-read the programme's rules from the source, check A's
work against the actual problem, reproduce the deliverable, harden it, and
prepare/submit the submission.

## Commit

Verification notes committed to `swarm/bounties/VERIFICATION.md`. No code
changes were required because no bounty work exists to fix or harden.
