import streamlit as st
import pandas as pd

#  task 4
# st.title("Aarohan 2026 — Fest Registration Desk")

# EVENTS = {
#     "Dance Night": 300,
#     "Hackathon": 200,
#     "Quiz League": 100,
#     "Open Mic": 150,
# }

# visitor_name = st.text_input("Visitor Name")
# tickets = st.number_input("Tickets", min_value=1, max_value=10, value=1, step=1)
# event = st.selectbox("Event", list(EVENTS.keys()))

# ticket_amount = EVENTS[event] * tickets
# st.write(f"Ticket amount: Rs {ticket_amount:,}")
#  task 2

# st.title("Aarohan 2026 — Fest Registration Desk")

# EVENTS = {
#     "Dance Night": 300,
#     "Hackathon": 200,
#     "Quiz League": 100,
#     "Open Mic": 150,
# }

# visitor_name = st.text_input("Visitor Name")
# tickets = st.number_input("Tickets", min_value=1, max_value=10, value=1, step=1)
# event = st.selectbox("Event", list(EVENTS.keys()))
# visitor_type = st.radio("Visitor Type", ["Student", "Guest"])
# coupons = st.slider("Food Coupons (Rs 40 each)", min_value=0, max_value=5, value=0)

# ticket_amount = EVENTS[event] * tickets
# discount = (ticket_amount * 10) // 100 if visitor_type == "Student" else 0
# coupon_amount = coupons * 40
# final_total = ticket_amount - discount + coupon_amount

# col1, col2, col3, col4 = st.columns(4)
# col1.metric("Ticket Amount", f"Rs {ticket_amount:,}")
# col2.metric("Discount", f"Rs {discount:,}")
# col3.metric("Coupon Amount", f"Rs {coupon_amount:,}")
# col4.metric("Final Total", f"Rs {final_total:,}")
# 
#  task 2

# st.title("Aarohan 2026 — Fest Registration Desk")

# if "bookings" not in st.session_state:
#     st.session_state["bookings"] = []

# EVENTS = {
#     "Dance Night": 300,
#     "Hackathon": 200,
#     "Quiz League": 100,
#     "Open Mic": 150,
# }

# visitor_name = st.text_input("Visitor Name")
# tickets = st.number_input("Tickets", min_value=1, max_value=10, value=1, step=1)
# event = st.selectbox("Event", list(EVENTS.keys()))
# visitor_type = st.radio("Visitor Type", ["Student", "Guest"])
# coupons = st.slider("Food Coupons (Rs 40 each)", min_value=0, max_value=5, value=0)

# ticket_amount = EVENTS[event] * tickets
# discount = (ticket_amount * 10) // 100 if visitor_type == "Student" else 0
# coupon_amount = coupons * 40
# final_total = ticket_amount - discount + coupon_amount

# if st.button("Add booking"):
#     if visitor_name.strip():
#         st.session_state["bookings"].append({
#             "Visitor Name": visitor_name.strip(),
#             "Event": event,
#             "Final Total (Rs)": final_total,
#         })

# col1, col2, col3, col4 = st.columns(4)
# col1.metric("Ticket Amount", f"Rs {ticket_amount:,}")
# col2.metric("Discount", f"Rs {discount:,}")
# col3.metric("Coupon Amount", f"Rs {coupon_amount:,}")
# col4.metric("Final Total", f"Rs {final_total:,}")

# st.subheader("Saved Bookings")
# if st.session_state["bookings"]:
#     st.write(pd.DataFrame(st.session_state["bookings"]))
# else:
#     st.write("No bookings recorded yet.")

# booking_count = len(st.session_state["bookings"])
# grand_total = sum(b["Final Total (Rs)"] for b in st.session_state["bookings"])
# st.write(f"**Total Bookings:** {booking_count} | **Grand Total:** Rs {grand_total:,}")

# task 3
import pandas as pd
import streamlit as st

st.title("Aarohan 2026 — Fest Registration Desk")

if "bookings" not in st.session_state:
    st.session_state["bookings"] = []

EVENTS = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150,
}

with st.sidebar:
    st.header("Booking Details")
    visitor_name = st.text_input("Visitor Name")
    tickets = st.number_input("Tickets", min_value=1, max_value=10, value=1, step=1)
    event = st.selectbox("Event", list(EVENTS.keys()))
    visitor_type = st.radio("Visitor Type", ["Student", "Guest"])
    coupons = st.slider("Food Coupons (Rs 40 each)", min_value=0, max_value=5, value=0)
    add_clicked = st.button("Add booking")

ticket_amount = EVENTS[event] * tickets
discount = (ticket_amount * 10) // 100 if visitor_type == "Student" else 0
coupon_amount = coupons * 40
final_total = ticket_amount - discount + coupon_amount

if add_clicked and visitor_name.strip():
    st.session_state["bookings"].append({
        "Visitor Name": visitor_name.strip(),
        "Event": event,
        "Final Total (Rs)": final_total,
    })

st.subheader("Current Selection Breakdown")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Ticket Amount", f"Rs {ticket_amount:,}")
col2.metric("Discount", f"Rs {discount:,}")
col3.metric("Coupon Amount", f"Rs {coupon_amount:,}")
col4.metric("Final Total", f"Rs {final_total:,}")

st.subheader("Saved Bookings")
if st.session_state["bookings"]:
    st.write(pd.DataFrame(st.session_state["bookings"]))
else:
    st.write("No bookings recorded yet.")

booking_count = len(st.session_state["bookings"])
grand_total = sum(b["Final Total (Rs)"] for b in st.session_state["bookings"])
st.write(f"**Total Bookings:** {booking_count} | **Grand Total:** Rs {grand_total:,}")