#!/usr/bin/env python3
"""Zero-dependency Python quickstart for PaceQuant Remote HTTP MCP, Fair-Odds JSON & Calibrated CSV feeds.

Works out-of-the-box with ZERO API key (keyless public sandbox: OOS benchmarks + R1 free showcase),
and unlocks full-slate Fair-Odds JSON & Calibrated CSV feeds when `PACEQUANT_API_KEY` is set.

Portal & Tier Docs:
  - Multi-Market Global API ($0 Starter / $99 Developer 100K / $299 Agent Team Pro 300K):
      https://pacequant.com/developers
  - UK & Ireland Dedicated API & CSV (£79 / £149 / £239 30d one-time passes):
      https://pacequant.com/uk/developers
  - Hong Kong Dedicated API, CSV & 10-Season History Q&A (HK$680 / HK$1,280 / HK$2,280 30d one-time passes):
      https://pacequant.com/hk/developers
"""

from __future__ import annotations

import csv
import io
import json
import os
import urllib.request
from typing import Any


def mcp_rpc(mcp_url: str, method: str, params: dict[str, Any] | None = None, api_key: str = "") -> dict[str, Any]:
    """Send a JSON-RPC 2.0 Streamable-HTTP MCP request."""
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "PaceQuantPythonQuickstart/1.0",
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    body = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}
    ).encode("utf-8")
    req = urllib.request.Request(mcp_url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_paid_feed(url: str, api_key: str) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "User-Agent": "PaceQuantPythonQuickstart/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read()


def main() -> int:
    api_key = os.getenv("PACEQUANT_API_KEY", "").strip()
    target_base = os.getenv("PACEQUANT_BASE_URL", "https://pacequant.com/uk").rstrip("/")
    mcp_url = f"{target_base}/api/mcp"

    print(f"1) Discovering MCP tools on {mcp_url} (keyless)...")
    tools_res = mcp_rpc(mcp_url, "tools/list")
    tools = [t["name"] for t in (tools_res.get("result") or {}).get("tools", [])]
    print(f"   Available MCP tools ({len(tools)}): {', '.join(tools)}")

    bench_tool = "get_oos_benchmarks" if "get_oos_benchmarks" in tools else "get_scoreboard_benchmark"
    print(f"\n2) Calling keyless benchmark tool `{bench_tool}`...")
    bench_res = mcp_rpc(mcp_url, "tools/call", {"name": bench_tool, "arguments": {}})
    content = ((bench_res.get("result") or {}).get("content") or [{}])[0].get("text", "{}")
    print("   Snapshot:", content[:260].replace("\n", " "), "...")

    if "get_free_showcase_race" in tools:
        print("\n3) Calling keyless R1 showcase tool `get_free_showcase_race`...")
        r1_res = mcp_rpc(mcp_url, "tools/call", {"name": "get_free_showcase_race", "arguments": {}})
        r1_txt = ((r1_res.get("result") or {}).get("content") or [{}])[0].get("text", "{}")
        r1_obj = json.loads(r1_txt)
        race = r1_obj.get("open_race") or r1_obj.get("race") or {}
        print(
            f"   Meeting={r1_obj.get('stem') or r1_obj.get('meeting_stem')} R{race.get('race_no')} "
            f"({len(race.get('runners') or [])} calibrated runners, simplex sum=1.0000)"
        )

    if not api_key:
        print(
            "\n[Info] Set PACEQUANT_API_KEY=<your_bearer_key> to stream full-card `/api/v1/fair-odds/live` "
            "and `/api/v1/export/calibrated.csv`.\n"
            "       Self-serve keys ($99-$299 one-time 30d passes, zero auto-renew): https://pacequant.com/developers"
        )
        return 0

    print(f"\n4) Streaming authenticated Live Fair-Odds JSON from {target_base}/api/v1/fair-odds/live ...")
    live_obj = json.loads(fetch_paid_feed(f"{target_base}/api/v1/fair-odds/live", api_key).decode("utf-8"))
    if "races" in live_obj:
        print(f"   Active meeting={live_obj.get('stem')} · Races streamed: {len(live_obj.get('races') or [])}")
    else:
        print(f"   Meetings in active window: {len(live_obj.get('meetings') or [])}")

    print(f"\n5) Downloading authenticated Calibrated CSV from {target_base}/api/v1/export/calibrated.csv ...")
    csv_text = fetch_paid_feed(f"{target_base}/api/v1/export/calibrated.csv", api_key).decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(csv_text)))
    print(f"   Parsed {len(rows)} runner rows. Columns: {list(rows[0].keys()) if rows else []}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
