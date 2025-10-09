import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt   # ✅ FIXED missing import
import uuid
import os

# ----------------------------
# Setup data storage
# ----------------------------
DATA_FILE = "registrations.csv"

if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=[
        "Coach Name", "Team Name", "Email", "Phone", 
        "Number of Players", "Player Age Category", 
        "Accommodation", "WhatsApp Group Link", "Unique Code"
    ])
    df.to_csv(DATA_FILE, index=False)


# ----------------------------
# Save Registration
# ----------------------------
def save_registration(coach_name, team_name, email, phone, players, age_category, accommodation):
    df = pd.read_csv(DATA_FILE)

    # Generate WhatsApp invite & unique code
    unique_code = str(uuid.uuid4())[:8]
    whatsapp_link = f"https://chat.whatsapp.com/invite/{unique_code}"

    new_entry = pd.DataFrame([{
        "Coach Name": coach_name,
        "Team Name": team_name,
        "Email": email,
        "Phone": phone,
        "Number of Players": players,
        "Player Age Category": age_category,
        "Accommodation": accommodation,
        "WhatsApp Group Link": whatsapp_link,
        "Unique Code": unique_code
    }])

    df = pd.concat([df, new_entry], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

    return whatsapp_link, unique_code


# ----------------------------
# Read Data
# ----------------------------
def read_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=[
        "Coach Name", "Team Name", "Email", "Phone", 
        "Number of Players", "Player Age Category", 
        "Accommodation", "WhatsApp Group Link", "Unique Code"
    ])


# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(page_title="Football Camp Registration", page_icon="⚽", layout="wide")

st.title("⚽ Football Camp Registration Portal")
st.markdown("Welcome, Coach! Please register your team for the upcoming tournament below.")

# Registration Form
with st.form("registration_form"):
    coach_name = st.text_input("Coach Name")
    team_name = st.text_input("Team Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    players = st.number_input("Number of Players", min_value=5, max_value=30, step=1)
    age_category = st.selectbox("Player Age Category", ["U12", "U14", "U16", "U18", "Open"])
    accommodation = st.radio("Do you need accommodation?", ["Yes", "No"])
    
    submitted = st.form_submit_button("Register Team")

    if submitted:
        if coach_name and team_name and email and phone:
            link, code = save_registration(coach_name, team_name, email, phone, players, age_category, accommodation)
            st.success(f"✅ Registration successful for **{team_name}**!")
            st.markdown(f"🔗 [Join WhatsApp Group]({link})")
            st.code(code, language="text")
        else:
            st.error("❌ Please fill in all required fields")


# ----------------------------
# Admin / Data View
# ----------------------------
st.markdown("---")
st.header("📊 Registration Dashboard (Admin View)")

df = read_data()

if len(df) > 0:
    st.write(f"### Total Teams Registered: {len(df)}")
    st.dataframe(df)

    # Age category breakdown
    st.markdown("### Age Category Breakdown")
    fig, ax = plt.subplots()
    df["Player Age Category"].value_counts().plot(kind="bar", ax=ax)
    ax.set_ylabel("Number of Teams")
    st.pyplot(fig)

    # Accommodation breakdown
    st.markdown("### Accommodation Breakdown")
    acc = df["Accommodation"].value_counts()
    fig2, ax2 = plt.subplots()
    acc.plot(kind="pie", autopct="%1.0f%%", ax=ax2)
    ax2.set_ylabel("")
    st.pyplot(fig2)

    # Download button
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("⬇️ Download all registrations (CSV)",
                       data=csv,
                       file_name="tournament_registrations.csv",
                       mime="text/csv")
else:
    st.info("No registrations yet.")





