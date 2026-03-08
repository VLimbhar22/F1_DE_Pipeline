
from src.utils.constants import AWS_BUCKET_NAME, OUTPUT_PATH_RAW, AWS_RAW_FOLDER_NAME
from src.etls.s3_upload import connect_to_s3, create_or_replace_if_not_exist, s3_upload_file


def upload_to_s3(**kwargs):

    #file_path = ti.xcom_pull(task_ids='extract_data', key='return_value')
    s3 = connect_to_s3()

    create_or_replace_if_not_exist(s3, AWS_BUCKET_NAME, AWS_RAW_FOLDER_NAME)

    s3_upload_file(s3, OUTPUT_PATH_RAW, AWS_BUCKET_NAME, AWS_RAW_FOLDER_NAME)
