import os
import json
import boto3
from typing import Dict, Any

sqs = boto3.client('sqs')
ses = boto3.client('ses')

QUEUE_URL = os.environ.get('SQS_QUEUE_URL')
FROM_EMAIL = os.environ.get('FROM_EMAIL')

def handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """AWS Lambda handler for booking confirmation emails"""
    
    if not QUEUE_URL:
        return {"statusCode": 500, "body": "SQS_QUEUE_URL not set"}
    
    # Poll SQS
    response = sqs.receive_message(
        QueueUrl=QUEUE_URL,
        MaxNumberOfMessages=10,
        WaitTimeSeconds=20
    )
    
    if 'Messages' not in response:
        return {"statusCode": 200, "body": "No messages to process"}
    
    for message in response['Messages']:
        try:
            body = json.loads(message['Body'])
            email = body['email']
            booking_details = body['booking']
            
            subject = "Booking Confirmation - Passport Appointment"
            body_text = f"""
Dear {body.get('username', 'User')},
            
Your booking has been confirmed!
Date: {booking_details['date']}
Time: {booking_details['start_time']} - {booking_details['end_time']}
Booking ID: {booking_details['booking_id']}
            
Thank you for using our service.
            
Regards,
Passport Booking Team
            """
            
            ses.send_raw_email(
                Source=FROM_EMAIL,
                Destinations=[email],
                RawMessage={
                    'Data': f"""From: {FROM_EMAIL}
To: {email}
Subject: {subject}

{body_text}
"""
                }
            )
            
            # Delete message from queue
            sqs.delete_message(
                QueueUrl=QUEUE_URL,
                ReceiptHandle=message['ReceiptHandle']
            )
            
        except Exception as e:
            print(f"Error processing message: {str(e)}")
            continue
    
    return {"statusCode": 200, "body": "Messages processed"}
