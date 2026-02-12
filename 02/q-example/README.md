# Feedback Application

A simple feedback application built with AWS CDK v2, featuring:

- **API Gateway**: REST API with GET / and POST /feedbacks endpoints
- **Lambda Functions**: 
  - Landing page function (returns HTML form)
  - Feedback processing function (saves to DynamoDB and sends SNS notification)
- **DynamoDB**: Stores feedback submissions
- **SNS**: Sends email notifications for new feedback

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Bootstrap CDK (if not done before):
```bash
cdk bootstrap
```

3. Deploy the stack:
```bash
cdk deploy
```

4. Subscribe to SNS topic for email notifications:
```bash
aws sns subscribe --topic-arn <SNS_TOPIC_ARN> --protocol email --notification-endpoint your-email@example.com
```

## Usage

- Visit the API Gateway URL to see the landing page
- Submit feedback through the form
- Check your email for notifications
- View feedback in DynamoDB table

## Cleanup

```bash
cdk destroy
```