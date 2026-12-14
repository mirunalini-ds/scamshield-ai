import json
import os
from PIL import Image
import plotly.graph_objects as go
import streamlit as st
from google import genai
from google.genai import types
from data import CSS_STYLE, PRESET_TEXTS

st.set_page_config(page_title="ScamShield AI | Autonomous Fraud Defence", page_icon="🛡️", layout="wide")
st.markdown(CSS_STYLE, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🛡️ ScamShield AI")
    st.caption("Neuro-Forensic Security Hub")
    st.divider()
    api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", ""))
    if not api_key:
        api_key = st.text_input("Gemini API Key", type="password")
    else:
        st.success("Neural Engine Online")

    st.markdown("#### Quick Scenarios")
    preset = st.selectbox("Dataset Preset", list(PRESET_TEXTS.keys()))
    target_lang = st.selectbox("Family Alert Language", ["English", "Tamil (தமிழ்)", "Hindi (हिंदी)", "Spanish", "French"])

st.markdown('<div class="neuro-badge"><span class="neuro-dot"></span>SCAMSHIELD NEURAL ENGINE • LIVE PROTECTION</div>', unsafe_allow_html=True)
st.markdown("## Welcome back, Defender 👋")
st.caption("Real-time multi-modal fraud forensics, behavioral radar telemetry, and automated incident response.")

left_col, right_col = st.columns([1.0, 1.4], gap="large")

with left_col:
    with st.container(border=True):
        st.markdown("#### 🔍 Evidence Ingestion")
        suspect_text = st.text_area(
            "Message, Transcript, or URL",
            value=PRESET_TEXTS[preset],
            height=165,
            placeholder="Paste suspicious SMS, WhatsApp text, or call transcript...",
        )
        uploaded_img = st.file_uploader("Upload Receipt / QR / Phishing Screenshot", type=["png", "jpg", "jpeg"])
        if uploaded_img is not None:
            st.image(Image.open(uploaded_img), caption="Visual Evidence", width=240)
        scan_btn = st.button("✨ Run Autonomous Forensic Scan", type="primary")

result = None
if scan_btn:
    if not api_key:
        st.error("Please configure GEMINI_API_KEY in Streamlit Secrets or the sidebar.")
    elif not suspect_text.strip() and uploaded_img is None:
        st.warning("Please enter suspicious text or upload an image first.")
    else:
        with st.spinner("Analyzing behavioral patterns, kill-chain stages & defense protocols..."):
            try:
                client = genai.Client(api_key=api_key)
                prompt = (
                    "You are an elite cyber-forensics and fraud incident-response AI analyst. Analyze the text/image for fraud, phishing, malware, or social engineering. "
                    "Weigh dangerous action requests (OTP, UPI PIN, APK install, screen sharing, secrecy, urgent money transfer) higher than urgent tone in legitimate bank alerts. "
                    "Return ONLY valid JSON with keys: verdict ('CRITICAL THREAT'|'SUSPICIOUS'|'SAFE'), risk_score (0-100), confidence_score (0-100), scam_type, forensic_summary (3 sentences), "
                    "indicators_of_compromise (list of 3 strings), red_flags (list of 4 strings), reality_check (2 sentences), "
                    "solution_immediate (list of 2 next-60-second actions), solution_verification (list of 2 verification steps), "
                    "solution_recovery (list of 2 freeze/reporting steps mentioning Helpline 1930 & cybercrime.gov.in), "
                    "psychology_scores (dict: Urgency, Fear_Intimidation, Authority_Impersonation, Greed_Reward_Bait, Secrecy_Isolation 0-100), "
                    "risk_dimensions (dict: Financial_Loss_Risk, Identity_Data_Theft, Psychological_Coercion, Technical_Deception 0-100), "
                    "kill_chain_stages (dict: Stage_1_Hook_Lure, Stage_2_Panic_Isolation, Stage_3_Credential_App_Trap, Stage_4_Direct_Fund_Drain 0-100), "
                    f"honeypot_reply (safe stalling reply), family_alert_card (warm warning message in {target_lang} for WhatsApp)."
                )
                contents = [prompt]
                if suspect_text.strip():
                    contents.append(f"SUSPICIOUS TEXT:\n{suspect_text}")
                if uploaded_img is not None:
                    contents.append(Image.open(uploaded_img))

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                    config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2),
                )
                result = json.loads(response.text)
            except Exception as e:
                st.error(f"Forensic scan error: {e}")

if result is None:
    result = {
        "verdict": "READY TO SCAN",
        "risk_score": 94,
        "confidence_score": 99,
        "scam_type": "Digital Arrest Extortion",
        "forensic_summary": "Click 'Run Autonomous Forensic Scan' on the left to analyze any suspicious message, call transcript, or payment screenshot in real time with Gemini AI.",
        "indicators_of_compromise": ["Fake Law Enforcement Impersonation", "Skype Video Coercion", "Secrecy & Account Freeze Threat"],
        "red_flags": ["Impersonates Mumbai Cyber Crime Branch", "Demands isolation from family members", "Threatens immediate Aadhaar/bank freeze", "Uses Skype instead of official legal notice"],
        "reality_check": "Indian police and cybercrime agencies never conduct arrests over Skype/WhatsApp video calls or demand money to cancel warrants.",
        "solution_immediate": ["Disconnect the call immediately and block the sender.", "Do not share Aadhaar, OTP, or bank details."],
        "solution_verification": ["Verify independently via official police station numbers.", "Discuss the message openly with family members."],
        "solution_recovery": ["Call National Cyber Crime Helpline 1930 immediately.", "Report evidence on cybercrime.gov.in."],
        "psychology_scores": {"Urgency": 92, "Fear_Intimidation": 96, "Authority_Impersonation": 95, "Greed_Reward_Bait": 10, "Secrecy_Isolation": 90},
        "risk_dimensions": {"Financial_Loss_Risk": 95, "Identity_Data_Theft": 85, "Psychological_Coercion": 98, "Technical_Deception": 78},
        "kill_chain_stages": {"Stage_1_Hook_Lure": 100, "Stage_2_Panic_Isolation": 92, "Stage_3_Credential_App_Trap": 84, "Stage_4_Direct_Fund_Drain": 76},
        "honeypot_reply": "I am currently at my local police station with an inspector—please share your badge number so he can verify this call.",
        "family_alert_card": "⚠️ FAMILY ALERT: Police NEVER arrest people on Skype or WhatsApp video calls. If someone threatens to freeze your bank account over a fake parcel, hang up immediately and call 1930.",
    }

verdict = result.get("verdict", "SUSPICIOUS")
risk_score = result.get("risk_score", 85)
conf = result.get("confidence_score", 90)
red_flags = result.get("red_flags", [])

with right_col:
    m1, m2, m3 = st.columns(3)
    m1.metric("Fraud Risk Index", f"{risk_score}/100", verdict)
    m2.metric("AI Confidence", f"{conf}%", "Neural Verified")
    m3.metric("Red Flags", f"{len(red_flags)} Active", result.get("scam_type", "Threat")[:20])

    with st.container(border=True):
        st.markdown("#### 📊 Visual Threat Telemetry")
        g1, g2, g3, g4 = st.tabs(["🎯 Risk Gauge", "🧠 Psychology Radar", "📊 Impact", "⛓️ Kill-Chain"])

        with g1:
            fig_g = go.Figure(go.Indicator(
                mode="gauge+number",
                value=risk_score,
                gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#6366F1"}, "bgcolor": "#070B1A"},
            ))
            fig_g.update_layout(height=255, margin=dict(l=20, r=20, t=25, b=10), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#F8FAFC"))
            st.plotly_chart(fig_g, use_container_width=True)

        with g2:
            ps = result.get("psychology_scores", {})
            cats = ["Urgency", "Fear", "Authority", "Greed", "Secrecy"]
            vals = [ps.get("Urgency", 0), ps.get("Fear_Intimidation", 0), ps.get("Authority_Impersonation", 0), ps.get("Greed_Reward_Bait", 0), ps.get("Secrecy_Isolation", 0)]
            fig_r = go.Figure(go.Scatterpolar(r=vals + [vals[0]], theta=cats + [cats[0]], fill="toself", line=dict(color="#818CF8", width=2.5), fillcolor="rgba(99, 102, 241, 0.3)"))
            fig_r.update_layout(polar=dict(bgcolor="#070B1A", radialaxis=dict(visible=True, range=[0, 100])), showlegend=False, height=255, margin=dict(l=35, r=35, t=20, b=15), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#F8FAFC"))
            st.plotly_chart(fig_r, use_container_width=True)

        with g3:
            rd = result.get("risk_dimensions", {})
            fig_b = go.Figure(go.Bar(
                x=[rd.get("Financial_Loss_Risk", 0), rd.get("Identity_Data_Theft", 0), rd.get("Psychological_Coercion", 0), rd.get("Technical_Deception", 0)],
                y=["Financial Loss", "Identity Theft", "Coercion", "Tech Deception"],
                orientation="h",
                marker_color=["#EF4444", "#F59E0B", "#818CF8", "#38BDF8"],
            ))
            fig_b.update_layout(xaxis=dict(range=[0, 100]), yaxis=dict(autorange="reversed"), height=255, margin=dict(l=15, r=15, t=20, b=15), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#070B1A", font=dict(color="#F8FAFC"))
            st.plotly_chart(fig_b, use_container_width=True)

        with g4:
            kc = result.get("kill_chain_stages", {})
            fig_f = go.Figure(go.Funnel(
                y=["1. Hook & Lure", "2. Panic & Isolation", "3. PIN / App Trap", "4. Direct Fund Drain"],
                x=[kc.get("Stage_1_Hook_Lure", 0), kc.get("Stage_2_Panic_Isolation", 0), kc.get("Stage_3_Credential_App_Trap", 0), kc.get("Stage_4_Direct_Fund_Drain", 0)],
                marker={"color": ["#6366F1", "#818CF8", "#F59E0B", "#EF4444"]},
            ))
            fig_f.update_layout(height=255, margin=dict(l=15, r=15, t=20, b=15), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#F8FAFC"))
            st.plotly_chart(fig_f, use_container_width=True)
with left_col:
    with st.container(border=True):
        st.markdown("#### ✨ AI Forensic Co-Pilot")
        if "CRITICAL" in verdict.upper():
            st.error(f"**{verdict}** — {result.get('scam_type', '')}")
        elif "SAFE" in verdict.upper():
            st.success(f"**{verdict}** — {result.get('scam_type', '')}")
        else:
            st.info(f"**{verdict}** — {result.get('scam_type', '')}")
        st.write(result.get("forensic_summary", ""))
        st.caption(f"Protocol Check: {result.get('reality_check', '')}")

st.markdown("### 🛡️ Real-World Defense & Recovery Bento")
b1, b2, b3 = st.columns(3, gap="medium")

with b1:
    with st.container(border=True):
        st.markdown("#### 🚩 Red Flags & IoCs")
        for flag in red_flags:
            st.write(f"• {flag}")
        for ioc in result.get("indicators_of_compromise", []):
            st.caption(f"IoC: {ioc}")

with b2:
    with st.container(border=True):
        st.markdown("#### ⚡ 3-Stage Action Playbook")
        st.caption("1. Next 60 Seconds")
        for step in result.get("solution_immediate", []):
            st.write(f"• {step}")
        st.caption("2. Safe Verification")
        for step in result.get("solution_verification", []):
            st.write(f"• {step}")
        st.caption("3. Freeze & Report (1930)")
        for step in result.get("solution_recovery", []):
            st.write(f"• {step}")

with b3:
    with st.container(border=True):
        st.markdown("#### 👨‍👩‍👧 Protection & Honeypot")
        st.caption(f"WhatsApp Alert ({target_lang})")
        st.success(result.get("family_alert_card", ""))
        st.caption("Safe Stalling Reply")
        st.info(result.get("honeypot_reply", ""))
