from dotenv import load_dotenv
import os

load_dotenv()  # carga el .env

# Credenciales Banco Central (desde variables de entorno)
BCCH_USER = os.getenv('BCCH_USER')
BCCH_PASS = os.getenv('BCCH_PASS')

# API
BASE_URL = "https://si3.bcentral.cl/SieteRestWS/SieteRestWS.ashx"


# Series a extraer
SERIES = {
    "ipc_general": "F074.IPC.IND.Z.EP23.C.M",
    "ipc_alimentos":  "F074.IPCA.IND.Z.2023.C.M",
    "ipc_vivienda":   "F074.IPCVIV.IND.Z.2023.C.M",
    "ipc_combustible": "F074.IPCCB.IND.Z.2013.C.M",
}

# Rango de fechas
FECHA_INICIO = "2020-01-01"
FECHA_FIN = "2026-04-01"

# GCP
GCP_PROJECT = "precios-chile"
GCP_BUCKET = "precios-chile-raw"
BQ_DATASET = "ipc_chile"
BQ_TABLE = "series_ipc"
GCP_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
