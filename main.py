import pandas as pd
import smtplib
import os
import html

from dotenv import load_dotenv
from email.message import EmailMessage

# Load credentials
load_dotenv()

EMAIL = os.getenv("EMAIL_ADDRESS")
PASSWORD = os.getenv("EMAIL_PASSWORD")

CSV_FILE = "recipients.csv"

# True = Send emails, False = Preview only
SEND_EMAILS = True


# Create personalized email
def create_email(name, receiver):

    msg = EmailMessage()

    msg["Subject"] = f"Hello {name}! We Have Something Special for You"
    msg["From"] = EMAIL
    msg["To"] = receiver

    msg.set_content(f"""
Hi {name},

We are excited to connect with you!

We have some exciting updates and offers to share with you.

Thank you for being part of our community.

Best Regards,
Email Marketing Team
""")

    # HTML email content
    msg.add_alternative(f"""
    <html>
    <body style="font-family: Arial; padding: 20px;">
        <h2>Hello {html.escape(name)}!</h2>
        <p>We are excited to connect with you!</p>
        <p>We have some exciting updates and offers to share with you.</p>
        <p>Thank you for being part of our community.</p>
        <br>
        <b>Best Regards,<br>Email Marketing Team</b>
    </body>
    </html>
    """, subtype="html")

    return msg


# Main campaign
def send_campaign():

    df = pd.read_csv(CSV_FILE)

    if not {"Name", "Email"}.issubset(df.columns):
        raise ValueError("CSV must contain Name and Email columns")

    success = 0
    failed = 0
    report = []

    print(f"\nTotal Recipients: {len(df)}")

    if SEND_EMAILS:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(EMAIL, PASSWORD)
    else:
        server = None
        print("PREVIEW MODE: Emails will not be sent.")

    try:
        for _, row in df.iterrows():

            name = str(row["Name"]).strip()
            receiver = str(row["Email"]).strip()

            if not name or name.lower() == "nan" or not receiver or receiver.lower() == "nan":
                failed += 1
                continue

            try:
                msg = create_email(name, receiver)

                if SEND_EMAILS:
                    server.send_message(msg)
                    success += 1
                    status = "Success"
                    print(f"Email sent to {name}")

                else:
                    print(f"\nTo: {receiver}")
                    print(f"Subject: {msg['Subject']}")
                    print(msg.get_body(preferencelist=("plain",)).get_content())
                    status = "Preview"

                report.append({
                    "Name": name,
                    "Email": receiver,
                    "Status": status
                })

            except Exception as e:
                failed += 1
                print(f"Failed: {name} - {e}")

                report.append({
                    "Name": name,
                    "Email": receiver,
                    "Status": "Failed"
                })

    finally:
        if server:
            server.quit()

    # Save campaign report
    pd.DataFrame(report).to_csv("campaign_report.csv", index=False)

    print("\n========== CAMPAIGN REPORT ==========")
    print("Total Recipients:", len(df))
    print("Successfully Sent:", success)
    print("Failed:", failed)
    print("Report saved: campaign_report.csv")
    print("=====================================")


# Execute program
if __name__ == "__main__":

    if not EMAIL or (SEND_EMAILS and not PASSWORD):
        print("Please configure your Gmail credentials in .env")

    elif not os.path.exists(CSV_FILE):
        print("CSV file not found!")

    else:
        send_campaign()