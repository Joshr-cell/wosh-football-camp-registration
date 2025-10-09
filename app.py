import streamlit as st
import requests
import json
import datetime

# --------------------------------------------------
# Streamlit App: Coach Registration Form
# --------------------------------------------------
# This version is graphical (Streamlit UI) so you can run it locally or deploy on Streamlit Cloud.
# It saves coach registration data to GitHub Gists via API.
# --------------------------------------------------

st.set_page_config(page_title="Coach Registration - Wosh FC", page_icon="⚽", layout="centered")

st.title("⚽ Wosh FC Coach Registration")
st.write("Register your team and delegates for the upcoming tournament.")

# Form inputs
with st.form("registration_form"):
    coach_name = st.text_input("Coach Full Name", "")
    club = st.text_input("Club / School Name", "")
    email = st.text_input("Email Address", "")
    phone = st.text_input("Phone Number", "")
    whatsapp = st.text_input("WhatsApp Number / Link", "")
    category = st.selectbox("Team Category", ["U8", "U10", "U12", "U14", "U16", "Senior"])
    number_of_players = st.number_input("Number of Players", min_value=5, max_value=25, value=12)
    players = st.text_area("List of Players (one per line)")
    additional_info = st.text_area("Additional Info / Delegates")
    github_token = st.text_input("GitHub Token (for demo only)", type="password")

    submitted = st.form_submit_button("✅ Register Team")

# Function to build registration object
def build_registration():
    player_list = [p.strip() for p in players.split("\n") if p.strip()]
    return {
        "submittedAt": datetime.datetime.utcnow().isoformat(),
        "coachName": coach_name,
        "club": club,
        "email": email,
        "phone": phone,
        "whatsapp": whatsapp,
        "category": category,
        "numberOfPlayers": number_of_players,
        "players": [{"name": name, "index": i+1} for i, name in enumerate(player_list)],
        "additionalInfo": additional_info,
        "event": "Wosh FC Tournament",
        "source": "streamlit-registration"
    }

# Function to create gist
def create_gist(data, token):
    filename = f"wosh-coach-{club.replace(' ', '_').lower()}-{int(datetime.datetime.now().timestamp())}.json"
    body = {
        "description": f"Wosh coach registration - {coach_name} - {club}",
        "public": False,
        "files": {
            filename: {
                "content": json.dumps(data, indent=2)
            }
        }
    }

    res = requests.post(
        "https://api.github.com/gists",
        headers={
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github+json"
        },
        json=body
    )

    if res.status_code != 201:
        st.error(f"GitHub API Error {res.status_code}: {res.text}")
        return None
    return res.json()

# Handle submission
if submitted:
    if not github_token:
        st.error("⚠️ Please provide a GitHub Token (for demo/testing only). In production, use a secure server.")
    else:
        registration = build_registration()
        gist = create_gist(registration, github_token)
        if gist:
            st.success("🎉 Registration saved successfully!")
            st.write(f"View your submission in Gist: [Open Gist]({gist['html_url']})")

# Instructions for admin
st.markdown("---")
st.subheader("ℹ️ How the Data is Stored")
st.write("""
- Each submission creates a **private GitHub Gist** with the registration data in JSON format.  
- You can fetch all registrations later from the GitHub API or view them directly in your account’s Gists.  
- Recommended for production: use a serverless backend (e.g., Vercel, Netlify, AWS Lambda) to securely store the GitHub Token instead of exposing it here.
""")

st.code("""
curl -H "Authorization: token YOUR_TOKEN" https://api.github.com/gists
""", language="bash")


