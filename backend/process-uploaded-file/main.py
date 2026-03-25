import boto3
import logging
import os
from datetime import datetime

logger = logging.getLogger()
logger.setLevel(logging.INFO)

ALLOWED_EXTENTIONS=[".jpg",".jpeg",".png",".pdf"]

#ENV from GIT
UPLOAD_BUCKET = os.environ('UPLOAD_BUCKET')
SNS_TOPIC_ARN = os.environ('SNS_TOPIC_ARN')

sns=boto3.client("sns")

def lambda_handler(event, context):
    s3 = boto3.client("s3")

    record = event['Records'][0]
    bucket_name = record['s3']['bucket']['name']
    object_key = record['s3']['object']['name']

    logger.info(f"New file uploaded to s3://{bucket_name}/{object_key}")

    if bucket_name!=UPLOAD_BUCKET:
        logger.warning(f"upload to unexpected bucket:{bucket_name}")
        return {
            "statusCode":403,            
            "body":f"file uploaded to unauthorized bucket: {bucket_name}"
        }
    if not is_valid_file_type(object_key):
        logger.warning(f"invalid file type:{bucket_name}")
        return {
            "statusCode":400,            
            "body":f"unsupported file type uploaded: {bucket_name}"
        }
    #timestamp
    timestamp= datetime.utcnow().strftime("%Y-%m-%d %H-%M-%S UTC")
    logger.info(f"Valid screenshot recieved {object_key} at {timestamp}")

    #send sns notification
    message = f"A file has been uploaded:\n\nFile: {object_key}\nTime: {timestamp}\nBucket: {bucket_name}"
    subject = "Devops Accelartor - New file uploaded"

    try:
        sns.publish(
            TopicArn = SNS_TOPIC_ARN,
            Message=message,
            Subjec=subject
        )
        logger.info("SNS Notification sent successfully!")
    except Exception as e:
        logger.error(f"failed to sent SNS Notification {e}")

        return {            
            "statusCode":200,
            "body":f"File {object_key} processed successfully"
        }
    

def is_valid_file_type(key):
    for ext in ALLOWED_EXTENTIONS:
        if key.lower().endswith(ext):
            return True
    return False

# " use zip -r lambda.zip . " because AWS Lambda requires your code and all its dependencies to be bundled into a single deployment package for it to run in their serverless environment.
