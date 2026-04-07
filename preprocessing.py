import pandas as pd

    # Charger le dataset
df = pd.read_csv(r"C:\Users\Lenovo\Documents\dashboard\energy_consumption.csv")

    # Conversion timestamp
df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
df=df.dropna(subset=['Timestamp'])

    # Extraction temporelle
df['Hour'] = df['Timestamp'].dt.hour
df['Day'] = df['Timestamp'].dt.day
df['Month'] = df['Timestamp'].dt.month

    # Colonnes catégorielles
categorical_features = ['HVACUsage', 'LightingUsage', 'DayOfWeek', 'Holiday']

    # Sécurité : ne garder que celles qui existent vraiment
categorical_features = [c for c in categorical_features if c in df.columns]

    # Forcer en string (élimine bool + object sale)
for col in categorical_features:
        df[col] = df[col].astype(str)

    # One-hot encoding → 0 / 1
df = pd.get_dummies(df, columns=categorical_features)

    # Conversion finale des bool résiduels (paranoïa saine)
bool_cols = df.select_dtypes(include='bool').columns
df[bool_cols] = df[bool_cols].astype(int)
print(df.dtypes)
print(df.head())

print("NaN :", df.isnull().sum().sum())

df.to_csv(r"C:\Users\Lenovo\Documents\dashboard\energy_consumption_clean.csv")
 