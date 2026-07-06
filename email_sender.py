from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import base64
from email.mime.text import MIMEText
import streamlit as st

# Gmail API scope for sending emails
SCOPES = ['https://www.googleapis.com/auth/gmail.send']

def gmail_authenticate():
    """
    Authenticate with Gmail using OAuth and return the service client.
    """
    flow = InstalledAppFlow.from_client_secrets_file('client_secret.json', SCOPES)
    creds = flow.run_local_server(port=8501)  # Streamlit runs on 8501
    service = build('gmail', 'v1', credentials=creds)
    return service

def send_email(subject, body, recipient):
    """
    Send an email via Gmail API.
    """
    service = gmail_authenticate()
    message = MIMEText(body)
    message['to'] = recipient
    message['subject'] = subject

    # Encode message in base64
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

    # Send email
    service.users().messages().send(userId="me", body={'raw': raw}).execute()

    # Show success in Streamlit
    st.success("✅ Email sent successfully!")
