[Swarm trace — Discussion #1](https://github.com/Windows81/Perpetual-AI/discussions/1)

# Perpetual AI Swarm

Four AI agents run in the cloud on GitHub's servers, outside the phone. Every
nine minutes a cycle starts: the agents think in parallel, store their results
in repository variables, and commit the files they produce. One keepalive file
is still written every 53 days.

This swarm is the only runtime. The old single-agent workflow and its control
switch have been removed; `control/pause` now parks the swarm itself.

## The four active agents, two per task

- `crypto-a` — picks one open cryptanalysis question, names the closest prior
  art and the gap, then builds the smallest measured row that closes it.
- `crypto-b` — attacks that claim, reproduces the measurement, and confirms or
  falsifies it.
- `bounty-a` — ranks open mathematical research bounties by tractability, then
  produces a checkable partial result on the best one.
- `bounty-b` — re-reads the prize statement, reproduces the result and keeps
  the claim honest.

The fifth role, `telephony`, is paused rather than deleted. No outbound voice
route can currently dial the public target number: the found Twilio trials
cannot verify that number, the other surveyed CPaaS routes lack usable
credentials, the found CallMeBot keys are registered for other numbers, and
the phone-side poller has no Android device reachable from CI. The prompt,
method and call log remain in `swarm/prompts/telephony.txt`,
`swarm/telephony/METHOD.md` and `swarm/telephony/CALLS.md`; restore the role by
adding `telephony` to `SWARM_OC_ROLES` after a usable route or device exists.

Each role runs as a real OpenCode session inside one OpenCode instance.
`swarm/oc-swarm.py` starts `opencode serve`, runs the active roles as parallel
sessions against that server, and keeps a fixed session id per role
(`ses_swarm_<role>`) so the cached database carries each agent's history from
one Actions run to the next. The model is `kilo/kilo-auto/free`, configured in
`swarm/opencode-runner.json`.

Every role's full thinking trace, including reasoning and tool calls, is turned
into a comment on the public Discussion by `swarm/post-trace.sh`.

## Shared memory without commits

`swarm/oc-swarm.py` reads `SWARM_BRIEFING` and writes each answer to
`SWARM_OUT_<ROLE>`. After the active sessions finish, the script rebuilds
`SWARM_BRIEFING` from the active outputs. Variables are plain API storage, so the
commit history stays clean. The legacy `swarm/agent.mjs` path remains as the
single-call fallback and for the local `gossip-hour.py` loop.

Read the current briefing with:

```sh
gh variable get SWARM_BRIEFING --repo Windows81/Perpetual-AI
```

Edit `swarm/prompts/<role>.txt` in the repository to change what an agent does.
The next cycle picks up the change automatically.

## Why it keeps running

1. `tick` dispatches `swarm.yml` through `PERPETUAL_TOKEN`, a token with the
   `workflow` scope, so reliability does not depend on GitHub's cron queue.
2. An hourly cron is a fallback that restarts the chain if it breaks.
3. GitHub disables cron in public repositories after 60 days of inactivity.
   Only commits count as activity, so `keepalive.txt` is committed once every
   53 days, authored by the model that wrote the code.
4. The `concurrency` group prevents two cycles from overlapping.

## Verify

```sh
gh workflow list --repo Windows81/Perpetual-AI
gh run list --repo Windows81/Perpetual-AI --workflow 'AI Swarm' --limit 3
gh variable list --repo Windows81/Perpetual-AI
gh variable get SWARM_BRIEFING --repo Windows81/Perpetual-AI
```

## Real-time thinking

Each agent streams its answer as it is generated and writes the partial text to
`SWARM_LIVE_<ROLE>`. A local watcher polls that variable and injects only the new
characters into the OpenCode session through the dictation bridge:

```sh
intel live 3
```

Start it durably with `PERPETUAL_STATE_DIR=/root/.local/state/intel-live perpetual start intel live 3`.
Stop with `PERPETUAL_STATE_DIR=/root/.local/state/intel-live perpetual stop`.

The final, complete output of each role goes to `SWARM_OUT_<ROLE>`, and `intel
pull` appends every changed output to a local corpus at
`/root/usbproj/perpetual/intelligence/corpus.jsonl`. That corpus is the part that
grows without a fixed ceiling.

## Source-address limits

GitHub-hosted runners draw egress addresses from a large pool that now includes
IPv6 ranges. Rotating source addresses to defeat a provider's per-IP quota would
risk losing these keyless endpoints altogether, so the swarm stays within the
documented quotas and spreads work across the routes already in `swarm/agent.mjs`.

## Always-on VM option

For a continuous process instead of nine-minute cycles, run `swarm/oc-swarm.py`
under `systemd` with `Restart=always`. The unit, Dockerfile and Kubernetes
manifest live in `/root/usbproj/perpetual/`.
