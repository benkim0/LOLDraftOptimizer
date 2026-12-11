import os 
import json
import requests 
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("RIOT_API_KEY")

headers = {
    "X-Riot-Token": api_key
}

url = (
    "https://na1.api.riotgames.com/"
    "lol/league/v4/challengerleagues/by-queue/"
    "RANKED_SOLO_5x5"
)

response = requests.get(url, headers=headers)

response.raise_for_status()

data = response.json()

puuids = [
    player["puuid"]
    for player in data["entries"]
]

os.makedirs("data/players", exist_ok=True)

with open("data/players/challenger_players.json", "w") as f:
    json.dump(puuids, f, indent=2)

print(f"Saved {len(puuids)} puuids")