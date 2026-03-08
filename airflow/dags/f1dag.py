from airflow import DAG
from datetime import datetime
from airflow.operators.python import PythonOperator
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pipelines import extract_f1_data, aws_s3_pipeline


default_args= {

    'owner': 'Vedant Limbhare',
    'start_date': datetime(2025, 11, 16)
}

dag = DAG(
    'F1_Data_Engineering_Pipeline',
    default_args=default_args,
    schedule_interval='@once',
    catchup = False,
    tags=['F1', 'Data Engineering']
)

#extract_task = PythonOperator(
#    task_id='extract_data',
#    python_callable=extract_f1_data.f1_data_pipeline,
#    dag=dag
#)


upload_s3_task = PythonOperator(
    task_id = "upload_to_s3",
    python_callable = aws_s3_pipeline.upload_to_s3,
    dag = dag
)

#extract_task >> upload_s3_task
