CSS_STYLE = """
<style>
@import url('https://googleapis.com');

@keyframes auroraShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes fadeSlideUp {
    0% { opacity: 0; transform: translateY(14px); }
    100% { opacity: 1; transform: translateY(0); }
}

@keyframes pulseOrb {
    0% { box-shadow: 0 0 0 0 rgba(99, 102, 241, 0.8); }
    70% { box-shadow: 0 0 0 9px rgba(99, 102, 241, 0); }
    100% { box-shadow: 0 0 0 0 rgba(99, 102, 241, 0); }
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: radial-gradient(circle at 75% 15%, #161E46 0%, #070A19 48%, #040610 100%);
    color: #F8FAFC;
}

section[data-testid="stSidebar"] {
    background-color: #060917;
    border-right: 1px solid rgba(99, 102, 241, 0.16);
}

/* Fix clashing brown text areas & uploaders */
textarea, input, div[data-baseweb="select"] > div {
    background-color: #070B1A !important;
    border: 1px solid rgba(99, 102, 241, 0.28) !important;
    border-radius: 12px !important;
    color: #F1F5F9 !important;
}

section[data-testid="stFileUploaderDropzone"] {
    background-color: #070B1A !important;
    border: 1px dashed rgba(99, 102, 241, 0.4) !important;
    border-radius: 14px !important;
}

/* NeuroBank Bento Metric Cards */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #101631, #0A0E22);
    border: 1px solid rgba(99, 102, 241, 0.24);
    border-radius: 18px;
    padding: 18px 20px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
    animation: fadeSlideUp 0.5s ease-out both;
    transition: transform 0.25s ease, border-color 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    border-color: rgba(129, 140, 248, 0.65);
}

/* NeuroBank Bento Containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(165deg, rgba(16, 22, 48, 0.92), rgba(9, 13, 29, 0.96));
    border: 1px solid rgba(99, 102, 241, 0.22) !important;
    border-radius: 20px !important;
    padding: 20px !important;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
    animation: fadeSlideUp 0.6s ease-out both;
    transition: transform 0.25s ease, border-color 0.25s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-3px);
    border-color: rgba(129, 140, 248, 0.55) !important;
}

.neuro-badge {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    background: rgba(79, 70, 229, 0.16);
    border: 1px solid rgba(129, 140, 248, 0.35);
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    color: #C7D2FE;
    margin-bottom: 6px;
}

.neuro-dot {
    width: 8px;
    height: 8px;
    background-color: #818CF8;
    border-radius: 50%;
    animation: pulseOrb 2s infinite;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background-color: #060917;
    padding: 5px;
    border-radius: 12px;
    border: 1px solid rgba(99, 102, 241, 0.2);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 9px;
    color: #94A3B8;
    font-weight: 500;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #6366F1, #4F46E5) !important;
    color: #FFFFFF !important;
}

.stButton>button {
    width: 100%;
    border-radius: 12px;
    font-weight: 600;
    background: linear-gradient(135deg, #6366F1, #4F46E5);
    color: #FFFFFF;
    border: 1px solid rgba(165, 180, 252, 0.3);
    padding: 12px 18px;
    box-shadow: 0 8px 24px rgba(79, 70, 229, 0.45);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 28px rgba(99, 102, 241, 0.65);
}
</style>
"""

PRESET_TEXTS = {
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
        "DEAR CUSTOMER, YOUR SBI YONO ACCOUNT WILL BE SUSPENDED TODAY DUE TO INCOMPLETE PAN KYC. "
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
    "Custom Input": "",
}
