#!/usr/bin/env python3
"""LinkedIn B2B firmographics, competitor graph & 24h hiring trigger pipeline."""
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
    slug = sys.argv[1] if len(sys.argv) > 1 else "openai"
    company = call("/v1/linkedin/company", {"companySlug": slug})
    graph = call("/v1/linkedin/company-graph", {"companySlug": slug})
    ads = call("/v1/linkedin/ads-search", {"accountOwner": slug, "limit": 5})
    print(json.dumps({"company": company, "graph": graph, "ads": ads}, indent=2))
