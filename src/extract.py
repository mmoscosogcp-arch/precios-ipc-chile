import os
import requests
import pandas as pd
from src.config import BCCH_USER
from src.config import BCCH_PASS
from src.config import BASE_URL
from src.config import SERIES
from src.config import FECHA_FIN, FECHA_INICIO


def extraer():
    datos = []
    for name_series, num_serie in SERIES.items():
        params = {
            "user": BCCH_USER,
            "pass": BCCH_PASS,
            "function": "GetSeries",
            "timeseries": num_serie,
            "firstdate": FECHA_INICIO,
            "lastdate": FECHA_FIN,
        }

        try:
            response = requests.get(BASE_URL, params=params)
            if response.status_code == 200:
                data = response.json()
                df = pd.DataFrame(data["Series"]["Obs"])
                df["serie"] = name_series
                datos.append(df)
        except Exception as e:
            print(f"No se pudo cargar la API {name_series}: {e}")
    df = pd.concat(datos)
    return df
