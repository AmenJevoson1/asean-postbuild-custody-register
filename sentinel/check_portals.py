#!/usr/bin/env python3
"""Weekly Anti-Link-Rot and Portal-Migration Sentinel for ASEAN Post-Build Custody Portals.

Checks official public procurement and statutory portal endpoints using zero-privilege HTTP probes,
records HTTP status, domain-migration redirects, SHA-256 content-header fingerprints, and Wayback
Machine lookup links, writes sentinel/latest_snapshot.json, and appends to sentinel/history.jsonl.

Usage:
  python3 sentinel/check_portals.py --dry-run
  python3 sentinel/check_portals.py --timeout 15
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

SENTINEL_DIR = Path(__file__).resolve().parent
PORTALS_PATH = SENTINEL_DIR / "portals.json"
SNAPSHOT_PATH = SENTINEL_DIR / "latest_snapshot.json"
HISTORY_PATH = SENTINEL_DIR / "history.jsonl"
DOCS_SNAPSHOT_PATH = SENTINEL_DIR.parent / "docs" / "sentinel_latest.json"

USER_AGENT = "ASEAN-PostBuild-Custody-Sentinel/1.0 (+https://orcid.org/0009-0004-3188-8230)"


def build_wayback_lookup_url(url: str) -> str:
    return f"https://web.archive.org/web/*/{url}"


def probe_portal(entry: Dict[str, Any], timeout: int, dry_run: bool) -> Dict[str, Any]:
    url = entry["url"]
    parsed_initial = urllib.parse.urlparse(url)
    base_result: Dict[str, Any] = {
        "portal_id": entry["portal_id"],
        "jurisdiction": entry["jurisdiction"],
        "iso3": entry["iso3"],
        "authority": entry["authority"],
        "url": url,
        "access_model": entry["access_model"],
        "linked_cards": entry["linked_cards"],
        "wayback_lookup_url": build_wayback_lookup_url(url),
    }

    if dry_run:
        status = "dry_run_login_gated" if entry["access_model"] == "login_gated_corporate" else "dry_run_scheduled"
        base_result.update(
            {
                "status": status,
                "http_code": None,
                "final_url": url,
                "portal_migrated": False,
                "content_sha256_prefix": None,
                "note": "Offline dry-run verification; live probe executes on GitHub Actions weekly schedule.",
            }
        )
        return base_result

    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            code = resp.getcode()
            final_url = resp.geturl()
            chunk = resp.read(65536)
            digest = hashlib.sha256(chunk).hexdigest()[:16]
            parsed_final = urllib.parse.urlparse(final_url)
            migrated = parsed_final.netloc.lower() != parsed_initial.netloc.lower()
            if entry["access_model"] == "login_gated_corporate":
                status = "login_gated_reachable"
            elif migrated:
                status = "redirected_domain_migration"
            else:
                status = "live_public"
            base_result.update(
                {
                    "status": status,
                    "http_code": code,
                    "final_url": final_url,
                    "portal_migrated": migrated,
                    "content_sha256_prefix": digest,
                    "note": "Zero-privilege GET check succeeded.",
                }
            )
    except urllib.error.HTTPError as exc:
        status = "login_gated_http_error" if exc.code in (401, 403) else "http_error"
        base_result.update(
            {
                "status": status,
                "http_code": exc.code,
                "final_url": url,
                "portal_migrated": False,
                "content_sha256_prefix": None,
                "note": f"HTTP error {exc.code}: {exc.reason}",
            }
        )
    except Exception as exc:
        base_result.update(
            {
                "status": "unreachable_or_timeout",
                "http_code": None,
                "final_url": url,
                "portal_migrated": False,
                "content_sha256_prefix": None,
                "note": f"Network exception: {type(exc).__name__}: {exc}",
            }
        )

    return base_result


def run_sentinel(dry_run: bool = False, timeout: int = 15, write_history: bool = True) -> Dict[str, Any]:
    config = json.loads(PORTALS_PATH.read_text(encoding="utf-8"))
    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    results: List[Dict[str, Any]] = [probe_portal(p, timeout=timeout, dry_run=dry_run) for p in config["portals"]]

    counts: Dict[str, int] = {}
    migrated_ids: List[str] = []
    login_gated_ids: List[str] = []
    for item in results:
        counts[item["status"]] = counts.get(item["status"], 0) + 1
        if item["portal_migrated"]:
            migrated_ids.append(item["portal_id"])
        if item["access_model"] == "login_gated_corporate":
            login_gated_ids.append(item["portal_id"])

    snapshot: Dict[str, Any] = {
        "sentinel_version": config["sentinel_version"],
        "generated_at_utc": now_utc,
        "mode": "dry_run" if dry_run else "live_http",
        "summary": {
            "total_portals": len(results),
            "status_counts": counts,
            "portal_migrated_ids": migrated_ids,
            "login_gated_corporate_ids": login_gated_ids,
        },
        "portals": results,
    }

    payload_txt = json.dumps(snapshot, indent=2, ensure_ascii=True) + "\n"
    SNAPSHOT_PATH.write_text(payload_txt, encoding="utf-8")
    if DOCS_SNAPSHOT_PATH.parent.is_dir():
        DOCS_SNAPSHOT_PATH.write_text(payload_txt, encoding="utf-8")
    if write_history:
        history_row = {
            "generated_at_utc": now_utc,
            "mode": snapshot["mode"],
            "summary": snapshot["summary"],
        }
        with HISTORY_PATH.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(history_row, ensure_ascii=True) + "\n")

    return snapshot


def main() -> int:
    parser = argparse.ArgumentParser(description="ASEAN Post-Build Custody Portal Sentinel")
    parser.add_argument("--dry-run", action="store_true", help="Do not make outbound network requests.")
    parser.add_argument("--timeout", type=int, default=15, help="HTTP request timeout in seconds.")
    parser.add_argument("--no-history", action="store_true", help="Do not append to sentinel/history.jsonl.")
    args = parser.parse_args()

    snap = run_sentinel(dry_run=args.dry_run, timeout=args.timeout, write_history=not args.no_history)
    print(json.dumps(snap["summary"], indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
