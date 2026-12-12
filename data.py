CSS_STYLE = """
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
.stButton>button {
    width: 100%;
    border-radius: 10px;
    font-weight: 700;
    background: linear-gradient(90deg, #0284c7, #4f46e5);
    color: white;
    border: none;
    padding: 12px 18px;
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
