import boto3
from botocore.exceptions import ClientError


def get_s3_buckets():
    s3_client = boto3.client("s3")

    response = s3_client.list_buckets()

    buckets = []

    for bucket in response["Buckets"]:

        bucket_name = bucket["Name"]

        # Get bucket region
        location = s3_client.get_bucket_location(Bucket=bucket_name)
        region = location["LocationConstraint"] or "us-east-1"

        # Check encryption
        try:
            s3_client.get_bucket_encryption(Bucket=bucket_name)
            encrypted = True
        except ClientError:
            encrypted = False

        # Check public/private
        try:
            policy = s3_client.get_bucket_policy_status(Bucket=bucket_name)
            public = policy["PolicyStatus"]["IsPublic"]
        except ClientError:
            public = False

        buckets.append(
            {
                "bucket_name": bucket_name,
                "region": region,
                "encrypted": encrypted,
                "public": public,
            }
        )

    return buckets