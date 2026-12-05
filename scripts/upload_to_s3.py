"""Uploads raw dataset to structured Amazon S3 prefix using default AWS credential chain."""
import argparse
from pathlib import Path

import boto3
from botocore.exceptions import BotoCoreError, ClientError


def upload_file_to_s3(local_path: str, bucket_name: str, s3_key: str, region: str = "us-east-1") -> str:
    file_path = Path(local_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Local file not found: {file_path}")

    s3_client = boto3.client("s3", region_name=region)
    try:
        s3_client.upload_file(str(file_path), bucket_name, s3_key)
        s3_uri = f"s3://{bucket_name}/{s3_key}"
        print(f"Successfully uploaded {file_path.name} -> {s3_uri}")
        return s3_uri
    except (BotoCoreError, ClientError) as exc:
        raise RuntimeError(f"Failed to upload to S3: {exc}") from exc


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--bucket", required=True, help="Target S3 bucket name")
    parser.add_argument("--file", default="data/raw/telco_churn.csv")
    parser.add_argument("--key", default="v1/raw/telco_churn.csv")
    args = parser.parse_args()
    upload_file_to_s3(args.file, args.bucket, args.key)