# 🏡 California House Price Prediction

## Project Overview
This project predicts median house values in California using Machine Learning.

A Random Forest Regressor is trained on the California Housing Dataset to estimate house values based on different features such as median income, house age, average rooms, population, and geographical location.

## Features
- Predicts estimated median house values.
- Uses eight input features.
- Interactive web application built with Streamlit.
- Input validation for user-entered values.
- Displays predictions in USD.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Regressor
- Streamlit
- Joblib

## Machine Learning Model
**Algorithm:** Random Forest Regressor

**Model Evaluation:**
- R² Score: 0.8046
- MAE: 0.3277

## Input Features
1. Median Income
2. House Age
3. Average Rooms
4. Average Bedrooms
5. Population
6. Average Occupancy
7. Latitude
8. Longitude

## Project Structure

```text
House_Price_Prediction/
│
├── app.py
├── house_price_model.pkl
├── requirements.txt
└── README.md
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install required libraries

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python -m streamlit run app.py
```

## Dataset
California Housing Dataset from Scikit-learn.

## Disclaimer
This project is developed for educational and learning purposes. Predictions are estimates of median house values, not professional property valuations.
