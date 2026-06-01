import base64
from email.mime.text import MIMEText

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

# Load Gmail credentials
creds = Credentials.from_authorized_user_file(
    "token.json",
    ["https://www.googleapis.com/auth/gmail.send"]
)

# Build Gmail service
service = build("gmail", "v1", credentials=creds)

# Read HTML digest
with open("digest.html", "r", encoding="utf-8") as file:
    html_content = file.read()

# Create email
message = MIMEText(html_content, "html")

message["to"] = "abc023@gmail.com"   # Replace with your email
message["subject"] = "AI News Digest"

# Encode email
raw_message = base64.urlsafe_b64encode(
    message.as_bytes()
).decode()

# Send email
service.users().messages().send(
    userId="me",
    body={"raw": raw_message}
).execute()

print("AI News Digest sent successfully!")
