import logging
import smtplib
from email.message import EmailMessage

from src.core.config import settings

logger = logging.getLogger(__name__)

def send_email(
    email_to: str,
    subject: str,
    html_content: str,
) -> None:
    """
    Send an email using SMTP settings from the configuration.
    """
    smtp_host = getattr(settings, "SMTP_HOST", None)
    if not smtp_host:
        logger.warning("SMTP_HOST not configured. Email sending skipped.")
        return

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = getattr(settings, "EMAILS_FROM_EMAIL", "info@example.com")
    msg["To"] = email_to
    msg.set_content(html_content, subtype="html")

    try:
        smtp_port = getattr(settings, "SMTP_PORT", 587)
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            if getattr(settings, "SMTP_TLS", True):
                server.starttls()
            
            smtp_user = getattr(settings, "SMTP_USER", None)
            smtp_password = getattr(settings, "SMTP_PASSWORD", None)
            if smtp_user and smtp_password:
                server.login(smtp_user, smtp_password)
                
            server.send_message(msg)
        logger.info(f"Successfully sent email to {email_to}")
    except Exception as e:
        logger.error(f"Failed to send email to {email_to}: {e}")

def send_test_email(email_to: str) -> None:
    """
    Send a test email to verify SMTP configuration.
    """
    project_name = getattr(settings, "PROJECT_NAME", "API Service")
    subject = f"{project_name} - Test Email"
    html_content = f"""
    <html>
        <body>
            <h2>Test email from {project_name}</h2>
            <p>This is an automated test email to confirm SMTP settings are working correctly.</p>
        </body>
    </html>
    """
    send_email(email_to, subject, html_content)
