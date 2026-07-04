import boto3
import csv
import io
import time


def check_root_mfa():

    iam = boto3.client("iam")

    # Generate the credential report
    iam.generate_credential_report()

    # Wait a moment for AWS to generate it
    time.sleep(2)

    # Download the report
    report = iam.get_credential_report()

    content = report["Content"].decode("utf-8")

    reader = csv.DictReader(io.StringIO(content))

    for row in reader:

        if row["user"] == "<root_account>":

            if row["mfa_active"] == "true":

                return {
                    "check": "Root account MFA enabled",
                    "status": "PASS",
                    "evidence": "Root account has MFA enabled"
                }

            return {
                "check": "Root account MFA enabled",
                "status": "FAIL",
                "evidence": "Root account MFA is disabled"
            }

    return {
        "check": "Root account MFA enabled",
        "status": "UNKNOWN",
        "evidence": "Root account not found in credential report"
    }