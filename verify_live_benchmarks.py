#!/usr/bin/env python3
"""15-second zero-dependency verifier for PaceQuant, TrackData & PropMonte live public endpoints."""

from __future__ import annotations

import json
import urllib.request
import xml.etree.ElementTree as ET

ENDPOINTS = [
    ("Global Hub Benchmarks JSON", "https://pacequant.com/api/v1/benchmarks", "json_bench"),
    ("Global Hub OpenAPI 3.1", "https://pacequant.com/api/v1/openapi.json", "openapi"),
    ("UK OpenAPI 3.1", "https://pacequant.com/uk/api/v1/openapi.json", "openapi"),
    ("HK OpenAPI 3.1", "https://pacequant.com/hk/api/v1/openapi.json", "openapi"),
    ("Global Hub llms.txt", "https://pacequant.com/llms.txt", "text"),
    ("AU PaceQuant RSS", "https://au.pacequant.com/rss.xml", "xml"),
    ("JP PaceQuant RSS", "https://jp.pacequant.com/rss.xml", "xml"),
    ("FR PaceQuant RSS", "https://fr.pacequant.com/rss.xml", "xml"),
    ("UK PaceQuant RSS", "https://pacequant.com/uk/rss.xml", "xml"),
    ("HK TrackData RSS", "https://pacequant.com/hk/rss.xml", "xml"),
    ("US PropMonte RSS", "https://propmonte.com/rss.xml", "xml"),
]

MCP_ENDPOINTS = [
    ("Global Remote MCP", "https://pacequant.com/api/mcp"),
    ("UK Remote MCP", "https://pacequant.com/uk/api/mcp"),
    ("HK Remote MCP", "https://pacequant.com/hk/api/mcp"),
]


def main() -> int:
    for label, url, kind in ENDPOINTS:
        req = urllib.request.Request(url, headers={"User-Agent": "PaceQuantBenchmarkVerifier/1.1"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            if kind == "json_bench":
                data = json.loads(raw)
                mkts = data.get("markets", {})
                print(f"[OK] {label}: {len(mkts)} markets ({', '.join(sorted(mkts.keys()))})")
                for m_id, info in sorted(mkts.items()):
                    oos = info.get("verified_oos_benchmark", {})
                    print(
                        f"     - {m_id.upper()}: corpus={info.get('canonical_races')} races | "
                        f"OOS={oos.get('blind_races')} races | #1 Win={oos.get('top1_win_pct')}% | Top-3={oos.get('top3_cov_pct')}%"
                    )
            elif kind == "openapi":
                spec = json.loads(raw)
                paths = spec.get("paths") or {}
                print(f"[OK] {label}: OpenAPI {spec.get('openapi')} · {len(paths)} documented paths")
            elif kind == "xml":
                root = ET.fromstring(raw)
                items = root.findall(".//item")
                print(f"[OK] {label}: HTTP {resp.status} · {len(items)} RSS items")
            else:
                lines = [ln for ln in raw.splitlines() if ln.strip()]
                print(f"[OK] {label}: HTTP {resp.status} · {len(lines)} lines")

    for label, mcp_url in MCP_ENDPOINTS:
        body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}).encode("utf-8")
        req = urllib.request.Request(
            mcp_url,
            data=body,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "PaceQuantBenchmarkVerifier/1.1",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
            tools = ((payload.get("result") or {}).get("tools")) or []
            print(f"[OK] {label}: JSON-RPC 2.0 · {len(tools)} MCP tools ({', '.join(t['name'] for t in tools)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
