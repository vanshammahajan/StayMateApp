import sqlite3
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib

# Load data
conn = sqlite3.connect('roomier.db')
df = pd.read_sql("SELECT * FROM preference", conn)

# Keep user_id separately
user_ids = df['user_id']

# Drop non-feature columns
df_features = df.drop(columns=['user_id', 'city', 'cluster'])

# All columns are categorical
categorical_cols = df_features.columns.tolist()

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown='ignore'), categorical_cols)
    ]
)

# Full pipeline
pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("scaler", StandardScaler(with_mean=False)),  # important for sparse data
    ("kmeans", KMeans(n_clusters=5, random_state=42, n_init=10))
])

# Train model
clusters = pipeline.fit_predict(df_features)

# Save clusters
df['cluster'] = clusters

# Update DB
for user_id, cluster in zip(user_ids, clusters):
    conn.execute(
        "UPDATE preference SET cluster = ? WHERE user_id = ?",
        (int(cluster), int(user_id))
    )

conn.commit()
conn.close()

# Save full pipeline (IMPORTANT)
joblib.dump(pipeline, 'roommate_pipeline.pkl')

print("Model trained and saved successfully")