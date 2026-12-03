# Control files

`control/pause` is the kill switch for the AI Swarm. Create that file in this
repository and commit it: the current run finishes and does not queue another
cycle. Delete the file and dispatch `swarm.yml` once to restart the chain.

The hourly cron stays enabled as a fallback, so a paused chain can still wake
once an hour. To stop even that, disable the workflow:

```sh
gh workflow disable 432293669 --repo Windows81/Perpetual-AI
```
