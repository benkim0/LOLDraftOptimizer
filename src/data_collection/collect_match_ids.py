import os 
import json 
import requests 
import sys
from dotenv import load_dotenv
from tqdm import tqdm 

load_dotenv()

api_key = os.getenv("RIOT_API_KEY")

headers = {
    "X-Riot-Token": api_key
}

with open("data/players/challenger_players.json", "r") as f:
    puuids = json.load(f)

all_match_ids = set()

for puuid in tqdm(puuids):
    url = (
        "https://americas.api.riotgames.com"
        f"/lol/match/v5/matches/by-puuid/{puuid}/ids?start=0&count=20"
    )

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Failed to collect matches")
        continue

    match_ids = response.json()

    all_match_ids.update(match_ids)

with open("data/matches/all_match_ids.json", "w") as f:
    json.dump(sorted(list(all_match_ids)), f, indent=2)

print(f"Saved {len(all_match_ids)} matches")