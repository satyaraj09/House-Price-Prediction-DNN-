# 🏠 House Price Prediction App

**DNN · FastAPI · Streamlit · Docker**

A **full-stack machine learning application** that predicts house prices in **King County, USA**, using a **Deep Neural Network (DNN)** trained on the Kaggle House Sales dataset.

The project demonstrates an **end-to-end ML workflow**, from preprocessing and model training to API serving and frontend deployment.

---

## ✨ Key Features

- Deep Neural Network (Keras) for regression
- Robust preprocessing using:

  - `StandardScaler` for numerical features
  - `OneHotEncoder(handle_unknown="ignore")` for categorical features

- REST API built with **FastAPI**
- Interactive UI built with **Streamlit**
- Dockerized deployment using **Docker Compose**
- Safe handling of unseen categorical values (e.g., zipcodes)

---

## 📁 Project Structure

```
house-price-app/
│
├── model/
│   ├── house_price_dnn/      # Saved Keras model
│   └── preprocessor.pkl      # Fitted preprocessing pipeline
│
├── api/
│   └── main.py               # FastAPI backend
│
├── app.py                    # Streamlit frontend
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 🧠 Machine Learning Pipeline (Offline)

1. Load dataset: `house_data.csv`
2. Feature engineering:

   - Drop ID columns
   - Extract year/month from date

3. Preprocessing:

   - Numerical → `StandardScaler`
   - Categorical → `OneHotEncoder(handle_unknown="ignore")`

4. Train/Test split (80/20)
5. Models trained and evaluated:

   - Linear Regression (baseline)
   - Base DNN
   - Tuned DNN (Keras Tuner)

6. Evaluation metrics:

   - Mean Squared Error (MSE)
   - R² Score

7. Final tuned DNN exported for inference

> ⚠️ **Note:** Model comparison and SHAP analysis are performed during training, not inside the deployed app.

---

## 📊 Model Performance

| Model      | MSE     | R²   |
| ---------- | ------- | ---- |
| Linear Reg | 1.2e+10 | 0.72 |
| Base DNN   | 9.5e+09 | 0.78 |
| Tuned DNN  | 8.1e+09 | 0.82 |

---

## 🚀 Running the Application (Docker)

### 1️⃣ Build and start services

```bash
docker-compose up --build
```

### 2️⃣ Access the services

- **FastAPI (Swagger UI)**
  [http://localhost:8000/docs](http://localhost:8000/docs)

- **Streamlit Frontend**
  [http://localhost:8501](http://localhost:8501)

---

## 🔌 API Usage

### POST `/predict`

Example request:

```bash
curl -X POST "http://localhost:8000/predict" \
-H "Content-Type: application/json" \
-d '{
  "bedrooms": 3,
  "bathrooms": 2,
  "sqft_living": 1800,
  "sqft_lot": 4000,
  "floors": 1,
  "waterfront": 0,
  "view": 0,
  "condition": 3,
  "grade": 7,
  "zipcode": "98103",
  "yr_built": 1995
}'
```

Response:

```json
{
  "predicted_price": 542000.75
}
```

---

## 🖥 Streamlit Frontend

- Enter house features via form inputs
- Click **Predict**
- Model inference is handled by FastAPI
- Displays predicted house price instantly

---

## 🔄 Updating the Model

After retraining:

```python
best_model.save("model/house_price_dnn")
joblib.dump(preprocessor, "model/preprocessor.pkl")
```

Then rebuild and redeploy:

```bash
docker-compose up --build
```

---

## 🛠 Tech Stack

- Python 3.11
- TensorFlow / Keras
- scikit-learn
- FastAPI
- Streamlit
- Docker & Docker Compose

---

## 📚 References

- Kaggle Dataset: _House Sales in King County_
- SHAP for model interpretability
- FastAPI & Streamlit documentation

---

## 📜 License

MIT License
