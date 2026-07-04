from fastapi import FastAPI

from app.services.aws_service import get_current_identity
from app.services.ec2_service import get_ec2_instances
from app.services.s3_service import get_s3_buckets
from app.services.cis_service import (check_public_s3_buckets, check_bucket_encryption,check_cloudtrail_enabled,check_security_groups)
from app.services.dynamodb_service import save_scan
from app.services.iam_service import check_root_mfa
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

    
@app.get("/")
def home():
    return {
        "message": "Cloud Posture Scanner API"
    }


@app.get("/identity")
def identity():
    return get_current_identity()

@app.get("/instances")
def instances():
    return get_ec2_instances()

@app.get("/buckets")
def buckets():
    return get_s3_buckets()

@app.get("/cis-results")
def cis_results():
    return [
        check_public_s3_buckets(),
        check_bucket_encryption(),
        check_cloudtrail_enabled(),
        check_security_groups(),
        check_root_mfa()

    ]

@app.post("/scan")
def run_scan():

    results = {
        "instances": get_ec2_instances(),
        "buckets": get_s3_buckets(),
        "cis_results": [
            check_public_s3_buckets(),
            check_bucket_encryption(),
            check_cloudtrail_enabled(),
            check_security_groups(),
            check_root_mfa()
        ]
    }

    return save_scan(results)