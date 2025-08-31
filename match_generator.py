import pandas as pd
import random

def play_next_fixture():
    fixtures_path = "data/fixtures.csv"
    matches_path = "data/liverpool_2023_24.csv"

    fixtures = pd.read_csv(fixtures_path)

    if fixtures.empty:
        print("Oynanacak maç kalmadı.")
        return

    next_match = fixtures.iloc[0]
    date = next_match["Date"]
    venue = next_match["Venue"]
    opponent = next_match["Opponent"]

    home_goals = random.randint(0, 4) 
    away_goals = random.randint(0, 4)

    if home_goals > away_goals:
        ftr = "H"
    elif home_goals < away_goals:
        ftr = "A"
    else:
        ftr = "D"

    match = {
        "Date": date,
        "Venue": venue,
        "Opponent": opponent,
        "HomeGoals": home_goals,
        "AwayGoals": away_goals,
        "FTR": ftr
    }


    df = pd.DataFrame([match])
    df.to_csv(matches_path, mode="a", header=False, index=False)
    print(" Maç oynandı ve eklendi:", match)

    fixtures = fixtures.drop(index=0)
    fixtures.to_csv(fixtures_path, index=False)

if __name__ == "__main__":
    play_next_fixture()