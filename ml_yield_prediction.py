import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

# ML touch - predict Corn yield from rainfall and fertilizer
# Run by Mallikarjunarao Nadikudi

df = pd.read_csv("data/crop_yield_data.csv")
corn = df[df["Crop"] == "Corn"]

X = corn[["Rainfall_mm", "Fertilizer_kg_per_ha"]]
y = corn["Yield_kg_per_ha"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Model accuracy (R2 score):", round(r2_score(y_test, pred), 2))

# Try a prediction: good rain year + standard fertilizer
sample = pd.DataFrame([[1000, 185]], columns=["Rainfall_mm", "Fertilizer_kg_per_ha"])
print("Predicted Corn yield for 1000mm rain, 185 kg/ha fertilizer:",
      round(model.predict(sample)[0]), "kg/ha")

# Try a dry year
sample2 = pd.DataFrame([[700, 185]], columns=["Rainfall_mm", "Fertilizer_kg_per_ha"])
print("Predicted Corn yield for 700mm rain, 185 kg/ha fertilizer:",
      round(model.predict(sample2)[0]), "kg/ha")
