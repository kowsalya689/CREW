import os
import boto3

S3_BUCKET = os.getenv("AWS_S3_BUCKET")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

s3_client = boto3.client(
    "s3",
    region_name=AWS_REGION
)


def upload_file_to_s3(file, object_key):
    s3_client.upload_fileobj(
        file,
        S3_BUCKET,
        object_key
    )
    return object_key