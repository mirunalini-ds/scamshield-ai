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
        background-color: #040711;
        background-image: 
            radial-gradient(circle at 12% 18%, rgba(56, 189, 248, 0.16) 0%, transparent 38%),
            radial-gradient(circle at 88% 82%, rgba(139, 92, 246, 0.16) 0%, transparent 38%),
            linear-gradient(rgba(56, 189, 248, 0.05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(56, 189, 248, 0.05) 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 32px 32px, 32px 32px;
        color: #e2e8f0;
    }
    section[data-testid="stSidebar"] {
        background-color: rgba(10, 15, 29, 0.95);
        border-right: 1px solid rgba(56, 189, 248, 0.25);
    }
    .glass-card {
        background: rgba(15, 23, 42, 0.82);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 14px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
        word-wrap: break-word;
        white-space: pre-wrap;
        line-height: 1.6;
    }
    .solution-card {
        background: rgba(6, 30, 48, 0.85);
        border-left: 5px solid #38bdf8;
        border-top: 1px solid rgba(56, 189, 248, 0.3);
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 14px;
        line-height: 1.6;
    }
    .verdict-critical {
        background: linear-gradient(135deg, rgba(69, 10, 10, 0.94), rgba(127, 29, 29, 0.72));
        border-left: 6px solid #ef4444;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 0 28px rgba(239, 68, 68, 0.25);
        margin-bottom: 14px;
    }
    .verdict-suspicious {
        background: linear-gradient(135deg, rgba(69, 26, 3, 0.94), rgba(120, 53, 15, 0.72));
        border-left: 6px solid #f59e0b;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 0 28px rgba(245, 158, 11, 0.25);
        margin-bottom: 14px;
    }
    .verdict-safe {
        background: linear-gradient(135deg, rgba(5, 46, 22, 0.94), rgba(20, 83, 45, 0.72));
        border-left: 6px solid #22c55e;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 0 28px rgba(34, 197, 94, 0.25);
        margin-bottom: 14px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        font-weight: 700;
        background: linear-gradient(90deg, #0284c7, #4f46e5);
        color: white;
        border: none;
        padding: 12px 18px;
        box-shadow: 0 4px 18px rgba(79, 70, 229, 0.45);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🛡️ ScamShield AI: Autonomous Cyber-Forensics & Fraud Defence")
st.caption("4-Engine Visual Telemetry • Kill-Chain Analysis • Real-World Incident Response Playbook")

api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", ""))

PRESET_TEXTS = {
    "Custom Input": "",
    "🚨 1. Fake 'Digital Arrest' Police Extortion": (
        "URGENT NOTICE: From Mumbai Cyber Crime Branch. An illegal parcel containing 5 fake passports and "
        "MDMA drugs booked under your Aadhaar number has been intercepted at customs. An arrest warrant is active. "
        "Stay on Skype video call immediately and do NOT inform family members or your bank accounts will be frozen."
    ),
    "💸 2. UPI Cashback / QR Collect PIN Trap": (
        "Congratulations! Your electricity bill cashback of ₹4,850 is approved. Click the link or scan the attached "
        "QR code and enter your 4/6-digit UPI PIN within 10 minutes to credit the amount directly to your bank account."
    ),
    "💼 3. Part-Time YouTube Like / Prepaid Task Scam": (
        "HR Manager: Earn ₹3,000 to ₹8,000 daily working from home! Simply like 3 YouTube videos and send screenshots "
        "on Telegram. Initial ₹150 bonus credited immediately. Deposit ₹2,000 in our VIP merchant task group to unlock ₹3,200 payout."
    ),
    "📦 4. Fake FedEx / Narcotics Parcel Scam": (
        "FedEx Express Alert: Your international package to Taiwan (AWB #8849201) is held by Narcotics Control Bureau "
        "due to prohibited items. Press 1 immediately to speak with a verification officer or face legal prosecution."
    ),
    "🏦 5. Fake Bank PAN/KYC Account Freeze Phishing": (
        "DEAR CUSTOMER, YOUR SBI YONO ACCOUNT WILL BE SUSPENDED TODAY DUE TO INCOMPLETE PAN KYC."
        "UPDATE IMMEDIATELY AT http://sbi-kyc-update-verify.in TO AVOID PERMANENT ACCOUNT BLOCK."
    ),
    "📲 6. Malicious APK Wedding Invite Spyware": (
        "Welcome! You are cordially invited to our family wedding ceremony. Download and install the digital invitation "
        "card app (Wedding_Invite_2026.apk) to view venue location and RSVP details."
    ),
    "🎙️ 7. AI Voice-Clone Family Emergency Scam": (
        "Transcript of frantic call: 'Mom/Dad, please don't tell anyone—I got into a minor accident and the police "
        "are holding my phone. Transfer ₹35,000 to this officer's UPI ID right now so they let me go before it goes on record!'"
    ),
    "⚡ 8. Fake Electricity Bill Disconnection Threat": (
        "Dear Consumer, Your electricity power supply will be disconnected tonight at 9:30 PM because your previous month "
        "bill was not updated. Immediately call our Electricity Officer at 98301-XXXXX and install QuickSupport app."
    ),
    "🎓 9. Fake MNC Job Offer / Security Deposit Scam": (
        "Congratulations! Your resume is shortlisted for Data Analyst at Infosys/TCS (CTC 9.5 LPA). Pay a refundable "
        "laptop & onboarding security deposit of ₹4,500 via UPI within 2 hours to release your official offer letter."
    ),
    "✅ 10. Legitimate Bank Alert (Control Benchmark)": (
        "Dear Customer, Rs. 1,250.00 has been debited from A/c XX4821 on 12-12-26 via UPI Ref 634910284. "
        "If not done by you, call 1800-258-6161 immediately to block your card. Never share OTP/PIN with anyone."
    ),
}

with st.sidebar:
    st.header("⚙️ SOC Command Center")
    if not api_key:
        api_key = st.text_input("Enter Gemini API Key", type="password")
    else:
        st.success("Gemini API Engine Online ✅")

    st.divider()
    st.subheader("📂 10 Real-World Dataset Cases")
    preset = st.selectbox("Select Real-World Scenario:", list(PRESET_TEXTS.keys()))
    st.caption("Includes 9 high-frequency real-world fraud vectors + 1 legitimate control benchmark.")

col1, col2 = st.columns([1.0, 1.2])

with col1:
    st.subheader("🔍 Evidence Ingestion")
    suspect_text = st.text_area(
        "Suspicious SMS, WhatsApp Message, Email, or Call Transcript:",
        value=PRESET_TEXTS[preset],
        height=175,
        placeholder="Paste suspicious message or pick any of the 10 scenarios on the left...",
    )
    uploaded_img = st.file_uploader(
        "Upload Visual Evidence (Fake UPI Receipt, QR Code, Phishing Screenshot):",
        type=["png", "jpg", "jpeg"],
    )
    if uploaded_img:
        st.image(Image.open(uploaded_img), caption="Visual Evidence Loaded", width=260)

        target_lang = st.selectbox(
        "Family Protection Alert Language:",
        ["English", "Tamil (தமிழ்)", "Hindi (हिंदी)", "Spanish", "French"],
    )
    scan_btn = st.button("🚀 Run Full 4-Graph Forensic & Solution Scan", type="primary")

if scan_btn:
    if not api_key:
        st.error("Please add your GEMINI_API_KEY in Streamlit Secrets or the sidebar.")
    elif not suspect_text.strip() and uploaded_img is None:
        st.warning("Please enter suspicious text or upload an image first.")
    else:
        with st.spinner("Executing multi-modal forensics, kill-chain mapping & incident response protocol..."):
            try:
                client = genai.Client(api_key=api_key)

                prompt = f"""
                You are an elite cyber-forensics, behavioral psychology, and incident-response AI analyst.
                Analyze the provided text and/or image for fraud, phishing, malware, social engineering, or visual forgery.
                Weigh actual dangerous action requests (asking for OTP, UPI PIN, APK installation, screen sharing, secrecy, urgent money transfer)
                much higher than mere urgent tone in legitimate bank alerts.

                Return ONLY valid JSON with this exact schema:
                {{
                  "verdict": "CRITICAL THREAT" | "SUSPICIOUS" | "SAFE",
                  "risk_score": <integer 0-100>,
                  "confidence_score": <integer 0-100>,
                  "scam_type": "<specific category>",
                  "forensic_summary": "<3-4 detailed sentences explaining exact technical & psychological mechanics>",
                  "indicators_of_compromise": ["<Extracted suspicious link, fake authority, payment trap, or requested credential 1>", "<IoC 2>", "<IoC 3>"],
                  "red_flags": ["<flag 1>", "<flag 2>", "<flag 3>", "<flag 4>"],
                  "reality_check": "<2 sentences contrasting how this message behaves vs. how genuine banks/police/companies actually operate>",
                  "solution_immediate": ["<Step 1: What to do in the next 60 seconds>", "<Step 2: Device/account isolation step>"],
                  "solution_verification": ["<Step 1: How to verify through official channels>", "<Step 2: Safe cross-check rule>"],
                  "solution_recovery": ["<Step 1: Emergency freeze/reporting e.g. India Cyber Helpline 1930 & cybercrime.gov.in or local bank fraud desk>", "<Step 2: Evidence preservation step>"],
                  "psychology_scores": {{
                    "Urgency": <integer 0-100>,
                    "Fear_Intimidation": <integer 0-100>,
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
                    st.subheader("📊 Executive Forensic Verdict")
                    verdict = result.get("verdict", "SUSPICIOUS")
                    risk_score = result.get("risk_score", 85)
                    conf = result.get("confidence_score", 90)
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
                            <h3>{verdict} (Risk: {risk_score}/100 | {conf}% Confidence)</h3>
                            <p><strong>Attack Vector:</strong> {scam_type}</p>
                            <p>{result.get("forensic_summary", "")}</p>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    g_tab1, g_tab2, g_tab3, g_tab4 = st.tabs(
                        [
                            "🎯 Threat Gauge",
                            "🧠 Psychology Radar",
                            "📊 Impact Breakdown",
                            "⛓️ Scam Kill-Chain",
                        ]
                    )

                    with g_tab1:
                        fig_gauge = go.Figure(
                            go.Indicator(
                                mode="gauge+number",
                                value=risk_score,
                                title={"text": "Overall Fraud Risk Index", "font": {"color": "#e2e8f0"}},
                                gauge={
                                    "axis": {"range":, "tickcolor": "#94a3b8"},
                                    "bar": {"color": "#38bdf8"},
                                    "bgcolor": "rgba(15, 23, 42, 0.6)",
                                    "steps": [
                                        {"range":, "color": "rgba(34, 197, 94, 0.35)"},
                                        {"range":, "color": "rgba(245, 158, 11, 0.35)"},
                                        {"range":, "color": "rgba(239, 68, 68, 0.45)"},
                                    ],
                                },
                            )
                        )
                        fig_gauge.update_layout(
                            height=280,
                            margin=dict(l=30, r=30, t=40, b=20),
                            paper_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="#e2e8f0"),
                        )
                        st.plotly_chart(fig_gauge, use_container_width=True)

                    with g_tab2:
                        scores = result.get("psychology_scores", {})
                        categories = ["Urgency", "Fear", "Authority", "Greed / Bait", "Secrecy"]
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
                            height=280,
                            margin=dict(l=40, r=40, t=25, b=25),
                            paper_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="#e2e8f0"),
                        )
                        st.plotly_chart(fig_radar, use_container_width=True)

                    with g_tab3:
                        r_dims = result.get("risk_dimensions", {})
                        bar_labels = ["Financial Loss", "Identity Theft", "Coercion", "Tech Deception"]
                        bar_vals = [
                            r_dims.get("Financial_Loss_Risk", 0),
                            r_dims.get("Identity_Data_Theft", 0),
                            r_dims.get("Psychological_Coercion", 0),
                            r_dims.get("Technical_Deception", 0),
                        ]
                        fig_bar = go.Figure(
                            data=[
                                go.Bar(
                                    x=bar_vals,
                                    y=bar_labels,
                                    orientation="h",
                                    marker_color=["#ef4444", "#f97316", "#eab308", "#38bdf8"],
                                    text=[f"{v}%" for v in bar_vals],
                                    textposition="auto",
                                )
                            ]
                        )
                        fig_bar.update_layout(
                            xaxis=dict(range=[0, 100], color="#94a3b8"),
                            yaxis=dict(autorange="reversed", color="#e2e8f0"),
                            height=280,
                            margin=dict(l=20, r=20, t=25, b=25),
                            paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(15, 23, 42, 0.6)",
                            font=dict(color="#e2e8f0"),
                        )
                        st.plotly_chart(fig_bar, use_container_width=True)

                    with g_tab4:
                        kc = result.get("kill_chain_stages", {})
                        fig_funnel = go.Figure(
                            go.Funnel(
                                y=[
                                    "1. Hook & Lure",
                                    "2. Panic & Isolation",
                                    "3. PIN / App Trap",
                                    "4. Direct Fund Drain",
                                ],
                                x=[
                                    kc.get("Stage_1_Hook_Lure", 0),
                                    kc.get("Stage_2_Panic_Isolation", 0),
                                    kc.get("Stage_3_Credential_App_Trap", 0),
                                    kc.get("Stage_4_Direct_Fund_Drain", 0),
                                ],
                                textinfo="value+percent initial",
                                marker={"color": ["#38bdf8", "#818cf8", "#f59e0b", "#ef4444"]},
                            )
                        )
                        fig_funnel.update_layout(
                            height=280,
                            margin=dict(l=20, r=20, t=25, b=25),
                            paper_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="#e2e8f0"),
                        )
                        st.plotly_chart(fig_funnel, use_container_width=True)

                st.divider()
                st.subheader("🔬 Deep Forensic Telemetry & Reality Check")
                t1, t2, t3 = st.columns(3)

                with t1:
                    st.markdown("**🚩 Detected Red Flags**")
                    for f in result.get("red_flags", []):
                        st.error(f"• {f}")

                with t2:
                    st.markdown("**🧬 Indicators of Compromise (IoCs)**")
                    for i in result.get("indicators_of_compromise", []):
                        st.warning(f"• {i}")

                with t3:
                    st.markdown("**⚖️ Real-World Protocol Check**")
                    st.info(result.get("reality_check", ""))

                st.subheader("🛡️ 3-Stage Real-World Defense & Recovery Playbook")
                s1, s2, s3 = st.columns(3)

                with s1:
                    st.markdown("**⚡ Stage 1: Next 60 Seconds**")
                    for idx, step in enumerate(result.get("solution_immediate", []), 1):
                        st.write(f"**{idx}.** {step}")

                with s2:
                    st.markdown("**✅ Stage 2: Safe Verification**")
                    for idx, step in enumerate(result.get("solution_verification", []), 1):
                        st.write(f"**{idx}.** {step}")

                with s3:
                    st.markdown("**🚨 Stage 3: Freeze & Report (Helpline 1930)**")
                    for idx, step in enumerate(result.get("solution_recovery", []), 1):
                        st.write(f"**{idx}.** {step}")

                st.divider()
