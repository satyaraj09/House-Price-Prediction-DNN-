import streamlit as st
import requests

st.set_page_config(page_title="House Price Prediction", layout="wide")
st.title("🏠 House Price Prediction App")

# FORM
with st.form("prediction_form"):

    # SIZE & STRUCTURE
    with st.expander("📐 Size & Structure", expanded=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            bedrooms = st.number_input("Bedrooms", 0, 10, 3)
            sqft_living = st.number_input("Living Area (sqft)", 0, 10000, 1800)
            floors = st.number_input("Floors", 0.0, 5.0, 1.0)
        with col2:
            bathrooms = st.number_input("Bathrooms", 0.0, 10.0, 2.0)
            sqft_above = st.number_input("Sqft Above Ground", 0, 10000, 1500)
            sqft_basement = st.number_input("Basement Sqft", 0, 5000, 300)
        with col3:
            sqft_lot = st.number_input("Lot Size (sqft)", 0, 100000, 5000)
            sqft_living15 = st.number_input("Living 15 Area", 0, 10000, 1800)
            sqft_lot15 = st.number_input("Lot 15 Area", 0, 100000, 5000)

    # QUALITY & CONDITION
    with st.expander("⭐ Quality & Condition"):
        col1, col2, col3 = st.columns(3)
        with col1:
            condition = st.selectbox("Condition", [1, 2, 3, 4, 5])
            grade = st.selectbox("Grade", list(range(1, 14)))
        with col2:
            waterfront = st.selectbox("Waterfront", [0, 1])
            view = st.selectbox("View", [0, 1, 2, 3, 4])
        with col3:
            yr_built = st.number_input("Year Built", 1800, 2025, 1990)
            yr_renovated = st.number_input("Year Renovated", 0, 2025, 0)

    # LOCATION & SALE INFO
    with st.expander("📍 Location & Sale Info"):
        col1, col2, col3 = st.columns(3)
        with col1:
            lat = st.number_input("Latitude", 47.0, 48.0, 47.5)
            zipcode = st.text_input("Zipcode", "98103")
        with col2:
            long = st.number_input("Longitude", -123.0, -121.0, -122.0)
            year_sold = st.number_input("Year Sold", 2000, 2025, 2014)
        with col3:
            month_sold = st.number_input("Month Sold", 1, 12, 6)

    # SUBMIT
    submitted = st.form_submit_button("🔮 Predict Price")

# FASTAPI REQUEST
if submitted:
    payload = {
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "sqft_living": sqft_living,
        "sqft_lot": sqft_lot,
        "floors": floors,
        "waterfront": waterfront,
        "view": view,
        "condition": condition,
        "grade": grade,
        "sqft_above": sqft_above,
        "sqft_basement": sqft_basement,
        "yr_built": yr_built,
        "yr_renovated": yr_renovated,
        "lat": lat,
        "long": long,
        "sqft_living15": sqft_living15,
        "sqft_lot15": sqft_lot15,
        "year_sold": year_sold,
        "month_sold": month_sold,
        "zipcode": zipcode
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload,
            timeout=5
        )

        if response.status_code == 200:
            price = response.json()["predicted_price"]
            st.success(f"💰 Estimated Price: ${price:,.0f}")
        else:
            st.error(f"Prediction failed: {response.text}")

    except requests.exceptions.RequestException as e:
        st.error(f"API connection error: {e}")
