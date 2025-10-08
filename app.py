import streamlit as st
import pandas as pd

st.set_page_config(page_title="WOSH Coach Registration", layout="centered")

st.title("⚽ WOSH Coach Registration Portal")

# Registration Form
with st.form("coach_form"):
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    experience = st.text_area("Coaching Experience (brief)")
    role = st.selectbox("Preferred Role", ["Head Coach", "Assistant Coach", "Trainer", "Mentor"])
    submit = st.form_submit_button("Register")

if submit:
    st.success(f"✅ Thank you {name}, your registration has been submitted!")
    st.write("We will reach out to you via email.")

    # Save data locally (for now as CSV)
    new_entry = pd.DataFrame([[name, email, phone, experience, role]],
                             columns=["Name", "Email", "Phone", "Experience", "Role"])
    new_entry.to_csv("registrations.csv", mode="a", header=False, index=False)
