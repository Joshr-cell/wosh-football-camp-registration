import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt  # ✅ Added missing import
from io import BytesIO

# ---------------------------
# Registration Form
# ---------------------------
st.set_page_config(page_title="Football Camp Registration", layout="wide")
st.title("⚽ Wosh FC Football Camp - Team Registration")

st.markdown(
    """
    Welcome, Coach! Please register your team for the upcoming **Wosh FC Football Camp**.
    Fill in the details carefully.
    """
)

# Initialize session state for data storage
if "registrations" not in st.session_state:
    st.session_state["registrations"] = []

with st.form("registration_form", clear_on_submit=True):
    coach_name = st.text_input("Coach Full Name")
    coach_phone = st.text_input("Coach Phone Number")
    coach_email = st.text_input("Coach Email")

    team_name = st.text_input("Team Name")
    age_group = st.selectbox("Age Group", ["U10", "U12", "U14", "U16"])
    num_players = st.number_input("Number of Players", min_value=7, max_value=18, step=1)
    accommodation = st.radio("Do you need accommodation?", ["Yes", "No"])
    transport = st.radio("Do you need transport?", ["Yes", "No"])

    submitted = st.form_submit_button("Register Team ✅")

    if submitted:
        if coach_name and coach_phone and team_name:
            entry = {
                "Coach Name": coach_name,
                "Coach Phone": coach_phone,
                "Coach Email": coach_email,
                "Team Name": team_name,
                "Age Group": age_group,
                "Players": num_players,
                "Accommodation": accommodation,
                "Transport": transport,
            }
            st.session_state["registrations"].append(entry)
            st.success(f"🎉 {team_name} has been registered successfully!")
        else:
            st.error("Please fill in all the required fields.")

# ---------------------------
# Display Registered Teams
# ---------------------------
st.markdown("## 📋 Registered Teams")

if len(st.session_state["registrations"]) > 0:
    df = pd.DataFrame(st.session_state["registrations"])
    st.dataframe(df, use_container_width=True)

    # Download as CSV
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("📥 Download Registrations CSV", csv, "registrations.csv", "text/csv")

else:
    st.info("No teams have registered yet.")

# ---------------------------
# Live Stats & Graphics
# ---------------------------
st.markdown("## 📊 Live Registration Stats")

if len(st.session_state["registrations"]) > 0:
    df = pd.DataFrame(st.session_state["registrations"])

    # Total teams registered
    total_regs = len(df)
    st.metric("Total Teams Registered", total_regs)

    # Accommodation needs - Pie Chart
    st.markdown("### Accommodation Requests")
    acc = df["Accommodation"].value_counts()
    fig1, ax1 = plt.subplots()
    acc.plot(kind="pie", autopct="%1.0f%%", ax=ax1)
    ax1.set_ylabel("")
    ax1.set_title("Accommodation Needs")
    st.pyplot(fig1)

    # Age Group distribution - Bar Chart
    st.markdown("### By Age Group")
    if total_regs > 0:
        ag = df["Age Group"].value_counts().reindex(["U10", "U12", "U14", "U16"], fill_value=0)
        fig2, ax2 = plt.subplots()
        ag.plot(kind="bar", ax=ax2, color="#004aad")
        ax2.set_xlabel("Age Group")
        ax2.set_ylabel("Teams")
        ax2.set_title("Teams per Age Group")
        st.pyplot(fig2)
    else:
        st.info("No registrations yet")

