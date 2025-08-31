import pandas as pd

def load_liverpool_data(path="data/liverpool_2023_24.csv"):
    df = pd.read_csv(path, parse_dates=["Date"])
    df["TotalGoals"] = df["HomeGoals"] + df["AwayGoals"]
    return df

def get_last_5_matches(df):
    return df.sort_values(by="Date", ascending=False).head(5)

def analyze_over25(df_last5):
    over_count = (df_last5["TotalGoals"] > 2.5).sum()
    return over_count, 5 - over_count

def analyze_venue_distribution(df_last5):
    return df_last5["Venue"].value_counts().to_dict()

def analyze_results(df_last5):
    def result(row):
        if row["FTR"] == "H" and row["Venue"] == "Home":
            return "Win"
        elif row["FTR"] == "A" and row["Venue"] == "Away":
            return "Win"
        elif row["FTR"] == "D":
            return "Draw"
        else:
            return "Lose"

    df_last5["Result"] = df_last5.apply(result, axis=1)
    return df_last5["Result"].value_counts().to_dict()

