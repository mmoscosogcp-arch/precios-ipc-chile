
from google.cloud import storage
from google.cloud import bigquery
from src.config import GCP_BUCKET
from src.config import GCP_PROJECT
from src.config import BQ_DATASET
from src.config import BQ_TABLE


def cargar(df):
    try:
        client = storage.Client(project=GCP_PROJECT)
        bucket = client.bucket(GCP_BUCKET)
        blob = bucket.blob("ipc/ipc_chile.csv")
        blob.upload_from_string(df.to_csv(index=False),
                                content_type="text/csv")
        client = bigquery.Client(project=GCP_PROJECT)
        table_id = f"{GCP_PROJECT}.{BQ_DATASET}.{BQ_TABLE}"
        job = client.load_table_from_dataframe(df, table_id,
                                               job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE"))
        job.result()
        print(f"CSV subido a gs://{GCP_BUCKET}/ipc/ipc_chile.csv")
        print(f"Datos cargados en BigQuery: {table_id}")
    except Exception as e:
        print(f"Hubo un problema con la carga: {e}")
