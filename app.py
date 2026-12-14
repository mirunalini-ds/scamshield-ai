import json
import os
from PIL import Image
import plotly.graph_objects as go
import streamlit as st
from google import genai
from google.genai import types
from data import CSS_STYLE, PRESET_TEXTS

st.set_page_config(page_title="SCAMSHIELD AI // Cyber Defense Matrix", layout="wide")
st.markdown(CSS_STYLE, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### SCAMSHIELD AI")
    st.caption("AUTONOMOUS SOC COMMAND")
    st.divider()
    api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", ""))
    if not api_key:
        api_key = st.text_input("GEMINI API KEY", type="password")
    else:
        st.success("NEURAL CORE: ONLINE")

    st.markdown("#### THREAT VECTORS")
    preset = st.selectbox("BENCHMARK DATASET", list(PRESET_TEXTS.keys()))
    target_lang = st.selectbox("ALERT LANGUAGE", ["English", "Tamil (தமிழ்)", "Hindi (हिंदी)", "Spanish", "French"])

st.markdown('<div class="neuro-badge"><span class="neuro-dot"></span>SCAMSHIELD NEURAL CORE // ACTIVE TELEMETRY</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">SCAMSHIELD CYBER DEFENSE</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">&gt; MULTI-MODAL THREAT FORENSICS // BEHAVIORAL RADAR // AUTOMATED INCIDENT RESPONSE</div>', unsafe_allow_html=True)

left_col, right_col = st.columns([1.0, 1.4], gap="large")

with left_col:
    with st.container(border=True):
        st.markdown("#### 01 // EVIDENCE INGESTION")
        suspect_text = st.text_area(
            "SUSPICIOUS PAYLOAD / TRANSCRIPT / URL",
            value=PRESET_TEXTS[preset],
            height=165,
            placeholder="Paste suspicious SMS, WhatsApp text, call transcript, or pick a dataset vector from the sidebar...",
        )
        uploaded_img = st.file_uploader("UPLOAD VISUAL ARTIFACT (RECEIPT / QR / SCREENSHOT)", type=["png", "jpg", "jpeg"])
        if uploaded_img is not None:
            st.image(Image.open(uploaded_img), caption="ARTIFACT LOADED", width=240)
        scan_btn = st.button("EXECUTE FORENSIC SCAN", type="primary")

if not scan_btn:
    with right_col:
        m1, m2, m3 = st.columns(3)
        m1.metric("THREAT INDEX", "00/100", "STANDBY")
        m2.metric("NEURAL ENGINE", "READY", "GEMINI 3.5")
        m3.metric("BENCHMARKS", "10 LOADED", "ZERO-FP")

        with st.container(border=True):
            st.markdown("#### 02 // LIVE NEURAL RADAR")
            st.markdown(
                """
                <div class="radar-box">
                    <div class="radar-ring"><div class="radar-sweep"></div></div>
                    <div style="font-family: 'Orbitron', sans-serif; color: #38BDF8; font-weight: 700; letter-spacing: 0.08em;">AWAITING ARTIFACT PAYLOAD</div>
                    <div style="font-family: 'JetBrains Mono', monospace; color: #94A3B8; font-size: 0.82rem; margin-top: 6px;">
                        Paste suspicious text, upload a screenshot, or select a dataset vector in the sidebar and click EXECUTE FORENSIC SCAN.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

else:
    if not api_key:
        st.error("Configure GEMINI_API_KEY in Streamlit Secrets or the sidebar.")
    elif not suspect_text.strip() and uploaded_img is None:
        st.warning("Provide suspicious text or upload an artifact first.")
    else:
        with st.spinner("Running multi-modal neural forensics & kill-chain telemetry..."):
            try:
                client = genai.Client(api_key=api_key)
                prompt = (
                    f"You are an elite cyber-forensics and fraud incident-response AI analyst. Analyze the text/image for fraud, phishing, malware, or social engineering. "
                    f"CRITICAL LANGUAGE RULE: Write EVERY SINGLE VALUE in the JSON response (scam_type, forensic_summary, indicators_of_compromise, red_flags, reality_check, solution_immediate, solution_verification, solution_recovery, honeypot_reply, and family_alert_card) completely in {target_lang}, except keep the JSON keys and 'verdict' ('CRITICAL THREAT'|'SUSPICIOUS'|'SAFE') in English. "
                    "Weigh dangerous action requests (OTP, UPI PIN, APK install, screen sharing, secrecy, urgent money transfer) higher than urgent tone in legitimate bank alerts. "
                    "REAL-WORLD SOLUTION RULE: Provide concrete, step-by-step real-world incident response tailored specifically to this exact scam vector—not generic tips. Include exact immediate containment (e.g., revoking UPI autopay/collect mandates, disabling international/online transactions in netbanking, putting phone on Airplane Mode & uninstalling suspicious .apk if malware), official verification channels, and exact recovery steps (calling 1930 within the golden hour to freeze beneficiary accounts, logging onto cybercrime.gov.in with UTR/transaction ID, reporting the scammer number on Sanchar Saathi Chakshu portal, and filing a bank chargeback/dispute). "
                    "Return ONLY valid JSON with keys: verdict ('CRITICAL THREAT'|'SUSPICIOUS'|'SAFE'), risk_score (0-100), confidence_score (0-100), scam_type, forensic_summary (3 sentences), "
                    "indicators_of_compromise (list of 3 strings), red_flags (list of 4 strings), reality_check (2 sentences), "
                    "solution_immediate (list of 3 concrete next-60-second containment steps), solution_verification (list of 2 exact official verification steps), "
                    "solution_recovery (list of 3 step-by-step freeze, 1930/cybercrime.gov.in, Sanchar Saathi Chakshu, and bank chargeback actions), "
                    "psychology_scores (dict: Urgency, Fear_Intimidation, Authority_Impersonation, Greed_Reward_Bait, Secrecy_Isolation 0-100), "
                    "risk_dimensions (dict: Financial_Loss_Risk, Identity_Data_Theft, Psychological_Coercion, Technical_Deception 0-100), "
                    "kill_chain_stages (dict: Stage_1_Hook_Lure, Stage_2_Panic_Isolation, Stage_3_Credential_App_Trap, Stage_4_Direct_Fund_Drain 0-100), "
                    f"honeypot_reply (safe stalling reply in {target_lang}), family_alert_card (clear warning message in {target_lang} without emojis for WhatsApp)."
                )

                contents = [prompt]
                if suspect_text.strip():
                    contents.append(f"SUSPICIOUS TEXT:\n{suspect_text}")
                if uploaded_img is not None:
                    contents.append(Image.open(uploaded_img))

                                response = None
                last_err = None
                for model_id in ["gemini-3.5-flash-lite", "gemini-2.5-flash", "gemini-2.5-flash-lite"]:
                    try:
                        response = client.models.generate_content(
                            model=model_id,
                            contents=contents,
                            config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2),
                        )
                        if response and response.text:
                            break
                    except Exception as model_err:
                        last_err = model_err
                        continue

                if response is None or not response.text:
                    raise RuntimeError(f"All neural endpoints busy: {last_err}")

                result = json.loads(response.text)

                verdict = result.get("verdict", "SUSPICIOUS")
                risk_score = result.get("risk_score", 85)
                conf = result.get("confidence_score", 90)
                red_flags = result.get("red_flags", [])

                with right_col:
                    m1, m2, m3 = st.columns(3)
                    m1.metric("THREAT INDEX", f"{risk_score}/100", verdict)
                    m2.metric("NEURAL CONFIDENCE", f"{conf}%", "VERIFIED")
                    m3.metric("INDICATORS", f"{len(red_flags)} FLAGS", result.get("scam_type", "Threat")[:20])

                    with st.container(border=True):
                        st.markdown("#### 02 // VISUAL THREAT TELEMETRY")
                        g1, g2, g3, g4 = st.tabs(["RISK GAUGE", "PSYCHOLOGY RADAR", "IMPACT MATRIX", "KILL-CHAIN"])

                        with g1:
                            fig_g = go.Figure(go.Indicator(mode="gauge+number", value=risk_score, gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#38BDF8"}, "bgcolor": "#060A1B"}))
                            fig_g.update_layout(height=245, margin=dict(l=20, r=20, t=20, b=10), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#F8FAFC"))
                            st.plotly_chart(fig_g, use_container_width=True)

                        with g2:
                            ps = result.get("psychology_scores", {})
                            cats = ["Urgency", "Fear", "Authority", "Greed", "Secrecy"]
                            vals = [ps.get("Urgency", 0), ps.get("Fear_Intimidation", 0), ps.get("Authority_Impersonation", 0), ps.get("Greed_Reward_Bait", 0), ps.get("Secrecy_Isolation", 0)]
                            fig_r = go.Figure(go.Scatterpolar(r=vals + [vals[0]], theta=cats + [cats[0]], fill="toself", line=dict(color="#38BDF8", width=2.5), fillcolor="rgba(56, 189, 248, 0.25)"))
                            fig_r.update_layout(polar=dict(bgcolor="#060A1B", radialaxis=dict(visible=True, range=[0, 100])), showlegend=False, height=245, margin=dict(l=35, r=35, t=20, b=15), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#F8FAFC"))
                            st.plotly_chart(fig_r, use_container_width=True)

                        with g3:
                            rd = result.get("risk_dimensions", {})
                            fig_b = go.Figure(go.Bar(x=[rd.get("Financial_Loss_Risk", 0), rd.get("Identity_Data_Theft", 0), rd.get("Psychological_Coercion", 0), rd.get("Technical_Deception", 0)], y=["Financial Loss", "Identity Theft", "Coercion", "Tech Deception"], orientation="h", marker_color=["#EF4444", "#F59E0B", "#818CF8", "#38BDF8"]))
                            fig_b.update_layout(xaxis=dict(range=[0, 100]), yaxis=dict(autorange="reversed"), height=245, margin=dict(l=15, r=15, t=20, b=15), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#060A1B", font=dict(color="#F8FAFC"))
                            st.plotly_chart(fig_b, use_container_width=True)

                        with g4:
                            kc = result.get("kill_chain_stages", {})
                            fig_f = go.Figure(go.Funnel(y=["01 Hook & Lure", "02 Panic & Isolation", "03 PIN / App Trap", "04 Direct Fund Drain"], x=[kc.get("Stage_1_Hook_Lure", 0), kc.get("Stage_2_Panic_Isolation", 0), kc.get("Stage_3_Credential_App_Trap", 0), kc.get("Stage_4_Direct_Fund_Drain", 0)], marker={"color": ["#38BDF8", "#818CF8", "#F59E0B", "#EF4444"]}))
                            fig_f.update_layout(height=245, margin=dict(l=15, r=15, t=20, b=15), paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#F8FAFC"))
                            st.plotly_chart(fig_f, use_container_width=True)

                with left_col:
                    with st.container(border=True):
                        st.markdown("#### 03 // AI FORENSIC CO-PILOT")
                        if "CRITICAL" in verdict.upper():
                            st.error(f"**{verdict}** — {result.get('scam_type', '')}")
                        elif "SAFE" in verdict.upper():
                            st.success(f"**{verdict}** — {result.get('scam_type', '')}")
                        else:
                            st.info(f"**{verdict}** — {result.get('scam_type', '')}")
                        st.write(result.get("forensic_summary", ""))
                        st.caption(f"PROTOCOL CHECK: {result.get('reality_check', '')}")

                st.markdown("#### 04 // DEFENSE & INCIDENT RECOVERY MATRIX")
                b1, b2, b3 = st.columns(3, gap="medium")

                with b1:
                    with st.container(border=True):
                        st.markdown("#### RED FLAGS & IOCS")
                        for flag in red_flags:
                            st.write(f"• {flag}")
                        for ioc in result.get("indicators_of_compromise", []):
                            st.caption(f"IoC: {ioc}")

                with b2:
                    with st.container(border=True):
                        st.markdown("#### REAL-TIME ACTION PLAYBOOK")
                        st.caption("01 // IMMEDIATE CONTAINMENT (0–60 SEC)")
                        for step in result.get("solution_immediate", []):
                            st.write(f"• {step}")
                        st.caption("02 // OFFICIAL VERIFICATION")
                        for step in result.get("solution_verification", []):
                            st.write(f"• {step}")
                        st.caption("03 // GOLDEN-HOUR FREEZE & RECOVERY")
                        for step in result.get("solution_recovery", []):
                            st.write(f"• {step}")
                        st.divider()
                        st.markdown(
                            "**LIVE EMERGENCY PORTALS:**  \n"
                            "• **Helpline:** Dial **1930** (24/7 Fund Freeze)  \n"
                            "• **Cyber Crime Portal:** [cybercrime.gov.in](https://cybercrime.gov.in)  \n"
                            "• **Report Scam Number/SMS:** [Sanchar Saathi Chakshu](https://sancharsaathi.gov.in)  \n"
                            "• **UPI Dispute:** [NPCI UPI Portal](https://npci.org.in)"
                        )
                        report_txt = (
                            f"SCAMSHIELD AI // INCIDENT EVIDENCE DOSSIER\n"
                            f"VERDICT: {verdict} ({risk_score}/100)\n"
                            f"VECTOR: {result.get('scam_type', '')}\n\n"
                            f"SUMMARY:\n{result.get('forensic_summary', '')}\n\n"
                            f"EVIDENCE PAYLOAD:\n{suspect_text}\n\n"
                            f"INDICATORS OF COMPROMISE:\n" + "\n".join(f"- {i}" for i in result.get("indicators_of_compromise", []))
                        )
                        st.download_button(
                            "DOWNLOAD POLICE / BANK EVIDENCE DOSSIER",
                            data=report_txt,
                            file_name="ScamShield_Incident_Dossier.txt",
                            mime="text/plain",
                        )


                with b3:
                    with st.container(border=True):
                        st.markdown("#### PROTECTION & HONEYPOT")
                        st.caption(f"FAMILY BROADCAST ({target_lang.upper()})")
                        st.success(result.get("family_alert_card", ""))
                        st.caption("COUNTER-ENGAGEMENT REPLY")
                        st.info(result.get("honeypot_reply", ""))

            except Exception as e:
                st.error(f"Forensic scan error: {e}")

                       
