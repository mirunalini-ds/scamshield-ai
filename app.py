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

st.title("🛡️ ScamShield AI: Autonomous Cyber-Forensics & Fraud Defence")
st.caption("4-Engine Visual Telemetry • Kill-Chain Analysis • Real-World Incident Response Playbook")

api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", ""))

with st.sidebar:
    st.header("⚙️ SOC Command Center")
    if not api_key:
        api_key = st.text_input("Enter Gemini API Key", type="password")
    else:
        st.success("Gemini API Engine Online ✅")
    st.divider()
    st.subheader("📂 10 Real-World Dataset Cases")
    preset = st.selectbox("Select Real-World Scenario:", list(PRESET_TEXTS.keys()))

col1, col2 = st.columns([1.0, 1.2])

with col1:
    st.subheader("🔍 Evidence Ingestion")
    suspect_text = st.text_area("Suspicious SMS, WhatsApp, Email, or Call Transcript:", value=PRESET_TEXTS[preset], height=175)
    uploaded_img = st.file_uploader("Upload Visual Evidence (Receipt, QR Code, Screenshot):", type=["png", "jpg", "jpeg"])
    if uploaded_img is not None:
        st.image(Image.open(uploaded_img), caption="Visual Evidence Loaded", width=260)
    target_lang = st.selectbox("Family Protection Alert Language:", ["English", "Tamil (தமிழ்)", "Hindi (हिंदी)", "Spanish", "French"])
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
                prompt = (
                    "You are an elite cyber-forensics and fraud incident-response AI analyst. Analyze the text/image for fraud, phishing, malware, or social engineering. "
                    "Weigh dangerous action requests (OTP, UPI PIN, APK install, screen sharing, secrecy, urgent money transfer) higher than urgent tone in legitimate bank alerts. "
                    "Return ONLY valid JSON with keys: verdict ('CRITICAL THREAT'|'SUSPICIOUS'|'SAFE'), risk_score (0-100), confidence_score (0-100), scam_type, forensic_summary (3-4 sentences), "
                    "indicators_of_compromise (list of 3 strings), red_flags (list of 4 strings), reality_check (2 sentences comparing scam vs real protocol), "
                    "solution_immediate (list of 2 next-60-second actions), solution_verification (list of 2 safe verification steps), "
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

                with col2:
                    st.subheader("📊 Executive Forensic Verdict")
                    verdict = result.get("verdict", "SUSPICIOUS")
                    risk_score = result.get("risk_score", 85)
                    conf = result.get("confidence_score", 90)
                    header = f"**{verdict}** — Risk Score: **{risk_score}/100** | Confidence: **{conf}%** | Vector: **{result.get('scam_type', 'Unknown')}**"
                    if "CRITICAL" in verdict.upper():
                        st.error(header)
                    elif "SAFE" in verdict.upper():
                        st.success(header)
                    else:
                        st.warning(header)
                    st.write(result.get("forensic_summary", ""))

                    g1, g2, g3, g4 = st.tabs(["🎯 Threat Gauge", "🧠 Psychology Radar", "📊 Impact Breakdown", "⛓️ Scam Kill-Chain"])

                    with g1:
                        fig_g = go.Figure(go.Indicator(mode="gauge+number", value=risk_score, title={"text": "Fraud Risk Index"}, gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#38bdf8"}}))
                        fig_g.update_layout(height=270, margin=dict(l=25, r=25, t=40, b=15), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
                        st.plotly_chart(fig_g, use_container_width=True)

                    with g2:
                        ps = result.get("psychology_scores", {})
                        cats = ["Urgency", "Fear", "Authority", "Greed", "Secrecy"]
                        vals = [ps.get("Urgency", 0), ps.get("Fear_Intimidation", 0), ps.get("Authority_Impersonation", 0), ps.get("Greed_Reward_Bait", 0), ps.get("Secrecy_Isolation", 0)]
                        fig_r = go.Figure(go.Scatterpolar(r=vals + [vals[0]], theta=cats + [cats[0]], fill="toself", line=dict(color="#38bdf8")))
                        fig_r.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])), showlegend=False, height=270, margin=dict(l=35, r=35, t=25, b=20), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
                        st.plotly_chart(fig_r, use_container_width=True)

                    with g3:
                        rd = result.get("risk_dimensions", {})
                        fig_b = go.Figure(go.Bar(x=[rd.get("Financial_Loss_Risk", 0), rd.get("Identity_Data_Theft", 0), rd.get("Psychological_Coercion", 0), rd.get("Technical_Deception", 0)], y=["Financial Loss", "Identity Theft", "Coercion", "Tech Deception"], orientation="h", marker_color=["#ef4444", "#f97316", "#eab308", "#38bdf8"]))
                        fig_b.update_layout(xaxis=dict(range=[0, 100]), yaxis=dict(autorange="reversed"), height=270, margin=dict(l=20, r=20, t=25, b=20), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.5)", font=dict(color="#e2e8f0"))
                        st.plotly_chart(fig_b, use_container_width=True)

                    with g4:
                        kc = result.get("kill_chain_stages", {})
                        fig_f = go.Figure(go.Funnel(y=["1. Hook & Lure", "2. Panic & Isolation", "3. PIN / App Trap", "4. Direct Fund Drain"], x=[kc.get("Stage_1_Hook_Lure", 0), kc.get("Stage_2_Panic_Isolation", 0), kc.get("Stage_3_Credential_App_Trap", 0), kc.get("Stage_4_Direct_Fund_Drain", 0)]))
                        fig_f.update_layout(height=270, margin=dict(l=20, r=20, t=25, b=20), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
                        st.plotly_chart(fig_f, use_container_width=True)

                st.divider()
                st.subheader("🔬 Deep Forensic Telemetry & Reality Check")
                t1, t2, t3 = st.columns(3)
                with t1:
                    st.markdown("**🚩 Detected Red Flags**")
                    for flag in result.get("red_flags", []):
                        st.error(f"• {flag}")
                with t2:
                    st.markdown("**🧬 Indicators of Compromise (IoCs)**")
                    for ioc in result.get("indicators_of_compromise", []):
                        st.warning(f"• {ioc}")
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
                c3, c4 = st.columns(2)
                with c3:
                    st.subheader("🍯 AI Honeypot Counter-Reply")
                    st.info(result.get("honeypot_reply", ""))
                with c4:
                    st.subheader(f"👨‍👩‍👧 Family Protection Card ({target_lang})")
                    st.success(result.get("family_alert_card", ""))

            except Exception as e:
                st.error(f"Forensic scan error: {e}")
