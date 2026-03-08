
import os
import s3fs
from src.utils.constants import AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY



def connect_to_s3():
    try:
        s3 = s3fs.S3FileSystem(anon = False,
                               key = AWS_ACCESS_KEY_ID,
                               secret = AWS_SECRET_ACCESS_KEY)

        return s3
    except Exception as e:
        print(e)

    
def create_or_replace_if_not_exist(s3, bucket, folder):
    try:
        if not s3.exists(bucket):
            s3.mkdir(bucket/folder)
            print('Bucket Created')
        else:
            print('Bucket exists')

    except Exception as e:
        print(e)

def s3_upload_file(s3, filepath, bucket, folder):
    try:
        for root, _, files in os.walk(filepath):
            for file in files:
                full_path = os.path.join(root, file)
                s3_key = full_path.replace(filepath + '/', '')
                s3.put(full_path, f"{bucket}/{folder}/{s3_key}")
                print(f'Uploaded {file} to S3 bucket {bucket} as {s3_key}')
    except FileNotFoundError:
        print('File not found')






