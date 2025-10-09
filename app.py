import streamlit as st
import pandas as pd
from datetime import date, datetime
import uuid
import os
from urllib.parse import quote
import streamlit as st
import pandas as pd
import os

# 🔑 Set your admin secret here
ADMIN_SECRET = "woshadmin2025"  # <-- change this to your own code

# CSV file for saving registrations
DATA_FILE = "registrations.csv"

# Ensure CSV exists
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Coach Name", "Team Name", "Age Group", "Number of Players", "Accommodation"])
    df.to_csv(DATA_FILE, index=False)

# Streamlit app
st.set_page_config(page_title="Football Camp Registration", page_icon="⚽", layout="centered")

st.title("⚽ Wosh Football Camp Registration")

menu = ["Register Team", "Admin Dashboard"]
choice = st.sidebar.selectbox("Menu", menu)

# -------------------------
# Team Registration
# -------------------------
if choice == "Register Team":
    st.subheader("📋 Team Registration Form")

    coach_name = st.text_input("Coach Name")
    team_name = st.text_input("Team Name")
    age_group = st.selectbox("Select Age Group", ["U10", "U12", "U14", "U16"])
    num_players = st.number_input("Number of Players", min_value=7, max_value=25, step=1)
    accommodation = st.radio("Accommodation Required?", ["Yes", "No"])

    if st.button("Submit Registration"):
        new_data = pd.DataFrame([[coach_name, team_name, age_group, num_players, accommodation]],
                                columns=["Coach Name", "Team Name", "Age Group", "Number of Players", "Accommodation"])
        new_data.to_csv(DATA_FILE, mode='a', header=False, index=False)
        st.success(f"✅ Team '{team_name}' registered successfully!")

# -------------------------
# Admin Dashboard
# -------------------------
elif choice == "Admin Dashboard":
    st.subheader("🔑 Admin Login")

    admin_code = st.text_input("Enter Admin Code", type="password")

    if admin_code == ADMIN_SECRET:
        st.success("Welcome Admin! ✅")

        df = pd.read_csv(DATA_FILE)

        if df.empty:
            st.warning("No teams registered yet.")
        else:
            st.dataframe(df)

            st.markdown("### 📊 Statistics")

            # Age Group Stats
            ag = df["Age Group"].value_counts().reindex(["U10", "U12", "U14", "U16"], fill_value=0)
            fig, ax = plt.subplots()
            ag.plot(kind="bar", ax=ax)
            ax.set_xlabel("Age Group")
            ax.set_ylabel("Teams")
            ax.set_title("Teams per Age Group")
            st.pyplot(fig)

            # Accommodation Stats
            st.markdown("### 🏠 Accommodation Breakdown")
            acc = df["Accommodation"].value_counts()

# ---------- CONFIG ----------
st.set_page_config(page_title="WOSH Tournament Registration",
                   page_icon="⚽",
                   layout="wide")

DATA_FILE = "tournament_registrations.csv"
BACKGROUND_IMAGE = "background.jpg"   # put your background image in the repo with this name
WHATSAPP_INVITE_LINK = "https://chat.whatsapp.com/YOUR_INVITE_LINK"  # <<-- Replace with your camp group invite link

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
    # short human-readable code
    return "WOSH-2025-" + uuid.uuid4().hex[:4].upper()

def save_registration(entry_dict):
    ensure_datafile()
    df = pd.read_csv(DATA_FILE)
    df = pd.concat([df, pd.DataFrame([entry_dict])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

def read_data():
    ensure_datafile()
    return pd.read_csv(DATA_FILE)

# ---------- Background styling ----------
if os.path.exists(BACKGROUND_IMAGE):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url('{BACKGROUND_IMAGE}');
            background-size: cover;
            background-position: top center;
        }}
        .card {{ background: rgba(255,255,255,0.92); border-radius: 12px; padding: 16px; }}
        </style>
        """, unsafe_allow_html=True)
else:
    # fallback: colored header
    st.markdown("""
    <style>
    .card { background: linear-gradient(90deg,#004aad,#00bf72); color: white; padding: 16px; border-radius:12px;}
    </style>
    """, unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("""
<div style="padding:10px;">
  <div class="card">
    <h1 style="margin:4px;">⚽ WOSH Football Mentorship Camp & Tournament</h1>
    <p style="margin:0">Coach & Team Registration Portal — 3 Days, 2 Nights | Boys U10/U12/U14/U16</p>
  </div>
</div>
""", unsafe_allow_html=True)

# ---------- Main layout ----------
col1, col2 = st.columns([2, 1])

with col1:
    with st.form("registration_form", clear_on_submit=False):
        st.subheader("👤 Coach Information")
        coach_name = st.text_input("Full Name", max_chars=80)
        coach_email = st.text_input("Email")
        coach_phone = st.text_input("Phone Number (WhatsApp)")
        coaching_license = st.selectbox("Coaching License", ["None", "CAF D", "CAF C", "UEFA B", "UEFA A", "Other"])
        experience = st.text_area("Coaching Experience (short)", height=80)

        st.subheader("🏆 Team Information")
        team_name = st.text_input("Team / School / Club Name")
        age_group = st.selectbox("Age Group", ["U10", "U12", "U14", "U16"])
        num_players = st.number_input("Number of Players", min_value=5, max_value=25, step=1, value=12)
        captain_name = st.text_input("Team Captain Name")
        kit_home = st.text_input("Kit Color (Home)")
        kit_away = st.text_input("Kit Color (Away)")

        st.markdown("📎 Upload Player List (CSV or XLSX with columns: Name, DOB, Position) — optional")
        player_file = st.file_uploader("Player List", type=["csv", "xlsx"])

        st.subheader("👥 Delegation & Logistics")
        num_assistants = st.number_input("Number of Assistant Coaches/Staff", min_value=0, max_value=10, step=1)
        physio = st.radio("Physiotherapist / Team Doctor", ["Yes", "No"])
        parents = st.number_input("Number of Parents/Guardians traveling", min_value=0, max_value=30, step=1)
        accommodation = st.radio("Accommodation Needed?", ["Yes", "No"])
        accommodation_type = st.selectbox("Accommodation Preference", ["Dorms", "Hostels", "Hotel"])
        transport = st.selectbox("Transport Arrangement", ["Own Bus", "Need Tournament Bus", "Not Sure"])
        meals = st.selectbox("Meal Preference", ["Regular", "Vegetarian", "Halal", "Other"])
        special_needs = st.text_area("Special Needs (Medical, Dietary, etc.)")

        st.subheader("📅 Tournament Logistics")
        today = date.today()
        arrival_date = st.date_input("Arrival Date", value=today)
        departure_date = st.date_input("Departure Date", value=today)

        st.subheader("📞 Emergency Contact")
        emergency_name = st.text_input("Emergency Contact Name")
        emergency_phone = st.text_input("Emergency Contact Phone")

        consent = st.checkbox("I consent to media (photos/videos) for camp promotion.", value=True)

        submit = st.form_submit_button("✅ Register Team")

    if submit:
        # generate code and timestamp
        reg_code = generate_code()
        timestamp = datetime.now().isoformat(timespec='seconds')

        # save uploaded player file (optional)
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

        # Save entry
        save_registration(entry)

        # WhatsApp message with code (prefilled)
        message = (f"Hello! I have registered my team '{team_name}' for the WOSH Camp. "
                   f"My registration code is {reg_code}. Please add us to the camp group.")
        wa_text = f"https://wa.me/?text={quote(message)}"

        st.success(f"✅ Registered! Your code is *{reg_code}*")
        st.write("Save this code — you'll need it at check-in and for admin communication.")
        st.markdown(f"[Open WhatsApp to send join message]({wa_text}) 📲 (or use the group invite link below)")

        if WHATSAPP_INVITE_LINK == "https://chat.whatsapp.com/YOUR_INVITE_LINK":
            st.warning("⚠ Replace WHATSAPP_INVITE_LINK in app.py with the real group invite link so coaches can join directly.")
        else:
            st.markdown(f"*Join camp WhatsApp group:* [Open Group Invite]({WHATSAPP_INVITE_LINK})")

with col2:
    st.subheader("Live Registration Stats")
    df = read_data()
    total_regs = len(df)
    total_teams = total_regs
    total_players = df["Players Count"].sum() if total_regs > 0 else 0
    st.metric("Total Registered Teams", total_teams)
    st.metric("Total Players (sum)", total_players)

    st.markdown("---")
    st.subheader("Admin Tools (Restricted)")

    admin_code = st.text_input("Enter Admin Code to access tools:", type="password")

    if admin_code == ADMIN_SECRET:
        st.success("✅ Admin Access Granted")
        if st.button("Reload Data"):
            st.experimental_rerun()

        df = read_data()
        if len(df) > 0:
            st.write("Preview latest registrations")
            st.dataframe(df.tail(50))

            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("⬇ Download all registrations (CSV)",
                               data=csv,
                               file_name="tournament_registrations.csv",
                               mime="text/csv")
        else:
            st.info("No registrations available yet. Once coaches register, their data will appear here.")
    else:
        st.warning("🔒 Admin tools are restricted. Enter the correct code to access.")

