import boto3

def get_current_identity():

    sts_client = boto3.client("sts")

    response = sts_client.get_caller_identity()

    return response