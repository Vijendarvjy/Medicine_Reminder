# 👵 Grandparent Medicine Reminder 👴

A simple, large-font Streamlit app that helps older adults keep track of their daily medicines. Add medicines with a dosage and time, tick them off as they are taken, and see at a glance what is pending or overdue.

## Features

- **Large, high-contrast interface** designed for older adults
- **Add medicines** with name, dosage, and reminder time (sidebar form)
- **One-tap "I took it!"** button, with an **Undo** option
- **Overdue warning** (red ⚠️) when a medicine's time has passed and it hasn't been taken
- **Daily reset**: every medicine shows as pending again each new day
- **Progress bar** showing how many medicines are taken today
- **Sorted by time**, so the schedule reads in order
- **Delete** a medicine with the 🗑️ button
- **Saved data**: medicines are stored in `medicines.json`, so they survive a page refresh
- **Correct local time** (Indian Standard Time by default), not the server's UTC clock

## Project Structure

```
medicine_reminder/
├── app.py               # Main Streamlit app
├── medicines.json       # Auto-created; stores your medicine list
├── requirements.txt     # Python dependencies
└── README.md
```

## Requirements

- Python 3.9 or newer
- Streamlit

`requirements.txt`:

```
streamlit
streamlit-autorefresh
tzdata
```

`streamlit-autorefresh` is optional but recommended: it refreshes the page every minute so the time and overdue status update on their own. `tzdata` makes sure timezone support works on every host.

## Installation and Running

```bash
# 1. Clone or download the project, then go into the folder
cd medicine_reminder

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## How to Use

1. Open the sidebar and enter the **medicine name**, **dosage**, and **reminder time**.
2. Click **Save Medicine 💾**.
3. The medicine appears in **Today's Schedule**.
4. When the medicine is taken, press **I took it! 👍**. Press **Undo 🔄** if it was clicked by mistake.
5. Press **🗑️** to remove a medicine that is no longer needed.

| Status | Meaning |
|--------|---------|
| ⏳ Pending | Not yet taken, and the time hasn't passed |
| ⚠️ Overdue | Time has passed and it hasn't been taken |
| ✅ Taken | Marked as taken today |

## Changing the Timezone

Streamlit servers usually run in UTC, so the app converts to your local time. The default is India (`Asia/Kolkata`). To change it, edit this line in `app.py`:

```python
TIMEZONE = "Asia/Kolkata"   # e.g. "America/New_York", "Europe/London"
```

If the timezone database is unavailable, the app falls back to a fixed UTC+5:30 offset.

## Deploying on Streamlit Community Cloud

1. Push the project to a GitHub repository (include `app.py` and `requirements.txt`).
2. Go to [share.streamlit.io](https://share.streamlit.io) and create a new app from the repository.
3. Set the main file to `app.py` and deploy.

> **Note:** On Streamlit Community Cloud, files written to disk (like `medicines.json`) can be reset when the app restarts or redeploys. For permanent storage, connect a database such as Supabase, Firebase, or Google Sheets.

## Customising the Look

Fonts and colours are controlled by the CSS block near the top of `app.py`. Increase `font-size` values for even larger text, or change the colours to suit your preference.

## Known Limitations

- The app shows reminders on screen only; it does not send phone notifications, SMS, or alarms.
- Data is stored per deployment, not per user, so everyone who opens the same deployed app sees the same list.
- Medicines are daily; there is no weekly or custom-day scheduling yet.

## Ideas for Future Improvements

- SMS or WhatsApp reminders (e.g. via Twilio)
- Caregiver view with a weekly "taken / missed" summary
- Edit existing medicines
- Voice alerts or alarm sound when a medicine is due
- Multi-user support with login
- Weekly and custom-day schedules

## Disclaimer

This app is a reminder aid only. It does not give medical advice. Always follow the instructions of your doctor or pharmacist.

## Author

Vijendar Eslavath, AI Trainer, Nirmaan Organization
