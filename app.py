import json
import os
from PIL import Image
import plotly.graph_objects as go
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="ScamShield AI | Autonomous Fraud Defence",
    page_icon="🛡️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .main {background-color: #0b0f19; color: #e2e8f0;}
    .stButton>button {width: 100%; border-radius: 8px; font-weight: 600;}
    .verdict-critical {background-color: #450a0a; border-left: 6px solid #ef4444; padding: 16px; border-radius: 8px;}
    .verdict-suspicious {background-color: #451a03; border-left: 6px solid #f59e0b; padding: 16px; border-radius: 8px;}
    .verdict-safe {background-color: #052e16; border-left: 6px solid #22c55e; padding: 16px; border-radius: 8px;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🛡️ ScamShield AI: Autonomous Fraud Defence")
st.caption("Multi-Modal Cyber Forensics • Psychological Manipulation Radar • AI Honeypot Simulator")

api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", ""))

with st.sidebar:
    st.header("⚙️ Forensic Engine")
    if not api_key:
        api_key = st.text_input("Enter Gemini API Key", type="password")
    else:
        st.success("Gemini API Key Loaded ✅")

    st.divider()
    st.subheader("⚡ 1-Click Test Scenarios")
    preset = st.selectbox(
        "Load Sample Threat:",
        [
            "Custom Input",
            "Fake 'Digital Arrest' Police Threat",
            "Fake UPI Refund / QR Scam",
            "Legitimate Bank Alert (Control Test)",
        ],
    )

PRESET_TEXTS = {
    "Custom Input": "",
    "Fake 'Digital Arrest' Police Threat": (
        "URGENT NOTICE: From Mumbai Cyber Crime Branch. An illegal parcel containing fake passports and "
        "drugs booked under your Aadhaar number has been intercepted at customs. An arrest warrant is active. "
        "Stay on Skype video call immediately and do NOT inform family members or your bank accounts will be frozen."
    ),
    "Fake UPI Refund / QR Scam": (
        "Congratulations! Your electricity bill cashback of ₹4,850 is approved. Click the link or scan the attached "
        "QR code and enter your UPI PIN within 10 minutes to credit the amount directly to your account."
    ),
    "Legitimate Bank Alert (Control Test)": (
        "Dear Customer, Rs. 1,250.00 has been debited from A/c XX4821 on 12-12-26 via UPI. "
        "If not done by you, call 1800-258-6161 immediately to block your card. Never share OTP/PIN with anyone."
    ),
}

col1, col2 = st.columns([1.1, 1])

with col1:
    st.subheader("🔍 Submit Evidence for Forensic Scan")
    suspect_text = st.text_area(
        "Paste Suspicious SMS, WhatsApp Message, Email, or Call Transcript:",
        value=PRESET_TEXTS[preset],
        height=170,
        placeholder="Paste suspicious text here...",
    )
    uploaded_img = st.file_uploader(
        "Upload Screenshot (Fake UPI Receipt, Phishing Page, Threat Notice):",
        type=["png", "jpg", "jpeg"],
    )
    target_lang = st.selectbox(
        "Family Protection Card Language:",
        ["English", "Tamil", "Hindi", "Spanish", "French"],
    )
    scan_btn = st.button("🚀 Run Autonomous Forensic Scan", type="primary")

if scan_btn:
    if not api_key:
        st.error("Please add your GEMINI_API_KEY in Streamlit Secrets or the sidebar.")
    elif not suspect_text.strip() and uploaded_img is None:
        st.warning("Please enter suspicious text or upload an image first.")
    else:
        with st.spinner("Analyzing social engineering patterns & visual artifacts..."):
            try:
                client = genai.Client(api_key=api_key)

                prompt = f"""
                You are an elite cyber-forensics and behavioral psychology AI analyst.
                Analyze the provided text and/or image for fraud, phishing, social engineering, or visual forgery.
                Weigh actual dangerous action requests (asking for OTP, UPI PIN, screen sharing, secrecy, urgent money transfer)
                much higher than mere urgent tone in legitimate bank alerts.

                Return ONLY valid JSON with this exact schema:
                {{
                  "verdict": "CRITICAL THREAT" | "SUSPICIOUS" | "SAFE",
                  "confidence_score": <integer 0-100>,
                  "scam_type": "<short category>",
                  "forensic_summary": "<2-3 clear sentences explaining the findings>",
                  "red_flags": ["<flag 1>", "<flag 2>", "<flag 3>"],
                  "psychology_scores": {{
                    "Urgency": <integer 0-100>,
                    "Fear_Intimidation": <integer 0-100>,
                    "Authority_Impersonation": <integer 0-100>,
                    "Greed_Reward_Bait": <integer 0-100>,
                    "Secrecy_Isolation": <integer 0-100>
                  }},
                  "honeypot_reply": "<A safe, clever, non-identifying reply designed to stall the scammer and waste their time>",
                  "family_alert_card": "<A clear, warm, jargon-free warning message in {target_lang} that the user can copy-paste to WhatsApp to protect parents or grandparents>"
                }}
                """

                contents = [prompt]
                if suspect_text.strip():
                    contents.append(f"SUSPICIOUS TEXT:\n{suspect_text}")
                if uploaded_img is not None:
                    img = Image.open(uploaded_img)
                    contents.append(img)

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        temperature=0.2,
                    ),
                )

                result = json.loads(response.text)

                with col2:
                    st.subheader("📊 Forensic Verdict & Manipulation Radar")
                    verdict = result.get("verdict", "SUSPICIOUS")
                    conf = result.get("confidence_score", 85)
                    scam_type = result.get("scam_type", "Unknown Threat")

                    css_class = (
                        "verdict-critical"
                        if "CRITICAL" in verdict.upper()
                        else "verdict-safe"
                        if "SAFE" in verdict.upper()
                        else "verdict-suspicious"
                    )

                    st.markdown(
                        f"""
                        <div class="{css_class}">
                            <h3>{verdict} ({conf}% Confidence)</h3>
                            <p><strong>Classification:</strong> {scam_type}</p>
                            <p>{result.get("forensic_summary", "")}</p>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    scores = result.get("psychology_scores", {})
                    categories = [
                        "Urgency",
                        "Fear & Intimidation",
                        "Authority Impersonation",
                        "Greed / Reward Bait",
                        "Secrecy & Isolation",
                    ]
                    values = [
                        scores.get("Urgency", 0),
                        scores.get("Fear_Intimidation", 0),
                        scores.get("Authority_Impersonation", 0),
                        scores.get("Greed_Reward_Bait", 0),
                        scores.get("Secrecy_Isolation", 0),
                    ]

                    fig = go.Figure(
                        data=go.Scatterpolar(
                            r=values + [values[0]],
                            theta=categories + [categories[0]],
                            fill="toself",
                            line_color="#38bdf8",
                            fillcolor="rgba(56, 189, 248, 0.3)",
                        )
                    )
                    fig.update_layout(
                        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                        showlegend=False,
                        height=320,
                        margin=dict(l=40, r=40, t=30, b=30),
                        paper_bgcolor="rgba(0,0,0,0)",
                        font=dict(color="#e2e8f0"),
                    )
                    st.plotly_chart(fig, use_container_width=True)

                st.divider()
                c1, c2, c3 = st.columns(3)

                with c1:
                    st.subheader("🚩 Detected Red Flags")
                    for flag in result.get("red_flags", []):
                        st.markdown(f"- {flag}")

                with c2:
                    st.subheader("🍯 AI Honeypot Counter-Reply")
                    st.info("Safe stalling response to waste scammer time without sharing real info:")
                    st.code(result.get("honeypot_reply", ""), language="text")

                with c3:
                    st.subheader(f"👨‍👩‍👧 Family Protection Card ({target_lang})")
                    st.success("Copy & share on WhatsApp to protect loved ones:")
                    st.code(result.get("family_alert_card", ""), language="text")

            except Exception as e:
                st.error(f"Forensic scan error: {e}")
