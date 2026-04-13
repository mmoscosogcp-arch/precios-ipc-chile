
from src.extract import extraer
from src.transform import transformar
from src.load import cargar


def ejecutar_pipeline():
    extraer_datos = extraer()
    transformar_datos = transformar(extraer_datos)
    cargar(transformar_datos)


if __name__ == "__main__":
    ejecutar_pipeline()
