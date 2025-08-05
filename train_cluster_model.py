import sqlite3
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.cluster import KMeans
import joblib


conn = sqlite3.connect('roomier.db')
df = pd.read_sql("SELECT * FROM preference", conn)


user_ids = df['user_id']


df_features = df.drop(columns=['user_id', 'city', 'cluster'])


le = LabelEncoder()
for col in df_features.columns:
    df_features[col] = le.fit_transform(df_features[col])


kmeans = KMeans(n_clusters=5, random_state=42)
clusters = kmeans.fit_predict(df_features)


df['cluster'] = clusters

for user_id, cluster in zip(user_ids, clusters):
    conn.execute("UPDATE preference SET cluster = ? WHERE user_id = ?", (int(cluster), int(user_id)))

conn.commit()
conn.close()


joblib.dump(kmeans, 'kmeans_model.pkl')
joblib.dump(le, 'label_encoder.pkl')
