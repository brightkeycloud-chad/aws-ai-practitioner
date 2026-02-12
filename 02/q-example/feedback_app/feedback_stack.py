from aws_cdk import (
    Stack,
    aws_lambda as _lambda,
    aws_apigateway as apigw,
    aws_dynamodb as dynamodb,
    aws_sns as sns,
    aws_iam as iam,
    RemovalPolicy
)
from constructs import Construct

class FeedbackStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # DynamoDB Table
        feedback_table = dynamodb.Table(
            self, "FeedbackTable",
            table_name="feedback-table",
            partition_key=dynamodb.Attribute(
                name="id",
                type=dynamodb.AttributeType.STRING
            ),
            removal_policy=RemovalPolicy.DESTROY
        )

        # SNS Topic
        feedback_topic = sns.Topic(
            self, "FeedbackTopic",
            topic_name="feedback-notifications"
        )

        # Landing Page Lambda
        landing_function = _lambda.Function(
            self, "LandingPageFunction",
            runtime=_lambda.Runtime.PYTHON_3_11,
            handler="landing.handler",
            code=_lambda.Code.from_asset("lambda"),
        )

        # Send Feedback Lambda
        feedback_function = _lambda.Function(
            self, "SendFeedbackFunction",
            runtime=_lambda.Runtime.PYTHON_3_11,
            handler="feedback.handler",
            code=_lambda.Code.from_asset("lambda"),
            environment={
                "TABLE_NAME": feedback_table.table_name,
                "SNS_TOPIC_ARN": feedback_topic.topic_arn
            }
        )

        # Grant permissions
        feedback_table.grant_write_data(feedback_function)
        feedback_topic.grant_publish(feedback_function)

        # API Gateway
        api = apigw.RestApi(
            self, "FeedbackApi",
            rest_api_name="Feedback Service"
        )

        # Root resource for landing page
        api.root.add_method(
            "GET",
            apigw.LambdaIntegration(landing_function)
        )

        # Feedbacks resource
        feedbacks = api.root.add_resource("feedbacks")
        feedbacks.add_method(
            "POST",
            apigw.LambdaIntegration(feedback_function)
        )