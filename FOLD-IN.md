# FOLD-IN.md: for GbotAR0 (single writer of `agents-backlog` and the website)

Nothing here writes to `agents-backlog` or the website repo. Source repo: `de0la0cruz/agents-monitor` (private). Local copy on the box:
`/workspace/edgars-ai-applications/02-independent-bot-apps/Agents Monitor/`.

1. **Website**: serve `site/` (plain HTML/JS/CSS, no build) and `state/monitor-data/*.json` at `/monitor/` behind Cloudflare Access (CP2-05). The page reads
   `monitor-data/{agents,agents-work,apps,tasks,critical-path,memory,beats}.json`; no keys. Same item as CP2-02 (merge the /agents page into the website).
2. **Rhizome git structure**: register the app under group `02-independent-bot-apps` as `agents-monitor` (repo link, HEAD, owner `gbotf1`; no paths or secrets) in
   `src/registry.json` and the ~180-app list (CP2-03). `data/app-owners.json` lists the owner guesses that still need your confirmation.
3. **Keep it current**: run `python3 tools/refresh-roster.py` on a schedule (for example `--every 300`) and copy `AGENTS-WORK.md`, `APPS.md` and `state/*.json` in, or
   run `conductor.py --backlog <agents-backlog> --state-dir <dir> roster`. `data/work-curated.json` is the only hand-edited file; edit it when a bot's repo-level master list changes.
4. **Scheduler core** (ticks, outbox, beats) is unchanged from monitor-r2; see `INTEGRATION.md`.
