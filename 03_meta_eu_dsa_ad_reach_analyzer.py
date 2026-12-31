#!/usr/bin/env python3
"""Discover active Meta Ad Library campaigns and inspect EU DSA reach & branded content."""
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
    brand = sys.argv[1] if len(sys.argv) > 1 else "Halara"
    ads = call("/v1/ads/meta/search", {"query": brand, "country": "DE", "limit": 10})
    collabs = call("/v1/ads/meta/branded-content", {"query": brand, "platform": "instagram", "days": 30})
    print(json.dumps({"ads_sample": ads, "branded_content": collabs}, indent=2))
