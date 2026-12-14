FONT_URL = (
    "https://fonts." + "https://googleapis.com"
    + "?family=JetBrains+Mono:wght@400;600;700"
    + "&family=Orbitron:wght@600;700;800"
    + "&family=Rubik+80s+Fade"
    + "&family=Space+Grotesk:wght@400;500;600;700&display=swap"
)

CSS_STYLE = '<link rel="stylesheet" href="' + FONT_URL + '">' + """
<style>
@keyframes gridScroll {
    0% { background-position: 0px 0px, 0px 0px, 50% 50%; }
    100% { background-position: 40px 40px, 40px 40px, 50% 50%; }
}

@keyframes fadeSlideUp {
    0% { opacity: 0; transform: translateY(14px); }
    100% { opacity: 1; transform: translateY(0); }
}

@keyframes pulseBeacon {
    0% { box-shadow: 0 0 0 0 rgba(56, 189, 248, 0.85); }
    70% { box-shadow: 0 0 0 9px rgba(56, 189, 248, 0); }
    100% { box-shadow: 0 0 0 0 rgba(56, 189, 248, 0); }
}

@keyframes radarSpin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

.block-container {
    padding-top: 1.3rem !important;
    padding-bottom: 1.5rem !important;
}

.stApp {
    background-color: #030612;
    background-image:
        linear-gradient(rgba(56, 189, 248, 0.06) 1px, transparent 1px),
        linear-gradient(90deg, rgba(99, 102, 241, 0.06) 1px, transparent 1px),
        radial-gradient(circle at 78% 14%, rgba(79, 70, 229, 0.26) 0%, #030612 62%);
    background-size: 40px 40px, 40px 40px, 100% 100%;
    animation: gridScroll 8s linear infinite;
    color: #F8FAFC;
}

section[data-testid="stSidebar"] {
    background-color: rgba(5, 8, 22, 0.94);
    backdrop-filter: blur(16px);
    border-right: 1px solid rgba(56, 189, 248, 0.22);
}

.hero-title {
    font-family: 'Rubik 80s Fade', system-ui;
    font-size: 2.55rem;
    font-weight: 400;
    letter-spacing: 0.04em;
    background: linear-gradient(90deg, #38BDF8, #818CF8, #C084FC);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 4px 0 6px 0;
    animation: fadeSlideUp 0.5s ease-out both;
}

.hero-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    color: #94A3B8;
    margin-bottom: 16px;
}

.neuro-badge {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.38);
    padding: 5px 14px;
    border-radius: 999px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.74rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    color: #7DD3FC;
}

.neuro-dot {
    width: 8px;
    height: 8px;
    background-color: #38BDF8;
    border-radius: 50%;
    animation: pulseBeacon 1.8s infinite;
}

.radar-box {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 28px 16px;
    text-align: center;
}

.radar-ring {
    width: 145px;
    height: 145px;
    border-radius: 50%;
    border: 1px solid rgba(56, 189, 248, 0.35);
    background: radial-gradient(circle, rgba(56, 189, 248, 0.08) 0%, transparent 70%);
    position: relative;
    overflow: hidden;
    box-shadow: 0 0 30px rgba(56, 189, 248, 0.15);
    margin-bottom: 16px;
}

.radar-sweep {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: conic-gradient(from 0deg, rgba(56, 189, 248, 0.45), transparent 45%);
    border-radius: 50%;
    animation: radarSpin 3.2s linear infinite;
}

textarea, input, div[data-baseweb="select"] > div {
    background-color: #060A1B !important;
    border: 1px solid rgba(56, 189, 248, 0.28) !important;
    border-radius: 12px !important;
    color: #F1F5F9 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.85rem !important;
}

section[data-testid="stFileUploaderDropzone"] {
    background-color: #060A1B !important;
    border: 1px dashed rgba(99, 102, 241, 0.45) !important;
    border-radius: 14px !important;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(13, 19, 44, 0.92), rgba(7, 11, 27, 0.96));
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 16px;
    padding: 15px 18px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.5);
    animation: fadeSlideUp 0.55s ease-out both;
    transition: transform 0.25s ease, border-color 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: #38BDF8;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(165deg, rgba(13, 19, 44, 0.9), rgba(7, 11, 27, 0.95));
    backdrop-filter: blur(14px);
    border: 1px solid rgba(99, 102, 241, 0.26) !important;
    border-radius: 18px !important;
    padding: 18px !important;
    box-shadow: 0 14px 38px rgba(0, 0, 0, 0.52);
    animation: fadeSlideUp 0.65s ease-out both;
    transition: transform 0.25s ease, border-color 0.25s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-3px);
    border-color: rgba(56, 189, 248, 0.6) !important;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background-color: #050817;
    padding: 5px;
    border-radius: 12px;
    border: 1px solid rgba(56, 189, 248, 0.22);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 9px;
    color: #94A3B8;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #0284C7, #4F46E5) !important;
    color: #FFFFFF !important;
}

.stButton>button {
    width: 100%;
    border-radius: 12px;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    background: linear-gradient(135deg, #0284C7, #4F46E5);
    color: #FFFFFF;
    border: 1px solid rgba(56, 189, 248, 0.45);
    padding: 13px 18px;
    box-shadow: 0 8px 26px rgba(56, 189, 248, 0.35);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 32px rgba(56, 189, 248, 0.6);
}
</style>
"""

PRESET_TEXTS = {
    "00 // Custom Evidence Input": "",
    "01 // Digital Arrest Police Extortion": (
        "URGENT NOTICE: From Mumbai Cyber Crime Branch. An illegal parcel containing 5 fake passports and "
        "MDMA drugs booked under your Aadhaar number has been intercepted at customs. An arrest warrant is active. "
        "Stay on Skype video call immediately and do NOT inform family members or your bank accounts will be frozen."
    ),
    "02 // UPI Cashback & QR Collect Trap": (
        "Congratulations! Your electricity bill cashback of ₹4,850 is approved. Click the link or scan the attached "
        "QR code and enter your 4/6-digit UPI PIN within 10 minutes to credit the amount directly to your bank account."
    ),
    "03 // Prepaid Task & Telegram Commission Fraud": (
        "HR Manager: Earn ₹3,000 to ₹8,000 daily working from home! Simply like 3 YouTube videos and send screenshots "
        "on Telegram. Initial ₹150 bonus credited immediately. Deposit ₹2,000 in our VIP merchant task group to unlock ₹3,200 payout."
    ),
    "04 // Customs & Narcotics Parcel Coercion": (
        "FedEx Express Alert: Your international package to Taiwan (AWB #8849201) is held by Narcotics Control Bureau "
        "due to prohibited items. Press 1 immediately to speak with a verification officer or face legal prosecution."
    ),
    "05 // Bank PAN & KYC Account Suspension": (
        "DEAR CUSTOMER, YOUR SBI YONO ACCOUNT WILL BE SUSPENDED TODAY DUE TO INCOMPLETE PAN KYC. "
        "UPDATE IMMEDIATELY AT http://sbi-kyc-update-verify.in TO AVOID PERMANENT ACCOUNT BLOCK."
    ),
    "06 // Malicious APK Payload Distribution": (
        "Welcome! You are cordially invited to our family wedding ceremony. Download and install the digital invitation "
        "card app (Wedding_Invite_2026.apk) to view venue location and RSVP details."
    ),
    "07 // Synthetic Voice Family Emergency": (
        "Transcript of frantic call: 'Mom/Dad, please don't tell anyone—I got into a minor accident and the police "
        "are holding my phone. Transfer ₹35,000 to this officer's UPI ID right now so they let me go before it goes on record!'"
    ),
    "08 // Utility Disconnection & Remote Access": (
        "Dear Consumer, Your electricity power supply will be disconnected tonight at 9:30 PM because your previous month "
        "bill was not updated. Immediately call our Electricity Officer at 98301-XXXXX and install QuickSupport app."
    ),
    "09 // Corporate Recruitment Deposit Scam": (
        "Congratulations! Your resume is shortlisted for Data Analyst at Infosys/TCS (CTC 9.5 LPA). Pay a refundable "
        "laptop & onboarding security deposit of ₹4,500 via UPI within 2 hours to release your official offer letter."
    ),
    "10 // Verified Bank Debit Alert (Control)": (
        "Dear Customer, Rs. 1,250.00 has been debited from A/c XX4821 on 12-12-26 via UPI Ref 634910284. "
        "If not done by you, call 1800-258-6161 immediately to block your card. Never share OTP/PIN with anyone."
    ),
}
