#!/usr/bin/env python3
"""Rank Instagram Reels by save-to-view & share-to-view conversion intent + verified country."""
import json, os, sys, urllib.request

API_KEY = os.environ["FETCHGRID_API_KEY"]
BASE = "https://api.fetchgrid.cc"

def call(route: str, body: dict) -> dict:
    req = urllib.request.Request(
        f"{BASE}{route}",
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

if __name__ == "__main__":
    handle = sys.argv[1] if len(sys.argv) > 1 else "nike"
    about = call("/v1/instagram/about", {"username": handle, "countryOnly": True})
    reels = call("/v1/instagram/reels", {"username": handle, "includeSaves": True, "includeShares": True})
    items = reels.get("items") or reels.get("data", {}).get("items") or []
    print(f"@{handle} | region={about} | reels_fetched={len(items)}")
    for it in items[:10]:
        plays = max(1, int(it.get("playCount") or it.get("play_count") or 0))
        saves = int(it.get("saveCount") or it.get("save_count") or 0)
        shares = int(it.get("shareCount") or it.get("share_count") or 0)
        print(f"  {it.get('shortcode')} | plays={plays:,} | saves={saves:,} ({saves/plays:.2%}) | shares={shares:,} ({shares/plays:.2%})")
