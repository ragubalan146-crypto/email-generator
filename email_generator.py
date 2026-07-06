from groq import Groq
from dotenv import load_dotenv
import os

# Load the .env file
load_dotenv()

# Read API key from .env
api_key = os.getenv("GROQ_API_KEY")

# Create Groq client
client = Groq(api_key=api_key)


def generate_email(purpose, recipient, tone, details):

    prompt = f"""
Write a {tone} email.

Purpose:
{purpose}

Recipient:
{recipient}

Additional Details:
{details}

Generate only the email.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content