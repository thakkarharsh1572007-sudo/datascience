import pandas as pd
import streamlit as st
import plotly.express as px

#  task 4

# st.title("Shantiniketan Residency — Electricity Dashboard")


# @st.cache_data
# def load_data() -> pd.DataFrame:
#     return pd.read_csv("society_power.csv", parse_dates=["month"])


# df = load_data()

# st.subheader("Monthly Units Consumed by Block")
# pivot_df = df.pivot(index="month", columns="block", values="units_kwh")
# st.line_chart(pivot_df)

# task 4

# st.title("Shantiniketan Residency — Electricity Dashboard")


# @st.cache_data
# def load_data() -> pd.DataFrame:
#     return pd.read_csv("society_power.csv", parse_dates=["month"])


# df = load_data()

# st.subheader("Monthly Units Consumed by Block")
# pivot_df = df.pivot(index="month", columns="block", values="units_kwh")
# st.line_chart(pivot_df)

# st.subheader("Total Units per Block (24 Months)")
# block_totals = df.groupby("block")["units_kwh"].sum()
# st.bar_chart(block_totals)

# st.subheader("Society-Wide Monthly Consumption")
# monthly_totals = df.groupby("month")["units_kwh"].sum()
# st.area_chart(monthly_totals)

# task 1


# st.title("Shantiniketan Residency — Electricity Dashboard")


# @st.cache_data
# def load_data() -> pd.DataFrame:
#     return pd.read_csv("society_power.csv", parse_dates=["month"])


# df = load_data()

# st.subheader("Monthly Consumption Trend")
# selected_col = st.selectbox("Select metric", ["units_kwh", "bill_inr"])
# selected_block = st.radio(
#     "Select block",
#     ["All", "A", "B", "C", "D"],
#     horizontal=True,
# )

# plot_df = df if selected_block == "All" else df[df["block"] == selected_block]

# fig_line = px.line(
#     plot_df,
#     x="month",
#     y=selected_col,
#     color="block",
#     markers=True,
#     hover_data={
#         "month": "|%b %Y",
#         "block": True,
#         selected_col: ":,.2f",
#     },
# )
# st.plotly_chart(fig_line)

# st.subheader("Total Units per Block (24 Months)")
# block_totals = df.groupby("block")["units_kwh"].sum()
# st.bar_chart(block_totals)

# st.subheader("Society-Wide Monthly Consumption")
# monthly_totals = df.groupby("month")["units_kwh"].sum()
# st.area_chart(monthly_totals)

#  task 2

st.title("Shantiniketan Residency — Electricity Dashboard")

BLOCK_COLORS = {
    "A": "#1f77b4",
    "B": "#ff7f0e",
    "C": "#2ca02c",
    "D": "#d62728",
}

LABELS = {
    "month": "Month",
    "block": "Block",
    "units_kwh": "Electricity Consumed (kWh)",
    "bill_inr": "Electricity Bill (INR)",
}


@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv("society_power.csv", parse_dates=["month"])


df = load_data()

st.subheader("Monthly Consumption Trend")
selected_col = st.selectbox("Select metric", ["units_kwh", "bill_inr"])
selected_block = st.radio(
    "Select block",
    ["All", "A", "B", "C", "D"],
    horizontal=True,
)

plot_df = df if selected_block == "All" else df[df["block"] == selected_block]
scope_label = "All Blocks" if selected_block == "All" else f"Block {selected_block}"

fig_line = px.line(
    plot_df,
    x="month",
    y=selected_col,
    color="block",
    markers=True,
    title=f"Monthly {LABELS[selected_col]} ({scope_label})",
    labels=LABELS,
    color_discrete_map=BLOCK_COLORS,
    hover_data={
        "month": "|%b %Y",
        "block": True,
        selected_col: ":,.2f",
    },
)
st.plotly_chart(fig_line)

st.subheader("Total Units per Block (24 Months)")
block_totals = (
    df.groupby("block", as_index=False)["units_kwh"]
    .sum()
    .sort_values("units_kwh", ascending=False)
)

fig_bar = px.bar(
    block_totals,
    x="block",
    y="units_kwh",
    color="block",
    title="Total 24-Month Electricity Consumption by Block (Highest to Lowest)",
    labels=LABELS,
    color_discrete_map=BLOCK_COLORS,
    category_orders={"block": block_totals["block"].tolist()},
    hover_data={"units_kwh": ":,.2f"},
)
st.plotly_chart(fig_bar)

st.subheader("Society-Wide Monthly Consumption")
monthly_totals = df.groupby("month")["units_kwh"].sum()
st.area_chart(monthly_totals)