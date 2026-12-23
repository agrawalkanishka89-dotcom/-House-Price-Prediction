import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏡",
    layout="wide"
)

# Main title
st.title("🏡 California House Price Prediction")
st.write(
    "Predict the estimated median house value using Machine Learning."
)

st.divider()

# Sidebar
st.sidebar.title("About Project")

st.sidebar.write("""
This project uses a Random Forest Regressor
to predict median house values in California.

### Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest
- Streamlit
""")

# Input section
st.subheader("Enter House Details")

col1, col2 = st.columns(2)

# First column
with col1:

    medinc = st.number_input(
        "Median Income (in $10,000s)",
        min_value=0.0,
        value=5.0
    )

    houseage = st.number_input(
        "House Age (years)",
        min_value=0.0,
        value=20.0
    )

    averooms = st.number_input(
        "Average Rooms",
        min_value=0.0,
        value=5.0
    )

    avebedrms = st.number_input(
        "Average Bedrooms",
        min_value=0.0,
        value=2.0
    )


# Second column
with col2:

    population = st.number_input(
        "Population",
        min_value=0.0,
        value=1000.0
    )

    aveoccup = st.number_input(
        "Average Occupancy",
        min_value=0.0,
        value=3.0
    )

    latitude = st.number_input(
        "Latitude",
        value=34.0
    )

    longitude = st.number_input(
        "Longitude",
        value=-118.0
    )


st.divider()

# Prediction button
if st.button("🔍 Predict House Price", use_container_width=True):

    # Input validation

    if medinc <= 0:
        st.error("Median Income must be greater than 0.")

    elif houseage < 0 or houseage > 52:
        st.error("House Age must be between 0 and 52 years.")

    elif averooms <= 0:
        st.error("Average Rooms must be greater than 0.")

    elif avebedrms <= 0:
        st.error("Average Bedrooms must be greater than 0.")

    elif population <= 0:
        st.error("Population must be greater than 0.")

    elif aveoccup <= 0:
        st.error("Average Occupancy must be greater than 0.")

    elif latitude < 32 or latitude > 42:
        st.error("Enter a valid California latitude.")

    elif longitude < -125 or longitude > -114:
        st.error("Enter a valid California longitude.")

    else:

        # Create input DataFrame

        input_data = pd.DataFrame([{
            "MedInc": medinc,
            "HouseAge": houseage,
            "AveRooms": averooms,
            "AveBedrms": avebedrms,
            "Population": population,
            "AveOccup": aveoccup,
            "Latitude": latitude,
            "Longitude": longitude
        }])

        # Make prediction

        prediction = model.predict(input_data)[0]

        predicted_price = prediction * 100000

        # Display result

        st.success("Prediction Completed!")

        st.metric(
            label="Estimated Median House Value",
            value=f"${predicted_price:,.2f}"
        )


# Footer
st.divider()

st.caption(
    "Note: This is an educational ML project, "
    "not a professional property valuation."
)