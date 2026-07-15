import boto3
from botocore.exceptions import ClientError

aws_management_console = boto3.session.Session(profile_name='dev')

s3 = aws_management_console.client('s3',region_name='eu-north-1')

bucket_name = "us-airline-project"

def check_bucket(bucket_name):
    try:
        s3.head_bucket(Bucket=bucket_name)
        return True   
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == '404':
            print(f" bucket not present {bucket_name} ")
            return False

def create_bucket(bucket_name):
    bucket = s3.create_bucket(
                    Bucket=bucket_name,           
                    CreateBucketConfiguration={            
                    'LocationConstraint': 'eu-north-1'
                    }
    )
    print(bucket['BucketArn'])

def upload_files(bucket_name):

    for month in range(1, 13):

        file_name = "On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2010_{}.csv".format(month)

        s3.upload_file(
            "Extracted_Files/" + file_name,
            bucket_name,
            file_name
        )

        print(file_name, "uploaded")    


isBucket = check_bucket(bucket_name)
if isBucket:
    print(' bucket is present')
else:
    print(' bucket is not present')
    create_bucket(bucket_name)

upload_files(bucket_name)





