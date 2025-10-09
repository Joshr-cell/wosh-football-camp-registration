import streamlit as st
import pandas as pd
from datetime import date, datetime
import uuid
import os
import base64
from urllib.parse import quote

# ---------- CONFIG ----------
st.set_page_config(page_title="WOSH Tournament Registration",
                   page_icon="⚽",
                   layout="wide")

ADMIN_SECRET = "ole"  # <-- change to your own secret
DATA_FILE = "tournament_registrations.csv"
BACKGROUND_IMAGE = "background.jpg"
WHATSAPP_INVITE_LINK = "https://chat.whatsapp.com/YOUR_INVITE_LINK"

# ---------- Background Utility ----------
def add_bg_from_local(image_file: str):
    if os.path.exists(image_file):
        with open(image_file, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url("data:image/jpg;base64,{encoded}");
                background-size: cover;
                background-repeat: no-repeat;
                background-attachment: fixed;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )

# Add background
add_bg_from_local(BACKGROUND_IMAGE)

# ---------- CSS Styling ----------
st.markdown("""
<style>
/* Header Card */
.header-card {
    background: rgba(0,0,0,0.6);
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    animation: slideDown 1s ease-out;
}

/* Forms */
.stTextInput > div > div > input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 12px;
    padding: 8px;
    border: 2px solid #00e676;
}

.stButton > button {
    background: linear-gradient(90deg,#ff9800,#ff5722);
    color: white;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px 18px;
    transition: transform 0.2s;
}
.stButton > button:hover {
    transform: scale(1.05);
    background: linear-gradient(90deg,#ff5722,#e91e63);
}

/* Cards */
.card {
    background: rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 20px;
    backdrop-filter: blur(6px);
    box-shadow: 0px 6px 20px rgba(0,0,0,0.25);
    animation: fadeIn 1.2s ease-in;
}

/* Metrics */
[data-testid="stMetricValue"] {
    color: #ffeb3b;
    font-size: 2em;
    font-weight: bold;
}

/* Animations */
@keyframes slideDown {
    from {opacity:0; transform: translateY(-50px);}
    to {opacity:1; transform: translateY(0);}
}
@keyframes fadeIn {
    from {opacity:0;}
    to {opacity:1;}
}
@keyframes bounce {
  0%, 20%, 50%, 80%, 100% {transform: translateY(0);}
  40% {transform: translateY(-20px);}
  60% {transform: translateY(-10px);}
}
</style>
""", unsafe_allow_html=True)

# ---------- Utility ----------
def ensure_datafile():
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=[
            "Timestamp", "RegCode",
            "Coach Name", "Email", "Phone", "License", "Experience",
            "Team", "Age Group", "Players Count", "Captain", "Kit Home", "Kit Away",
            "Assistants", "Physio", "Parents", "Accommodation", "Accommodation Type",
            "Transport", "Meals", "Special Needs", "Arrival", "Departure",
            "Emergency Contact", "Emergency Phone", "Media Consent", "Player File"
        ])
        df.to_csv(DATA_FILE, index=False)

def generate_code():
    return "WOSH-2025-" + uuid.uuid4().hex[:4].upper()

def save_registration(entry_dict):
    ensure_datafile()
    df = pd.read_csv(DATA_FILE)
    df = pd.concat([df, pd.DataFrame([entry_dict])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

def read_data():
    ensure_datafile()
    return pd.read_csv(DATA_FILE)

# ---------- Header ----------
st.markdown(f"""
<div class="header-card">
  <img src="football.gif" width="80" style="animation: bounce 2s infinite;">
  <h1>⚽ WOSH Tournament Registration</h1>
  <p>Boys U10 • U12 • U14 • U16 | 3 Days, 2 Nights | Football • Mentorship • Camp</p>
</div>
""", unsafe_allow_html=True)

# ---------- Layout ----------
col1, col2 = st.columns([2, 1])

with col1:
    with st.form("registration_form", clear_on_submit=False):
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("👤 Team Information")
        coach_name = st.text_input("Full Name")
        coach_email = st.text_input("Email")
        coach_phone = st.text_input("Phone Number (WhatsApp)")
        coaching_license = st.selectbox("Coaching License", ["None", "CAF D", "CAF C", "UEFA B", "UEFA A", "Other"])
        experience = st.text_area("About Your Team")

        st.subheader("🏆 Team Details")
        team_name = st.text_input("Team / School / Club Name")
        age_group = st.selectbox("Age Group", ["U10", "U12", "U14", "U16", "All Categories"])
        num_players = st.number_input("Number of Players", min_value=5, max_value=25, value=12)
        captain_name = st.text_input("Team Captain(s)")
        kit_home = st.text_input("Kit Color (Home)")
        kit_away = st.text_input("Kit Color (Away)")
        player_file = st.file_uploader("📎 Upload Players List (CSV/XLSX)", type=["csv", "xlsx"])

        st.subheader("👥 Delegation & Logistics")
        num_assistants = st.number_input("Assistant Coaches/Staff", min_value=0, max_value=10, step=1)
        physio = st.radio("Physiotherapist / Doctor", ["Yes", "No"])
        parents = st.number_input("Parents/Guardians", min_value=0, max_value=30, step=1)
        accommodation = st.radio("Accommodation Needed?", ["Yes", "No"])
        accommodation_type = st.selectbox("Accommodation Type", ["Dorms", "Hostels", "Hotel"])
        transport = st.selectbox("Transport Arrangement", ["Own Bus", "Need Tournament Bus", "Not Sure"])
        meals = st.selectbox("Meal Preference", ["Regular", "Vegetarian", "Halal", "Other"])
        special_needs = st.text_area("Special Needs")

        st.subheader("📅 Tournament Logistics")
        today = date.today()
        arrival_date = st.date_input("Arrival Date", value=today)
        departure_date = st.date_input("Departure Date", value=today)

        st.subheader("📞 Emergency Contact")
        emergency_name = st.text_input("Contact Name")
        emergency_phone = st.text_input("Contact Phone")

        consent = st.checkbox("I consent to media (photos/videos) use.", value=True)

        submit = st.form_submit_button("✅ Register Team")
        st.markdown("</div>", unsafe_allow_html=True)

    if submit:
        reg_code = generate_code()
        timestamp = datetime.now().isoformat(timespec='seconds')
        player_filename = ""

        if player_file is not None:
            pfname = f"players_{reg_code}.{player_file.name.split('.')[-1]}"
            with open(pfname, "wb") as f:
                f.write(player_file.getbuffer())
            player_filename = pfname

        entry = {
            "Timestamp": timestamp,
            "RegCode": reg_code,
            "Coach Name": coach_name,
            "Email": coach_email,
            "Phone": coach_phone,
            "License": coaching_license,
            "Experience": experience,
            "Team": team_name,
            "Age Group": age_group,
            "Players Count": int(num_players),
            "Captain": captain_name,
            "Kit Home": kit_home,
            "Kit Away": kit_away,
            "Assistants": int(num_assistants),
            "Physio": physio,
            "Parents": int(parents),
            "Accommodation": accommodation,
            "Accommodation Type": accommodation_type,
            "Transport": transport,
            "Meals": meals,
            "Special Needs": special_needs,
            "Arrival": arrival_date,
            "Departure": departure_date,
            "Emergency Contact": emergency_name,
            "Emergency Phone": emergency_phone,
            "Media Consent": bool(consent),
            "Player File": player_filename
        }

        save_registration(entry)

        message = f"Hello! I have registered my team '{team_name}' for WOSH Camp. Code: {reg_code}"
        wa_text = f"https://wa.me/?text={quote(message)}"

        st.success(f"✅ Registered! Your code is *{reg_code}*")
        st.balloons()
        st.image("trophy.gif", width=200)  # spinning trophy GIF
        st.markdown(f"[📲 Send confirmation on WhatsApp]({wa_text})")
        st.markdown(f"[Join Camp WhatsApp Group]({WHATSAPP_INVITE_LINK})")

with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📊 Live Stats")
    df = read_data()
    total_regs = len(df)
    total_players = df["Players Count"].sum() if total_regs > 0 else 0
    st.metric("Registered Teams", total_regs)
    st.metric("Total Players", total_players)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🔐 Admin Tools")
    admin_code = st.text_input("Enter Admin Code:", type="password")
    if admin_code == ADMIN_SECRET:
        st.success("✅ Admin Access Granted")
        df = read_data()
        if len(df) > 0:
            st.dataframe(df.tail(50))
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("⬇ Download All Registrations", data=csv,
                               file_name="tournament_registrations.csv", mime="text/csv")
        else:
            st.info("No registrations yet.")
    else:
        st.warning("🔒 Enter correct code to access.")
    st.markdown("</div>", unsafe_allow_html=True)


