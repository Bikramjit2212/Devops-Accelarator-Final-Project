import json
import os
import boto3
import uuid 

s3 = boto3.client('s3')
BUCKET_NAME = os.environ["BUCKET_NAME"]

def lambda_handler(event, context):
    # handle CORS (cross origin resource sharing),(frontend will not connect to backend) preflight request
    if event.get("httpMethod")== "OPTIONS":
        return {
            "statusCode":200,
            "headers": {
               "Access-Control-Allow-Origin":"*",
               "Access-Control-Allow-Headers":"*",
               "Access-Control-Allow-Methods":"OPTIONS,POST,GET",
            },
            "body":json.dumps("CORS predefined success")
        }
    try:
        body = json.loads(event['body'])
        filename= body.get("filename")
        content_type= body.get("contentType")
        full_name= body.get("fullName")
        email=body.get("email")
        notes=body.get("notes")
        #log process
        print(f"Recieved upload from {full_name} ({email}), Notes:{notes}")
        if not filename or not content_type:
            return {
            "statusCode":200,
            "headers": {
               "Access-Control-Allow-Origin":"*",
               "Access-Control-Allow-Headers":"*",
               "Access-Control-Allow-Methods":"OPTIONS,POST,GET",
            },
            "body":json.dumps("Missing filename or ContentType")
        }
        key = f"{uuid.uuid4()}_{filename}"
        presigned_url = s3.generate_presigned_url(
            'put_object',
            Params={'Bucket': BUCKET_NAME, 'Key': key, "Content-Type": content_type},
            ExpiresIn=300)
        return {
            "statusCode":200,
            "headers": {
               "Access-Control-Allow-Origin":"*",
               "Access-Control-Allow-Headers":"*",
               "Access-Control-Allow-Methods":"OPTIONS,POST,GET",
            },
            "body":json.dumps({"uploaded URL": {presigned_url}, "Key":{key}})
        }
    except Exception as e:
        return {
            "statusCode":200,
            "headers": {
               "Access-Control-Allow-Origin":"*",
               "Access-Control-Allow-Headers":"*",
               "Access-Control-Allow-Methods":"OPTIONS,POST,GET",
            },
            "body":json.dumps({"message": "Error Generating URL", "error":str(e)})
        }
    
    # " use zip -r lambda.zip . " -> because AWS Lambda requires your code and all its dependencies to be bundled into a single deployment package for it to run in their serverless environment.