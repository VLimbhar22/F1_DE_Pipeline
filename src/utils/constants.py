import configparser
import os

parser = configparser.ConfigParser()
parser.read(os.path.join(os.path.dirname(os.path.dirname(__file__)), '../config/config.conf'))
#BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
#parser.read(os.path.join(BASE_DIR, "config", "config.conf"))


DB_HOST = parser.get('database', 'database_host')
DB_NAME = parser.get('database', 'database_name')
DB_PORT = parser.get('database', 'database_port')
DB_USER = parser.get('database', 'database_username')
DB_PASSWORD = parser.get('database', 'database_password')

#INPUT_PATH = parser.get('file_paths', 'input_path')
OUTPUT_PATH_RAW = parser.get('file_paths', 'output_path_raw')
OUTPUT_PATH_BRONZE = parser.get('file_paths', 'output_path_bronze')
OUTPUT_PATH_SILVER = parser.get('file_paths', 'output_path_silver')
OUTPUT_PATH_GOLD = parser.get('file_paths', 'output_path_gold')

AWS_ACCESS_KEY_ID = parser.get('aws', 'aws_access_key_id')
AWS_SECRET_ACCESS_KEY = parser.get('aws', 'aws_secret_access_key')
AWS_REGION = parser.get('aws', 'aws_region')
AWS_BUCKET_NAME = parser.get('aws', 'aws_bucket_name')
AWS_RAW_FOLDER_NAME = parser.get('aws', 'aws_raw_folder_name')
AWS_BRONZE_FOLDER_NAME = parser.get('aws', 'aws_bronze_folder_name')
AWS_SILVER_FOLDER_NAME = parser.get('aws', 'aws_silver_folder_name')
AWS_GOLD_FOLDER_NAME = parser.get('aws', 'aws_gold_folder_name')


raw_years = parser.get('race_settings', 'input_years')
YEARS = [int(y.strip()) for y in raw_years.split(',')]
SESSION_TYPE = parser.get('race_settings', 'session')




