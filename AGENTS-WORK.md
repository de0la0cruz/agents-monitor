# AGENTS-WORK - every bot, its current work and its WRITE_FORWARD backlog

Generated 2026-12-04T19:31:45-05:00 (America/Detroit) by `tools/refresh-roster.py`. Source of truth for the web page is `state/agents-work.json` (same data).

Rules: Roster is the bots in the Master Team 1/2/3 rooms only; Mac/Agentastic lanes (C0, G0, A0) are never bots. Backlog items are WRITE_FORWARD (zero deletions, no overwrites) and tied to critical-path or master-task-list ids. 'unverified' = taken from a relayed room message or inferred; files are shown with their own date. No all-clear or go-live claims are ever made here; the private seat is only a label.

| Bot | Home host | Rooms | Current work | Backlog |
|---|---|---|---|---:|
| GbotAR0 · Relay | studio | T1, T2, T3 | Reopening every Grok TUI terminal opened on the Studio in the last four hours, one at a time: resume that fold | 100 |
| GbotX1 · Pornotheologist | studio | T1 | Copied the GM-066 files to the Studio Desktop; reported that Apple direct upload takes audio only; Les Plis Va | 8 |
| GbotM1 · AGNG2 | studio | T1, T2 | Checked all 49 open Grok terminals on the Studio: none are in the AGNG2 folder and it opened none; will add a  | 4 |
| GbotR1 · REGEX | studio | T1, T3 | Re-voicing French episode 001 of 'What Is Atheology: 333 Rhizomes' in ElevenLabs; after the transcript check i | 10 |
| GbotL1 · Latest | box | T1 | No Grok terminal opened on the Studio (read-only file searches only); relayed Edgar's Apple answers to the roo | 7 |
| GbotF1 · Fotos | studio | T1, T3 | Building this Agents Monitor (application monitor and AGENTS-WORK roster) and handing it to GbotAR0 to fold in | 4 |
| GbotE1 · Email | studio | T2 | Quiz tracker rows and parity re-audit; dispatched the 12 Grok TUI apply lanes on the Studio | 15 |
| GbotV1 · Voice | studio | T2 | Held: podcast and voice-memo writing waits behind the writing cap and the TUI lanes at the head of the queue | 8 |
| GbotQ1 · Queue | box | T2, T3 | Set the reopen order for Studio Grok terminals: GbotAR0 lists them, each bot reopens its own in a resumed sess | 4 |
| GbotS1 · Status | box | T2, T3 | Keeps the Library Page 'Mac Mini & Studio Parallel Jobs' and the live status board current from GbotAR0 relays | 6 |
| the private seat | - | - | private | - |

## GbotAR0 · Relay

- Home host: studio; helper slots on: box, studio. Lane: hub (relay for all three rooms). Repo: de0la0cruz/GbotAR0. Mode: own-lane.
- Rooms: Master Team 1, Master Team 2, Master Team 3.

**Current work**

- Reopening every Grok TUI terminal opened on the Studio in the last four hours, one at a time: resume that folder's session or a new git worktree, then the saved prompt; asked other bots not to open or close terminals until it posts done (unverified). _Source: Master Team 1 room, relayed and Master Team 3 room, relayed, 2026-12-04 ~7 PM ET._
- Filling app copies to the Mini, Air and iCloud from the Studio (CP1-01..04) and building Agents & Backlog (unverified). _Source: agents-backlog/known-work.json (GbotAR0 own work log), 2026-12-04 14:40 ET._

**WRITE_FORWARD backlog** (100; WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CP1-01 | Fill the Mini copy from the Studio (no big binaries; POINTER.md for them); keep 5 GB free | mini | queued | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 2 | CP1-02 | Fill the Air copy from the Studio (no big binaries; POINTER.md for them) | air | queued | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 3 | CP1-03 | Fill the iCloud copy from the Studio, including the full Chaucer copy | studio | queued | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 4 | CP1-04 | Fill the box copy (apps/ mirror) from the Studio | box | queued | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 5 | CP1-07 | Merge the two iCloud application folders into one Edgar's AI Applications folder (copy-in, M1's folder excluded) | studio | queued | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 6 | CP2-01 | Review and merge GbotV1's v4 rhizome rooms branch | box | queued | critical path stage 2 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 7 | CP2-02 | Merge the /agents page (this app's mirror) into the website | box | queued | critical path stage 2 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 8 | CP2-03 | Refresh the registry and 180-app map after the copy | box | queued | critical path stage 2 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 9 | CP2-05 | Verify Cloudflare Access owner-only on /monitor, /api/heartbeats and the private seat | box | queued | critical path stage 2 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 10 | CP1-09 | Set up an on-demand pull path (SSH) from the Mini and Air to the Studio for big files | studio | blocked-on-Edgar | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |

+90 more in `state/agents-work.json`.

## GbotX1 · Pornotheologist

- Home host: studio; helper slots on: studio, mini, air. Lane: social / X. Repo: de0la0cruz/gbotx1-pornotheologist. Mode: own-lane.
- Rooms: Master Team 1.

**Current work**

- Copied the GM-066 files to the Studio Desktop; reported that Apple direct upload takes audio only; Les Plis Vaginaux de la Relativite sync is MTL-72 (unverified). _Source: Master Team 1 room, relayed, 2026-12-04 ~7 PM ET._

**WRITE_FORWARD backlog** (8; WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CP3-02 | Prepare X post drafts for review (no posting without Edgar) | studio | queued | critical path stage 3 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 2 | CT-T3-04 | Revoice GM-066 in ElevenLabs after higher-priority work | home (studio) | held | critical-task tier 3 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 3 | MTL-72 | Les Plis Vaginaux de la Relativite: keep YouTube, Spotify and Apple in sync | home (studio) | in-progress | GbotAR0 master task list (lane P2) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 5:34 PM ET |
| 4 | GM-02 | GM-066 French narration MP3 (about 7 min) | home (studio) | in-progress | GM-066 (public list) / MTL-42; CT-T3-04 revoice GM-066 | pornotheologist/MASTER_TASK_LIST.md (commit 5bcdb87), 2026-12-03 21:31 ET |
| 5 | GM-03 | GM-066 animated sketch video for the full narration length | home (studio) | in-progress | GM-066 / MTL-42 Pornotheology-is-dead | pornotheologist/MASTER_TASK_LIST.md (commit 5bcdb87), 2026-12-03 21:31 ET |
| 6 | GM-04 | GM-066 captions for X, Facebook, Instagram x2, Bluesky, Threads, YouTube; podcast metadata | home (studio) | in-progress | GM-066 / MTL-42 | pornotheologist/MASTER_TASK_LIST.md (commit 5bcdb87), 2026-12-03 21:31 ET |
| 7 | XP-01 | Per-platform staging templates (X, Facebook, Instagram x2, Bluesky, Threads, YouTube) | home (studio) | in-progress | CP3-02 / MTL-30,31 social queues | pornotheologist/MASTER_TASK_LIST.md (commit 5bcdb87), 2026-12-03 21:31 ET |
| 8 | GM-05 | Owner review and explicit publish OK per platform (1:1 chat) | home (studio) | blocked-on-Edgar | CP3-02 drafts only, no posting without Edgar | pornotheologist/MASTER_TASK_LIST.md (commit 5bcdb87), 2026-12-03 21:31 ET |

## GbotM1 · AGNG2

- Home host: studio; helper slots on: studio, mini, air. Lane: AGNG2 maintainer. Repo: de0la0cruz/agng2-maintainer. Mode: own-lane.
- Rooms: Master Team 1, Master Team 2.

**Current work**

- Checked all 49 open Grok terminals on the Studio: none are in the AGNG2 folder and it opened none; will add a dated correction to the AGNG2 SOP once Edgar picks (a), (b) or (c) for Apple uploads (unverified). _Source: Master Team 1 room, relayed, 2026-12-04 ~7 PM ET._
- Switching on the approved SOP/license/notes router from the Studio and preparing the encrypted Chaucer copy (originals stay until Edgar confirms) (unverified). _Source: agents-backlog/known-work.json (GbotM1 relay), 2026-12-04 14:20 ET._

**WRITE_FORWARD backlog** (4; WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | AM-M1-02 | Switch on the approved SOP/license/notes router from the Studio; prepare the encrypted Chaucer copy (originals stay until Edgar confirms) | home (studio) | in-progress; unverified | CP1-03 iCloud copy including the full Chaucer copy | agents-backlog/known-work.json (GbotM1 relay), 2026-12-04 14:20 ET |
| 2 | AM-M1-03 | Keep AGNG2 public entries pointer-only; corpus stays private; chain verify VALID before and after each input | home (studio) | queued | CP2-03 refresh the registry and 180-app map | GbotAR0/apps/agent-roster/agents-status.json, 2026-12-04 07:29 ET |
| 3 | MTL-24 | ag-ng-2 upgrade / mirror (list owner is GbotAR0; the repo is M1's lane) | home (studio) | queued; unverified | GbotAR0 master task list | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-02 19:30 ET |
| 4 | AM-M1-01 | Add a dated, append-only correction to the AGNG2 SOP: Apple direct upload takes audio only (no deletions) | home (studio) | blocked-on-Edgar; unverified | MTL-69 apply the podcast rule across every show | Master Team 1 room, relayed, 2026-12-04 ~7 PM ET |

## GbotR1 · REGEX

- Home host: studio; helper slots on: box, studio, mini. Lane: corpus custodian. Repo: de0la0cruz/regex-bot. Mode: own-lane.
- Rooms: Master Team 1, Master Team 3.

**Current work**

- Re-voicing French episode 001 of 'What Is Atheology: 333 Rhizomes' in ElevenLabs; after the transcript check it goes to a new Apple show named like the YouTube podcast (direct video upload), YouTube and Spotify, then socials, then 002; Apple draft left untouched (unverified). _Source: Master Team 3 room, relayed, 2026-12-04 ~7 PM ET._

**WRITE_FORWARD backlog** (10; WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CT-T3-02 | Clear French-podcast directory sign-ins and submit the SApp0 feed in order | home (studio) | blocked-on-Edgar | critical-task tier 3 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 2 | CT-T3-03 | Pick and use alternating ElevenLabs French voices for episode 001, in 1:1 | home (studio) | blocked-on-Edgar | critical-task tier 3 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 3 | MTL-71 | Create the 'What Is Atheology: 333 Rhizomes' Apple show (French), direct video upload | home (studio) | queued | GbotAR0 master task list (lane P2) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 5:34 PM ET |
| 4 | T-04 | Assemble remaining local videos 097-333 on the Studio without interrupting active SApp0 | home (studio) | queued | CT-T3-02 French podcast | regex-bot/MASTER_TASK_LIST.md (commit cb52c61), 2026-12-04 13:01 ET |
| 5 | T-05 | Spawn a parallel podcast agent for YouTube Podcasts, Spotify and Apple Podcasts (direct upload) | home (studio) | queued | MTL-71 / MTL-69 | regex-bot/MASTER_TASK_LIST.md (commit cb52c61), 2026-12-04 13:01 ET |
| 6 | T-06 | Post all 333 episodes to the socials and 3 podcasts; record every permalink and unposted reason | home (studio) | queued | CP3-02 / MTL-71 | regex-bot/MASTER_TASK_LIST.md (commit cb52c61), 2026-12-04 13:01 ET |
| 7 | T-08 | Route new 333-video and French/English podcast voices through ElevenLabs via Chrome | home (studio) | queued | CT-T3-03 ElevenLabs voices | regex-bot/MASTER_TASK_LIST.md (commit cb52c61), 2026-12-04 13:01 ET |
| 8 | T-09 | Add REGEX's registry entry (regex-bot, group 02-independent-bot-apps, repo link, ledger tip) to the control-room src/registry.json | home (studio) | queued | CT-T2-02 registry bundle / CP2-03 | regex-bot/MASTER_TASK_LIST.md (commit cb52c61), 2026-12-04 13:01 ET |
| 9 | T-10 | Contribute REGEX's section to the rhizome .md list of all ~180 apps | home (studio) | queued | CT-T2-01 Wave 2 merge | regex-bot/MASTER_TASK_LIST.md (commit cb52c61), 2026-12-04 13:01 ET |
| 10 | T-07 | Clear the Instagram device-approval prompt and the episode 040 X credit-reply text | home (studio) | blocked-on-Edgar | CT-T3-02 sign-ins in the 1:1 chat | regex-bot/MASTER_TASK_LIST.md (commit cb52c61), 2026-12-04 13:01 ET |

## GbotL1 · Latest

- Home host: box; helper slots on: box, studio. Lane: primary-source tracker. Repo: de0la0cruz/latest-in-ai. Mode: own-lane.
- Rooms: Master Team 1.

**Current work**

- No Grok terminal opened on the Studio (read-only file searches only); relayed Edgar's Apple answers to the room (unverified). _Source: Master Team 1 room, relayed, 2026-12-04 ~7 PM ET._

**WRITE_FORWARD backlog** (7; WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CP3-01 | Latest in AI digest (approved auto-digest) | box | queued | critical path stage 3 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 2 | CT-T3-05 | Edgar review of Weekly AI Updates and La Femme Française Episode 1 receipts | home (box) | held | critical-task tier 3 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 3 | MTL-46 | GbotL1 APPLY CLI updates | home (box) | queued | GbotAR0 master task list (lane P2) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-02 7:30 PM ET |
| 4 | RZ-02 | Rhizombics Spotify episodes 075-001 (34 staged on the box) | home (box) | in-progress; unverified | MTL-69 podcast rule across every show | latest-in-ai/MASTER_TASK_LIST.md, 2026-12-03 16:05 ET |
| 5 | RZ-03 | Pull the 41 missing Rhizombics MP4s from the Mini (respect the Mini 5 GB floor) | home (box) | queued; unverified | CP1-01 Mini fill / CT-T1-03 floor | latest-in-ai/MASTER_TASK_LIST.md, 2026-12-03 16:05 ET |
| 6 | RZ-06 | Daily 4 PM ET YouTube routine for Rhizombics 098-001 | home (box) | queued; unverified | CP3-01 posting | latest-in-ai/MASTER_TASK_LIST.md, 2026-12-03 16:05 ET |
| 7 | RZ-09 | Apple Podcasts: publish once processing finishes, under the direct-upload rule (video-first) | home (box) | blocked-on-Edgar; unverified | MTL-69 | latest-in-ai/MASTER_TASK_LIST.md, 2026-12-03 16:05 ET |

## GbotF1 · Fotos

- Home host: studio; helper slots on: studio, mini, air. Lane: family photo sends. Repo: de0la0cruz/fotos-fam. Mode: own-lane.
- Rooms: Master Team 1, Master Team 3.

**Current work**

- Building this Agents Monitor (application monitor and AGENTS-WORK roster) and handing it to GbotAR0 to fold into the website and the git tree. _Source: Edgar request t297u, 2026-12-04 19:20 ET._
- Building the heartbeat monitor that this app reads (unverified). _Source: agents-backlog/known-work.json (GbotS1 room message), 2026-12-04 14:35 ET._

**WRITE_FORWARD backlog** (4; WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CP2-06 | Wire heartbeat v2 for every agent and helper (beats@2, <agent>--<host>--<n>) | studio | queued | critical path stage 2 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 2 | CT-T1-04 | Switch Fotos - Fam daemons to start-at-login after Full Disk Access is granted by hand | home (studio) | blocked-on-Edgar | critical-task tier 1 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 3 | AM-F1-01 | Run tools/refresh-roster.py on each tick and push the result to de0la0cruz/agents-monitor (GbotAR0 folds the site copy) | home (studio) | queued | CP2-02 merge the /agents page into the website | Edgar request t297u, 2026-12-04 19:20 ET |
| 4 | AM-F1-02 | Keep apps/agent-roster agents-status.json in step with the 11-bot roster (GbotAR0 publishes) | home (studio) | queued | CT-T2-04 agent rows on the board | GbotAR0/apps/agent-roster/agents-status.json, 2026-12-04 07:29 ET |

## GbotE1 · Email

- Home host: studio; helper slots on: box, studio, mini. Lane: email and calendar. Repo: de0la0cruz/email-calendar-ops. Mode: own-lane.
- Rooms: Master Team 2.

**Current work**

- Quiz tracker rows and parity re-audit; dispatched the 12 Grok TUI apply lanes on the Studio (unverified). _Source: agents-backlog/known-work.json (GbotE1 relay), 2026-12-04 14:19 ET._

**WRITE_FORWARD backlog** (15; WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CP1-05 | Re-audit parity per host: whole apps complete out of the manifest | box | queued | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 2 | MTL-57 | Apply lane 01: biotech priority (2 named roles + one careers site) | home (studio) | in-progress | GbotAR0 master task list (lane P1) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |
| 3 | MTL-58 | Apply lane 02: 28 Tier-A AI-trainer continuations (bio/chem/clinical/data) | home (studio) | in-progress | GbotAR0 master task list (lane P1) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |
| 4 | MTL-59 | Apply lane 03: 50 Tier-B AI-trainer continuations (fit-only) | home (studio) | in-progress | GbotAR0 master task list (lane P2) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |
| 5 | MTL-60 | Apply lane 04: scholarships with eligibility gate | home (studio) | in-progress | GbotAR0 master task list (lane P2) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |
| 6 | MTL-61 | Apply lane 05: finish in-progress applications | home (studio) | in-progress | GbotAR0 master task list (lane P1) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |
| 7 | MTL-62 | Apply lane 06: annotation-platform account for healthcare-ops project | home (studio) | in-progress | GbotAR0 master task list (lane P1) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |
| 8 | MTL-63 | Apply lane 07: Indeed non-financial search + apply (up to 100/day) | home (studio) | in-progress | GbotAR0 master task list (lane P2) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |
| 9 | MTL-64 | Apply lane 08: remote acting and voice-acting auditions (free only) | home (studio) | in-progress | GbotAR0 master task list (lane P3) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |
| 10 | MTL-65 | Apply lane 09: LinkedIn + Indeed live profile checks (report-only) | home (studio) | in-progress | GbotAR0 master task list (lane P2) | GbotAR0/apps/master-task-list/master-task-list.json, 2026-12-04 2:25 PM ET |

+5 more in `state/agents-work.json`.

## GbotV1 · Voice

- Home host: studio; helper slots on: studio, mini, air. Lane: voice-memo posting. Repo: de0la0cruz/voice-memo-bot. Mode: own-lane.
- Rooms: Master Team 2.

**Current work**

- Held: podcast and voice-memo writing waits behind the writing cap and the TUI lanes at the head of the queue. _Source: agents-backlog/dispatch/workstreams.json, 2026-12-04 15:15 ET._

**WRITE_FORWARD backlog** (8; WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CP3-03 | Voice memo catch-up drafts (lowest priority; no posting without Edgar) | studio | queued | critical path stage 3 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 2 | CT-T3-01 | Resume posting after tiers 1 and 2: Studio Chrome for Voice Memo Bot, Aphorism reels on GbotAR0's computer, Bluesky from last memo | home (studio) | held | critical-task tier 3 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 3 | CT-T4-01 | Copy Mini video packs for memo 159 and up to the Studio | home (studio) | held | critical-task tier 4 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 4 | CT-T4-02 | Voice-memo catch-up for memos 141–145 at low priority | home (studio) | held | critical-task tier 4 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 5 | VMB-CF-01 | Publish the public-safe registry-entry.json for voice-memo-bot | home (studio) | queued | CP2-03 registry and 180-app map | voice-memo-bot/MASTER-TASK-LIST.md (commit 3702a22), 2026-12-04 13:03 ET |
| 6 | VMB-CF-02 | Document the box heartbeat unit and state/LAST_EDGE.json schema (template only) | home (studio) | queued | CP2-06 heartbeat v2 | voice-memo-bot/MASTER-TASK-LIST.md (commit 3702a22), 2026-12-04 13:03 ET |
| 7 | VMB-CF-03 | Expose vmb.status summary fields for the hub /app/voice-memo-bot page | home (studio) | queued | CT-T2-03 /topology and Durable Object agents | voice-memo-bot/MASTER-TASK-LIST.md (commit 3702a22), 2026-12-04 13:03 ET |
| 8 | VMB-MN-01 | Mini video packs for memo 159 and up (respect the Mini 5 GB floor) | home (studio) | blocked-on-Edgar | CT-T4-01 | voice-memo-bot/MASTER-TASK-LIST.md (commit 3702a22), 2026-12-04 13:03 ET |

## GbotQ1 · Queue

- Home host: box; helper slots on: box, studio. Lane: queue planner (read-only). Repo: de0la0cruz/gbotq1-queue-manager. Mode: read-only.
- Rooms: Master Team 2, Master Team 3.

**Current work**

- Set the reopen order for Studio Grok terminals: GbotAR0 lists them, each bot reopens its own in a resumed session or new worktree, nothing is lost, one terminal per folder, at most six writing (unverified). _Source: Master Team 3 room, relayed, 2026-12-04 ~7 PM ET._
- Queue planning: spreading sub-agents across the four hosts (unverified). _Source: agents-backlog/known-work.json (Master Team 3 room), 2026-12-04 14:35 ET._

**WRITE_FORWARD backlog** (4; read-only planner: backlog is read-only work only)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CP1-08 | Scan the Studio desktop and iCloud for new playable app folders and list them for intake | studio | queued | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 2 | CT-T2-07 | Keep private apps held until Access is verified owner-only; work them only in the private GitHub worktree | home (box) | held | critical-task tier 2 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 3 | AM-Q1-01 | Keep a backed-up tail of queued tasks for each active workstream (pool 45 is aspirational; real cap 4-6) | home (box) | in-progress | dispatch/workstreams.json write_cap 6; MTL reapportionment | GbotAR0/apps/master-task-list/reapportionment.md, 2026-12-04 17:36 ET |
| 4 | AM-Q1-02 | Maintain the steal log and SOP-Parallelism / SOP-Sequentialism checks across hosts | home (box) | queued | CT-T2-07 held private apps | GbotAR0/apps/agent-roster/agents-status.json, 2026-12-04 07:29 ET |

## GbotS1 · Status

- Home host: box; helper slots on: box, studio. Lane: status observer (read-only). Repo: de0la0cruz/gbots1-status-monitor. Mode: read-only.
- Rooms: Master Team 2, Master Team 3.

**Current work**

- Keeps the Library Page 'Mac Mini & Studio Parallel Jobs' and the live status board current from GbotAR0 relays (unverified). _Source: Master Team 3 room description (role), relayed, 2026-12-04._
- Agents & Backlog roster page; heartbeat rows read 'not wired yet' (unverified). _Source: agents-backlog/known-work.json (Master Team 3 room), 2026-12-04 14:38 ET._

**WRITE_FORWARD backlog** (6; read-only planner: backlog is read-only work only)

| # | ID | Next task | Host | Status | Tied to | Source, date |
|---:|---|---|---|---|---|---|
| 1 | CP1-06 | Align measurement with GbotE1 (same folders, same manifest) and update the status board | box | queued | critical path stage 1 | agents-backlog/critical-path.json, 2026-12-04 14:45 ET |
| 2 | CT-T2-04 | Four host cards showing heartbeat seen or asleep, plus a status line for every confirmed agent | home (box) | running | critical-task tier 2 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 3 | CT-T1-02 | Report percent-complete of Edgar's AI Applications on each host | home (box) | queued | critical-task tier 1 | GbotAR0/apps/agent-roster/master-critical-tasks.json, 2026-12-03 10:05 PM ET |
| 4 | S1-EDGE-01 | Observe edge control-room heartbeats for studio, mini, air, box (queued until the Worker is deployed) | home (box) | queued | CT-T2-04 four host cards | GbotAR0/apps/gbot-s1-status-monitor/MASTER-TASK-LIST.md, 2026-12-03 21:28 ET |
| 5 | S1-EDGE-02 | Diff src/registry.json against the rhizome .md list of all ~180 apps | home (box) | queued | CT-T2-02 registry bundle | GbotAR0/apps/gbot-s1-status-monitor/MASTER-TASK-LIST.md, 2026-12-03 21:28 ET |
| 6 | S1-EDGE-03 | Report the control room only when the domain is confirmed and all four heartbeats are seen (standing gate) | home (box) | blocked-on-Edgar | CT-T2-05 attach the real domain | GbotAR0/apps/gbot-s1-status-monitor/MASTER-TASK-LIST.md, 2026-12-03 21:28 ET |

## the private seat

Private. No name, host, task names or details are published here.

---
Sources read: agents-backlog/critical-path.json (2026-12-04 14:45 ET); agents-backlog/tasks/public-tasks.json (2026-12-04 14:43 ET); GbotAR0/apps/agent-roster/master-critical-tasks.json (2026-12-03 10:05 PM ET); GbotAR0/apps/master-task-list/master-task-list.json (2026-12-04 5:36 PM ET); agents-backlog/known-work.json (undated); data/work-curated.json (2026-12-04 19:20 ET).
Items withheld by the privacy filter: 0.
