# Pipeline IPC Chile — GCP

Pipeline ETL que extrae series del Índice de Precios al Consumidor (IPC) desde la API del Banco Central de Chile, las transforma y las carga en Google Cloud Platform.

## Arquitectura

```
Banco Central de Chile API
        │
        ▼
   extract.py        ← extrae 4 series IPC vía REST API
        │
        ▼
  transform.py       ← limpia fechas, convierte tipos, filtra registros OK
        │
        ▼
    load.py          ← sube CSV a Cloud Storage + carga en BigQuery
        │
   ┌────┴────┐
   ▼         ▼
Cloud      BigQuery
Storage    (data warehouse)
```

El pipeline se orquesta con **Apache Airflow** y se ejecuta automáticamente el primer día de cada mes.

## Series extraídas

| Serie | Descripción |
|---|---|
| `ipc_general` | IPC General |
| `ipc_alimentos` | IPC Alimentos y bebidas no alcohólicas |
| `ipc_vivienda` | IPC Vivienda y servicios básicos |
| `ipc_combustible` | IPC Combustibles |

## Stack

- **Python** — extracción, transformación y carga
- **Apache Airflow** — orquestación mensual
- **Google Cloud Storage** — data lake (CSV raw)
- **Google BigQuery** — data warehouse
- **Banco Central de Chile API** — fuente de datos oficial

## Estructura del proyecto

```
precios-chile/
├── dags/
│   └── ipc_dag.py       # DAG de Airflow (schedule mensual)
├── src/
│   ├── config.py        # configuración y variables de entorno
│   ├── extract.py       # extracción desde API BCCH
│   ├── transform.py     # limpieza y transformación
│   └── load.py          # carga a GCS y BigQuery
├── main.py              # punto de entrada del pipeline
├── requirements.txt
└── .env.example
```

## Configuración

1. Clona el repositorio
2. Crea un entorno virtual e instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Crea un archivo `.env` con las siguientes variables:
   ```
   BCCH_USER=tu_usuario
   BCCH_PASS=tu_contraseña
   GOOGLE_APPLICATION_CREDENTIALS=/ruta/a/credenciales.json
   ```
4. Carga las variables de entorno:
   ```bash
   source .env
   ```
5. Ejecuta el pipeline:
   ```bash
   python3 -m main
   ```

## Credenciales necesarias

- **Banco Central de Chile**: registro gratuito en [si3.bcentral.cl](https://si3.bcentral.cl)
- **GCP**: Service Account con permisos sobre Cloud Storage y BigQuery
