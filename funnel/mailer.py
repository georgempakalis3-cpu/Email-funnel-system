import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()


class Mailer:
    """Handles SMTP connection and email sending."""

    def __init__(self):
        self.host = os.getenv("SMTP_HOST", "smtp.gmail.com")
        self.port = int(os.getenv("SMTP_PORT", 587))
        self.user = os.getenv("SMTP_USER")
        self.password = os.getenv("SMTP_PASSWORD")
        self.sender_name = os.getenv("SENDER_NAME", "My Business")

        if not self.user or not self.password:
            raise ValueError("SMTP_USER and SMTP_PASSWORD must be set in .env")

    def send(self, to_email: str, subject: str, html_body: str, text_body: str = "") -> bool:
        """
        Send an email to a single recipient.

        Args:
            to_email: Recipient email address.
            subject: Email subject line.
            html_body: HTML version of the email body.
            text_body: Plain-text fallback (optional).

        Returns:
            True if sent successfully, False otherwise.
        """
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = f"{self.sender_name} <{self.user}>"
        msg["To"] = to_email

        if text_body:
            msg.attach(MIMEText(text_body, "plain"))
        msg.attach(MIMEText(html_body, "html"))

        try:
            with smtplib.SMTP(self.host, self.port) as server:
                server.ehlo()
                server.starttls()
                server.login(self.user, self.password)
                server.sendmail(self.user, to_email, msg.as_string())
            return True
        except Exception as e:
            print(f"[Mailer] Failed to send to {to_email}: {e}")
            return False
