# app.py
from flask import Flask, request, jsonify
import pandas as pd
import os
import joblib
from dash import Dash, html, dcc
import dash_bootstrap_components as dbc

# Import des composants locaux
from layouts.layout import index_layout, temp_layout, renewable_layout, prediction_layout
from callbacks.callback import register_callbacks, register_page_routing
from style import COLORS

# --------------------------------------------------
# 1. Initialisation du Serveur Flask
# --------------------------------------------------
server = Flask(__name__)

# --------------------------------------------------
# 2. Chargement et préparation des données
# --------------------------------------------------
DATA_PATH = os.path.join("data", "energy_consumption_clean.csv")

try:
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
        df["Timestamp"] = pd.to_datetime(df["Timestamp"])

        # Création des colonnes nécessaires pour les graphiques et filtres
        df["Date"] = df["Timestamp"].dt.date
        df["Hour"] = df["Timestamp"].dt.hour
        df["Month"] = df["Timestamp"].dt.month
        df["type_jour"] = df["Timestamp"].apply(
            lambda x: "Weekend" if x.weekday() >= 5 else "Semaine"
        )

        # Harmonisation du statut HVAC
        if "HVACUsage_On" in df.columns:
            df["HVAC_Status"] = df["HVACUsage_On"].map({1: "ON", 0: "OFF"})
        else:
            df["HVAC_Status"] = "Inconnu"

        print("✅ Données chargées avec succès.")
    else:
        print(f"⚠️ Attention : Fichier de données introuvable à {DATA_PATH}")
        df = pd.DataFrame()

except Exception as e:
    print(f"❌ Erreur lors du chargement des données : {e}")
    df = pd.DataFrame()


# --------------------------------------------------
# 3. Chargement des modèles ML
# --------------------------------------------------
MODEL_DIR = "model"
lr_path = os.path.join(MODEL_DIR, "model_lr.pkl")
rf_path = os.path.join(MODEL_DIR, "model_rf.pkl")

try:
    if os.path.exists(lr_path) and os.path.exists(rf_path):
        lr_model = joblib.load(lr_path)
        rf_model = joblib.load(rf_path)
        models_loaded = True
        print("✅ Modèles ML chargés avec succès.")
    else:
        print("⚠️ Attention : Un ou plusieurs fichiers modèles (.pkl) sont manquants.")
        models_loaded = False
except Exception as e:
    print(f"❌ Erreur lors du chargement des modèles : {e}")
    models_loaded = False


# --------------------------------------------------
# 4. Configuration Dash
# --------------------------------------------------
app = Dash(
    __name__,
    server=server, # Dash s'appuie sur le serveur Flask défini plus haut
    external_stylesheets=[dbc.themes.DARKLY],
    suppress_callback_exceptions=True,
    title="Smart Energy | Premium Dashboard"
)

# Structure principale de l'application
app.layout = html.Div(
    [
        dcc.Location(id="url", refresh=False),
        html.Div(id="page-content") # Ce conteneur sera rempli dynamiquement par le routage
    ],
    style={
        "backgroundColor": COLORS["background"],
        "minHeight": "100vh"
    }
)

# Enregistrement des callbacks (Logique métier et Navigation)
register_callbacks(app, df)
register_page_routing(app)


# --------------------------------------------------
# 5. Route API – Prédiction énergétique (Point d'accès Flask)
# --------------------------------------------------
@server.route("/predict_energy", methods=["POST"])
def predict_energy():
    """
    Endpoint API pour recevoir les paramètres de simulation
    et renvoyer les prédictions des modèles LR et RF.
    """
    if not models_loaded:
        return jsonify({
            "success": False,
            "error": "Les modèles ML ne sont pas disponibles sur le serveur."
        }), 500

    data = request.json

    try:
        # Création d'un DataFrame avec une seule ligne pour la prédiction
        # Les noms des colonnes doivent correspondre exactement à l'entraînement
        sample = pd.DataFrame([{
            "Temperature": float(data.get("Temperature", 20)),
            "Humidity": float(data.get("Humidity", 50)),
            "Occupancy": int(data.get("Occupancy", 1)),
            "SquareFootage": float(data.get("SquareFootage", 100)),
            "HVACUsage_On": int(data.get("HVACUsage_On", 0)),
            "LightingUsage_On": int(data.get("LightingUsage_On", 0)),
        }])

        # Exécution des prédictions
        pred_lr = lr_model.predict(sample)[0]
        pred_rf = rf_model.predict(sample)[0]

        return jsonify({
            "prediction_lr": round(float(pred_lr), 2),
            "prediction_rf": round(float(pred_rf), 2),
            "success": True
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"Erreur de prédiction : {str(e)}"
        }), 500


# --------------------------------------------------
# 6. Lancement de l'application
# --------------------------------------------------
if __name__ == "__main__":
    # Flask + Dash partagent le même processus sur le port 5000
    app.run(debug=True, port=5000)