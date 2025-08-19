import os
import vonage
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

api_key = os.getenv("VONAGE_API_KEY")
api_secret = os.getenv("VONAGE_API_SECRET")
from_number = os.getenv("VONAGE_PHONE_NUMBER")

# Initialize Vonage client
client = vonage.Client(key=api_key, secret=api_secret)
sms = vonage.Sms(client)

# Get user input
to_number = input("Enter the recipient's phone number (e.g. +15551234567): ").strip()
message_text = input("Enter your message: ").strip()

# Send the SMS
response = sms.send_message({
    "from": from_number,
    "to": to_number,
    "text": message_text,
})

# Handle the response
if response["messages"][0]["status"] == "0":
    print("✅ Message sent successfully.")
else:
    print(f"❌ Message failed with error: {response['messages'][0]['error-text']}")
