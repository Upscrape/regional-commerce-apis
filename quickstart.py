import os
import sys
import json
import requests

API_KEY = os.environ.get("UPSCRAPE_API_KEY", "")
BASE_URL = "https://data.upscrape.com/v1/execute"

EXAMPLES = {
    "swiggy": {"platform": "swiggy", "action": "search", "params": {"query": "biryani", "lat": 12.9716, "lng": 77.5946}},
    "zomato": {"platform": "zomato", "action": "search", "params": {"query": "pizza", "city": "bengaluru"}},
    "blinkit": {"platform": "blinkit", "action": "search", "params": {"query": "greek yogurt", "lat": 28.4595, "lng": 77.0266}},
    "flipkart": {"platform": "flipkart", "action": "search", "params": {"query": "wireless earbuds"}},
    "ocado": {"platform": "ocado", "action": "search", "params": {"query": "sourdough bread"}},
    "tesco": {"platform": "tesco", "action": "search", "params": {"query": "organic milk"}},
    "talabat": {"platform": "talabat", "action": "search", "params": {"query": "shawarma", "country": "ae"}},
    "agoda": {"platform": "agoda", "action": "search", "params": {"destination": "Singapore", "check_in": "2027-01-15", "check_out": "2027-01-17"}},
    "ziprecruiter": {"platform": "ziprecruiter", "action": "search", "params": {"query": "data engineer", "location": "New York, NY"}},
    "ikea": {"platform": "ikea", "action": "search", "params": {"query": "standing desk", "country": "us"}},
}

def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "ocado"
    if target not in EXAMPLES:
        print(f"Available examples: {', '.join(EXAMPLES.keys())}")
        sys.exit(1)
    if not API_KEY:
        print("Set UPSCRAPE_API_KEY first (get a key at https://upscrape.com).")
        sys.exit(1)
    r = requests.post(
        BASE_URL,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json=EXAMPLES[target],
        timeout=60,
    )
    r.raise_for_status()
    print(json.dumps(r.json(), indent=2))

if __name__ == "__main__":
    main()
