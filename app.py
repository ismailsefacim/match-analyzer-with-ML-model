import streamlit as st
import pandas as pd
import pickle
from main import (
    load_liverpool_data,
    get_last_5_matches,
    analyze_over25,
    analyze_venue_distribution,
    analyze_results,
)
from ml_model import predict_match

language = st.selectbox("🌐 Dil Seç / Select Language", ["Türkçe", "English"])

texts = {
    "Türkçe": {
        "title": "🔴 Liverpool Analiz Paneli",
        "button": "🔍 Analiz Et",
        "last5": "📅 Son 5 Maç",
        "venue": "🏟️ Ev / Deplasman Dağılımı",
        "results": "✅ Maç Sonuçları",
        "prediction": "🧠 Tahmin"
    },
    "English": {
        "title": "🔴 Liverpool Analysis Panel",
        "button": "🔍 Start Analysis",
        "last5": "📅 Last 5 Matches",
        "venue": "🏟️ Home / Away Distribution",
        "results": "✅ Match Results",
        "prediction": "🧠 Prediction"
    }
}

fixtures_df = pd.read_csv("data/fixtures.csv")

st.subheader("📆 Yaklaşan Maçlar")
st.dataframe(fixtures_df)

st.set_page_config(page_title=texts[language]["title"], page_icon="⚽")
st.title(texts[language]["title"])

df = load_liverpool_data()

with open("model/logreg_model.pkl", "rb") as f:
    model = pickle.load(f)  

if st.button(texts[language]["button"]):
    df = load_liverpool_data()
    last5 = get_last_5_matches(df)

    st.subheader(texts[language]["last5"])
    st.dataframe(last5)

    st.subheader(texts[language]["venue"])
    venue_counts = analyze_venue_distribution(last5)
    st.write(venue_counts)
    
    st.subheader(texts[language]["results"])
    result_counts = analyze_results(last5)
    st.write(result_counts)

    st.subheader(texts[language]["prediction"])
    next_match = fixtures_df.iloc[0]
    venue = next_match["Venue"]
    opponent = next_match["Opponent"]

    avg_goal_diff = last5["HomeGoals"].mean() - last5["AwayGoals"].mean()
    avg_scored = last5["HomeGoals"].mean()
    avg_conceded = last5["AwayGoals"].mean()
    form = last5["FTR"].apply(lambda x: 3 if x == "H" else 1 if x == "D" else 0).mean()

    opponent_list = df["Opponent"].unique().tolist()
    opponent_code = opponent_list.index(opponent) if opponent in opponent_list else 0

    prediction = predict_match(
        model,
        venue,
        avg_goal_diff,
        avg_scored,
        avg_conceded,
        opponent_code,
        form
    )

    st.success(f"🧠 Tahmin: {prediction}")
    st.markdown(f"""
    **🆚 Rakip:** {opponent}  
    **📍 Yer:** {venue}  
    **⚽ Tahmini Sonuç:** `{prediction}`
    """)
 