import streamlit as st 
import datetime

# task 1
# st.title('Hello, Streamlit')
# st.write('hello')

# task 2

# st.title("Ketli & Kulhad Chai")

# st.header("Menu")

# st.markdown("""
# - **Masala Chai** — ₹20
# - Adrak Chai — ₹20
# - **Kulhad Elaichi Chai** — ₹30
# - Cutting Chai — ₹15
# - Bun Maska — ₹35
# - Khari Biscuit Plate — ₹25
# """)

# st.write("Opening Hours: Daily, 6:30 AM – 10:30 PM")
# st.caption("Freshly brewed on slow flame · Cash & UPI accepted")

# task 3

st.title("Ketli & Kulhad Chai")
st.write(f"Last updated: {datetime.datetime.now().strftime('%H:%M:%S')}")

st.header("Menu")

st.markdown("""
- **Masala Chai** — ₹25
- Adrak Chai — ₹20
- **Kulhad Elaichi Chai** — ₹30
- Cutting Chai — ₹15
- Bun Maska — ₹35
- Khari Biscuit Plate — ₹25
- Kesar Badam Chai — ₹40
""")

st.write("Opening Hours: Daily, 6:30 AM – 10:30 PM")
st.caption("Freshly brewed on slow flame · Cash & UPI accepted")
