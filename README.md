# BMW Price Prediction

An end-to-end Machine Learning application for predicting BMW vehicle prices using XGBoost, FastAPI, Streamlit, and Docker.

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