```markdown
# 🏠 House Price Prediction App (DNN + FastAPI + Streamlit)

A **full-stack machine learning application** that predicts house prices in King County, USA using a **Deep Neural Network (DNN)**. The app includes:

- **Deep Learning Model**: Tuned DNN for regression.
- **Preprocessing Pipeline**: StandardScaler + OneHotEncoder for categorical features.
- **API Layer**: FastAPI for predictions.
- **Frontend**: Streamlit for interactive user input.
- **Deployment**: Docker + Docker Compose for easy setup.

---

## 📁 Project Structure
```

house-price-app/
│
├── model/
│ ├── house_price_dnn/ # Saved Keras model
│ └── preprocessor.pkl # Saved preprocessing pipeline
│
├── api/
│ └── main.py # FastAPI backend
│
├── app.py # Streamlit frontend
├── Dockerfile # Docker setup
├── docker-compose.yml # Multi-container orchestration
├── requirements.txt
└── README.md

````

---

## 🚀 Features

- Predict house prices based on features like bedrooms, bathrooms, sqft, zipcode, year sold, etc.
- Handles **unseen zipcodes** safely using `handle_unknown='ignore'`.
- Compare **Linear Regression**, **base DNN**, and **tuned DNN** models.
- Visualize **feature importance** using SHAP.
- Production-ready Dockerized setup with **FastAPI + Streamlit**.

---

## 🛠 Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/house-price-app.git
cd house-price-app
````

2. **Build Docker image**

```bash
docker build -t house-price-app .
```

3. **Run with Docker Compose**

```bash
docker-compose up
```

- FastAPI: [http://localhost:8000/docs](http://localhost:8000/docs)
- Streamlit: [http://localhost:8501](http://localhost:8501)

---

## 📊 ML Pipeline Overview

1. Load dataset: `house_data.csv`
2. Feature engineering: Extract year/month, drop ID
3. Preprocessing: StandardScaler + OneHotEncoder (`handle_unknown='ignore'`)
4. Split: Train/Test (80/20)
5. Models: Linear Regression, DNN, Tuned DNN with Keras Tuner
6. Evaluation: MSE & R² score
7. Feature Importance: SHAP for DNN

---

## ⚡ Tech Stack

- Python 3.11
- TensorFlow / Keras
- scikit-learn
- FastAPI
- Streamlit
- Docker + Docker Compose

---

## 🔧 Usage

1. Open Streamlit frontend:

```bash
streamlit run app.py
```

2. Enter house features (bedrooms, bathrooms, sqft, zipcode, etc.)
3. Click **Predict** → Estimated price displayed

OR call FastAPI endpoint:

```bash
curl -X POST "http://localhost:8000/predict" -H "Content-Type: application/json" -d '{
  "bedrooms": 3,
  "bathrooms": 2,
  "sqft_living": 1800,
  "zipcode": "98103"
}'
```

---

## 🔁 Model Updates

- Save updated model and preprocessor:

```python
best_model.save("model/house_price_dnn")
joblib.dump(preprocessor, "model/preprocessor.pkl")
```

- Update Docker image and redeploy.

---

## 📈 Results

| Model      | MSE     | R²   |
| ---------- | ------- | ---- |
| Linear Reg | 1.2e+10 | 0.72 |
| Base DNN   | 9.5e+09 | 0.78 |
| Tuned DNN  | 8.1e+09 | 0.82 |

---

## 🔗 References

- Dataset: [Kaggle - House Sales in King County](https://www.kaggle.com/datasets/harlfoxem/housesalesprediction)
- SHAP for feature importance
- FastAPI & Streamlit official docs

---

## 📜 License

MIT License
