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
    .stApp {
        background-color: #050811;
        background-image: 
            radial-gradient(circle at 15% 15%, rgba(56, 189, 248, 0.14) 0%, transparent 40%),
            radial-gradient(circle at 85% 80%, rgba(99, 102, 241, 0.14) 0%, transparent 40%),
            linear-gradient(rgba(56, 189, 248, 0.05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(56, 189, 248, 0.05) 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 36px 36px, 36px 36px;
        color: #e2e8f0;
    }
    section[data-testid="stSidebar"] {
        background-color: rgba(11, 17, 32, 0.94);
        border-right: 1px solid rgba(56, 189, 248, 0.22);
    }
    .glass-card {
        background: rgba(15, 23, 42, 0.78);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 12px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
        word-wrap: break-word;
        white-space: pre-wrap;
        line-height: 1.55;
    }
    .verdict-critical {
        background: linear-gradient(135deg, rgba(69, 10, 10, 0.92), rgba(127, 29, 29, 0.7));
        border-left: 6px solid #ef4444;
        border-top: 1px solid rgba(239, 68, 68, 0.4);
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 0 25px rgba(239, 68, 68, 0.22);
        margin-bottom: 14px;
    }
    .verdict-suspicious {
        background: linear-gradient(135deg, rgba(69, 26, 3, 0.92), rgba(120, 53, 15, 0.7));
        border-left: 6px solid #f59e0b;
        border-top: 1px solid rgba(245, 158, 11, 0.4);
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 0 25px rgba(245, 158, 11, 0.22);
        margin-bottom: 14px;
    }
    .verdict-safe {
        background: linear-gradient(135deg, rgba(5, 46, 22, 0.92), rgba(20, 83, 45, 0.7));
        border-left: 6px solid #22c55e;
        border-top: 1px solid rgba(34, 197, 94, 0.4);
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 0 25px rgba(34, 197, 94, 0.22);
        margin-bottom: 14px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        font-weight: 700;
        letter-spacing: 0.4px;
        background: linear-gradient(90deg, #0284c7, #2563eb);
        color: white;
        border: none;
        padding: 10px 16px;
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.4);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🛡️ ScamShield AI: Autonomous Fraud Defence")
st.caption("Multi-Modal Cyber Forensics • Behavioral Threat Radar • Actionable Defense Protocol")

api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", ""))

PRESET_TEXTS = {
    "Custom Input": "",
    "🚨 Fake 'Digital Arrest' Police Threat": (
        "URGENT NOTICE: From Mumbai Cyber Crime Branch. An illegal parcel containing fake passports and "
        "MDMA drugs booked under your Aadhaar number has been intercepted at customs. An arrest warrant is active. "
        "Stay on Skype video call immediately and do NOT inform family members or your bank accounts will be frozen."
    ),
    "💸 Fake UPI Cashback / QR Collect Trap": (
        "Congratulations! Your electricity bill cashback of ₹4,850 is approved. Click the link or scan the attached "
        "QR code and enter your 4/6-digit UPI PIN within 10 minutes to credit the amount directly to your bank account."
    ),
    "💼 Part-Time YouTube Like / Prepaid Task Scam": (
        "HR Manager: Earn ₹3,000 to ₹8,000 daily working from home! Simply like 3 YouTube videos and send screenshots "
        "on Telegram. Initial ₹150 bonus credited immediately. Join our VIP merchant task group to unlock higher payouts."
    ),
    "📦 Fake FedEx / Customs Drug Parcel Scam": (
        "FedEx Express Alert: Your international package to Taiwan (AWB #8849201) is held by Narcotics Control Bureau "
        "due to prohibited items. Press 1 immediately to speak with a verification officer or face legal prosecution."
    ),
    "🏦 Fake Bank KYC Suspension Phishing": (
        "DEAR CUSTOMER, YOUR SBI YONO ACCOUNT WILL BE SUSPENDED TODAY DUE TO INCOMPLETE PAN KYC. "
        "UPDATE IMMEDIATELY AT http://sbi-kyc-update-verify.in TO AVOID PERMANENT ACCOUNT BLOCK."
    ),
    "📲 Malicious APK Wedding / Delivery File": (
        "Welcome! You are cordially invited to our family wedding ceremony. Download and install the digital invitation "
        "card app (Wedding_Invite_2026.apk) to view venue location and RSVP details."
    ),
    "🎙️ AI Voice-Clone Family Emergency Scam": (
        "Transcript of frantic call: 'Mom/Dad, please don't tell anyone—I got into a minor accident and the police "
        "are holding my phone. Transfer ₹35,000 to this officer's UPI ID right now so they let me go before it goes on record!'"
    ),
    "✅ Legitimate Bank Alert (Control Test)": (
        "Dear Customer, Rs. 1,250.00 has been debited from A/c XX4821 on 12-12-26 via UPI Ref 634910284. "
        "If not done by you, call 1800-258-6161 immediately to block your card. Never share OTP/PIN with anyone."
    ),
}

with st.sidebar:
    st.header("⚙️ SOC Forensic Engine")
    if not api_key:
        api_key = st.text_input("Enter Gemini API Key", type="password")
    else:
        st.success("Gemini API Key Active ✅")

    st.divider()
    st.subheader("⚡ 8 Real-World Test Scenarios")
    preset = st.selectbox("Select Scenario Dataset:", list(PRESET_TEXTS.keys()))
    st.info("💡 Try both high-risk scams and the Legitimate Bank Alert control test.")

col1, col2 = st.columns([1.05, 1.15])

with col1:
    st.subheader("🔍 Submit Threat Evidence")
    suspect_text = st.text_area(
        "Suspicious SMS, WhatsApp Message, Email, or Call Transcript:",
        value=PRESET_TEXTS[preset],
        height=180,
        placeholder="Paste suspicious text here or pick a scenario from the left sidebar...",
    )
    uploaded_img = st.file_uploader(
        "Optional Visual Evidence (Fake UPI Receipt, QR Code, Phishing Screenshot):",
        type=["png", "jpg", "jpeg"],
    )
    if uploaded_img:
        st.image(Image.open(uploaded_img), caption="Uploaded Visual Evidence", width=260)

    target_lang = st.selectbox(
        "Family Protection Card Language:",
        ["English", "Tamil (தமிழ்)", "Hindi (हिंदी)", "Spanish", "French"],
    )
    scan_btn = st.button("🚀 Run Full Forensic & Behavioral Scan", type="primary")

if scan_btn:
    if not api_key:
        st.error("Please add your GEMINI_API_KEY in Streamlit Secrets or the sidebar.")
    elif not suspect_text.strip() and uploaded_img is None:
        st.warning("Please enter suspicious text or upload an image first.")
    else:
        with st.spinner("Running deep linguistic forensics, risk scoring & defense protocol generation..."):
            try:
                client = genai.Client(api_key=api_key)

                prompt = f"""
                You are an elite cyber-forensics, behavioral psychology, and fraud incident-response AI analyst.
                Analyze the provided text and/or image for fraud, phishing, malware, social engineering, or visual forgery.
                Weigh actual dangerous action requests (asking for OTP, UPI PIN, APK installation, screen sharing, secrecy, urgent money transfer)
                much higher than mere urgent tone in legitimate bank alerts.

                Return ONLY valid JSON with this exact schema:
                {{
                  "verdict": "CRITICAL THREAT" | "SUSPICIOUS" | "SAFE",
                  "confidence_score": <integer 0-100>,
                  "scam_type": "<specific category>",
                  "forensic_summary": "<3-4 detailed sentences explaining the exact technical & behavioral mechanics of this message>",
                  "red_flags": ["<specific flag 1>", "<specific flag 2>", "<specific flag 3>", "<specific flag 4>"],
                  "solution_steps": [
                    "<Immediate Action 1: What to do right now>",
                    "<Verification Step 2: How to verify safely via official channels>",
                    "<Reporting / Containment Step 3: Official helpline e.g. 1930 / cybercrime.gov.in or device action>"
                  ],
                  "psychology_scores": {{
                    "Urgency": <integer 0-100>,
                    "Fear_Intimidation": <integer 0-100>,
                    "Authority_Impersonation": <integer 0-100>,
                    "Greed_Reward_Bait": <integer 0-100>,
                    "Secrecy_Isolation": <integer 0-100>
                  }},
                  "risk_dimensions": {{
                    "Financial_Loss_Risk": <integer 0-100>,
                    "Identity_Data_Theft": <integer 0-100>,
                    "Psychological_Coercion": <integer 0-100>,
                    "Technical_Deception": <integer 0-100>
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
                    st.subheader("📊 Forensic Verdict & Deep Analysis")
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
                            <h3>{verdict} — {conf}% Confidence</h3>
                            <p><strong>Attack Vector:</strong> {scam_type}</p>
                            <p>{result.get("forensic_summary", "")}</p>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    chart_tab1, chart_tab2 = st.tabs(
                        ["🧠 Psychological Radar", "📈 Threat Impact Breakdown"]
                    )

                    with chart_tab1:
                        scores = result.get("psychology_scores", {})
                        categories = [
                            "Urgency",
                            "Fear & Intimidation",
                            "Authority",
                            "Greed / Bait",
                            "Secrecy",
                        ]
                        values = [
                            scores.get("Urgency", 0),
                            scores.get("Fear_Intimidation", 0),
                            scores.get("Authority_Impersonation", 0),
                            scores.get("Greed_Reward_Bait", 0),
                            scores.get("Secrecy_Isolation", 0),
                        ]

                        fig_radar = go.Figure(
                            data=go.Scatterpolar(
                                r=values + [values[0]],
                                theta=categories + [categories[0]],
                                fill="toself",
                                line=dict(color="#38bdf8", width=2.5),
                                fillcolor="rgba(56, 189, 248, 0.28)",
                            )
                        )
                        fig_radar.update_layout(
                            polar=dict(
                                bgcolor="rgba(15, 23, 42, 0.6)",
                                radialaxis=dict(visible=True, range=[0, 100], color="#94a3b8"),
                                angularaxis=dict(color="#e2e8f0"),
                            ),
                            showlegend=False,
                            height=300,
                            margin=dict(l=40, r=40, t=25, b=25),
                            paper_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="#e2e8f0"),
                        )
                        st.plotly_chart(fig_radar, use_container_width=True)

                    with chart_tab2:
                        r_dims = result.get("risk_dimensions", {})
                        bar_labels = [
                            "Financial Loss",
                            "Identity / Data Theft",
                            "Psychological Coercion",
                            "Technical Deception",
                        ]
                        bar_vals = [
                            r_dims.get("Financial_Loss_Risk", 0),
                            r_dims.get("Identity_Data_Theft", 0),
                            r_dims.get("Psychological_Coercion", 0),
                            r_dims.get("Technical_Deception", 0),
                        ]
                        bar_colors = ["#ef4444", "#f97316", "#eab308", "#38bdf8"]

                        fig_bar = go.Figure(
                            data=[
                                go.Bar(
                                    x=bar_vals,
                                    y=bar_labels,
                                    orientation="h",
                                    marker_color=bar_colors,
                                    text=[f"{v}%" for v in bar_vals],
                                    textposition="auto",
                                )
                            ]
                        )
                        fig_bar.update_layout(
                            xaxis=dict(range=[0, 100], title="Severity Score (0-100)", color="#94a3b8"),
                            yaxis=dict(autorange="reversed", color="#e2e8f0"),
                            height=300,
                            margin=dict(l=20, r=20, t=25, b=25),
                            paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(15, 23, 42, 0.6)",
                            font=dict(color="#e2e8f0"),
                        )
                        st.plotly_chart(fig_bar, use_container_width=True)

                st.divider()
                c1, c2 = st.columns(2)

                with c1:
                    st.subheader("🚩 Forensic Red Flags")
                    flags_list = "".join([f"<li>{f}</li>" for f in result.get("red_flags", [])])
                    st.markdown(f'<div class="glass-card"><ul>{flags_list}</ul></div>', unsafe_allow_html=True)

                with c2:
                    st.subheader("🛡️ Actionable Defense & Solution Protocol")
                    sol_list = "".join([f"<li>{s}</li>" for s in result.get("solution_steps", [])])
                    st.markdown(f'<div class="glass-card"><ol>{sol_list}</ol></div>', unsafe_allow_html=True)

                c3, c4 = st.columns(2)

                with c3:
                    st.subheader("🍯 AI Honeypot Counter-Reply")
                    st.markdown(
                        f'<div class="glass-card"><strong>Safe Stalling Reply:</strong><br><br>{result.get("honeypot_reply", "")}</div>',
                        unsafe_allow_html=True,
                    )

                with c4:
                    st.subheader(f"👨‍👩‍👧 Family Protection Card ({target_lang})")
                    st.markdown(
                        f'<div class="glass-card"><strong>Share on WhatsApp:</strong><br><br>{result.get("family_alert_card", "")}</div>',
                        unsafe_allow_html=True,
                    )

            except Exception as e:
                st.error(f"Forensic scan error: {e}")
