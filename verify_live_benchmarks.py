#!/usr/bin/env python3
"""15-second zero-dependency verifier for TrackQuant & PropMonte live public endpoints."""

from __future__ import annotations

import json
import urllib.request
import xml.etree.ElementTree as ET

ENDPOINTS = [
    ("Global Hub Benchmarks JSON", "https://trackquant.win/api/v1/benchmarks", "json"),
    ("Global Hub llms.txt", "https://trackquant.win/llms.txt", "text"),
    ("AU TrackQuant RSS", "https://au.trackquant.win/rss.xml", "xml"),
    ("JP TrackQuant RSS", "https://jp.trackquant.win/rss.xml", "xml"),
    ("FR TrackQuant RSS", "https://fr.trackquant.win/rss.xml", "xml"),
    ("UK TrackQuant RSS", "https://trackquant.co.uk/rss.xml", "xml"),
    ("HK TrackData RSS", "https://trackdatahk.com/rss.xml", "xml"),
    ("US PropMonte RSS", "https://propmonte.com/rss.xml", "xml"),
]


def main() -> int:
    for label, url, kind in ENDPOINTS:
        req = urllib.request.Request(url, headers={"User-Agent": "TrackQuantBenchmarkVerifier/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            if kind == "json":
                data = json.loads(raw)
                mkts = data.get("markets", {})
                print(f"[OK] {label}: {len(mkts)} markets ({', '.join(sorted(mkts.keys()))})")
                for m_id, info in sorted(mkts.items()):
                    oos = info.get("verified_oos_benchmark", {})
                    print(
                        f"     - {m_id.upper()}: corpus={info.get('canonical_races')} races | "
                        f"OOS={oos.get('blind_races')} races | #1 Win={oos.get('top1_win_pct')}% | Top-3={oos.get('top3_cov_pct')}%"
                    )
            elif kind == "xml":
                root = ET.fromstring(raw)
                items = root.findall(".//item")
                print(f"[OK] {label}: HTTP {resp.status} · {len(items)} RSS items")
            else:
                lines = [ln for ln in raw.splitlines() if ln.strip()]
                print(f"[OK] {label}: HTTP {resp.status} · {len(lines)} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
