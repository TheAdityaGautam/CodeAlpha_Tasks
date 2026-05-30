import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score

df = pd.read_csv("dataset/german.csv", sep=";")
df = df.dropna()
X = df.drop("Creditability", axis=1)
y = df["Creditability"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    random_state=42
)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]
print("\n==============================")
print(" CREDIT SCORING MODEL RESULTS")
print("==============================\n")
print("Classification Report:")
print(classification_report(y_test, y_pred))
print("\nROC-AUC Score:")
print(round(roc_auc_score(y_test, y_prob), 4))
importances = pd.Series(model.feature_importances_, index=X.columns)
importances = importances.sort_values(ascending=False)
print("\nTop 5 Financial Features Influencing Credit:")
print(importances.head(5))