def extract_draft(match_data):
    draft = {}

    for p in match_data["info"]["participants"]:
        team = "blue" if p["teamId"] == 100 else "red"

        role = {
            "TOP": "top",
            "JUNGLE": "jungle",
            "MIDDLE": "middle",
            "BOTTOM": "bottom",
            "UTILITY": "support"
        }.get(p["teamPosition"])

        draft[f"{team}_{role}"] = p["championName"]

    draft["winner"] = (
        "blue" if match_data["info"]["participants"][0]["win"]
        else "red"
    )

    draft["patch"] = match_data["info"]["gameVersion"]

    return draft