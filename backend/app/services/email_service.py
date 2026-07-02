import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from app.logger import logger

load_dotenv()

EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")


def send_completion_email(document):
    if not EMAIL_SENDER or not EMAIL_PASSWORD:
        logger.warning("Email credentials not configured, skipping email")
        return

    subject = f"✅ Document Processed: {document.filename}"

    body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; padding: 20px;">
        <h2 style="color: #2c3e50;">Document Processing Complete!</h2>
        <p>Your document has been successfully processed by the AI Document Intelligence Platform.</p>

        <table style="border-collapse: collapse; width: 100%;">
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;"><strong>Filename</strong></td>
                <td style="padding: 8px; border: 1px solid #ddd;">{document.filename}</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;"><strong>Status</strong></td>
                <td style="padding: 8px; border: 1px solid #ddd; color: green;">✅ Completed</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;"><strong>Summary</strong></td>
                <td style="padding: 8px; border: 1px solid #ddd;">{document.summary}</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;"><strong>Keywords</strong></td>
                <td style="padding: 8px; border: 1px solid #ddd;">{", ".join(document.keywords or [])}</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;"><strong>People Mentioned</strong></td>
                <td style="padding: 8px; border: 1px solid #ddd;">{", ".join(document.people_mentioned or [])}</td>
            </tr>
            <tr>
                <td style="padding: 8px; border: 1px solid #ddd;"><strong>Important Dates</strong></td>
                <td style="padding: 8px; border: 1px solid #ddd;">{", ".join(document.important_dates or [])}</td>
            </tr>
        </table>

        <br>
        <p>View full results at: <a href="http://localhost:8000/documents/{document.id}">http://localhost:8000/documents/{document.id}</a></p>

        <p style="color: #888; font-size: 12px;">AI Document Intelligence Platform</p>
    </body>
    </html>
    """

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = EMAIL_SENDER
        msg["To"] = EMAIL_RECEIVER
        msg.attach(MIMEText(body, "html"))

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())

        logger.info(f"Email sent successfully for document {document.id}")

    except Exception as e:
        logger.error(f"Failed to send email: {e}")
        raise