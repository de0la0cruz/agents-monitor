#!/usr/bin/env python3
"""Regenerate AGENTS-WORK.md, APPS.md, state/agents-work.json and state/apps.json (plus the monitor-data copies).

Usage: python3 tools/refresh-roster.py [--backlog DIR] [--state-dir DIR] [--manifest FILE] [--parity FILE]
                                      [--mtl FILE] [--ct FILE] [--no-git] [--every SEC [--count N]]
Reads only; the single writer is appmon.refresh(). Run it from cron/launchd or `--every 300` to keep the data current.
"""
import argparse
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import appmon  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--backlog", help="agents-backlog root (read-only)")
    ap.add_argument("--state-dir")
    ap.add_argument("--root", default=ROOT, help="where AGENTS-WORK.md and APPS.md are written")
    ap.add_argument("--manifest")
    ap.add_argument("--apps-manifest-md")
    ap.add_argument("--parity")
    ap.add_argument("--mtl")
    ap.add_argument("--ct")
    ap.add_argument("--curated")
    ap.add_argument("--owners")
    ap.add_argument("--no-git", action="store_true", help="skip live git HEAD reads")
    ap.add_argument("--every", type=float, default=0, help="repeat every N seconds")
    ap.add_argument("--count", type=int, default=0)
    a = ap.parse_args(argv)
    src = {k: v for k, v in {"backlog": a.backlog or os.environ.get("AB_ROOT"), "manifest": a.manifest, "apps_manifest_md": a.apps_manifest_md,
                              "parity": a.parity, "mtl": a.mtl, "ct": a.ct}.items() if v}
    n = 0
    while True:
        n += 1
        r = appmon.refresh(state_dir=a.state_dir, root=a.root, sources=src, curated_path=a.curated, owners_path=a.owners, probe_git=not a.no_git)
        print(json.dumps(r), flush=True)
        if not a.every or (a.count and n >= a.count):
            return 0
        time.sleep(a.every)


if __name__ == "__main__":
    sys.exit(main())
