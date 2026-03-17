from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr
from jinja2 import Environment, FileSystemLoader
import smtplib
import os
from typing import Optional
from app.core.logging import logger
from app.core.config import settings

class EmailService:
    def __init__(self):
        self.template_env = Environment(
            loader=FileSystemLoader('templates'),
            autoescape=True  # Always escape HTML
        )
        self.smtp_server = settings.SMTP_SERVER
        self.smtp_port = settings.SMTP_PORT
        self.smtp_user = settings.SMTP_USER
        self.smtp_password = settings.SMTP_PASSWORD
        
    def _sanitize_email(self, email: str) -> str:
        """Sanitize email addresses"""
        email = email.strip().lower()
        if '@' not in email or '..' in email:
            raise ValueError("Invalid email format")
        return email
    
    async def send_confirmation_email(
        self, 
        to_email: str, 
        booking, 
        slot
    ) -> bool:
        """Send booking confirmation email with sanitized content"""
        try:
            template = self.template_env.get_template('confirmation_email.html')
            
            # Sanitize all dynamic data
            sanitized_data = {
                'user_email': self._sanitize_email(to_email),
                'booking_id': str(booking.id),
                'slot_datetime': slot.start_time.strftime('%Y-%m-%d %H:%M'),
                'slot_duration': f"{slot.duration} minutes",
                'service_name': str(slot.service_name),  # Sanitize
                'confirmation_link': f"{settings.FRONTEND_URL}/confirm/{booking.confirmation_token}"
            }
            
            html_body = template.render(**sanitized_data)
            
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f"Booking Confirmed - Appointment #{booking.id}"
            msg['From'] = formataddr((settings.SENDER_NAME, settings.SENDER_EMAIL))
            msg['To'] = self._sanitize_email(to_email)
            
            html_part = MIMEText(html_body, 'html')
            msg.attach(html_part)
            
            # Connect securely to SMTP
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.send_message(msg)
                
            logger.info(f"Confirmation email sent to {to_email}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send email: {str(e)}")
            return False
