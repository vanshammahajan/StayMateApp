# 🏠 Roommate Recommendation System

A Flask-based web application that intelligently matches users with compatible roommates using Machine Learning.

---

## 🚀 Features

* User Registration & Login System
* Preference-based Profile Creation
* Machine Learning Clustering (KMeans)
* Smart Roommate Matching using Cosine Similarity
* City-based Filtering
* Room Listing & Search System

---

## 🧠 How It Works

1. Users register and log in
2. Fill out a detailed preference form (lifestyle, habits, etc.)
3. Preferences are stored in an SQLite database
4. A Machine Learning pipeline:

   * Encodes categorical data (OneHotEncoder)
   * Scales features (StandardScaler)
   * Groups users (KMeans clustering)
5. Each user is assigned a cluster
6. When searching for roommates:

   * Users from the same **city + cluster** are selected
   * **Cosine similarity** is used to calculate compatibility score
7. Results are shown as match percentages

---

## 🛠️ Tech Stack

* **Backend:** Flask (Python)
* **Database:** SQLite
* **Machine Learning:**

  * Scikit-learn (KMeans, OneHotEncoder, Pipeline)
* **Frontend:** HTML, CSS (Jinja Templates)

---

## 📁 Project Structure

```
.
├── app.py
├── train_cluster_model.py
├── roommate_pipeline.pkl
├── roomier.db
├── requirements.txt
├── templates/
│   ├── login.html
│   ├── registration.html
│   ├── preference.html
│   ├── home.html
│   ├── find.html
│   ├── result.html
│   ├── room.html
│   ├── roomregister.html
│   ├── roomfind.html
│   └── roomresults.html
```

---



## 🤖 Machine Learning Pipeline

* **Encoding:** OneHotEncoder (handles categorical data properly)
* **Scaling:** StandardScaler (improves clustering performance)
* **Clustering:** KMeans (groups similar users)
* **Similarity:** Cosine Similarity (better matching accuracy)

---

## ⚡ Performance Optimization

* Model is not retrained on every request
* Retraining is triggered periodically (e.g., after every 10 users)
* Pipeline is saved using `joblib` for reuse

---

## 📊 Matching Logic

* Users are filtered by:

  * Same **city**
  * Same **cluster**
* Compatibility is calculated using:

  * **Cosine Similarity**
* Output:

  * Match percentage (0–100%)

---

