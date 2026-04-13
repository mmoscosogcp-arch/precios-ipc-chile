
import pandas as pd


def transformar(df):
    df = df.rename(columns={"indexDateString": "fecha", "value": "valor"})
    df["fecha"] = pd.to_datetime(df["fecha"], format="%d-%m-%Y")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df = df[df["statusCode"] == "OK"]
    df = df.drop(columns=["statusCode"])
    df = df.sort_values(by=["serie", "fecha"])
    return df
