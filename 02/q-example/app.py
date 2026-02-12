#!/usr/bin/env python3
import aws_cdk as cdk
from feedback_app.feedback_stack import FeedbackStack

app = cdk.App()
FeedbackStack(app, "FeedbackStack")
app.synth()