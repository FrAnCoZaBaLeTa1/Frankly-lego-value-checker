import json
import os
import requests
from config import API_KEY

BASE_URL = "https://brickset.com/api/v3.asmx"
CACHE_FILE = "lego_2026_cache.json"

def get_lego_sets(year="2026"):
  if os.path.exists(CACHE_FILE):
    print("Load sets from local cache now...")
    with open(CACHE_FILE, "r", encoding="utf-8")as f:
      return json.load(f)

  print("Fetching sets from Brickset API...")
  url = f"{BASE_URL}/getSets"
  params = {
    "apiKey" : API_KEY,
    "userHash" : "",
    "params": json.dumps({"year":year, "pageSize": 500}),
  }
  response = requests.get(url, params=params)
  data = response.json()

  if data.get("status") == "success":
    sets = data.get("sets", [])
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
      json.dump(sets, f, indent=2)
    print(f"Saved {len(sets)} sets to {CACHE_FILE}!!!")
    return sets
  else:
    print("API Error:", data.get("message"))
    return []
def evaluate_deals(sets, max_ppp=0.10):
  print(f"\n--- Lego sets worth buying (Under ${max_ppp:.2f}/piece)")
  for s in sets:
    name = s.get("name")
    set_num = s.get("number")
    pieces = s.get("pieces")
    price = s.get("LEGOCom", {}).get("US", {}).get("retailPrice")

    if not pieces or not price or pieces <= 0: 
      continue

    ppp = price/pieces
    if ppp <= max_ppp:
      print(
        f"[YES] {set_num} - {name}: ${price:.2f} for {pieces} pcs"
        f" (${ppp:.3f}/pc)"
      )

if __name__ == "__main__":
    lego_sets = get_lego_sets("2026")
    evaluate_deals(lego_sets, max_ppp=0.10)