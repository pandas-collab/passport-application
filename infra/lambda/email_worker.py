import boto3
import json
import os
from typing import Dict, Any

ses = boto3.client('ses', region_name=os.environ.get('AWS_REGION', 'us-east-1'))

def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """Process booking confirmation emails from SQS"""
    
    try:
        for record in event.get('Records', []):
            message = json.loads(record['body'])
            
            booking_details = message['booking']
            user_email = message['email']
            
            subject = f"Booking Confirmed - Reference: {booking_details['booking_reference']}"
            
            body_text = f"""
Dear Applicant,

Your booking has been confirmed!

Details:
- Office: {booking_details['office_name']}
- Date: {booking_details['date']}
- Time: {booking_details['start_time']} - {booking_details['end_time']}
- Reference: {booking_details['booking_reference']}

Please arrive 15 minutes before your scheduled time.

Thank you,
Passport Booking System
"""
            
            body_html = f"""
<html>
<head><title>Booking Confirmation</title></head>
<body>
<h1>Booking Confirmed</h1>
<p>Dear Applicant,<br>
Your booking has been confirmed!</p>
<ul>
<li><strong>Office:</strong> {booking_details['office_name']}</li>
<li><strong>Date:</strong> {booking_details['date']}</li>
<li><strong>Time:</strong> {booking_details['start_time']} - {booking_details['end_time']}</li>
<li><strong>Reference:</strong> {booking_details['booking_reference']}</li>
</ul>
<p>Please arrive 15 minutes before your scheduled time.</p>
<p>Thank you,<br>Passport Booking System</p>
</body>
</html>
"""
            
            response = ses.send_email(
                Source=os.environ.get('SES_SENDER_EMAIL', 'noreply@passport-booking.com'),
                Destination={'ToAddresses': [user_email]},
                Message={
                    'Subject': {'Data': subject},
                    'Body': {
                        'Text': {'Data': body_text},
                        'Html': {'Data': body_html}
                    }
                }
            )
            
            print(f"Email sent successfully: {response['MessageId']}")
            
    except Exception as e:
        print(f"Error processing email: {str(e)}")
        raise e
    
    return {
        'statusCode': 200,
        'body': json.dumps('Email processing completed')
    }
