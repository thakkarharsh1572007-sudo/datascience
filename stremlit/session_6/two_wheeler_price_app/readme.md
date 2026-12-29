# Used Two-Wheeler Price Estimator

A Streamlit web app powered by a scikit-learn `RandomForestRegressor` to estimate used two-wheeler resale prices in INR.

## Live App
https://twowheelerpriceapp-jhsqgbhm3gugpplqojispg.streamlit.app/

## Run Locally

```bash
python -m venv fresh_env
pip install -r requirements.txt
python train_model.py
streamlit run app.py