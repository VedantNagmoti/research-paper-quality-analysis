import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("journal_ranking_data.csv")

features = [
    "SJR-index","CiteScore","H-index",
    "Total Docs.","Total Cites 3y","Cites/Doc. 2y"
]

df = df.dropna(subset=features + ["Best Subject Area"])

X = df[features]
y = df["Best Subject Area"]

le = LabelEncoder()
y_encoded = le.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

def predict_journal_area(metrics):
    pred = model.predict([metrics])[0]
    return le.inverse_transform([pred])[0]
