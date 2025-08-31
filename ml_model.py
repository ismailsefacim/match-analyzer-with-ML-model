import pandas as pd
import pickle
from datetime import datetime
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

def add_features_to_dataset(df):
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").reset_index(drop=True)

    form_list = []
    scored_avg_list = []
    conceded_avg_list = []
    days_since_last_list = []

    for i in range(len(df)):
        current_row = df.loc[i]
        current_date = current_row["Date"]
        previous_matches = df.iloc[:i]
 
        if len(previous_matches) >= 3:
            last3 = previous_matches.tail(3)

            form = sum(
                (last3["FTR"] == "H") & (last3["Venue"] == "Home") 
                (last3["FTR"] == "A") & (last3["Venue"] == "Away")
            )
            form_list.append(form)

            scored_avg = last3["HomeGoals"].mean()
            conceded_avg = last3["AwayGoals"].mean()
            scored_avg_list.append(scored_avg)
            conceded_avg_list.append(conceded_avg)
        else:
            form_list.append(0)
            scored_avg_list.append(0)
            conceded_avg_list.append(0)

        if i > 0:
            last_date = df.loc[i - 1, "Date"]
            delta_days = (current_date - last_date).days
            days_since_last_list.append(delta_days)
        else:
            days_since_last_list.append(0)

    df["Form"] = form_list
    df["Avg_Scored_Last3"] = scored_avg_list
    df["Avg_Conceded_Last3"] = conceded_avg_list
    df["Days_Since_Last"] = days_since_last_list
    
    return df

def prepare_dataset(csv_path="data/liverpool_2023_24.csv"):
    df = pd.read_csv(csv_path)
    df = add_features_to_dataset(df)
    
    def map_result(row):
        if row["FTR"] == "H":
            return "Win"
        elif row["FTR"] == "D":
            return "Draw"
        else:
            return "Lose"
    
    df["Label"] = df.apply(map_result, axis=1)
    
    df["Venue_Code"] = df["Venue"].apply(lambda x: 1 if x == "Home" else 0)

    df["Goal_Diff"] = df["HomeGoals"] - df["AwayGoals"]
    
    features = df[["Venue_Code", "Goal_Diff", "Form", "Avg_Scored_Last3", "Avg_Conceded_Last3", "Days_Since_Last"]]
    labels = df["Label"]
    
    return features, labels
  
def train_model():
    X, y = prepare_dataset()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    model = LogisticRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print("Test Sonuçları:")
    print(classification_report(y_test, y_pred))
    
    with open("model/logreg_model.pkl", "wb") as f:
        pickle.dump(model, f)

    return model
  
def predict_match(model, venue, goal_diff, avg_scored, avg_conceded, opponent_code, form):
    
    venue_code = 1 if venue == "Home" else 0

    form_code = 2 if form == "Win" else 1 if form == "Draw" else 0

    input_data = [[
        venue_code,
        goal_diff,
        avg_scored,
        avg_conceded,
        opponent_code,
        form_code
    ]]

    prediction = model.predict(input_data)[0]
    return prediction    

if __name__ == "__main__":
    train_model()  

