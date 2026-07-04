import boto3
from datetime import datetime


dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table("cloud-posture-scans")


def save_scan(scan_data):

    scan_id = datetime.utcnow().isoformat()

    item = {
        "scan_id": scan_id,
        **scan_data
    }

    table.put_item(Item=item)

    return item