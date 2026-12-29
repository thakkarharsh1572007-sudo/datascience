# Gym Member Churn Predictor

A Streamlit and scikit-learn `LogisticRegression` app that predicts gym member churn risk and visualizes membership trends with Plotly.

## Live App
https://gymchurnapp-6vv2c9cp5m5jyicjry4aqg.streamlit.app/

## Run Locally

```bash
python -m venv fresh_env
pip install -r requirements.txt
python train_gym_model.py
python run_tests.py
streamlit run app.py