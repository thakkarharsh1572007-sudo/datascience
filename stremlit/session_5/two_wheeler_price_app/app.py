import joblib
import streamlit as st
import pandas as pd

# task 3

# st.title("Used Two-Wheeler Price Estimator")


# @st.cache_resource
# def load_model():
#     return joblib.load("two_wheeler_model.pkl")


# model = load_model()

# with st.form("price_form"):
#     age_years = st.number_input(
#         "Age (years)", min_value=1, max_value=12, value=3, step=1
#     )
#     km_driven = st.number_input(
#         "Kilometres Driven", min_value=0, max_value=90000, value=15000, step=500
#     )
#     engine_cc = st.selectbox("Engine Capacity (cc)", [100, 110, 125, 150, 200, 350], index=3)
#     owners = st.radio("Previous Owners", [1, 2, 3], horizontal=True)
#     submitted = st.form_submit_button("Estimate price")

#  task 4


# st.title("Used Two-Wheeler Price Estimator")


# @st.cache_resource
# def load_model():
#     return joblib.load("two_wheeler_model.pkl")


# def format_inr(amount: int) -> str:
#     sign = "-" if amount < 0 else ""
#     s = str(abs(int(amount)))
#     if len(s) <= 3:
#         return f"{sign}{s}"
#     last_three = s[-3:]
#     rest = s[:-3]
#     groups = []
#     while len(rest) > 2:
#         groups.append(rest[-2:])
#         rest = rest[:-2]
#     if rest:
#         groups.append(rest)
#     return f"{sign}{','.join(reversed(groups))},{last_three}"


# model = load_model()

# with st.form("price_form"):
#     age_years = st.number_input(
#         "Age (years)", min_value=1, max_value=12, value=3, step=1
#     )
#     km_driven = st.number_input(
#         "Kilometres Driven", min_value=0, max_value=90000, value=15000, step=500
#     )
#     engine_cc = st.selectbox("Engine Capacity (cc)", [100, 110, 125, 150, 200, 350], index=3)
#     owners = st.radio("Previous Owners", [1, 2, 3], horizontal=True)
#     submitted = st.form_submit_button("Estimate price")

# if submitted:
#     input_df = pd.DataFrame([{
#         "age_years": age_years,
#         "km_driven": km_driven,
#         "engine_cc": engine_cc,
#         "owners": owners,
#     }])
#     raw_prediction = float(model.predict(input_df)[0])
#     rounded_price = int(round(raw_prediction, -2))
#     st.success(f"Estimated price: Rs {format_inr(rounded_price)}")


# task 1

st.title("Used Two-Wheeler Price Estimator")


@st.cache_resource
def load_model():
    return joblib.load("two_wheeler_model.pkl")


def format_inr(amount: int) -> str:
    sign = "-" if amount < 0 else ""
    s = str(abs(int(amount)))
    if len(s) <= 3:
        return f"{sign}{s}"
    last_three = s[-3:]
    rest = s[:-3]
    groups = []
    while len(rest) > 2:
        groups.append(rest[-2:])
        rest = rest[:-2]
    if rest:
        groups.append(rest)
    return f"{sign}{','.join(reversed(groups))},{last_three}"


try:
    model = load_model()
except FileNotFoundError:
    st.error(
        "Model file 'two_wheeler_model.pkl' not found. Run `python train_model.py` first."
    )
    st.stop()

with st.form("price_form"):
    age_years = st.number_input(
        "Age (years)", min_value=1, max_value=12, value=3, step=1
    )
    km_driven = st.number_input(
        "Kilometres Driven", min_value=0, max_value=90000, value=15000, step=500
    )
    engine_cc = st.selectbox("Engine Capacity (cc)", [100, 110, 125, 150, 200, 350], index=3)
    owners = st.radio("Previous Owners", [1, 2, 3], horizontal=True)
    submitted = st.form_submit_button("Estimate price")

if submitted:
    if age_years > 5 and km_driven < 5000:
        st.error(
            "Invalid input: a two-wheeler older than 5 years with fewer than 5,000 km driven is blocked from estimation."
        )
    else:
        input_df = pd.DataFrame([{
            "age_years": age_years,
            "km_driven": km_driven,
            "engine_cc": engine_cc,
            "owners": owners,
        }])
        raw_prediction = float(model.predict(input_df)[0])
        rounded_price = int(round(raw_prediction, -2))
        st.success(f"Estimated price: Rs {format_inr(rounded_price)}")