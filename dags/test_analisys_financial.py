from airflow import DAG
from airflow.providers.oracle.hooks.oracle import OracleHook
from airflow.providers.snowflake.hooks.snowflake import SnowflakeHook
from airflow.operators.python import PythonOperator
from datetime import datetime
import oracledb
import os

try:
    if not os.environ.get("ORACLE_CLIENT_LIB"):
        print("ORACLE_CLIENT_LIB environment variable is not set")
    oracledb.init_oracle_client(lib_dir=os.environ.get("ORACLE_CLIENT_LIB"))
except Exception as e:
    print("Error initializing Oracle client:", e)


def transferir_dados():
    print("Transferindo dados")

    oracle_hook = OracleHook(oracle_conn_id="oracle_financial")

    sql_oracle = """
        SELECT
            FILIAL,
            TITULO,
            NUMPARCELA,
            NDO,
            EMPRESA,
            RATEIO,
            VALOR,
            COD_CLASSIFICACAO
        FROM HISTREC_NDO
        WHERE ROWNUM <= 100"""
    
    records = oracle_hook.get_records(sql=sql_oracle)
    print(f"Total de registros: {len(records)}")

    if not records:
        raise ValueError("Nenhum registro encontrado")
        return

    snowflake_hook = SnowflakeHook(snowflake_conn_id="snowflake_default")

    target_fields = [
        'FILIAL',
        'TITULO',
        'NUMPARCELA',
        'NDO',
        'EMPRESA',
        'RATEIO',
        'VALOR',
        'COD_CLASSIFICACAO'
    ]

    snowflake_hook.insert_rows(
        table="PROJETO_FINANCEIRO.PUBLIC.HISTREC_NDO",
        rows=records,
        target_fields=target_fields
    )

with DAG(
    dag_id="test_analisys_financial",
    schedule_interval=None,
    start_date=datetime(2025, 12, 22),
    catchup=False
) as dag:
    start_transfer = PythonOperator(
        task_id="oracle_to_snowflake_full",
        python_callable=transferir_dados
    )
