# train.py
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import numpy as np
import os

# Charger les données
DATA_PATH = r"C:\Users\Lenovo\Documents\dashboard\energy_consumption_clean.csv"
df = pd.read_csv(DATA_PATH)

# Features utilisées (DOIVENT correspondre à la prédiction)
features = [
    'Temperature',
    'Humidity',
    'Occupancy',
    'SquareFootage',
    'HVACUsage_On',
    'LightingUsage_On'
]

target = 'EnergyConsumption'

df = df.dropna(subset=features + [target])

X = df[features]
y = df[target]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Modèles
lr = LinearRegression()
rf = RandomForestRegressor(
    n_estimators=150,
    random_state=42,
    n_jobs=-1
)

lr.fit(X_train, y_train)
rf.fit(X_train, y_train)

# Évaluationc:\Users\Lenovo\Documents\dashboard\codes\energy_consumption_clean.csv
def metrics(name, y_true, y_pred):
    print(f"\n{name}")
    print("R2  :", r2_score(y_true, y_pred))
    print("MAE :", mean_absolute_error(y_true, y_pred))
    print("RMSE:", np.sqrt(mean_squared_error(y_true, y_pred)))

metrics("Linear Regression", y_test, lr.predict(X_test))
metrics("Random Forest", y_test, rf.predict(X_test))

# Sauvegarde
os.makedirs("model", exist_ok=True)

joblib.dump(lr, "model/model_lr.pkl")
joblib.dump(rf, "model/model_rf.pkl")

print("\nModèles sauvegardés avec joblib dans /model")
