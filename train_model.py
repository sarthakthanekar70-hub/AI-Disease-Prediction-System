import pandas as pd
import pickle
from sklearn.preprocessing import MultiLabelBinarizer, LabelEncoder
from sklearn.ensemble import RandomForestClassifier

# --------------------------
# Load Dataset
# --------------------------
df = pd.read_csv("dataset.csv")

# Disease column
target = "Disease"

# Symptom columns
symptom_cols = [col for col in df.columns if col.startswith("Symptom")]

# Convert symptoms into list
symptom_lists = (
    df[symptom_cols]
    .fillna("")
    .values
    .tolist()
)

symptom_lists = [
    [sym.strip() for sym in row if sym != ""]
    for row in symptom_lists
]

# --------------------------
# Feature Engineering
# --------------------------
mlb = MultiLabelBinarizer()
X = mlb.fit_transform(symptom_lists)

# Encode disease names
le = LabelEncoder()
y = le.fit_transform(df[target])

# --------------------------
# Train Model
# --------------------------
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X, y)

# --------------------------
# Save PKL Files
# --------------------------
with open("disease_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("symptom_encoder.pkl", "wb") as f:
    pickle.dump(mlb, f)

with open("disease_encoder.pkl", "wb") as f:
    pickle.dump(le, f)

print("PKL files generated successfully.")