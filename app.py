import streamlit as st
from email_generator import generate_email
from email_sender import send_email   # now uses Gmail OAuth

st.set_page_config(
    page_title="AI Email Generator",
    page_icon="📧",
    layout="centered"
)

st.title("📧 AI Email Generator")
st.write("Generate professional emails using AI")

purpose = st.text_input("📌 Email Purpose")
recipient_name = st.text_input("👤 Recipient Name")
recipient_email = st.text_input("📧 Recipient Email Address")

tone = st.selectbox(
    "🎯 Select Tone",
    [
        "Professional",
        "Friendly",
        "Formal",
        "Apology",
        "Thank You",
        "Request"
    ]
)

details = st.text_area("📝 Additional Details", height=150)

if st.button("🚀 Generate & Send Email"):
    with st.spinner("Generating Email..."):
        email = generate_email(purpose, recipient_name, tone, details)

        st.subheader("Generated Email")
        st.write(email)

        send_email("AI Generated Email", email, recipient_email)
        st.success("✅ Email sent successfully!")
