from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pandas as pd
import joblib
from keras.models import load_model

app = FastAPI(title="House Price Prediction API")


# Load model & preprocessor ONCE at startup
try:
    model = load_model('model/house_price_dnn.keras')
    preprocessor = joblib.load('model/preprocessor.pkl')
except Exception as e:
    print(f"Error loading model or preprocessor: {e}")
    raise e


# Define Input Schema
class HouseInput(BaseModel):
    bedrooms: int = Field(..., ge=0, le=10)
    bathrooms: float = Field(..., ge=0.0, le=10.0)
    sqft_living: int = Field(..., ge=0)
    sqft_lot: int = Field(..., ge=0)
    floors: float = Field(..., ge=0.0, le=5.0)
    waterfront: int = Field(..., ge=0, le=1)
    view: int = Field(..., ge=0, le=4)
    condition: int = Field(..., ge=1, le=5)
    grade: int = Field(..., ge=1, le=13)
    sqft_above: int = Field(..., ge=0)
    sqft_basement: int = Field(..., ge=0)
    yr_built: int = Field(..., ge=1800)
    yr_renovated: int = Field(..., ge=0)
    lat: float = Field(..., ge=47.0, le=48.0)
    long: float = Field(..., ge=-123.0, le=-121.0)
    sqft_living15: int = Field(..., ge=0)
    sqft_lot15: int = Field(..., ge=0)
    year_sold: int = Field(..., ge=2000, le=2025)
    month_sold: int = Field(..., ge=1, le=12)
    zipcode: str


@app.post('/predict')
def predict(data: HouseInput):
    try:
        df = pd.DataFrame([data.model_dump()])

        X = preprocessor.transform(df)
        price = model.predict(X)[0][0]

        return {"predicted_price": float(price)}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
