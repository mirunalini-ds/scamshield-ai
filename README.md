# 🛡️ ScamShield AI: Autonomous Cyber-Forensics & Fraud Defence

**ScamShield AI** is a multi-modal fraud intelligence, behavioral psychology, and incident-response platform built with **Python**, **Streamlit**, **Plotly**, and the **Google Gemini API**. 

Instead of basic spam filtering, ScamShield AI inspects suspicious SMS/WhatsApp messages, call transcripts, and payment/phishing screenshots to expose *how* scammers psychologically manipulate victims—and provides an immediate, real-world recovery playbook to protect families before money or credentials are lost.

🔗 **Live Application:** [scamshield-ai.streamlit.app](https://streamlit.app)

---

## ✨ Key Features

* **Multi-Modal Evidence Ingestion:** Analyzes suspicious text messages, call transcripts, and uploaded screenshots (fake UPI receipts, malicious QR codes, phishing pages) simultaneously.
* **4-Engine Interactive Visual Telemetry:**
  * 🎯 **Threat Severity Gauge:** Real-time Fraud Risk Index (`0–100`) and confidence score.
  * 🧠 **5-Axis Psychological Manipulation Radar:** Quantifies *Urgency, Fear & Intimidation, Authority Impersonation, Greed/Reward Bait,* and *Secrecy/Isolation*.
  * 📊 **Attack Impact Breakdown:** Evaluates *Financial Loss Risk, Identity Theft, Psychological Coercion,* and *Technical Deception*.
  * ⛓️ **Scam Kill-Chain Funnel:** Maps how far the attack has progressed (*Hook & Lure → Panic & Isolation → PIN/App Trap → Direct Fund Drain*).
* **Deep Forensic Telemetry & Reality Check:** Extracts **Indicators of Compromise (IoCs)**, flags social-engineering triggers, and contrasts the message against real-world banking/police protocols.
* **3-Stage Real-World Defense & Recovery Playbook:**
  1. **Next 60 Seconds:** Immediate device and account containment steps.
  2. **Safe Verification:** How to verify claims safely via official channels.
  3. **Freeze & Report:** Step-by-step reporting guidance including India's **National Cyber Crime Helpline (`1930`)** and **`cybercrime.gov.in`**.
* **AI Honeypot Counter-Reply:** Generates safe, non-identifying stalling replies to waste scammers' time.
* **Multilingual Family Protection Cards:** Creates one-click, jargon-free WhatsApp warnings in **English, Tamil, Hindi, Spanish, and French** to alert parents and elders.
* **10 Real-World Benchmark Scenarios:** Includes 9 high-frequency fraud vectors (*Fake "Digital Arrest"*, *UPI Collect/QR Trap*, *YouTube Prepaid Task Scam*, *FedEx Narcotics Parcel*, *Bank KYC Phishing*, *APK Wedding Malware*, *AI Voice-Clone Emergency*, *Electricity Disconnection*, *Fake MNC Job Offer*) plus a **Legitimate Bank Alert** control test to verify zero false positives.

---

## 🛠️ Tech Stack

* **Frontend & UI:** Python, Streamlit (Custom Cyber-Grid & Glassmorphism CSS)
* **AI & Multi-Modal Reasoning:** Google Gemini API (`google-genai` / `gemini-3.5-flash-lite` with structured JSON outputs)
* **Data Visualization:** Plotly (`Scatterpolar`, `Indicator`, `Bar`, `Funnel`)
* **Image Processing:** Pillow (`PIL`)

---

## 🚀 Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd scamshield-ai
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your Gemini API key:**
   Create a `.streamlit/secrets.toml` file in the project root:
   ```toml
   GEMINI_API_KEY = api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", ""))

   ```

4. **Launch the app:**
   ```bash
   streamlit run app.py
   ```

---

## 📁 Project Structure

```text
scamshield-ai/
├── app.py              # Core Streamlit SOC dashboard, Gemini forensic engine & Plotly charts
├── data.py             # Custom cyber-grid styling & 10 real-world scam benchmark datasets
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```
