import boto3

client = boto3.client('s3')
bucket_name = 'monishbucket2342543'
location = 'ap-south-1'

response = client.create_bucket(Bucket=bucket_name, CreateBucketConfiguration={'LocationConstraint': location})
print(response["ResponseMetadata"]["HTTPHeaders"]["location"])
