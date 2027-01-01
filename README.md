# BMW Price Prediction

An end-to-end Machine Learning application for predicting BMW vehicle prices using XGBoost, FastAPI, Streamlit, and Docker.

## Model Development & Training

The BMW price prediction model was developed using Python and Scikit-learn.

### Training Workflow

- Loaded and explored the BMW car dataset.
- Separated input features and target variable (`price_usd`).
- Split the dataset into training and testing sets.
- Handled missing values using SimpleImputer.
- Applied StandardScaler to numerical features.
- Applied OneHotEncoder to categorical features.
- Combined preprocessing and regression models using Scikit-learn Pipelines.
- Compared multiple regression algorithms using RandomizedSearchCV with 5-fold cross-validation.
- Selected the best-performing model based on cross-validation RMSE.

### Models Evaluated

- Linear Regression
- Ridge Regression
- Random Forest Regressor
- XGBoost Regressor
- Support Vector Regression (SVR)

### Model Evaluation
Models were evaluated using:
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

### Business Insights

- Helps estimate BMW car prices.
- Supports better pricing decisions.
- Helps dealerships make informed decisions.

## Tech Stack

- Python 3.11
- XGBoost & Scikit-learn
- FastAPI (Backend API)
- Streamlit (Frontend)
- Docker & Docker Compose

## Project Structure

```text
BMW_Price_Prediction/
├── api/
│   └── main.py
├── models/
│   └── BMW_model.joblib
├── streamlit_app/
│   └── app.py
├── Dockerfile.api
├── Dockerfile.streamlit
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Run with Docker

**1. Clone the repository**

```bash
git clone https://github.com/mawaisuaf1/-BMW-Price-Prediction-Deployment.git
cd -BMW-Price-Prediction-Deployment
```

**2. Build and start services**

```bash
docker compose up --build
```

## Application URLs

| Service | URL |
|---|---|
| Streamlit UI | http://localhost:8501 |
| FastAPI | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

## Model

- Algorithm: XGBoost Regressor
- Task: Regression
- Target: `price_usd`
- Model artifact: `models/BMW_model.joblib`

The application accepts vehicle specifications and returns the predicted price in USD.

## Author

**Muhammad Awais**

[GitHub Profile](https://github.com/mawaisuaf1)