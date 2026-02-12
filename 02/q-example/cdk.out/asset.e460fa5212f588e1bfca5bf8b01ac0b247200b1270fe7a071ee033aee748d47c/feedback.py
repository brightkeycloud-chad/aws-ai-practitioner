import json
import boto3
import uuid
import os
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')

def handler(event, context):
    try:
        # Parse request body
        body = json.loads(event['body'])
        message = body.get('message')
        email = body.get('email')
        
        if not message or not email:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Message and email are required'})
            }
        
        # Save to DynamoDB
        table = dynamodb.Table(os.environ['TABLE_NAME'])
        feedback_id = str(uuid.uuid4())
        
        table.put_item(
            Item={
                'id': feedback_id,
                'message': message,
                'email': email,
                'timestamp': datetime.utcnow().isoformat()
            }
        )
        
        # Send SNS notification
        sns.publish(
            TopicArn=os.environ['SNS_TOPIC_ARN'],
            Message=f"New feedback received:\n\nFrom: {email}\nMessage: {message}",
            Subject="New Feedback Submission"
        )
        
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'POST'
            },
            'body': json.dumps({'message': 'Feedback submitted successfully'})
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }