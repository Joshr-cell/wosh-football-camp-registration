import streamlit as st
import pandas as pd
import base64
import os
import matplotlib.pyplot as plt

# ================================
# CONFIG: Secret code for admin
# ================================
ADMIN_SECRET = "wosh2025"
DATA_FILE = "registrations.csv"

# ================================
# Add background image
# ================================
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
    else:
        st.warning(f"⚠️ Background image '{image_file}' not found!")

# Call background
add_bg_from_local("background.jpg")

# ================================
# Title
# ================================
st.title("⚽ WOSH Football Camp - Team Registration")

# ================================
# Registration Form
# ================================
with st.form("registration_form", clear_on_submit=True):
    coach_name = st.text_input("👤 Coach Full Name")
    team_name = st.text_input("🏆 Team Name")
    age_group = st.selectbox("📅 Age Group", ["U10", "U12", "U14", "U16", "U18"])
    num_players = st.number_input("👥 Number of Players", min_value=5, max_value=30, step=1)
    contact = st.text_input("📞 Contact (Phone or Email)")
    submit_button = st.form_submit_button("✅ Register Team")

# Handle submission
if submit_button:
    if coach_name and team_name and contact:
        new_data = pd.DataFrame(
            [[coach_name, team_name, age_group, num_players, contact]],
            columns=["Coach", "Team", "Age Group", "Players", "Contact"]
        )
        new_data.to_csv(DATA_FILE, mode="a", header=not os.path.exists(DATA_FILE), index=False)

        st.success("🎉 Team Registered Successfully! 🎉")
        st.balloons()
        if os.path.exists("trophy.png"):
            st.image("trophy.png", width=200)
    else:
        st.error("⚠️ Please fill in all required fields!")

# ================================
# Admin Dashboard
# ================================
st.markdown("---")
st.subheader("🔑 Admin Access")

admin_code = st.text_input("Enter Admin Code", type="password")

if admin_code == ADMIN_SECRET:
    st.success("✅ Admin Access Granted")

    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        st.dataframe(df)

        # Stats: Teams per Age Group
        st.markdown("### 📊 Teams per Age Group")
        fig, ax = plt.subplots()
        df["Age Group"].value_counts().plot(kind="bar", ax=ax, color="skyblue")
        ax.set_title("Teams per Age Group")
        st.pyplot(fig)

        # Stats: Players Distribution
        st.markdown("### 📊 Players Distribution")
        fig2, ax2 = plt.subplots()
        df.groupby("Age Group")["Players"].sum().plot(kind="pie", autopct="%1.0f%%", ax=ax2)
        ax2.set_ylabel("")
        st.pyplot(fig2)

    else:
        st.warning("No registrations yet.")
elif admin_code != "":
    st.error("❌ Wrong Admin Code")

