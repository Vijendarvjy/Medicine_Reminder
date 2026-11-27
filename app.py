import streamlit as st
import datetime
import json
import os
import uuid

try:
    from zoneinfo import ZoneInfo
except ImportError:
    ZoneInfo = None

# ---------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------
st.set_page_config(
    page_title="Grandparent Medicine Reminder",
    page_icon="👵",
    layout="centered",
)

# Optional: auto-refresh every 60 seconds so overdue status stays current.
# Install with: pip install streamlit-autorefresh
try:
    from streamlit_autorefresh import st_autorefresh
    st_autorefresh(interval=60 * 1000, key="clock_refresh")
except ImportError:
    pass

# ---------------------------------------------------------------
# Styling for older adults (large fonts, clear contrast)
# ---------------------------------------------------------------
css_style = """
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
.overdue {
    color: #C0392B;
    font-weight: bold;
}
div.stButton > button {
    font-size: 22px !important;
    height: 3em;
    width: 100%;
    border-radius: 10px;
}
div.stButton > button[kind="primary"],
div.stButton > button[data-testid="stBaseButton-primary"] {
    background-color: #27AE60;
    color: white;
    border: none;
}
</style>
"""
st.markdown(css_style, unsafe_allow_html=True)

st.markdown(
    '<p class="grandma-title">👵 Grandparent Medicine Reminder 👴</p>',
    unsafe_allow_html=True,
)
st.write("---")

# ---------------------------------------------------------------
# Storage helpers (saved to a JSON file so data survives refresh)
# ---------------------------------------------------------------
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "medicines.json")

DEFAULT_MEDICINES = [
    {"id": "default-1", "name": "Vitamin D", "time": "08:00", "dosage": "1 Tablet", "last_taken": None},
    {"id": "default-2", "name": "Blood Pressure Medicine", "time": "20:00", "dosage": "1/2 Tablet", "last_taken": None},
]


def load_medicines():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass
    return [dict(m) for m in DEFAULT_MEDICINES]


def save_medicines(medicines):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(medicines, f, indent=2)
    except OSError:
        st.warning("Could not save data to disk. Changes will last only for this session.")


if "medicines" not in st.session_state:
    st.session_state.medicines = load_medicines()

# Cloud servers run in UTC, so always use the user's own timezone.
# Change this to your timezone, e.g. "America/New_York" or "Europe/London".
TIMEZONE = "Asia/Kolkata"


def get_local_now():
    try:
        if ZoneInfo is not None:
            return datetime.datetime.now(ZoneInfo(TIMEZONE))
    except Exception:
        pass
    # Fallback: India Standard Time (UTC+5:30)
    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    return datetime.datetime.now(ist)


now = get_local_now()
today_str = now.date().isoformat()
current_time = now.strftime("%H:%M")


def is_taken_today(med):
    return med.get("last_taken") == today_str


# ---------------------------------------------------------------
# Sidebar - add a new medicine
# ---------------------------------------------------------------
st.sidebar.markdown("## ➕ Add New Medicine")
new_med = st.sidebar.text_input("Medicine Name:", placeholder="e.g., Aspirin")
new_dosage = st.sidebar.text_input("Dosage:", placeholder="e.g., 1 pill")
new_time = st.sidebar.time_input("Reminder Time:", datetime.time(8, 0))

if st.sidebar.button("Save Medicine 💾"):
    if new_med.strip():
        st.session_state.medicines.append({
            "id": str(uuid.uuid4()),
            "name": new_med.strip(),
            "time": new_time.strftime("%H:%M"),
            "dosage": new_dosage.strip(),
            "last_taken": None,
        })
        save_medicines(st.session_state.medicines)
        st.toast(f"Added {new_med.strip()} successfully!", icon="✅")
        st.rerun()
    else:
        st.sidebar.warning("Please enter a medicine name.")

# ---------------------------------------------------------------
# Main dashboard
# ---------------------------------------------------------------
st.markdown('<p class="grandma-header">📅 Today\'s Schedule</p>', unsafe_allow_html=True)

medicines = st.session_state.medicines

if not medicines:
    st.info("No medicines scheduled yet. Add some in the sidebar!")
else:
    # Progress summary
    taken_count = sum(1 for m in medicines if is_taken_today(m))
    st.progress(taken_count / len(medicines))
    st.markdown(
        f"<p class='large-text'>{taken_count} of {len(medicines)} medicines taken today</p>",
        unsafe_allow_html=True,
    )
    st.write("---")

    # Show in time order
    for med in sorted(medicines, key=lambda m: m["time"]):
        med_id = med["id"]
        taken = is_taken_today(med)
        overdue = (not taken) and med["time"] < current_time

        if taken:
            status = "✅ Taken"
        elif overdue:
            status = "<span class='overdue'>⚠️ Overdue</span>"
        else:
            status = "⏳ Pending"

        col1, col2, col3, col4 = st.columns([3, 1.6, 1.6, 0.7])

        with col1:
            dosage_text = f" ({med['dosage']})" if med.get("dosage") else ""
            st.markdown(
                f"<p class='large-text'>🔔 <b>{med['time']}</b> - {med['name']}{dosage_text}</p>",
                unsafe_allow_html=True,
            )
        with col2:
            st.markdown(f"<p class='large-text'>{status}</p>", unsafe_allow_html=True)
        with col3:
            if not taken:
                if st.button("I took it! 👍", key=f"take_{med_id}", type="primary"):
                    med["last_taken"] = today_str
                    save_medicines(medicines)
                    st.toast(f"Great job taking your {med['name']}!", icon="🎉")
                    st.rerun()
            else:
                if st.button("Undo 🔄", key=f"reset_{med_id}"):
                    med["last_taken"] = None
                    save_medicines(medicines)
                    st.rerun()
        with col4:
            if st.button("🗑️", key=f"del_{med_id}", help="Delete this medicine"):
                st.session_state.medicines = [m for m in medicines if m["id"] != med_id]
                save_medicines(st.session_state.medicines)
                st.rerun()
        st.write("---")

# ---------------------------------------------------------------
# Footer
# ---------------------------------------------------------------
st.info(
    f"🕒 Current Time: {now.strftime('%I:%M %p')} ({current_time}) | "
    f"{now.strftime('%A, %d %B %Y')}. Keep up the healthy routine!"
)
