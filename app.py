import streamlit as st
import pandas as pd
from datetime import date, datetime
import uuid
import os
from urllib.parse import quote
import base64

# ---------- CONFIG ----------
st.set_page_config(page_title="WOSH Tournament Registration",
                   page_icon="⚽",
                   layout="wide",
                   initial_sidebar_state="collapsed")

# Put your assets in the same folder as app.py:
DATA_FILE = "tournament_registrations.csv"
# Background choices - drop files with these names in your repo to enable them
BACKGROUND_IMAGE = "background.jpg"   # static background (jpeg/png)
BACKGROUND_GIF = "background.gif"     # animated GIF background (optional)
BACKGROUND_VIDEO = "background.mp4"   # muted looping mp4 video background (optional)

# Floating decorative graphics (optional). Place the files in the repo.
FLOAT_1 = "ball1.png"
FLOAT_2 = "ball2.png"
FLOAT_3 = "ball3.png"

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

def file_to_base64(path):
    """Return base64 string for embedding images/videos in CSS/HTML."""
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# ---------- Background + floating assets handling ----------
bg_image_b64 = file_to_base64(BACKGROUND_IMAGE) if os.path.exists(BACKGROUND_IMAGE) else None
bg_gif_b64 = file_to_base64(BACKGROUND_GIF) if os.path.exists(BACKGROUND_GIF) else None
bg_video_b64 = file_to_base64(BACKGROUND_VIDEO) if os.path.exists(BACKGROUND_VIDEO) else None

float1_b64 = file_to_base64(FLOAT_1) if os.path.exists(FLOAT_1) else None
float2_b64 = file_to_base64(FLOAT_2) if os.path.exists(FLOAT_2) else None
float3_b64 = file_to_base64(FLOAT_3) if os.path.exists(FLOAT_3) else None

# ---------- Inject CSS & HTML for visuals ----------
# The CSS creates layers:
#   - .bg-video for mp4 background (if provided)
#   - .bg-image for static/gif background
#   - .bg-overlay: semi-transparent dark overlay for legibility
#   - .card: semi-transparent panels for content
#   - .floating: decorative images that gently float
custom_css = """
<style>
/* Make the app container full-bleed so backgrounds cover whole screen */
.css-1d391kg { padding-top: 1rem; } /* small tweak for header spacing (may vary by Streamlit version) */

/* Background layers container */
.bg-container {
  position: fixed;
  inset: 0;
  z-index: -100;
  overflow: hidden;
  pointer-events: none;
}

/* ensure the Streamlit main area sits above backgrounds */
.reportview-container .main, .stApp {
  position: relative;
  z-index: 10;
}

/* overlay for legibility */
.bg-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.36); /* darken background slightly */
  backdrop-filter: blur(2px);
  z-index: -50;
}

/* content card style */
.card {
  background: rgba(255,255,255,0.9);
  border-radius: 12px;
  padding: 18px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.15);
}

/* accent header */
.hero {
  background: linear-gradient(90deg,#004aad,#00bf72);
  color: white;
  padding: 14px 18px;
  border-radius: 12px;
  box-shadow: 0 8px 20px rgba(0,0,0,0.15);
}

/* floating decorations */
.floating {
  position: fixed;
  z-index: -20;
  width: 140px;
  opacity: 0.95;
  pointer-events: none;
  animation: floaty 7s ease-in-out infinite;
  transform-origin: center;
}

@keyframes floaty {
  0% { transform: translateY(0px) rotate(0deg); }
  50% { transform: translateY(-30px) rotate(6deg); }
  100% { transform: translateY(0px) rotate(0deg); }
}

/* second floating, different timing/size */
.floating.small { width: 96px; animation-duration: 9s; opacity: 0.9; }
.floating.tiny { width: 64px; animation-duration: 11s; opacity: 0.85; }

/* responsive tweaks */
@media (max-width: 800px) {
  .floating { display: none; } /* hide decorations on small screens for readability */
}
</style>
"""

# Build the HTML background block based on available assets
bg_html_parts = ['<div class="bg-container">']
if bg_video_b64:
    # embed mp4 video
    bg_html_parts.append(f"""
    <video class="bg-video" autoplay muted loop playsinline style="position:absolute; inset:0; width:100%; height:100%; object-fit:cover; z-index:-90;">
      <source src="data:video/mp4;base64,{bg_video_b64}" type="video/mp4">
    </video>
    """)
elif bg_gif_b64:
    # use gif as background image
    bg_html_parts.append(f"""
    <div style="position:absolute; inset:0; background-image:url('data:image/gif;base64,{bg_gif_b64}'); background-size:cover; background-position:center; z-index:-90;"></div>
    """)
elif bg_image_b64:
    # static image background
    bg_html_parts.append(f"""
    <div style="position:absolute; inset:0; background-image:url('data:image/jpeg;base64,{bg_image_b64}'); background-size:cover; background-position:center; z-index:-90;"></div>
    """)

# overlay
bg_html_parts.append('<div class="bg-overlay"></div>')

# floating decorations (if available)
if float1_b64:
    bg_html_parts.append(f'<img class="floating" src="data:image/png;base64,{float1_b64}" style="left:6%; top:18%; z-index:-20;">')
if float2_b64:
    bg_html_parts.append(f'<img class="floating small" src="data:image/png;base64,{float2_b64}" style="right:6%; top:28%; z-index:-20;">')
if float3_b64:
    bg_html_parts.append(f'<img class="floating tiny" src="data:image/png;base64,{float3_b64}" style="left:22%; bottom:10%; z-index:-20;">')

bg_html_parts.append('</div>')
bg_html = "\n".join(bg_html_parts)

# render CSS + background HTML
st.markdown(custom_css, unsafe_allow_html=True)
st.markdown(bg_html, unsafe_allow_html=True)

# ---------- Header (styled) ----------
st.markdown("""
<div class="hero">
  <h1 style="margin:0;">⚽ WOSH Football Mentorship Camp & Tournament</h1>
  <div style="opacity:0.95; font-size:14px;">Coach & Team Registration Portal — 3 Days, 2 Nights | Boys U10/U12/U14/U16</div>
</div>
""", unsafe_allow_html=True)

# ---------- Main layout (keeps original functionality) ----------
col1, col2 = st.columns([2, 1])

with col1:
    # Use a card wrapper for the form (keeps background visible)
    st.markdown('<div class="card">', unsafe_allow_html=True)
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
    st.markdown('</div>', unsafe_allow_html=True)  # close card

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

        st.success(f"✅ Registered! Your code is **{reg_code}**")
        st.write("Save this code — you'll need it at check-in and for admin communication.")
        st.markdown(f"[Open WhatsApp to send join message]({wa_text}) 📲 (or use the group invite link below)")

        if WHATSAPP_INVITE_LINK == "https://chat.whatsapp.com/YOUR_INVITE_LINK":
            st.warning("⚠️ Replace `WHATSAPP_INVITE_LINK` in app.py with the real group invite link so coaches can join directly.")
        else:
            st.markdown(f"**Join camp WhatsApp group:** [Open Group Invite]({WHATSAPP_INVITE_LINK})")

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Live Registration Stats")
    df = read_data()
    total_regs = len(df)
    total_teams = total_regs
    total_players = int(df["Players Count"].sum()) if total_regs > 0 else 0
    st.metric("Total Registered Teams", total_teams)
    st.metric("Total Players (sum)", total_players)

    st.markdown("### By Age Group")
    if total_regs > 0:
        ag = df["Age Group"].value_counts().reindex(["U10", "U12", "U14", "U16"], fill_value=0)
        fig, ax = plt.subplots()
        ag.plot(kind="bar", ax=ax)
        ax.set_xlabel("Age Group")
        ax.set_ylabel("Teams")
        ax.set_title("Teams per Age Group")
        st.pyplot(fig)
    else:
        st.info("No registrations yet")

    st.markdown("### Accommodation Breakdown")
    if total_regs > 0:
        acc = df["Accommodation"].value_counts()
        fig2, ax2 = plt.subplots()
        acc.plot(kind="pie", autopct="%1.0f%%", ax=ax2)
        ax2.set_ylabel("")
        st.pyplot(fig2)
    else:
        st.info("No registrations yet")

    st.markdown("---")
    st.subheader("Admin Tools")
    if st.button("Reload Data"):
        st.experimental_rerun()

    df = read_data()
    if len(df) > 0:
        st.write("Preview latest registrations")
        st.dataframe(df.tail(50))

        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("⬇️ Download all registrations (CSV)",
                           data=csv,
                           file_name="tournament_registrations.csv",
                           mime="text/csv")
    else:
        st.info("No registrations available yet. Once coaches register, their data will appear here.")
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------------------
# NOTES / TROUBLESHOOTING
# ------------------------------
# - To enable dynamic background, add one of: background.mp4, background.gif, or background.jpg
# - To add floating decorations, add files called ball1.png, ball2.png, ball3.png (or change the constants)
# - Large video/GIF files can slow page load or exceed Streamlit Cloud limits — prefer compressed files (~1-5MB)
# - If CSS selectors don't match due to Streamlit updates, tweak `.stApp` or other selectors
# - If you'd like Lottie animations instead of embedded images, I can add streamlit-lottie integration.





