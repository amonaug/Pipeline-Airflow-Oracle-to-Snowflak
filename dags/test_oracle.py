from airflow import DAG
from airflow.providers.oracle.operators.oracle import OracleOperator
from datetime import datetime
import oracledb
import os


try:
    if not os.environ.get("LD_LIBRARY_PATH"):
         print("AVISO: LD_LIBRARY_PATH não encontrado, tentando caminho padrão...")
    oracledb.init_oracle_client(lib_dir="/opt/oracle/instantclient_19_21")
    print("Sucesso: Oracle Thick Mode ativado!")
except Exception as e:
    print(f"Aviso: Não foi possível ativar o Thick Mode (pode já estar ativo). Erro: {e}")


with DAG(
    dag_id='teste_conexao_oracle_thick_v5',
    start_date=datetime(2023, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=['teste', 'oracle']
) as dag:

    verificar_conexao = OracleOperator(
        task_id='ping_banco_thick',
        oracle_conn_id='oracle_financial',
        sql='SELECT 1 FROM DUAL'
    )