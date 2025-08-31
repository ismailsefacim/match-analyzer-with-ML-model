# Match Analyzer with ML Model

Streamlit app that analyzes recent Liverpool matches and predicts the outcome (Win/Draw/Lose) using a Logistic Regression model trained on historical data.

## Features

- Streamlit UI (TR/EN ready)
- Last-5 matches summary and venue stats
- ML prediction via saved model (`model/logreg_model.pkl`)
- Simple fixtures simulator

## Project Structure

match-analyzer-with-ML-model/
├── app.py # Streamlit UI
├── main.py # Data loading & analysis helpers
├── ml_model.py # Feature engineering & LogisticRegression (train/save)
├── match_generator.py # Append next simulated match from fixtures.csv
├── data/
│ ├── liverpool_2023_24.csv
│ └── fixtures.csv
├── model/
│ └── logreg_model.pkl
├── requirements.txt
├── .gitignore
└── README.md

## Quick Start

```bash
python -m venv venv
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

Retrain the Model

Inside ml_model.py, call train_model() to regenerate model/logreg_model.pkl after updating data.

Notes
• If the model file is large, consider using Git LFS or exclude it and document how to retrain.
• Data format expects columns like: Date, Venue, Opponent, HomeGoals, AwayGoals, FTR.
