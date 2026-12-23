#!/usr/bin/env python3
"""
Fetch jobs from Zaplata.bg via Apify and score them.
"""

import os
import sys
from apify_client import ApifyClient

# Add parent directory so we can import scoring
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scoring.score import score_candidate

APIFY_TOKEN = os.getenv("APIFY_TOKEN")  # set this in your environment
ACTOR_ID = "studio-amba/zaplata-bg-scraper"

def map_to_candidate(item: dict) -> dict:
    """Map Zaplata.bg output to the fields expected by score_candidate."""
    return {
        "trade": item.get("title") or "",
        "city": item.get("city") or "",
        "region": item.get("region") or "",
        "experience_years": 0,  # not available in the listing; can be enriched later
        "company": item.get("company"),
        "salary_min": item.get("salaryMin"),
        "salary_max": item.get("salaryMax"),
        "url": item.get("url"),
        "description": item.get("description"),
    }

def fetch_and_score(keywords: list[str], max_results: int = 50):
    if not APIFY_TOKEN:
        print("Error: Set the APIFY_TOKEN environment variable.")
        return

    client = ApifyClient(APIFY_TOKEN)
    run_input = {
        "keywords": keywords,
        "maxResults": max_results,
    }

    print(f"Starting Zaplata.bg scrape for keywords: {keywords}")
    run = client.actor(ACTOR_ID).call(run_input=run_input)

    print(f"Run finished. Dataset ID: {run['defaultDatasetId']}")
    items = client.dataset(run["defaultDatasetId"]).list_items().items

    results = []
    for item in items:
        candidate = map_to_candidate(item)
        color, reason = score_candidate(candidate)
        results.append({**candidate, "score": color, "reason": reason})

    # Sort: green first, then yellow
    order = {"green": 0, "yellow": 1, "red": 2}
    results.sort(key=lambda x: order.get(x["score"], 3))

    print(f"\n=== Shortlist ({len(results)} jobs) ===\n")
    for r in results:
        if r["score"] in ("green", "yellow"):
            salary = ""
            if r["salary_min"] or r["salary_max"]:
                salary = f" | {r['salary_min']}-{r['salary_max']} BGN"
            print(f"[{r['score'].upper()}] {r['trade']} — {r['city']}{salary}")
            print(f"         {r['reason']}")
            print(f"         {r['url']}\n")

if __name__ == "__main__":
    # Example: shortage-related keywords
    fetch_and_score(
        keywords=["sofia", "plovdiv", "varna", "sklad", "shofior", "meditsinski", "stroitel"],
        max_results=30,
    )
