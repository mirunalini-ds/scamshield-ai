import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
import plotly.graph_objects as go
import json
import os
import tempfile

st.set_page_config(page_title="ScamShield AI | Cyber Forensics", page_icon="🛡️", layout="wide")

st.markdown("""
<style>
    .stApp {
        background-color: #070b14;
        color: #e2e8f0;
    }
    .metric-card {
        background: linear-gradient(135deg, #162032 0%, #0b1120 100%);
        border: 1px solid #2a3b55;
        border-radius: 12px;
        padding: 18px;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0, 212, 255, 0.08);
    }
    .risk-high { border-left: 6px solid #ef4444; box-shadow: 0 4px 20px rgba(239, 68, 68, 0.2); }
    .risk-med { border-left: 6px solid #f59e0b; box-shadow: 0 4px 20px rgba(245, 158, 11, 0.2); }
    .risk-low { border-left: 6px solid #10b981; box-shadow: 0 4px 20px rgba(16, 185, 129, 0.2); }
    .chat-scammer {
        background-color: #2a1215;
        border-left: 4px solid #ef4444;
        padding: 10px 14px;
        border-radius: 8px;
        margin-bottom: 8px;
    }
    .chat-ai {
        background-color: #0f2942;
        border-left: 4px solid #38bdf8;
        padding: 10px 14px;
        border-radius: 8px;
        margin-bottom: 8px;
    }
    h1, h2, h3 { color: #38bdf8 !important; }
</style>
""", unsafe_allow_html=True)

st.title("🛡️ ScamShield AI: Autonomous Fraud Defense")
st.markdown("**Text, Screenshot & Voice-Call Forensics • Psychological Radar • AI Honeypot Simulator**")

with st.sidebar:
    st.header("⚡ SOC Command Center")
    api_key = st.text_input("Gemini API Key", type="password", value=os.getenv("GEMINI_API_KEY", ""))
    st.markdown("---")
    st.subheader("🌐 Family Alert Language")
    alert_lang = st.selectbox("Translate warning card into:", ["English", "Tamil (தமிழ்)", "Hindi (हिंदी)"])
    st.markdown("---")
    enable_honeypot = st.checkbox("🕵️‍♂️ Generate AI Scam-Bait Simulation", value=True)
    st.markdown("---")
    st.info("🔒 **Zero-Retention Privacy:** Text, screenshots, and voice notes are analyzed in memory and never stored.")

tab1, tab2, tab3 = st.tabs([
    "📩 SMS / WhatsApp / Link",
    "📸 Screenshot & QR Forensics",
    "🎙️ Voice Note & 'Digital Arrest' Call"
])

user_text = ""
uploaded_image = None
uploaded_audio = None

with tab1:
    samples = {
        "Select a real-world scam test case...": "",
        "🚨 Fake 'Digital Arrest' Police Threat": "CBI CYBER CELL NOTICE: An illegal parcel with 5 passports and MDMA drugs linked to your Aadhaar was seized at Mumbai Airport. Join Skype video call immediately or face arrest in 2 hours.",
        "💸 UPI Cashback / QR Trap": "Congrats! You won ₹12,500 PhonePe Cashback! Click link & enter your 4/6-digit UPI PIN to deposit into your bank account now: bit.ly/claim-upi",
        "🏦 Fake Bank KYC Suspension": "URGENT: Your SBI YONO account will be blocked today due to incomplete PAN KYC. Update immediately at http://sbi-kyc-verify.in.",
        "✅ Legitimate Bank Alert": "Alert: Rs 450.00 debited from A/c XX9102 on 12-12-26 to Zomato via UPI Ref 634910284. Not you? Call 18002586161."
    }
    choice = st.selectbox("Load test scenario:", list(samples.keys()))
    user_text = st.text_area("Paste suspicious text, link, or threat:", value=samples[choice], height=115)

with tab2:
    st.write("Upload a screenshot of a **fake UPI payment receipt, WhatsApp chat, or malicious QR code**.")
    uploaded_file = st.file_uploader("Upload Image (PNG, JPG, JPEG)", type=["png", "jpg", "jpeg"])
    if uploaded_file:
        uploaded_image = Image.open(uploaded_file)
        st.image(uploaded_image, caption="Visual Evidence Loaded", width=300)

with tab3:
    st.write("Upload a suspicious **WhatsApp voice note or recorded scam call** (MP3, WAV, OGG, M4A).")
    audio_file = st.file_uploader("Upload Audio Evidence", type=["mp3", "wav", "ogg", "m4a"])
    if audio_file:
        st.audio(audio_file)
        uploaded_audio = audio_file

if st.button("🚀 INITIATE FULL FORENSIC SCAN", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Enter your Gemini API Key in the left sidebar first!")
    elif not user_text.strip() and uploaded_image is None and uploaded_audio is None:
        st.warning("⚠️ Provide text, a screenshot, or an audio clip to analyze.")
    else:
        with st.spinner("Running Multi-Modal Forensics, Psychological Profiling & Honeypot Simulation..."):
            try:
                client = genai.Client(api_key=api_key)

                system_prompt = f"""
                You are an elite cyber-forensics, behavioral psychology, and digital fraud defense AI.
                Analyze the provided evidence (text, screenshot image, and/or voice recording) for scams (UPI fraud, Digital Arrest extortion, fake receipts, QR traps, phishing, voice impersonation).

                Return ONLY a valid JSON object with NO markdown formatting and this exact schema:
                {{
                    "risk_level": "HIGH RISK" or "MEDIUM RISK" or "LOW RISK",
                    "risk_score": <integer 0 to 100>,
                    "scam_category": "<e.g., Digital Arrest Extortion, UPI Collect Trap, Fake Receipt, Legitimate Alert>",
                    "triggers": {{
                        "Urgency": <0-100>,
                        "Greed_Reward": <0-100>,
                        "Fear_Authority": <0-100>,
                        "Fake_Trust": <0-100>,
                        "Secrecy_Isolation": <0-100>
                    }},
                    "forensic_findings": [
                        "<Specific technical, visual, or audio red flag 1>",
                        "<Specific technical, visual, or audio red flag 2>",
                        "<Specific technical, visual, or audio red flag 3>"
                    ],
                    "action_steps": [
                        "<Actionable safety step 1>",
                        "<Actionable safety step 2>"
                    ],
                    "honeypot_simulation": [
                        {{"sender": "AI Decoy", "message": "<Safe, slightly confused dummy reply designed to make the scammer reveal their fake link/UPI without giving real info>"}},
                        {{"sender": "Predicted Scammer Reply", "message": "<How the scammer typically escalates and exposes their true fraud mechanism>"}},
                        {{"sender": "Forensic Takeaway", "message": "<What this simulated exchange proves about the scammer's exact trap>"}}
                    ],
                    "family_alert": "<Short, reassuring WhatsApp warning card in {alert_lang} that a teen can forward to protect parents/grandparents from this exact scam>"
                }}
                """

                contents = [system_prompt]
                if user_text.strip():
                    contents.append(f"Text Evidence:\n{user_text}")
                if uploaded_image is not None:
                    contents.append("Visual Evidence (inspect fonts, alignment, UPI status, QR traps):")
                    contents.append(uploaded_image)
                if uploaded_audio is not None:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_audio.name.split('.')[-1]}") as tmp:
                        tmp.write(uploaded_audio.getvalue())
                        tmp_path = tmp.name
                    uploaded_gemini_audio = client.files.upload(file=tmp_path)
                    contents.append("Audio Evidence (inspect speaker tone, urgency, call-center background noise, impersonation):")
                    contents.append(uploaded_gemini_audio)

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=contents,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json"
                    )
                )

                data = json.loads(response.text)

                st.markdown("---")
                col1, col2, col3 = st.columns(3)
                risk = data["risk_level"]
                css_class = "risk-high" if "HIGH" in risk else ("risk-med" if "MEDIUM" in risk else "risk-low")
                emoji = "🔴" if "HIGH" in risk else ("🟡" if "MEDIUM" in risk else "🟢")

                with col1:
                    st.markdown(f'<div class="metric-card {css_class}"><h4>THREAT VERDICT</h4><h2>{emoji} {risk}</h2></div>', unsafe_allow_html=True)
                with col2:
                    st.markdown(f'<div class="metric-card"><h4>RISK INDEX</h4><h2>{data["risk_score"]}/100</h2></div>', unsafe_allow_html=True)
                with col3:
                    st.markdown(f'<div class="metric-card"><h4>ATTACK VECTOR</h4><h3>{data["scam_category"]}</h3></div>', unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)

                left_col, right_col = st.columns([1.2, 1])

                with left_col:
                    st.subheader("🔬 Multi-Modal Forensic Evidence")
                    for item in data["forensic_findings"]:
                        st.markdown(f"- {item}")

                    st.subheader("🛡️ Defense Protocol")
                    for step in data["action_steps"]:
                        st.markdown(f"- {step}")

                with right_col:
                    st.subheader("🧠 Psychological Trigger Radar")
                    triggers = data["triggers"]
                    categories = ["Urgency", "Greed / Reward", "Fear / Authority", "Fake Trust", "Secrecy"]
                    values = [
                        triggers.get("Urgency", 0),
                        triggers.get("Greed_Reward", 0),
                        triggers.get("Fear_Authority", 0),
                        triggers.get("Fake_Trust", 0),
                        triggers.get("Secrecy_Isolation", 0)
                    ]

