import streamlit as st
import datetime
import time
import pandas as pd

# Set page configuration
st.set_page_config(
    page_title="Grandparent Medicine Reminder",
    page_icon="👵👴",
    layout="centered"
)

# Custom styling for older adults (large fonts, clear contrast)
css_style = '''
<style>
.grandma-title {
    font-size: 42px !important;
    font-weight: bold;
    color: #2E4053;
    text-align: center;
}
.grandma-header {
    font-size: 28px !important;
    color: #1F618D;
}
.large-text {
    font-size: 20px !important;
}
div.stButton > button:first-child {
    font-size: 24px !important;
    height: 3em;
    width: 100%;
    background-color: #27AE60;
    color: white;
    border-radius: 10px;
}
</style>
'''
st.markdown(css_style, unsafe_allow_html=True)

st.markdown('<p class="grandma-title">👵 Grandparent Medicine Reminder 👴</p>', unsafe_allow_html=True)
st.write("---")

# Initialize session states for storing medicines
if "medicines" not in st.session_state:
    st.session_state.medicines = [
        {"name": "Vitamin D", "time": "08:00", "taken": False, "dosage": "1 Tablet"},
        {"name": "Blood Pressure Medicine", "time": "20:00", "taken": False, "dosage": "1/2 Tablet"}
    ]

# Sidebar - Add New Medicine
st.sidebar.markdown("## ➕ Add New Medicine")
new_med = st.sidebar.text_input("Medicine Name:", placeholder="e.g., Aspirin")
new_dosage = st.sidebar.text_input("Dosage:", placeholder="e.g., 1 pill")
new_time = st.sidebar.time_input("Reminder Time:", datetime.time(8, 0))

if st.sidebar.button("Save Medicine 💾"):
    if new_med:
        formatted_time = new_time.strftime("%H:%M")
        st.session_state.medicines.append({
            "name": new_med,
            "time": formatted_time,
            "taken": False,
            "dosage": new_dosage
        })
        st.sidebar.success(f"Added {new_med} successfully!")
        st.rerun()
    else:
        st.sidebar.warning("Please enter a medicine name.")

# Main Dashboard Display
st.markdown('<p class="grandma-header">📅 Today's Schedule</p>', unsafe_allow_html=True)

if not st.session_state.medicines:
    st.info("No medicines scheduled yet. Add some in the sidebar!")
else:
    for idx, med in enumerate(st.session_state.medicines):
        status_emoji = "✅ Taken" if med["taken"] else "⏳ Pending"
        col1, col2, col3 = st.columns([3, 1.5, 1.5])
        
        with col1:
            st.markdown(f"<p class='large-text'>🔔 <b>{med['time']}</b> - {med['name']} ({med['dosage']})</p>", unsafe_allow_html=True)
        with col2:
            st.markdown(f"Status: **{status_emoji}**")
        with col3:
            if not med["taken"]:
                if st.button("I took it! 👍", key=f"take_{idx}"):
                    st.session_state.medicines[idx]["taken"] = True
                    st.success(f"Great job taking your {med['name']}!")
                    time.sleep(1)
                    st.rerun()
            else:
                if st.button("Reset 🔄", key=f"reset_{idx}"):
                    st.session_state.medicines[idx]["taken"] = False
                    st.rerun()
        st.write("---")

# Simple AI/Helper reminder notification simulation
current_time = datetime.datetime.now().strftime("%H:%M")
st.info(f"🕒 Current Time: {current_time}. Keep up the healthy routine!")
