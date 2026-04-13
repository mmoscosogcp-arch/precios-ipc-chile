# isort: skip_file
from airflow.operators.python import PythonOperator
from airflow import DAG
from datetime import datetime
import sys
import os


def _ejecutar():
    sys.path.insert(0, os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))))
    from main import ejecutar_pipeline
    ejecutar_pipeline()


with DAG(
    dag_id="ipc_pipeline",
    start_date=datetime(2026, 4, 10),
    schedule="0 9 1 * *",
    catchup=False
) as dag:

    tarea_ejecutar_pipeline = PythonOperator(
        task_id="ejecutar_ipc_pipeline",
        python_callable=_ejecutar,
        dag=dag
    )
