#!/usr/bin/env python3
"""Agents Monitor - application monitor + agents-work roster builder.  Python 3 standard library only.

READS (never writes) these sources when they exist (all paths are overridable, see DEFAULT_SOURCES):
  agents-backlog:  agents.json, critical-path.json, tasks/public-tasks.json, known-work.json, dispatch/queue.jsonl
  GbotAR0:         apps/master-task-list/master-task-list.json, apps/agent-roster/master-critical-tasks.json
  Apps:            edgars-ai-applications/MANIFEST.json, 02-independent-bot-apps/MANIFEST.md,
                   a git-mesh parity file (GbotAR0 Olympus state)
  This repo:       data/work-curated.json (hand-curated rows, each with its own source + date), data/app-owners.json

WRITES (only through refresh()) into the state dir and the repo root:
  state/agents-work.json   one section per bot in Master Team 1/2/3 (no Mac/Agentastic lanes)
  state/apps.json          applications per host, repo, HEAD, owner agent
  AGENTS-WORK.md / APPS.md human-readable twins
  state/monitor-data/{agents-work,apps}.json   copies the web page reads

Rules baked in: the private seat is only the label "the private seat"; nothing is ever called GREEN or LIVE;
text that matches a private term, an email address or a phone number is withheld; anything taken from a room
message or inferred is marked unverified.
"""
import datetime as dt
import hashlib
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
TZ_NAME = "America/Detroit"
HOSTS = ["box", "studio", "mini", "air"]
WORK = "/workspace"
EAA = WORK + "/edgars-ai-applications"
DEFAULT_SOURCES = {
    "backlog": EAA + "/agents-backlog",
    "manifest": EAA + "/MANIFEST.json",
    "apps_manifest_md": EAA + "/02-independent-bot-apps/MANIFEST.md",
    "parity": EAA + "/apps/01-core-hubs/gbotar0/00-Olympus/state/git-mesh-parity.json",
    "mtl": WORK + "/GbotAR0/apps/master-task-list/master-task-list.json",
    "ct": WORK + "/GbotAR0/apps/agent-roster/master-critical-tasks.json",
}
# Roster = bots in the Master Team 1/2/3 rooms only, in this order. Mac/Agentastic lanes are never bots.
ROSTER_ORDER = ["gbotar0", "gbotx1", "gbotm1", "gbotr1", "gbotl1", "gbotf1", "gbote1", "gbotv1", "gbotq1", "gbots1", "private-seat"]
PRIVATE_LABEL = "the private seat"
# Names the master lists use for each bot (first token match, case-insensitive).
ALIASES = {
    "gbotar0": ["gbotar0", "agentastic relay", "relay"],
    "gbotx1": ["gbotx1", "pornotheologist"],
    "gbotm1": ["gbotm1", "agng2 maintainer", "agng2"],
    "gbotr1": ["gbotr1", "regex"],
    "gbotl1": ["gbotl1", "latest in ai", "latest"],
    "gbotf1": ["gbotf1", "fotos - fam", "fotos"],
    "gbote1": ["gbote1", "email"],
    "gbotv1": ["gbotv1", "voice memo bot", "voice"],
    "gbotq1": ["gbotq1", "queue manager", "queue"],
    "gbots1": ["gbots1", "status monitor", "status"],
}
# Private-term deny list: no private name is stored in this file. Two sources are used together (same method as
# agents-backlog/scripts/privacy_terms.py): (1) host-local, never-committed deny files, one case-insensitive pattern per
# line ($AB_PRIVATE_DENY, ~/.config/agents-backlog/private-terms.txt, ~/.git-mesh/private-deny.txt); (2) SHA-256 hashes of
# lowercased, hyphen-joined word windows (1-4 words), which cannot be read back into names.
_HASHES = frozenset([
    "098630a4745619dc64501780878d1e24119a0041357bad87040d00c7be1b16ed",
    "0ec72a4fe0921dd32ef5a0faba0d22290a50699dd726b43b3cad8a6dc3b8734d",
    "21a7f61c15cef4ddedae076d6b7393f1d3d4a9b5c870df60ca0c59b195ef1602",
    "365cdec9744938ce39ba33640c303a764be5958cf15d81b9cbe24f4d0325a5e9",
    "71f1f3240b282d87424666afdc21e4ba146092d81e203f63a67afbf1a03fe444",
    "74bbbe0957dff13978b4ded48bbed8805447416a649809c11750b4ecb7f04b46",
    "96acc6b64c74f9d87277e0efd7c7bb3138af2a0871feb2efb414fe810e9f0f0e",
    "a06868f203cd2e0aa6cac6218534a4d5b1cada8705d0658bf5a6360993136e96",
    "a259e614f1c6b7b56a994b2ace0f566e923935022ec8e525e87e19642e25b9d8",
    "aa039b72a18e95912cbd98cb0f83c31c244bf0b094e1140f7958f70a84e9da29",
    "cbd2af8c386e14c968553fddf9815c10d35af4b2ef9f947e20a79f7ed827300e",
    "e599dbe7d74273762b3b23cc0f9203fb5556c8a99d964b59f8429e629417ed25",
    "fe35a9b3eecd3c5c3abe136ed69e4b6e0536ce1918399200d4bd59ee836859b2",
])
_LENS = (6, 7, 8, 9, 10, 11, 12, 15, 16, 19, 21)
_WORD = re.compile(r"[a-z0-9]+")
_DENY_FILES = ["~/.config/agents-backlog/private-terms.txt", "~/.git-mesh/private-deny.txt"]
_EXTERNAL = None
_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
_PHONE = re.compile(r"(\+?1[ .-]?)?\(?[0-9]{3}\)?[ .-][0-9]{3}[ .-][0-9]{4}\b")
_STATUS_WORDS = re.compile(r"\b(GREEN|LIVE)\b")
_URL_CRED = re.compile(r"(https?://)[^/@\s]+@")


def now_et(now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    try:
        import zoneinfo
        return now.astimezone(zoneinfo.ZoneInfo(TZ_NAME))
    except Exception:  # pragma: no cover - zoneinfo missing
        return now.astimezone(dt.timezone(dt.timedelta(hours=-5)))


def stamp(now=None):
    return now_et(now).isoformat(timespec="seconds")


def load_json(path, default=None):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def file_date(path):
    try:
        return now_et(dt.datetime.fromtimestamp(os.path.getmtime(path), dt.timezone.utc)).strftime("%Y-%m-%d %H:%M ET")
    except OSError:
        return None


def fmt_asof(v):
    """'2026-12-04T14:45:00-05:00' -> '2026-12-04 14:45 ET'; other strings pass through."""
    v = re.sub(r"\s*America/Detroit\s*\((?:EST|EDT)\)", " ET", str(v or ""))
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})(?::\d{2}(?:\.\d+)?)?(Z|[+-]\d{2}:\d{2})?$", v)
    if not m:
        return v
    if m.group(3) and m.group(3) != "-05:00":
        try:
            d = dt.datetime.fromisoformat(v.replace("Z", "+00:00"))
            return now_et(d).strftime("%Y-%m-%d %H:%M ET")
        except ValueError:
            return v
    return "%s %s ET" % (m.group(1), m.group(2))


def _external_patterns():
    global _EXTERNAL
    if _EXTERNAL is None:
        pats = []
        paths = [os.environ.get("AB_PRIVATE_DENY")] + _DENY_FILES
        for path in filter(None, paths):
            try:
                with open(os.path.expanduser(path), encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#"):
                            try:
                                pats.append(re.compile(r"(?<![A-Za-z0-9])(?:%s)(?![A-Za-z0-9])" % line, re.I))
                            except re.error:
                                pats.append(re.compile(re.escape(line), re.I))
            except OSError:
                pass
        _EXTERNAL = pats
    return _EXTERNAL


def _hash_hit(text):
    words = _WORD.findall((text or "").lower())
    seen = set()
    for i in range(len(words)):
        for n in range(1, 5):
            if i + n > len(words):
                break
            joined = "-".join(words[i:i + n])
            for ln in _LENS:
                if ln > len(joined):
                    break
                cand = joined[:ln]
                if cand in seen:
                    continue
                seen.add(cand)
                if hashlib.sha256(cand.encode()).hexdigest() in _HASHES:
                    return True
    return False


def has_private(text):
    """True when text holds a private term (hashed list or host-local deny file), an email address or a phone number."""
    t = text or ""
    return _hash_hit(t) or any(p.search(t) for p in _external_patterns()) or bool(_EMAIL.search(t)) or bool(_PHONE.search(t))


def clean(text):
    """Make a source string safe to publish: no GREEN/LIVE claims, no URL credentials."""
    t = _URL_CRED.sub(r"\1", text or "")
    return _STATUS_WORDS.sub("[gated status word]", t).strip()


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp.%d" % os.getpid()
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def write_text(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp.%d" % os.getpid()
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


# ------------------------------------------------------------------ git helpers (read-only)
def git(path, *args, timeout=15):
    try:
        r = subprocess.run(["git", "-C", path] + list(args), capture_output=True, text=True, timeout=timeout)
        return r.stdout.strip() if r.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def repo_info(path):
    """HEAD (7 chars), branch and credential-free origin URL of a git work tree, or None."""
    if not path or not os.path.exists(os.path.join(path, ".git")):
        return None
    head = git(path, "rev-parse", "--short=7", "HEAD")
    if not head:
        return None
    url = _URL_CRED.sub(r"\1", git(path, "config", "--get", "remote.origin.url") or "")
    return {"head": head, "branch": git(path, "rev-parse", "--abbrev-ref", "HEAD"), "remote": url or None,
            "committed": git(path, "log", "-1", "--format=%cI")}


# ------------------------------------------------------------------ apps
def parse_apps_manifest_md(path):
    """02-independent-bot-apps/MANIFEST.md rows -> {app: {"git": url, "head": sha}}."""
    out = {}
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return out
    for line in text.splitlines():
        if not line.startswith("| bot-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        m = re.search(r"(https://github\.com/\S+?)\s*@([0-9a-f]{6,40})", cells[2])
        if m:
            out[cells[0]] = {"git": m.group(1), "head": m.group(2)[:7]}
    return out


def _slug_repo(url):
    m = re.search(r"github\.com[/:]([^/]+/[^/]+?)(?:\.git)?$", url or "")
    return m.group(1).lower() if m else None


def owner_for(app, roster_by_repo, owners, remote):
    o = (owners.get("apps") or {}).get(app)
    if o:
        return o, "curated (data/app-owners.json; unverified)"
    repo = _slug_repo(remote)
    if repo and repo in roster_by_repo:
        return roster_by_repo[repo], "agents.json repo field"
    return None, "unassigned (unverified)"


def build_apps(sources, roster_agents, owners, now=None, probe_git=True):
    manifest = load_json(sources["manifest"], {}) or {}
    md = parse_apps_manifest_md(sources.get("apps_manifest_md", ""))
    parity = load_json(sources.get("parity", ""), {}) or {}
    by_repo = {}
    for a in roster_agents:
        if a.get("repo") and not a.get("private"):
            by_repo[a["repo"].lower()] = a["slug"]
    parity_repos = parity.get("repos") or {}
    apps = []
    withheld_apps = set(owners.get("withhold_apps") or [])
    withhold_repo = set(owners.get("withhold_repo") or [])
    n_withheld = 0
    for name, m in sorted((manifest.get("apps") or {}).items()):
        if name in withheld_apps or hashlib.sha256(name.encode()).hexdigest() in withheld_apps or has_private(name):
            n_withheld += 1
            continue
        src = m.get("source_host", "")
        host = next((h for h in HOSTS if src.startswith(h)), "unknown")
        info = repo_info(m.get("source_path")) if probe_git and host == "box" else None
        remote = (info or {}).get("remote") or (md.get(name) or {}).get("git")
        owner, basis = owner_for(name, by_repo, owners, remote)
        files = m.get("file_count") or 0
        copied = (m.get("copied_now") or 0) + (m.get("already_present") or 0)
        complete = bool(files) and not m.get("errors") and copied >= files
        repo_name = (_slug_repo(remote) or "").split("/")[-1]
        if name in withhold_repo or has_private(remote or ""):
            remote, repo_name = ("withheld (private repo)" if remote else None), ""
        par = parity_repos.get(repo_name) or parity_repos.get(name.replace("bot-", "", 1)) or None
        app = {
            "app": name, "group": m.get("group"), "source_host": src, "host": host,
            "file_count": files, "bytes": m.get("bytes"), "errors": m.get("errors", 0),
            "complete_in_manifest": complete, "manifest_done": m.get("done"),
            "repo": remote, "head": (info or {}).get("head"), "head_basis": "git on box (live read)" if info else None,
            "manifest_head": (md.get(name) or {}).get("head"),
            "owner": owner, "owner_basis": basis,
            "parity": ({"hosts": par.get("hosts"), "identical": par.get("identical"), "as_of": parity.get("generated_at"),
                        "note": "stale snapshot; unverified now"} if par else None),
        }
        if not info:
            app["head_note"] = "no git work tree readable on the box (HEAD unverified)"
        if info and app["manifest_head"] and not info["head"].startswith(app["manifest_head"][:7]):
            app["head_drift"] = "box HEAD %s differs from the 02-independent-bot-apps manifest %s" % (info["head"], app["manifest_head"])
        apps.append(app)
    per_host = {}
    for h in HOSTS:
        rows = [a for a in apps if a["host"] == h]
        per_host[h] = {
            "apps": len(rows), "complete_in_manifest": sum(1 for a in rows if a["complete_in_manifest"]),
            "files": sum(a["file_count"] for a in rows),
            "with_repo_head": sum(1 for a in rows if a["head"]),
            "owned": sum(1 for a in rows if a["owner"]),
            "basis": "MANIFEST.json (%s) by source_host; whole apps complete out of the manifest" % (manifest.get("updated") or "undated"),
        }
    parity_summary = {
        "generated_at": parity.get("generated_at"), "hosts_reporting": parity.get("hosts_reporting"),
        "linked_repo_count_per_host": parity.get("linked_repo_count_per_host"), "all_identical": parity.get("all_identical"),
        "differing_repos": sorted(k for k, v in parity_repos.items() if not v.get("identical")),
        "note": "snapshot from the GbotAR0 git-mesh parity file; the other three hosts are unverified now",
    } if parity else None
    unowned = sorted(a["app"] for a in apps if not a["owner"])
    return {
        "schema": "agents-monitor/apps@1", "generatedAt": stamp(now), "timezone": TZ_NAME,
        "note": ("Applications in Edgar's AI Applications, per host. Owner is read from agents.json (repo field) or data/app-owners.json; "
                 "HEAD is a live git read on the box only. GbotE1's own parity-audit manifest was not found on the box; "
                 "MANIFEST.json (gar106-manifest/1) and the git-mesh parity file are used instead. No all-clear or go-live claims."),
        "counts": {"apps": len(apps), "owned": len(apps) - len(unowned), "unowned": len(unowned), "with_head": sum(1 for a in apps if a["head"]),
                   "head_drift": sum(1 for a in apps if a.get("head_drift")), "withheld_apps": n_withheld},
        "per_host": per_host, "parity": parity_summary, "unowned": unowned, "withheld_apps": n_withheld, "apps": apps,
    }


def render_apps_md(doc):
    L = ["# APPS - application monitor", "", "Generated %s (%s). %s" % (doc["generatedAt"], TZ_NAME, doc["note"]), "",
         "| Host | Apps | Complete in manifest | Files | With repo HEAD |", "|---|---:|---:|---:|---:|"]
    for h in HOSTS:
        p = doc["per_host"][h]
        L.append("| %s | %d | %d | %d | %d |" % (h, p["apps"], p["complete_in_manifest"], p["files"], p["with_repo_head"]))
    if doc.get("parity"):
        p = doc["parity"]
        L += ["", "Parity snapshot (%s): all identical = %s; differing repos: %s. Unverified now." % (
            p.get("generated_at"), p.get("all_identical"), ", ".join(p.get("differing_repos") or []) or "none")]
    L += ["", "| App | Group | Host | Owner | Repo | HEAD | Notes |", "|---|---|---|---|---|---|---|"]
    for a in doc["apps"]:
        notes = "; ".join(x for x in (a.get("head_drift"), a.get("head_note")) if x)
        L.append("| %s | %s | %s | %s | %s | %s | %s |" % (a["app"], (a["group"] or "").split("-", 1)[-1], a["host"], a["owner"] or "unassigned (unverified)",
                                                       (a["repo"] or "-").replace("https://github.com/", ""), a["head"] or a.get("manifest_head") or "-", notes or ""))
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ agents work
def who(name):
    """Map a master-list owner/agent string to a roster slug (or None)."""
    n = (name or "").lower()
    best = None
    for slug in ROSTER_ORDER:
        for a in ALIASES.get(slug, []):
            m = re.search(r"(?<![a-z0-9])" + re.escape(a) + r"(?![a-z0-9])", n)
            if m and (best is None or m.start() < best[0]):
                best = (m.start(), slug)
    return best[1] if best else None


def _item(id_, title, status, source, as_of, **kw):
    it = {"id": id_, "title": title, "status": status, "source": source, "as_of": as_of}
    it.update({k: v for k, v in kw.items() if v not in (None, "", [])})
    return it


def _public_safe(items, redactions):
    out = []
    for it in items:
        blob = " ".join(str(v) for v in it.values() if isinstance(v, str))
        if has_private(blob):
            redactions.append(it.get("id"))
            continue
        for k, v in list(it.items()):
            if isinstance(v, str):
                it[k] = clean(v)
        out.append(it)
    return out


def collect_items(sources, now=None):
    """Return ({slug: [backlog items]}, {slug: [known-work current rows]}, source list)."""
    bl = sources["backlog"]
    cp = load_json(os.path.join(bl, "critical-path.json"), {}) or {}
    pub = load_json(os.path.join(bl, "tasks", "public-tasks.json"), {}) or {}
    known = load_json(os.path.join(bl, "known-work.json"), {}) or {}
    ct = load_json(sources.get("ct", ""), {}) or {}
    mtl = load_json(sources.get("mtl", ""), {}) or {}
    used = []
    items = {s: [] for s in ROSTER_ORDER}
    cp_src = "agents-backlog/critical-path.json"
    cp_date = fmt_asof(cp.get("updated"))
    if cp:
        used.append({"source": cp_src, "as_of": fmt_asof(cp.get("updated"))})
    done_ids = set()
    for st in cp.get("stages", []):
        for it in st.get("items", []):
            if it.get("status") in ("done", "cancelled"):
                done_ids.add(it["id"])
    for st in cp.get("stages", []):
        for it in st.get("items", []):
            slug = it.get("owner")
            if slug in items and it.get("status") not in ("done", "cancelled"):
                items[slug].append(_item(it["id"], it["title"], "blocked-on-Edgar" if it.get("gate") else "queued", cp_src, cp_date,
                                         tied_to="critical path stage %s" % st.get("stage"), host=it.get("host"), mode=it.get("mode"),
                                         gate=it.get("gate"), depends_on=it.get("depends_on"), kind="critical-path", verified=True))
    if pub:
        used.append({"source": "agents-backlog/tasks/public-tasks.json", "as_of": fmt_asof(pub.get("updated") or pub.get("importedAt"))})
    for t in pub.get("tasks", []):
        slug = t.get("owner")
        if slug in items and t.get("status") in ("queued", "in-progress", "for-review"):
            items[slug].append(_item(t["id"], t["title"], t["status"], "agents-backlog/tasks/public-tasks.json",
                                     fmt_asof(pub.get("updated") or pub.get("importedAt")), tied_to="master task list (public list), stage %s" % t.get("stage"),
                                     dispatchable=t.get("dispatchable"), kind="master-task", verified=True))
    if ct:
        used.append({"source": "GbotAR0/apps/agent-roster/master-critical-tasks.json", "as_of": fmt_asof(ct.get("generated_at"))})
    for t in ct.get("tasks", []):
        slug = who(t.get("primary_agent"))
        if slug and t.get("state") not in ("done", "retired"):
            items[slug].append(_item(t["id"], t["title"], t["state"], "GbotAR0/apps/agent-roster/master-critical-tasks.json", fmt_asof(ct.get("generated_at")),
                                     tied_to="critical-task tier %s" % t.get("priority_tier"), blocked_on=t.get("blocked_on"), kind="critical-task", verified=True,
                                     note="older register (2026-12-03); state may have moved"))
    if mtl:
        used.append({"source": "GbotAR0/apps/master-task-list/master-task-list.json", "as_of": fmt_asof(mtl.get("updatedAt"))})
    for t in mtl.get("tasks", []):
        if t.get("status") in ("done", "cancelled"):
            continue
        owner = (t.get("owner") or "").split("->")[0].split(";")[0]
        slug = None if owner.lower().startswith("chaucer lane") else who(owner)
        if slug in items:
            items[slug].append(_item("MTL-%s" % t["id"], t["title"], t["status"], "GbotAR0/apps/master-task-list/master-task-list.json",
                                     fmt_asof(t.get("last_updated")), tied_to="GbotAR0 master task list (lane %s)" % t.get("priorityLane"),
                                     kind="master-task", verified=True))
    if known:
        used.append({"source": "agents-backlog/known-work.json", "as_of": None})
    return items, known.get("agents") or {}, used, done_ids


def dedupe(items):
    seen, out = set(), []
    for it in items:
        if it["id"] in seen:
            continue
        seen.add(it["id"])
        out.append(it)
    return out


_KIND_RANK = {"critical-path": 0, "critical-task": 1, "master-task": 2, "curated": 3, "upkeep": 4}
_STATUS_RANK = {"in-progress": 0, "running": 0, "queued": 1, "awaiting-approval": 2, "for-review": 3, "held": 4, "blocked-on-Edgar": 5, "blocked": 5}


def order_backlog(items):
    return sorted(items, key=lambda i: (_KIND_RANK.get(i.get("kind"), 9), _STATUS_RANK.get(i.get("status"), 6)))


def upkeep_items(cp, agent, repo, home_host, mode_read_only):
    """Standing per_agent_fill templates from critical-path.json, so every bot always has a backlog."""
    out = []
    for tpl in (cp.get("per_agent_fill") or {}).get("templates", []):
        mode = tpl.get("mode")
        if mode_read_only and mode not in ("read-only",):
            continue
        out.append(_item("%s:%s" % (tpl["id"], agent), tpl["title"].format(agent=agent, host=home_host, repo=repo or "its repo"),
                         "queued", "agents-backlog/critical-path.json per_agent_fill", fmt_asof(cp.get("updated")), kind="upkeep",
                         tied_to="critical path upkeep (%s)" % tpl["id"], mode=mode, host=home_host, verified=True))
    return out


MIN_BACKLOG = 3


def build_agents_work(sources, curated, now=None):
    bl = sources["backlog"]
    ag_doc = load_json(os.path.join(bl, "agents.json"), {}) or {}
    agents = {a["slug"]: a for a in ag_doc.get("agents", [])}
    cp = load_json(os.path.join(bl, "critical-path.json"), {}) or {}
    auto, known, used, _done = collect_items(sources, now)
    cur = (curated or {}).get("agents", {})
    redactions = []
    out = []
    for slug in ROSTER_ORDER:
        a = agents.get(slug)
        if slug == "private-seat":
            out.append({"slug": "private-seat", "label": PRIVATE_LABEL, "private": True,
                        "note": "Private. No name, host, task names or details are published."})
            continue
        a = a or {"slug": slug, "name": slug}
        c = cur.get(slug, {})
        current = [dict(row) for row in c.get("current", [])]
        k = known.get(slug) or {}
        if k.get("busy_on") and not str(k["busy_on"]).startswith("unknown"):
            current.append({"text": k["busy_on"], "source": "agents-backlog/known-work.json (%s)" % k.get("basis"), "as_of": fmt_asof(k.get("as_of")),
                            "unverified": True, "basis": "relayed report, not a heartbeat"})
        backlog = list(auto.get(slug, []))
        for row in c.get("backlog", []):
            r = dict(row)
            r.setdefault("kind", "curated")
            r.setdefault("status", "queued")
            backlog.append(r)
        backlog = dedupe(order_backlog(backlog))
        ro = (a.get("write_mode") == "read-only")
        if len([b for b in backlog if b.get("kind") != "upkeep"]) < MIN_BACKLOG:
            backlog += dedupe(upkeep_items(cp, slug, a.get("repo"), a.get("home_host"), ro))
        backlog = _public_safe(backlog, redactions)
        current = _public_safe([dict(r, id=r.get("id") or "cur") for r in current], redactions)
        for r in current:
            r.pop("id", None)
        slots = a.get("slots") or {}
        out.append({
            "slug": slug, "code": a.get("code"), "name": clean(a.get("name") or slug), "private": False,
            "rooms": c.get("rooms") or a.get("rooms"), "teams": a.get("teams"), "home_host": a.get("home_host"),
            "hosts_with_slots": [h for h in HOSTS if slots.get(h)], "lane": a.get("lane"), "repo": a.get("repo"),
            "write_mode": a.get("write_mode"), "current": current, "backlog_total": len(backlog), "backlog": backlog,
            "backlog_rule": "WRITE_FORWARD only; one writer per folder; gated items stay blocked-on-Edgar" if not ro else "read-only planner: backlog is read-only work only",
        })
    return {
        "schema": "agents-monitor/agents-work@1", "generatedAt": stamp(now), "timezone": TZ_NAME,
        "rules": ["Roster is the bots in the Master Team 1/2/3 rooms only; Mac/Agentastic lanes (C0, G0, A0) are never bots.",
                  "Backlog items are WRITE_FORWARD (zero deletions, no overwrites) and tied to critical-path or master-task-list ids.",
                  "'unverified' = taken from a relayed room message or inferred; files are shown with their own date.",
                  "No all-clear or go-live claims are ever made here; the private seat is only a label."],
        "sources": used + [{"source": "data/work-curated.json", "as_of": (curated or {}).get("as_of")}],
        "withheld_items": len(redactions), "agents": out,
    }


def render_agents_md(doc, max_backlog=10):
    L = ["# AGENTS-WORK - every bot, its current work and its WRITE_FORWARD backlog", "",
         "Generated %s (%s) by `tools/refresh-roster.py`. Source of truth for the web page is `state/agents-work.json` (same data)." % (doc["generatedAt"], doc["timezone"]), ""]
    L += ["Rules: " + " ".join(doc["rules"]), "", "| Bot | Home host | Rooms | Current work | Backlog |", "|---|---|---|---|---:|"]
    for a in doc["agents"]:
        if a.get("private"):
            L.append("| %s | - | - | private | - |" % a["label"])
            continue
        cw = (a["current"][0]["text"] if a["current"] else "no report (unverified)")
        L.append("| %s | %s | %s | %s | %d |" % (a["name"], a.get("home_host") or "-", ", ".join(r.replace("Master Team ", "T") for r in (a.get("rooms") or [])),
                                                  cw.replace("|", "/")[:110], a["backlog_total"]))
    L.append("")
    for a in doc["agents"]:
        if a.get("private"):
            L += ["## %s" % a["label"], "", "Private. No name, host, task names or details are published here.", ""]
            continue
        L += ["## %s" % a["name"], "",
              "- Home host: %s; helper slots on: %s. Lane: %s. Repo: %s. Mode: %s." % (a.get("home_host"), ", ".join(a["hosts_with_slots"]) or "none", a.get("lane"), a.get("repo") or "none", a.get("write_mode")),
              "- Rooms: %s." % ", ".join(a.get("rooms") or []), "", "**Current work**", ""]
        if not a["current"]:
            L.append("- No report on file. (unverified)")
        for r in a["current"]:
            tag = " (unverified)" if r.get("unverified") else ""
            L.append("- %s%s. _Source: %s%s._" % (r["text"].rstrip("."), tag, r.get("source"), (", " + r["as_of"]) if r.get("as_of") else ""))
        L += ["", "**WRITE_FORWARD backlog** (%d; %s)" % (a["backlog_total"], a["backlog_rule"]), "",
              "| # | ID | Next task | Host | Status | Tied to | Source, date |", "|---:|---|---|---|---|---|---|"]
        for n, b in enumerate(a["backlog"][:max_backlog], 1):
            st = b["status"] + ("; unverified" if b.get("unverified") else "")
            L.append("| %d | %s | %s | %s | %s | %s | %s, %s |" % (n, b["id"], b["title"].replace("|", "/")[:150], b.get("host") or "home (%s)" % a.get("home_host"), st, (b.get("tied_to") or "-").replace("|", "/"), b["source"], b.get("as_of") or "undated"))
        if a["backlog_total"] > max_backlog:
            L.append("")
            L.append("+%d more in `state/agents-work.json`." % (a["backlog_total"] - max_backlog))
        L.append("")
    L += ["---", "Sources read: " + "; ".join("%s (%s)" % (s["source"], s.get("as_of") or "undated") for s in doc["sources"]) + ".",
          "Items withheld by the privacy filter: %d." % doc["withheld_items"], ""]
    return "\n".join(L)


# ------------------------------------------------------------------ refresh (the one writer)
def refresh(state_dir=None, root=None, sources=None, curated_path=None, owners_path=None, now=None, probe_git=True):
    root = root or HERE
    state_dir = state_dir or os.path.join(root, "state")
    src = dict(DEFAULT_SOURCES)
    src.update(sources or {})
    curated = load_json(curated_path or os.path.join(root, "data", "work-curated.json"), {}) or {}
    owners = load_json(owners_path or os.path.join(root, "data", "app-owners.json"), {}) or {}
    ag_doc = load_json(os.path.join(src["backlog"], "agents.json"), {}) or {}
    work = build_agents_work(src, curated, now)
    apps = build_apps(src, ag_doc.get("agents", []), owners, now, probe_git)
    pub = os.path.join(state_dir, "monitor-data")
    for d in (state_dir, pub):
        write_json(os.path.join(d, "agents-work.json"), work)
        write_json(os.path.join(d, "apps.json"), apps)
    write_text(os.path.join(root, "AGENTS-WORK.md"), render_agents_md(work))
    write_text(os.path.join(root, "APPS.md"), render_apps_md(apps))
    return {"agents": len(work["agents"]), "backlog_items": sum(a.get("backlog_total", 0) for a in work["agents"]),
            "apps": apps["counts"]["apps"], "withheld": work["withheld_items"], "generatedAt": work["generatedAt"]}
