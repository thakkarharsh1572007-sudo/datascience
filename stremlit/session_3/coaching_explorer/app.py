import pandas as pd
import streamlit as st
#  task 4
# st.title("Navrang Classes, Ahmedabad — Student Data Explorer")

# uploaded_file = st.file_uploader("Upload student CSV file", type=["csv"])

# if uploaded_file is not None:
#     df = pd.read_csv(uploaded_file)

#     st.write(f"**Rows:** {df.shape[0]} | **Columns:** {df.shape[1]}")

#     preview_rows = st.number_input(
#         "Number of rows to preview",
#         min_value=5,
#         max_value=50,
#         value=10,
#         step=1,
#     )
#     st.subheader("Data Preview")
#     st.dataframe(df.head(preview_rows))
# else:
#     st.info("Upload a CSV file to start exploring student records.")


#  task 1

# st.title("Navrang Classes, Ahmedabad — Student Data Explorer")

# uploaded_file = st.file_uploader("Upload student CSV file", type=["csv"])

# if uploaded_file is not None:
#     df = pd.read_csv(uploaded_file)

#     st.write(f"**Rows:** {df.shape[0]} | **Columns:** {df.shape[1]}")

#     preview_rows = st.number_input(
#         "Number of rows to preview",
#         min_value=5,
#         max_value=50,
#         value=10,
#         step=1,
#     )
#     st.subheader("Data Preview")
#     st.dataframe(df.head(preview_rows))
# else:
#     st.info("Upload a CSV file to start exploring student records.")


# task 2

st.title("Navrang Classes, Ahmedabad — Student Data Explorer")

uploaded_file = st.file_uploader("Upload student CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    required = ["batch", "attendance_pct", "fees_paid"]
    missing = sorted(set(required) - set(df.columns))

    if missing:
        st.error(f"Uploaded file is missing required column(s): {', '.join(missing)}")
        st.stop()

    st.write(f"**Rows:** {df.shape[0]} | **Columns:** {df.shape[1]}")

    preview_rows = st.number_input(
        "Number of rows to preview",
        min_value=5,
        max_value=50,
        value=10,
        step=1,
    )
    st.subheader("Data Preview")
    st.dataframe(df.head(preview_rows))

    st.subheader("Filter Students")
    selected_batch = st.selectbox("Batch", ["All", "Morning", "Evening", "Weekend"])
    min_attendance = st.slider("Minimum Attendance (%)", min_value=50, max_value=100, value=50)
    selected_fees = st.radio("Fees Paid", ["All", "Yes", "No"], horizontal=True)

    mask = df["attendance_pct"] >= min_attendance

    if selected_batch != "All":
        mask = mask & (df["batch"] == selected_batch)

    if selected_fees != "All":
        mask = mask & (df["fees_paid"] == selected_fees)

    filtered_df = df.loc[mask]

    st.write(f"Showing {len(filtered_df)} of {len(df)} students")
    st.dataframe(filtered_df)
else:
    st.info("Upload a CSV file to start exploring student records.")