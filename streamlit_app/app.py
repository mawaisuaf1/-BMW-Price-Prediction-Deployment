
import streamlit as st
import pandas as pd
import requests

#API_URL = "http://127.0.0.1:8000/predict"
API_URL = "http://api:8000/predict"
# =====================================
# 1. Page Configuration
# =====================================

st.set_page_config(
    page_title="BMW Price Prediction",
    page_icon="🚗",
    layout="wide"
)


# =====================================
# 2. Application Header
# =====================================

st.title("🚗 BMW Price Prediction System")

st.write(
    "Enter BMW vehicle details to estimate "
    "its market price using Machine Learning."
)

st.divider()


# =====================================
# 3. Input Form
# =====================================

st.subheader("BMW Vehicle Information")

with st.form("bmw_prediction_form"):

    col1, col2 = st.columns(2)

    # -------- Column 1 --------

    with col1:

        model_name = st.selectbox(
            "BMW Model",
            [
                "1 Series", "3 Series", "5 Series",
                "7 Series", "X1", "X3", "X5",
                "X7", "Z4", "i3", "i4", "i7"
            ]
        )

        year = st.number_input(
            "Manufacturing Year",
            min_value=1980,
            max_value=2026,
            value=2020
        )

        engine_size = st.number_input(
            "Engine Size",
            min_value=0.0,
            value=2.0,
            step=0.1
        )

        horsepower = st.number_input(
            "Horsepower",
            min_value=0,
            value=150
        )

        fuel_type = st.selectbox(
            "Fuel Type",
            ["diesel", "electric", "hybrid", "petrol"]
        )

        transmission = st.selectbox(
            "Transmission",
            ["automatic", "manual"]
        )

        drivetrain = st.selectbox(
            "Drivetrain",
            ["FWD", "RWD", "AWD"]
        )

        mileage_km = st.number_input(
            "Mileage (KM)",
            min_value=0,
            value=50000
        )

        fuel_consumption = st.number_input(
            "Fuel Consumption (L/100km)",
            min_value=0.0,
            value=7.0,
            step=0.1
        )


    # -------- Column 2 --------

    with col2:

        co2_emissions = st.number_input(
            "CO2 Emissions (g/km)",
            min_value=0.0,
            value=150.0,
            step=1.0
        )

        doors = st.number_input(
            "Doors",
            min_value=2,
            max_value=5,
            value=4
        )

        seats = st.number_input(
            "Seats",
            min_value=2,
            max_value=8,
            value=5
        )

        body_type = st.selectbox(
            "Body Type",
            ["Sedan", "SUV", "Coupe", "Hatchback", "Convertible", "Wagon"]
        )

        color = st.selectbox(
            "Color",
            ["Black", "White", "Blue", "Red", "Silver", "Grey"]
        )

        owner_count = st.number_input(
            "Previous Owners",
            min_value=0,
            value=1
        )

        accident_history = st.selectbox(
            "Accident History",
            ["No", "Yes"]
        )

        service_history = st.selectbox(
            "Service History",
            ["Full", "Partial", "None"]
        )

        country_sold = st.selectbox(
            "Country Sold",
            ["USA", "Germany", "UK", "Canada", "Australia"]
        )


    # =====================================
    # 4. Prediction Button
    # =====================================

    submitted = st.form_submit_button(
        "Predict BMW Price",
        use_container_width=True
    )


    # =====================================
    # 5. Prepare Input Data
    # =====================================

    
if submitted:

    input_data = pd.DataFrame({
        "model": [model_name],
        "year": [year],
        "engine_size": [engine_size],
        "horsepower": [horsepower],
        "fuel_type": [fuel_type],
        "transmission": [transmission],
        "drivetrain": [drivetrain],
        "mileage_km": [mileage_km],
        "fuel_consumption_l_per_100km": [fuel_consumption],
        "co2_emissions_g_km": [co2_emissions],
        "doors": [doors],
        "seats": [seats],
        "body_type": [body_type],
        "color": [color],
        "owner_count": [owner_count],
        "accident_history": [accident_history],
        "service_history": [service_history],
        "country_sold": [country_sold]
    })

    input_json = input_data.to_dict(orient="records")[0]

    try:
        response = requests.post(
            API_URL,
            json=input_json,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()
        predicted_price = result["predicted_price_usd"]

        st.success("Prediction successful!")

        st.metric(
            "Estimated BMW Price",
            f"${predicted_price:,.2f}"
        )

        st.dataframe(input_data, use_container_width=True)

    except requests.exceptions.RequestException as error:
        st.error(f"API Error: {error}")

    except (KeyError, ValueError, TypeError):
        st.error("Invalid prediction response from API.")
