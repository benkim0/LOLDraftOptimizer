import os 
import json 
import pandas as pd 
import sys
from pathlib import Path 

sys.path.append(str(Path(__file__).resolve().parent.parent))
from scripts.extract_draft import extract_draft

rows = []

for file in os.listdir("data/raw"):
    with open(f"data/raw/{file}") as f:
        match = json.load(f)

    rows.append(extract_draft(match))

df = pd.DataFrame(rows)

df.to_csv("data/drafts.csv", index=False)

print(len(df))