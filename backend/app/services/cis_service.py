import boto3
from botocore.exceptions import ClientError


def check_public_s3_buckets():

    s3 = boto3.client("s3")

    response = s3.list_buckets()

    public_buckets = []

    for bucket in response["Buckets"]:

        try:
            status = s3.get_bucket_policy_status(
                Bucket=bucket["Name"]
            )

            if status["PolicyStatus"]["IsPublic"]:
                public_buckets.append(bucket["Name"])

        except ClientError:
            pass

    if len(public_buckets) == 0:
        return {
            "check": "No S3 buckets publicly accessible",
            "status": "PASS",
            "evidence": "All buckets are private"
        }

    return {
        "check": "No S3 buckets publicly accessible",
        "status": "FAIL",
        "evidence": public_buckets
    }



def check_bucket_encryption():

    s3 = boto3.client("s3")

    response = s3.list_buckets()

    unencrypted = []

    for bucket in response["Buckets"]:

        try:
            s3.get_bucket_encryption(
                Bucket=bucket["Name"]
            )

        except ClientError:
            unencrypted.append(bucket["Name"])

    if len(unencrypted) == 0:
        return {
            "check": "All S3 buckets encrypted",
            "status": "PASS",
            "evidence": "All buckets have encryption enabled"
        }

    return {
        "check": "All S3 buckets encrypted",
        "status": "FAIL",
        "evidence": unencrypted
    }



def check_cloudtrail_enabled():

    cloudtrail = boto3.client("cloudtrail")

    response = cloudtrail.describe_trails()

    trails = response.get("trailList", [])

    if len(trails) > 0:
        return {
            "check": "CloudTrail enabled",
            "status": "PASS",
            "evidence": f"{len(trails)} trail(s) configured"
        }

    return {
        "check": "CloudTrail enabled",
        "status": "FAIL",
        "evidence": "No CloudTrail trails configured"
    }


def check_security_groups():

    ec2 = boto3.client("ec2")

    response = ec2.describe_security_groups()

    insecure_groups = []

    for sg in response["SecurityGroups"]:

        for permission in sg.get("IpPermissions", []):

            from_port = permission.get("FromPort")

            if from_port in [22, 3389]:

                for ip in permission.get("IpRanges", []):

                    if ip.get("CidrIp") == "0.0.0.0/0":

                        insecure_groups.append(sg["GroupName"])

    if len(insecure_groups) == 0:

        return {
            "check": "Security groups not open to SSH/RDP",
            "status": "PASS",
            "evidence": "No insecure security groups found"
        }

    return {
        "check": "Security groups not open to SSH/RDP",
        "status": "FAIL",
        "evidence": insecure_groups
    }