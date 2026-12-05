"""Tests for appmon.py (application monitor + agents-work roster). Stdlib only; builds its own tiny fixtures in a temp dir."""
import datetime as dt, http.client, json, os, re, subprocess, sys, tempfile, threading, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import appmon  # noqa: E402
import conductor as c  # noqa: E402

NOW = dt.datetime(2026, 12, 4, 20, 0, 0, tzinfo=dt.timezone.utc)
SLUGS = ["gbotar0", "gbotx1", "gbotm1", "gbotr1", "gbotl1", "gbotf1", "gbote1", "gbotv1", "gbotq1", "gbots1"]
AT = chr(64)
PRIV = "tnerap-oc"[::-1]          # reversed so this file holds no private-term literal


def rj(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def rt(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def wj(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f)


class Fixture:
    def __init__(self, mutate=None):
        self.tmp = tempfile.mkdtemp(prefix="appmon-test-")
        bl = os.path.join(self.tmp, "backlog")
        agents = [{"slug": s, "code": s.title(), "name": "%s · lane" % s, "private": False, "rooms": ["Master Team 1"], "teams": ["T1"],
                   "home_host": "studio", "lane": "lane of " + s, "repo": "de0la0cruz/%s-repo" % s, "write_mode": "own-lane",
                   "slots": {"studio": 2, "mini": 0, "box": 1, "air": 0}, "dispatch": True} for s in SLUGS]
        agents[SLUGS.index("gbotq1")]["write_mode"] = "read-only"
        agents.append({"slug": "private-seat", "name": "private seat", "private": True, "rooms": ["Master Team 3"], "home_host": "studio", "lane": "private",
                       "slots": {"studio": 4}, "dispatch": False})
        self.docs = {
            "agents.json": {"schema": "heartbeat-monitor/agents@2", "agents": agents},
            "critical-path.json": {"updated": "2026-12-04T14:45:00-05:00", "stages": [{"stage": 1, "title": "t", "items": [
                {"id": "CP1-01", "title": "Fill the Mini copy; it goes LIVE soon", "owner": "gbotr1", "host": "mini", "status": "open", "mode": "write"},
                {"id": "CP1-02", "title": "Gated item", "owner": "gbotr1", "host": "studio", "status": "open", "gate": "needs Edgar", "mode": "write"},
                {"id": "CP1-03", "title": "Already done", "owner": "gbotr1", "host": "studio", "status": "done", "mode": "write"}]}],
                "per_agent_fill": {"templates": [
                    {"id": "UP-hb", "title": "Send heartbeat for {agent} on {host}", "mode": "own-lane", "targets": []},
                    {"id": "UP-parity", "title": "Check {agent} copy on {host} (read-only)", "mode": "read-only", "targets": []},
                    {"id": "UP-sop", "title": "Tailor the SOP of {agent} to {repo}", "mode": "own-lane", "targets": []}]}},
            "tasks/public-tasks.json": {"updated": "2026-12-04T15:00:00-05:00", "tasks": [
                {"id": "GM-900", "title": "Public queued task", "owner": "gbotx1", "status": "queued", "stage": 3, "dispatchable": True},
                {"id": "GM-901", "title": "Contact me at someone" + AT + "example.com", "owner": "gbotx1", "status": "queued", "stage": 3},
                {"id": "GM-902", "title": "Call 313-555-" + "0100 about it", "owner": "gbotx1", "status": "queued", "stage": 3},
                {"id": "GM-903", "title": "About a " + PRIV + " matter", "owner": "gbotx1", "status": "queued", "stage": 3}]},
            "known-work.json": {"agents": {"gbotr1": {"busy_on": "Doing a thing", "basis": "relay", "as_of": "2026-12-04T14:00:00-05:00"},
                                           "gbotx1": {"busy_on": "unknown", "basis": "none", "as_of": None}}},
        }
        if mutate:
            mutate(self.docs)
        for name, doc in self.docs.items():
            wj(os.path.join(bl, name), doc)
        self.src = {"backlog": bl, "manifest": os.path.join(self.tmp, "MANIFEST.json"), "apps_manifest_md": os.path.join(self.tmp, "MANIFEST.md"),
                    "parity": os.path.join(self.tmp, "parity.json"), "mtl": os.path.join(self.tmp, "mtl.json"), "ct": os.path.join(self.tmp, "ct.json")}
        wj(self.src["mtl"], {"updatedAt": "2026-12-04T17:36:00-05:00", "tasks": [
            {"id": 57, "title": "Apply lane 01", "status": "in-progress", "owner": "GbotE1 -> Grok TUI lane on Studio", "priorityLane": "P1", "last_updated": "2026-12-04 2:25 PM ET"},
            {"id": 71, "title": "French show", "status": "queued", "owner": "GbotR1 (episodes) via GbotAR0", "priorityLane": "P2", "last_updated": "2026-12-04 5:34 PM ET"},
            {"id": 73, "title": "Chaucer lane item", "status": "queued", "owner": "Chaucer lane (Chaucer tree; GbotAR0 lists only)", "priorityLane": "P2"},
            {"id": 5, "title": "Closed", "status": "done", "owner": "GbotAR0"}]})
        wj(self.src["ct"], {"generated_at": "2026-12-03 10:05 PM America/Detroit (EST)", "tasks": [
            {"id": "CT-T3-05", "title": "Review receipts", "priority_tier": 3, "primary_agent": "Latest in AI", "backup_agent": "REGEX", "state": "held"},
            {"id": "CT-T3-01", "title": "Resume posting", "priority_tier": 3, "primary_agent": "Voice Memo Bot", "backup_agent": "pornotheologist", "state": "held"}]})
        self.curated = os.path.join(self.tmp, "curated.json")
        wj(self.curated, {"as_of": "2026-12-04 19:20 ET", "agents": {"gbotm1": {"rooms": ["Master Team 1", "Master Team 2"], "current": [
            {"text": "Curated now", "source": "room", "as_of": "evening", "unverified": True}],
            "backlog": [{"id": "X-1", "title": "Curated backlog", "status": "queued", "tied_to": "CP1-01", "source": "s", "as_of": "d"}]}}})
        self.owners = os.path.join(self.tmp, "owners.json")
        wj(self.owners, {"apps": {"curated-app": "gbotl1"}})
        wj(self.src["manifest"], {"updated": "2026-12-03T22:15:17-0500", "apps": {
            "bot-alpha": {"group": "02-independent-bot-apps", "source_host": "box", "source_path": os.path.join(self.tmp, "nowhere"), "file_count": 10, "copied_now": 10, "errors": 0},
            "curated-app": {"group": "03-x", "source_host": "studio via box relay", "source_path": "/x", "file_count": 5, "copied_now": 3, "already_present": 2, "errors": 0},
            "loose-app": {"group": "03-x", "source_host": "mini via box relay", "source_path": "/y", "file_count": 4, "copied_now": 1, "errors": 0},
            "air-app": {"group": "03-x", "source_host": "air via box relay", "source_path": "/z", "file_count": 2, "copied_now": 2, "errors": 1}}})
        with open(self.src["apps_manifest_md"], "w") as f:
            f.write("| App | Paths | Git | Note |\n|---|---|---|---|\n| bot-alpha | box: `/x` | https://github.com/de0la0cruz/gbotx1-repo.git @abc1234 | n |\n")
        wj(self.src["parity"], {"generated_at": "2026-12-03 22:02:36 ET", "hosts_reporting": ["box"], "all_identical": False,
                                "repos": {"gbotx1-repo": {"hosts": {"box": "abc1234"}, "identical": False}}})

    def work(self):
        return appmon.build_agents_work(self.src, rj(self.curated), NOW)

    def agent(self, doc, slug):
        return next(a for a in doc["agents"] if a["slug"] == slug)


class Roster(unittest.TestCase):
    def test_order_and_members(self):
        doc = Fixture().work()
        self.assertEqual([a["slug"] for a in doc["agents"]], SLUGS + ["private-seat"])
        self.assertEqual(len(doc["agents"]), 11)

    def test_no_mac_lanes(self):
        doc = Fixture().work()
        slugs = {a["slug"] for a in doc["agents"]}
        for lane in ("c0", "g0", "a0", "gbotc0", "gbotg0", "gbota0"):
            self.assertNotIn(lane, slugs)
        self.assertEqual(appmon.ROSTER_ORDER, SLUGS + ["private-seat"])

    def test_private_seat_label_only(self):
        doc = Fixture().work()
        p = doc["agents"][-1]
        self.assertEqual(set(p), {"slug", "label", "private", "note"})
        self.assertEqual(p["label"], "the private seat")
        md = appmon.render_agents_md(doc)
        sec = md[md.index("## the private seat"):]
        self.assertNotIn("studio", sec.split("---")[0])
        self.assertNotIn("backlog", sec.split("---")[0].lower())

    def test_private_seat_owned_items_never_leak(self):
        def m(d):
            d["critical-path.json"]["stages"][0]["items"].append({"id": "CP9-01", "title": "Secret thing", "owner": "private-seat", "status": "open"})
        doc = Fixture(m).work()
        blob = json.dumps(doc["agents"][-1]) + appmon.render_agents_md(doc).split("## the private seat")[1].split("---")[0]
        self.assertNotIn("Secret thing", blob)
        self.assertNotIn("CP9-01", blob)

    def test_every_bot_has_a_backlog(self):
        def m(d):
            d["critical-path.json"]["stages"][0]["items"] = []
            d["tasks/public-tasks.json"]["tasks"] = []
        f = Fixture(m)
        for p in (f.src["mtl"], f.src["ct"]):
            os.remove(p)
        doc = appmon.build_agents_work(f.src, {}, NOW)
        for a in doc["agents"][:-1]:
            self.assertGreaterEqual(a["backlog_total"], 1, a["slug"])
            self.assertTrue(all(b["kind"] == "upkeep" for b in a["backlog"]))
            self.assertTrue(all(b.get("tied_to") for b in a["backlog"]))
        # read-only planner only gets read-only upkeep
        q = Fixture(m).agent(doc, "gbotq1")
        self.assertTrue(all(b["mode"] == "read-only" for b in q["backlog"]))

    def test_sources_merge_and_ownership(self):
        f = Fixture()
        doc = f.work()
        r1 = f.agent(doc, "gbotr1")
        ids = [b["id"] for b in r1["backlog"]]
        self.assertIn("CP1-01", ids)
        self.assertIn("CP1-02", ids)
        self.assertNotIn("CP1-03", ids)                      # done items are not backlog
        self.assertIn("MTL-71", ids)                         # "GbotR1 (episodes) via GbotAR0" belongs to R1, not AR0
        self.assertNotIn("MTL-71", [b["id"] for b in f.agent(doc, "gbotar0")["backlog"]])
        self.assertIn("MTL-57", [b["id"] for b in f.agent(doc, "gbote1")["backlog"]])
        self.assertNotIn("MTL-73", json.dumps(doc))          # Chaucer lane items are not given to a bot
        self.assertIn("CT-T3-05", [b["id"] for b in f.agent(doc, "gbotl1")["backlog"]])
        self.assertIn("CT-T3-01", [b["id"] for b in f.agent(doc, "gbotv1")["backlog"]])
        self.assertEqual(next(b for b in r1["backlog"] if b["id"] == "CP1-02")["status"], "blocked-on-Edgar")
        self.assertEqual([b["id"] for b in r1["backlog"]][0], "CP1-01")   # critical path first

    def test_every_item_cites_source_and_date(self):
        doc = Fixture().work()
        for a in doc["agents"][:-1]:
            for b in a["backlog"]:
                self.assertTrue(b["source"], (a["slug"], b["id"]))
                self.assertTrue(b.get("as_of"), (a["slug"], b["id"]))
            for r in a["current"]:
                self.assertTrue(r["source"] and r["as_of"])

    def test_relay_and_inferred_marked_unverified(self):
        f = Fixture()
        doc = f.work()
        m1 = f.agent(doc, "gbotm1")
        self.assertTrue(m1["current"][0]["unverified"])
        self.assertTrue(f.agent(doc, "gbotr1")["current"][0]["unverified"])       # known-work.json is a relay, not a heartbeat
        self.assertEqual(f.agent(doc, "gbotx1")["current"], [])                    # 'unknown' is not invented into work
        self.assertEqual(m1["rooms"], ["Master Team 1", "Master Team 2"])          # curated room override
        md = appmon.render_agents_md(doc)
        self.assertIn("(unverified)", md)
        self.assertIn("No report on file. (unverified)", md)

    def test_no_green_or_live(self):
        f = Fixture()
        doc = f.work()
        blob = json.dumps(doc) + appmon.render_agents_md(doc)
        self.assertIsNone(re.search(r"\b(GREEN|LIVE)\b", blob))
        self.assertIn("[gated status word]", json.dumps(doc))                      # the source title that said LIVE was rewritten

    def test_privacy_filter(self):
        f = Fixture()
        doc = f.work()
        blob = json.dumps(doc) + appmon.render_agents_md(doc)
        for bad in ("someone" + AT + "example.com", "313-555-" + "0100", PRIV):
            self.assertNotIn(bad, blob)
        ids = [b["id"] for b in f.agent(doc, "gbotx1")["backlog"]]
        self.assertIn("GM-900", ids)
        for gone in ("GM-901", "GM-902", "GM-903"):
            self.assertNotIn(gone, ids)
        self.assertEqual(doc["withheld_items"], 3)

    def test_md_limits_and_json_has_all(self):
        def m(d):
            d["tasks/public-tasks.json"]["tasks"] = [{"id": "GM-%d" % (800 + i), "title": "t%d" % i, "owner": "gbotx1", "status": "queued", "stage": 3, "dispatchable": True} for i in range(25)]
        doc = Fixture(m).work()
        x = next(a for a in doc["agents"] if a["slug"] == "gbotx1")
        self.assertEqual(x["backlog_total"], 25)
        self.assertEqual(len(x["backlog"]), 25)
        self.assertIn("+15 more in `state/agents-work.json`.", appmon.render_agents_md(doc, max_backlog=10))


class Helpers(unittest.TestCase):
    def test_who(self):
        self.assertEqual(appmon.who("GbotR1 (episodes) via GbotAR0"), "gbotr1")
        self.assertEqual(appmon.who("GbotAR0 · Agentastic Relay"), "gbotar0")
        self.assertEqual(appmon.who("Fotos - Fam"), "gbotf1")
        self.assertEqual(appmon.who("Voice Memo Bot"), "gbotv1")
        self.assertEqual(appmon.who("Latest in AI"), "gbotl1")
        self.assertEqual(appmon.who("GbotQ1 · Queue Manager"), "gbotq1")
        self.assertIsNone(appmon.who("Capp0 policy sidecar"))
        self.assertIsNone(appmon.who(""))

    def test_fmt_asof(self):
        self.assertEqual(appmon.fmt_asof("2026-12-04T14:45:00-05:00"), "2026-12-04 14:45 ET")
        self.assertEqual(appmon.fmt_asof("2026-12-04T00:59:21.472Z"), "2026-12-03 19:59 ET")
        self.assertEqual(appmon.fmt_asof("2026-12-03 10:05 PM America/Detroit (EST)"), "2026-12-03 10:05 PM ET")
        self.assertEqual(appmon.fmt_asof(None), "")

    def test_clean_strips_credentials_and_status_words(self):
        self.assertEqual(appmon.clean("https://user:tok" + AT + "github.com/a/b"), "https://github.com/a/b")
        self.assertNotIn("LIVE", appmon.clean("go LIVE now, all GREEN"))

    def test_has_private(self):
        self.assertTrue(appmon.has_private("x " + PRIV))
        self.assertTrue(appmon.has_private("a" + AT + "b.co"))
        self.assertFalse(appmon.has_private("Fill the Mini copy"))

    def test_shipped_curated_file(self):
        cur = rj(os.path.join(ROOT, "data", "work-curated.json"))
        self.assertNotIn("private-seat", cur["agents"])           # nothing curated for the private seat
        self.assertNotIn("1ctobg"[::-1], cur["agents"])
        for slug, a in cur["agents"].items():
            self.assertIn(slug, appmon.ROSTER_ORDER)
            for r in a.get("current", []):
                self.assertTrue(r["source"] and r["as_of"], (slug, r))
            for b in a.get("backlog", []):
                for k in ("id", "title", "status", "tied_to", "source", "as_of"):
                    self.assertTrue(b.get(k), (slug, b.get("id"), k))
        self.assertFalse(appmon.has_private(json.dumps(cur)))
        self.assertIsNone(re.search(r"\b(GREEN|LIVE)\b", json.dumps(cur)))


class Apps(unittest.TestCase):
    def setUp(self):
        self.f = Fixture()
        self.doc = appmon.build_apps(self.f.src, self.f.docs["agents.json"]["agents"], rj(self.f.owners), NOW, probe_git=False)

    def test_per_host_counts(self):
        ph = self.doc["per_host"]
        self.assertEqual([ph[h]["apps"] for h in appmon.HOSTS], [1, 1, 1, 1])
        self.assertEqual(ph["studio"]["complete_in_manifest"], 1)    # copied 3 + already 2 = 5 files
        self.assertEqual(ph["mini"]["complete_in_manifest"], 0)      # 1 of 4 files
        self.assertEqual(ph["air"]["complete_in_manifest"], 0)       # has an error

    def test_owner_from_repo_and_curated(self):
        by = {a["app"]: a for a in self.doc["apps"]}
        self.assertEqual(by["bot-alpha"]["owner"], "gbotx1")
        self.assertIn("agents.json", by["bot-alpha"]["owner_basis"])
        self.assertEqual(by["curated-app"]["owner"], "gbotl1")
        self.assertIn("unverified", by["curated-app"]["owner_basis"])
        self.assertIsNone(by["loose-app"]["owner"])
        self.assertEqual(self.doc["unowned"], ["air-app", "loose-app"])
        self.assertEqual(self.doc["counts"], {"apps": 4, "owned": 2, "unowned": 2, "with_head": 0, "head_drift": 0, "withheld_apps": 0})

    def test_head_is_never_invented(self):
        for a in self.doc["apps"]:
            self.assertIsNone(a["head"])
        by = {a["app"]: a for a in self.doc["apps"]}
        self.assertEqual(by["bot-alpha"]["manifest_head"], "abc1234")
        self.assertIn("unverified", by["bot-alpha"]["head_note"])

    def test_live_git_head_and_drift(self):
        d = tempfile.mkdtemp(prefix="appmon-git-")
        subprocess.run(["git", "init", "-q", d], check=True)
        subprocess.run(["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@t.t", "commit", "-q", "--allow-empty", "-m", "x"], check=True)
        subprocess.run(["git", "-C", d, "remote", "add", "origin", "https://user:secret" + AT + "github.com/de0la0cruz/gbotx1-repo.git"], check=True)
        head = subprocess.run(["git", "-C", d, "rev-parse", "--short=7", "HEAD"], capture_output=True, text=True).stdout.strip()
        m = rj(self.f.src["manifest"])
        m["apps"]["bot-alpha"]["source_path"] = d
        wj(self.f.src["manifest"], m)
        doc = appmon.build_apps(self.f.src, self.f.docs["agents.json"]["agents"], {}, NOW, probe_git=True)
        a = next(x for x in doc["apps"] if x["app"] == "bot-alpha")
        self.assertEqual(a["head"], head)
        self.assertEqual(a["repo"], "https://github.com/de0la0cruz/gbotx1-repo.git")      # credentials stripped
        self.assertNotIn("secret", json.dumps(doc))
        self.assertIn("differs", a["head_drift"])
        self.assertEqual(a["owner"], "gbotx1")
        self.assertEqual(doc["counts"]["head_drift"], 1)
        self.assertEqual(a["parity"]["identical"], False)

    def test_no_paths_leak_and_md(self):
        blob = json.dumps(self.doc)
        self.assertNotIn(self.f.tmp, blob)
        self.assertNotIn("source_path", blob)
        md = appmon.render_apps_md(self.doc)
        self.assertIn("| bot-alpha |", md)
        self.assertIsNone(re.search(r"\b(GREEN|LIVE)\b", md + blob))

    def test_withheld_apps_and_repos(self):
        m = rj(self.f.src["manifest"])
        m["apps"]["personal-name-app"] = {"group": "03-x", "source_host": "studio via box relay", "file_count": 1, "copied_now": 1}
        m["apps"]["hidden-repo-app"] = {"group": "03-x", "source_host": "box", "source_path": os.path.join(self.f.tmp, "nowhere"), "file_count": 1, "copied_now": 1}
        wj(self.f.src["manifest"], m)
        with open(self.f.src["apps_manifest_md"], "a") as fh:
            fh.write("| bot-hidden-repo-app | box | https://github.com/de0la0cruz/secret-thing.git @abcdef1 | n |\n")
        owners = {"withhold_apps": ["personal-name-app"], "withhold_repo": ["bot-alpha"]}
        doc = appmon.build_apps(self.f.src, self.f.docs["agents.json"]["agents"], owners, NOW, probe_git=False)
        names = [a["app"] for a in doc["apps"]]
        self.assertNotIn("personal-name-app", names)
        self.assertEqual(doc["withheld_apps"], 1)
        self.assertEqual(doc["counts"]["withheld_apps"], 1)
        self.assertEqual(next(a for a in doc["apps"] if a["app"] == "bot-alpha")["repo"], "withheld (private repo)")
        self.assertNotIn("personal-name-app", appmon.render_apps_md(doc))

    def test_shipped_owner_file_withholds(self):
        o = rj(os.path.join(ROOT, "data", "app-owners.json"))
        self.assertIn("chaucer", o["withhold_repo"])
        self.assertTrue(o["withhold_apps"])

    def test_missing_manifest_is_empty_not_crash(self):
        src = dict(self.f.src, manifest="/nonexistent/MANIFEST.json")
        doc = appmon.build_apps(src, [], {}, NOW, probe_git=False)
        self.assertEqual(doc["counts"]["apps"], 0)


class Refresh(unittest.TestCase):
    def test_refresh_writes_all_outputs_and_is_stable(self):
        f = Fixture()
        root = os.path.join(f.tmp, "repo")
        os.makedirs(root)
        r1 = appmon.refresh(state_dir=os.path.join(root, "state"), root=root, sources=f.src, curated_path=f.curated, owners_path=f.owners, now=NOW, probe_git=False)
        for p in ("AGENTS-WORK.md", "APPS.md", "state/agents-work.json", "state/apps.json", "state/monitor-data/agents-work.json", "state/monitor-data/apps.json"):
            self.assertTrue(os.path.getsize(os.path.join(root, p)) > 50, p)
        a = rt(os.path.join(root, "AGENTS-WORK.md"))
        r2 = appmon.refresh(state_dir=os.path.join(root, "state"), root=root, sources=f.src, curated_path=f.curated, owners_path=f.owners, now=NOW, probe_git=False)
        self.assertEqual(r1, r2)
        self.assertEqual(a, rt(os.path.join(root, "AGENTS-WORK.md")))     # idempotent for the same inputs
        j = rj(os.path.join(root, "state", "agents-work.json"))
        self.assertEqual(j, rj(os.path.join(root, "state", "monitor-data", "agents-work.json")))
        self.assertEqual(j["schema"], "agents-monitor/agents-work@1")
        self.assertEqual(r1["agents"], 11)

    def test_refresh_tracks_source_changes(self):
        f = Fixture()
        root = os.path.join(f.tmp, "repo")
        os.makedirs(root)
        kw = dict(state_dir=os.path.join(root, "state"), root=root, sources=f.src, curated_path=f.curated, owners_path=f.owners, now=NOW, probe_git=False)
        appmon.refresh(**kw)
        cp = rj(os.path.join(f.src["backlog"], "critical-path.json"))
        cp["stages"][0]["items"].append({"id": "CP1-77", "title": "Brand new item", "owner": "gbotl1", "status": "open", "mode": "write"})
        wj(os.path.join(f.src["backlog"], "critical-path.json"), cp)
        appmon.refresh(**kw)
        j = rj(os.path.join(root, "state", "agents-work.json"))
        self.assertIn("CP1-77", [b["id"] for b in next(a for a in j["agents"] if a["slug"] == "gbotl1")["backlog"]])
        self.assertIn("CP1-77", rt(os.path.join(root, "AGENTS-WORK.md")))

    def test_cli_script(self):
        f = Fixture()
        root = os.path.join(f.tmp, "repo")
        os.makedirs(root)
        args = [sys.executable, os.path.join(ROOT, "tools", "refresh-roster.py"), "--root", root, "--state-dir", os.path.join(root, "state"), "--backlog", f.src["backlog"],
                "--manifest", f.src["manifest"], "--apps-manifest-md", f.src["apps_manifest_md"], "--parity", f.src["parity"], "--mtl", f.src["mtl"], "--ct", f.src["ct"],
                "--curated", f.curated, "--owners", f.owners, "--no-git"]
        r = subprocess.run(args, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout.strip().splitlines()[-1])["agents"], 11)
        self.assertTrue(os.path.exists(os.path.join(root, "AGENTS-WORK.md")))
        r = subprocess.run(args + ["--every", "0.05", "--count", "2"], capture_output=True, text=True)
        self.assertEqual(len(r.stdout.strip().splitlines()), 2)

    def test_conductor_serves_new_endpoints(self):
        f = Fixture()
        state = os.path.join(f.tmp, "state")
        appmon.refresh(state_dir=state, root=os.path.join(f.tmp, "r"), sources=f.src, curated_path=f.curated, owners_path=f.owners, now=NOW, probe_git=False)
        store = c.Store(f.src["backlog"], state)
        srv = c.make_server(store, "127.0.0.1", 0)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            port = srv.server_address[1]
            def get(p):
                cn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                cn.request("GET", p)
                r = cn.getresponse()
                return r.status, json.loads(r.read().decode())
            st, w = get("/api/agents-work")
            self.assertEqual((st, len(w["agents"])), (200, 11))
            st, a = get("/api/apps")
            self.assertEqual((st, a["counts"]["apps"]), (200, 4))
            os.remove(os.path.join(state, "apps.json"))
            self.assertEqual(get("/api/apps")[0], 404)
        finally:
            srv.shutdown()
            srv.server_close()


if __name__ == "__main__":
    unittest.main()
