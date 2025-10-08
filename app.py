import streamlit as st
import pandas as pd
from datetime import date

# --- Page Config ---
st.set_page_config(page_title="WOSH Tournament Registration",
                   page_icon="⚽",
                   layout="centered")

# --- Header / Banner ---
st.markdown("""
<div style="text-align:center; padding:15px; background:linear-gradient(90deg, #004aad, #00bf72); color:white; border-radius:12px;">
    <h1>⚽ WOSH Football Mentorship Camp & Tournament</h1>
    <h3>Coach & Team Registration Portal</h3>
</div>
""", unsafe_allow_html=True)

st.write("Fill in your details below to register your team for the camp & tournament.")

# --- Registration Form ---
with st.form("registration_form"):

    # Coach Info
    st.subheader("👤 Coach Information")
    coach_name = st.text_input("Full Name")
    coach_email = st.text_input("Email")
    coach_phone = st.text_input("Phone Number")
    coaching_license = st.selectbox("Coaching License", 
                                    ["None", "CAF D", "CAF C", "UEFA B", "UEFA A", "Other"])
    experience = st.text_area("Coaching Experience (short)")

    # Team Info
    st.subheader("🏆 Team Information")
    team_name = st.text_input("Team / School / Club Name")
    age_group = st.selectbox("Age Group", ["U10", "U12", "U14", "U16"])
    num_players = st.number_input("Number of Players", min_value=5, max_value=25, step=1)
    captain_name = st.text_input("Team Captain Name")
    kit_home = st.text_input("Kit Color (Home)")
    kit_away = st.text_input("Kit Color (Away)")

    st.markdown("📎 **Upload Player List (Excel or CSV with Name, DOB, Position):**")
    player_file = st.file_uploader("Upload File", type=["csv", "xlsx"])

    # Delegation Info
    st.subheader("👥 Delegation & Logistics")
    num_assistants = st.number_input("Number of Assistant Coaches/Staff", min_value=0, max_value=10, step=1)
    physio = st.radio("Physiotherapist / Team Doctor", ["Yes", "No"])
    parents = st.number_input("Number of Parents/Guardians traveling", min_value=0, max_value=30, step=1)
    accommodation = st.radio("Accommodation Needed?", ["Yes", "No"])
    accommodation_type = st.selectbox("Accommodation Preference", ["Dorms", "Hostels", "Hotel"])
    transport = st.selectbox("Transport Arrangement", ["Own Bus", "Need Tournament Bus", "Not Sure"])
    meals = st.selectbox("Meal Preference", ["Regular", "Vegetarian", "Halal", "Other"])
    special_needs = st.text_area("Special Needs (Medical, Dietary, etc.)")

    # Tournament Info
    st.subheader("📅 Tournament Schedule")
    arrival_date = st.date_input("Arrival Date")
    departure_date = st.date_input("Departure Date")

    # Emergency
    st.subheader("📞 Emergency Contact")
    emergency_name = st.text_input("Emergency Contact Name")
    emergency_phone = st.text_input("Emergency Contact Phone")

    # Consent
    consent = st.checkbox("I give consent for my team to appear in photos/videos for tournament promotion.")

    # Submit
    submitted = st.form_submit_button("✅ Register Team")

# --- Save Submission ---
if submitted:
    st.success(f"✅ Thank you {coach_name}! Your team **{team_name} ({age_group})** has been registered.")

    # Prepare Data
    entry = pd.DataFrame([[coach_name, coach_email, coach_phone, coaching_license, experience,
                           team_name, age_group, num_players, captain_name, kit_home, kit_away,
                           num_assistants, physio, parents, accommodation, accommodation_type,
                           transport, meals, special_needs, arrival_date, departure_date,
                           emergency_name, emergency_phone, consent]],
                         columns=["Coach Name", "Email", "Phone", "License", "Experience",
                                  "Team", "Age Group", "Players", "Captain", "Kit Home", "Kit Away",
                                  "Assistants", "Physio", "Parents", "Accommodation", "Accommodation Type",
                                  "Transport", "Meals", "Special Needs", "Arrival", "Departure",
                                  "Emergency Contact", "Emergency Phone", "Media Consent"])

    # Save to CSV
    entry.to_csv("tournament_registrations.csv", mode="a", header=False, index=False)

    # Show uploaded file preview
    if player_file is not None:
        if player_file.name.endswith(".csv"):
            df = pd.read_csv(player_file)
        else:
            df = pd.read_excel(player_file)
        st.write("📋 Player List Uploaded:")
        st.dataframe(df)

# --- Footer ---
st.markdown("""
---
<div style="text-align:center; font-size:14px; color:grey;">
    Developed by <b>WOSH Football</b> ⚽ | For inquiries: +254 702 816 585
</div>
""", unsafe_allow_html=True)
