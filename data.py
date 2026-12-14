CSS_STYLE = """
<style>
@import url('https://googleapis.com');

@keyframes auroraShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes fadeSlideUp {
    0% { opacity: 0; transform: translateY(16px); }
    100% { opacity: 1; transform: translateY(0); }
}

@keyframes pulseOrb {
    0% { box-shadow: 0 0 0 0 rgba(99, 102, 241, 0.75); }
    70% { box-shadow: 0 0 0 10px rgba(99, 102, 241, 0); }
    100% { box-shadow: 0 0 0 0 rgba(99, 102, 241, 0); }
}

@keyframes shimmerSweep {
    0% { background-position: -200% center; }
    100% { background-position: 200% center; }
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(-45deg, #050816, #0B1026, #0F1535, #070B1E);
    background-size: 300% 300%;
    animation: auroraShift 16s ease infinite;
    color: #F8FAFC;
}

section[data-testid="stSidebar"] {
    background-color: rgba(9, 13, 30, 0.92);
    backdrop-filter: blur(16px);
    border-right: 1px solid rgba(99, 102, 241, 0.22);
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(19, 25, 52, 0.88), rgba(12, 17, 36, 0.92));
    border: 1px solid rgba(99, 102, 241, 0.25);
    border-radius: 18px;
    padding: 16px 20px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    animation: fadeSlideUp 0.55s ease-out both;
    transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.28s ease, box-shadow 0.28s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: rgba(129, 140, 248, 0.65);
    box-shadow: 0 14px 36px rgba(79, 70, 229, 0.28);
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(160deg, rgba(17, 23, 48, 0.9), rgba(11, 15, 33, 0.94));
    backdrop-filter: blur(14px);
    border: 1px solid rgba(99, 102, 241, 0.24) !important;
    border-radius: 20px !important;
    padding: 20px !important;
    box-shadow: 0 14px 38px rgba(0, 0, 0, 0.42);
    animation: fadeSlideUp 0.65s ease-out both;
    transition: transform 0.3s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.3s ease, box-shadow 0.3s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-4px);
    border-color: rgba(99, 102, 241, 0.6) !important;
    box-shadow: 0 18px 42px rgba(79, 70, 229, 0.25);
}

.neuro-badge {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    background: rgba(79, 70, 229, 0.16);
    border: 1px solid rgba(129, 140, 248, 0.35);
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 600;
    color: #C7D2FE;
    margin-bottom: 8px;
}

.neuro-dot {
    width: 9px;
    height: 9px;
    background-color: #818CF8;
    border-radius: 50%;
    animation: pulseOrb 2s infinite;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background-color: rgba(8, 12, 28, 0.85);
    padding: 6px;
    border-radius: 14px;
    border: 1px solid rgba(99, 102, 241, 0.2);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    color: #94A3B8;
    font-weight: 500;
    transition: all 0.25s ease;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #6366F1, #4F46E5) !important;
    color: #FFFFFF !important;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.45);
}

.stButton>button {
    width: 100%;
    border-radius: 14px;
    font-weight: 600;
    letter-spacing: 0.3px;
    background: linear-gradient(90deg, #4F46E5, #7C3AED, #6366F1, #4F46E5);
    background-size: 200% auto;
    color: #FFFFFF;
    border: 1px solid rgba(165, 180, 252, 0.35);
    padding: 13px 20px;
    box-shadow: 0 8px 24px rgba(79, 70, 229, 0.45);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stButton>button:hover {
    animation: shimmerSweep 2.2s linear infinite;
    transform: translateY(-2px);
    box-shadow: 0 12px 30px rgba(99, 102, 241, 0.65);
}
</style>
"""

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
}
