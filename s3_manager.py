import boto3
from botocore.exceptions import NoCredentialsError

def list_s3_buckets():
    s3 = boto3.client('s3')
    response = s3.list_buckets()
    print("--- Available AWS S3 Buckets ---")
    for bucket in response['Buckets']:
        print(f"- {bucket['Name']}")

def upload_to_s3(file_name, bucket_name, object_name=None):
    if object_name is None:
        object_name = file_name
    s3 = boto3.client('s3')
    try:
        s3.upload_file(file_name, bucket_name, object_name)
        print(f"Success: '{file_name}' uploaded to S3 bucket '{bucket_name}'.")
    except NoCredentialsError:
        print("Error: AWS IAM credentials not configured.")

if __name__ == "__main__":
    # Example usage with AWS S3
    list_s3_buckets()
    # upload_to_s3("report.csv", "my-company-backup-bucket")
