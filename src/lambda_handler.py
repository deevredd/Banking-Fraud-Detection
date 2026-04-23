from mangum import Mangum
from src.app import app
import logging

# Set up cloud-friendly logging for AWS CloudWatch (Question 8)
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# This is the "Entry Point" AWS Lambda looks for
handler = Mangum(app, lifespan="off")

def lambda_handler(event, context):
    # Question 8: Production Tracing
    # We log the incoming AWS Request ID to correlate with our Internal RID
    logger.info(f"AWS Request ID: {context.aws_request_id}")
    
    # Mangum handles the conversion and calls your FastAPI /predict route
    return handler(event, context)