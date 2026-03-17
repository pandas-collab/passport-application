import boto3
from typing import Dict, Any
import os
from datetime import datetime

# Initialize AWS SES client
SES_REGION = os.getenv("SES_REGION", "us-east-1")
ses_client = boto3.client('ses', region_name=SES_REGION)

# Email configuration
SENDER_EMAIL = os.getenv("SES_SENDER_EMAIL", "noreply@passport-booking.com")
SENDER_NAME = "Passport Booking System"

def send_confirmation_email(
    recipient_email: str,
    booking_details: Dict[str, Any],
    slot_details: Dict[str, Any]
) -> bool:
    """Send booking confirmation email via AWS SES."""
    
    try:
        subject = f"Passport Appointment Confirmed - {booking_details['reference']}"
        
        # Format slot details
        slot_info = f"""
Office: Office #{slot_details['office_id']}
Date: {slot_details['date']}
Time: {slot_details['start_time']} - {slot_details['end_time']}
Booking Reference: {booking_details['reference']}
        """.strip()
        
        # Plain text body
        body_text = f"""
Dear Passport Applicant,

Your passport appointment has been confirmed!

{slot_info}

Please arrive at least 15 minutes before your appointment time.
Bring your booking confirmation and required documents.

If you need to cancel or reschedule, visit our website and log into your account.

Thank you,
Passport Booking Team
        """.strip()
        
        # HTML body
        body_html = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
        .header {{ background-color: #007bff; color: white; padding: 20px; text-align: center; }}
        .content {{ padding: 20px; }}
        .details {{ background-color: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0; }}
        .reference {{ font-family: monospace; font-weight: bold; font-size: 1.2em; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Passport Appointment Confirmed</h1>
    </div>
    <div class="content">
        <h2>Booking Details</h2>
        <div class="details">
            <p><strong>Appointment Date:</strong> {slot_details['date']}</p>
            <p><strong>Time:</strong> {slot_details['start_time']} - {slot_details['end_time']}</p>
            <p><strong>Office:</strong> Office #{slot_details['office_id']}</p>
            <p><strong>Booking Reference:</strong> <span class="reference">{booking_details['reference']}</span></p>
        </div>
        
        <h3>Important Reminders:</h3>
        <ul>
            <li>Arrive 15 minutes before your appointment time</li>
            <li>Bring your booking confirmation and required documents</li>
            <li>Valid ID and passport-related documents required</li>
            <li>Visit our website to cancel or reschedule if needed</li>
        </ul>
        
        <p>If you have any questions, please contact our support team.</p>
        
        <p>Thank you,<br>Passport Booking Team</p>
    </div>
</body>
</html>
        """.strip()
        
        response = ses_client.send_email(
            Source=f"{SENDER_NAME} <{SENDER_EMAIL}>",
            Destination={'ToAddresses': [recipient_email]},
            Message={
                'Subject': {
                    'Data': subject,
                    'Charset': 'UTF-8'
                },
                'Body': {
                    'Text': {
                        'Data': body_text,
                        'Charset': 'UTF-8'
                    },
                    'Html': {
                        'Data': body_html,
                        'Charset': 'UTF-8'
                    }
                }
            }
        )
        
        return response.get('MessageId') is not None
        
    except Exception as e:
        print(f"Failed to send email: {str(e)}")
        return False


def send_cancellation_email(
    recipient_email: str,
    booking_reference: str,
    slot_date: str,
    slot_time: str
) -> bool:
    """Send booking cancellation email via AWS SES."""
    
    try:
        subject = f"Passport Appointment Cancelled - {booking_reference}"
        
        body_text = f"""
Dear Passport Applicant,

Your appointment for {slot_date} at {slot_time} has been cancelled.

Booking Reference: {booking_reference}

You can book a new appointment by logging into your account.

Thank you,
Passport Booking Team
        """.strip()
        
        body_html = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
        .header {{ background-color: #dc3545; color: white; padding: 20px; text-align: center; }}
        .content {{ padding: 20px; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Appointment Cancelled</h1>
    </div>
    <div class="content">
        <p>Your appointment for <strong>{slot_date}</strong> at <strong>{slot_time}</strong> has been cancelled.</p>
        <p>Booking Reference: <strong>{booking_reference}</strong></p>
        <p>You can book a new appointment by logging into your account.</p>
    </div>
</body>
</html>
        """.strip()
        
        response = ses_client.send_email(
            Source=f"{SENDER_NAME} <{SENDER_EMAIL}>",
            Destination={'ToAddresses': [recipient_email]},
            Message={
                'Subject': {
                    'Data': subject,
                    'Charset': 'UTF-8'
                },
                'Body': {
                    'Text': {
                        'Data': body_text,
                        'Charset': 'UTF-8'
                    },
                    'Html': {
                        'Data': body_html,
                        'Charset': 'UTF-8'
                    }
                }
            }
        )
        
        return response.get('MessageId') is not None
        
    except Exception as e:
        print(f"Failed to send cancellation email: {str(e)}")
        return False
