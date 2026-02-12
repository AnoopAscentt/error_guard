def send_error_email(event):
    print("\n🚨 ERROR EVENT CAPTURED")
    for key, value in event.items():
        print(f"{key}: {value}")


"""import smtplib
import os
from email.mime.text import MIMEText


def send_error_email(event):
    sender = os.getenv("ERROR_SENDER_EMAIL")
    receiver = os.getenv("ERROR_RECEIVER_EMAIL")
    password = os.getenv("ERROR_EMAIL_PASSWORD")

    if not all([sender, receiver, password]):
        print("Email configuration missing. Skipping email send.")
        return

    message = MIMEText(str(event))
    message["Subject"] = "Application Error Detected"
    message["From"] = sender
    message["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.sendmail(sender, receiver, message.as_string())
"""