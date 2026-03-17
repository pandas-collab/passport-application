import smtplib
import os
from email.message import EmailMessage
from typing import Dict

class EmailService:
    @staticmethod
    async def send_booking_confirmation(recipient: str, slot_details: Dict[str, str]):
        sender = os.getenv("SES_FROM", "noreply@passport.local")
        msg = EmailMessage()
        msg["Subject"] = "Slot booking confirmation"
        msg["From"] = sender
        msg["To"] = recipient
        body = f"Dear user,\n\nYour slot at office {slot_details['office_id']} "\
               f"on {slot_details['date']} ({slot_details['start_time']} - {slot_details['end_time']}) "\
               f"has been confirmed.\n\nThank you."
        msg.set_content(body)
        try:
            with smtplib.SMTP(os.getenv("SES_HOST", "localhost"), 587) as smtp:
                smtp.starttls()
                smtp.login(os.getenv("SES_USER"), os.getenv("SES_PASS"))
                smtp.send_message(msg)
        except TimeoutError:
            # TODO: offload to Celery on production
            pass
