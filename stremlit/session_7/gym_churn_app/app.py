from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import streamlit as st
# task 1
# BASE_DIR = Path(__file__).parent

# st.title("Gym Member Churn Predictor")


# @st.cache_resource
# def load_model():
#     return joblib.load(BASE_DIR / "gym_churn_model.joblib")


# model = load_model()

# with st.sidebar:
#     st.header("Member Profile")
#     age = st.number_input("Age", min_value=18, max_value=60, value=30, step=1)
#     visits_per_week = st.slider("Visits per Week", min_value=0, max_value=7, value=3)
#     months_active = st.slider("Months Active", min_value=1, max_value=36, value=6)
#     monthly_fee_inr = st.selectbox("Monthly Fee (INR)", [800, 1200, 1800], index=1)

# input_df = pd.DataFrame([{
#     "age": age,
#     "visits_per_week": visits_per_week,
#     "months_active": months_active,
#     "monthly_fee_inr": monthly_fee_inr,
# }])

# churn_prob = float(model.predict_proba(input_df)[0][1])
# churn_pct = churn_prob * 100

# st.metric("Predicted Churn Risk", f"{churn_pct:.1f}%")

# if churn_pct < 30:
#     st.success("Low churn risk — this member is likely to stay active.")
# else:
#     st.error("Elevated churn risk — consider a retention check-in or coaching offer.")

#  task 3


st.set_page_config(page_title="Gym Member Churn Predictor", layout="wide")

BASE_DIR = Path(__file__).parent


@st.cache_resource
def load_model():
    return joblib.load(BASE_DIR / "gym_churn_model.joblib")


@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv(BASE_DIR / "gym_members.csv")


model = load_model()
df = load_data()

st.title("Gym Member Churn Predictor")

with st.sidebar:
    st.header("Member Profile")
    age = st.number_input("Age", min_value=18, max_value=60, value=30, step=1)
    visits_per_week = st.slider("Visits per Week", min_value=0, max_value=7, value=3)
    months_active = st.slider("Months Active", min_value=1, max_value=36, value=6)
    monthly_fee_inr = st.selectbox("Monthly Fee (INR)", [800, 1200, 1800], index=1)

tab_check, tab_overview = st.tabs(["Check a member", "Gym overview"])

with tab_check:
    st.subheader("Individual Churn Risk Assessment")
    input_df = pd.DataFrame([{
        "age": age,
        "visits_per_week": visits_per_week,
        "months_active": months_active,
        "monthly_fee_inr": monthly_fee_inr,
    }])

    churn_prob = float(model.predict_proba(input_df)[0][1])
    churn_pct = churn_prob * 100

    st.metric("Predicted Churn Risk", f"{churn_pct:.1f}%")

    if churn_pct < 30:
        st.success("Low churn risk — this member is likely to stay active.")
    else:
        st.error("Elevated churn risk — consider a retention check-in or coaching offer.")

with tab_overview:
    st.subheader("Membership & Churn Overview")
    col1, col2 = st.columns(2)

    with col1:
        fee_churn = df.groupby("monthly_fee_inr", as_index=False)["churned"].mean()
        fee_churn["churn_rate_pct"] = fee_churn["churned"] * 100
        fee_churn["monthly_fee_label"] = fee_churn["monthly_fee_inr"].astype(str)

        fig_bar = px.bar(
            fee_churn,
            x="monthly_fee_label",
            y="churn_rate_pct",
            title="Churn Rate by Monthly Fee (INR)",
            labels={
                "monthly_fee_label": "Monthly Fee (INR)",
                "churn_rate_pct": "Churn Rate (%)",
            },
            category_orders={"monthly_fee_label": ["800", "1200", "1800"]},
        )
        st.plotly_chart(fig_bar)

    with col2:
        plot_df = df.copy()
        plot_df["churn_status"] = plot_df["churned"].map({0: "Retained", 1: "Churned"})

        fig_hist = px.histogram(
            plot_df,
            x="visits_per_week",
            color="churn_status",
            barmode="group",
            title="Weekly Visits Distribution by Churn Status",
            labels={
                "visits_per_week": "Visits per Week",
                "churn_status": "Status",
            },
        )
        fig_hist.update_layout(yaxis_title="Number of Members")
        st.plotly_chart(fig_hist)