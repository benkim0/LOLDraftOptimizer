import os 
import json 
import time
import requests 
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("RIOT_API_KEY")

headers = {
    "X-Riot-Token": api_key
}

with open("data/matches/all_match_ids.json", "r") as f:
    match_ids = json.load(f)

os.makedirs("data/raw", exist_ok=True)

for i, match_id in enumerate(match_ids):
    output_file = f"data/raw/{match_id}.json"

    if os.path.exists(output_file):
        continue

    url = (
        "https://americas.api.riotgames.com"
        f"/lol/match/v5/matches/{match_id}"
    )

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        with open(output_file, "w") as f:
            json.dump(response.json(), f, indent=2)

            print(
                f"[{i+1}/len(match_ids)]"
                f"Saved {match_id}"
            )

    elif response.status_code == 429:
        print("Rate limit hit")
        
        time.sleep(10)

        continue

    else:
        print(
            f"Failed {match_id}"
            f"{response.status_code}"
        )

    time.sleep(0.2)