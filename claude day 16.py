import os
import smtplib
from email.message import EmailMessage
from pathlib import Path


def build_email(sender, to, subject, body, attachment_path=None):
    if not to:
        raise ValueError("Recipient is required")

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    if attachment_path is not None:
        with open(attachment_path, "rb") as f:
            data = f.read()
        msg.add_attachment(
            data,
            maintype="application",
            subtype="octet-stream",
            filename=Path(attachment_path).name,
        )

    return msg


def send_mail(msg):
    address = os.environ.get("mailid")
    password = os.environ.get("Password")

    if not address or not password:
        return False

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10) as server:
            server.login(address, password)
            server.send_message(msg)
    except (smtplib.SMTPException, OSError):
        return False
    else:
        return True


def main():
    address = os.environ.get("mailid")
    if not address:
        print("Email address is not set")
        return

    csv_path = Path(__file__).parent / "users.csv"
    if not csv_path.exists():
        print(f"{csv_path.name} not found next to this script")
        return

    msg = build_email(address, address, "Day 16 test", "Ye ek test email hai", csv_path)

    if send_mail(msg):
        print("Email sent")
    else:
        print("Failed to send email.")


main()