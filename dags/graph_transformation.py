from airflow import DAG
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator
from datetime import datetime


with DAG(
    dag_id="analise_grafica_financeira",
    schedule_interval='30 7 * * *', 
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=['financeiro', 'transformacao', 'snowflake']
) as dag:
    criar_tabela_grafico = SnowflakeOperator(
        task_id="criar_tabela_transitoria_agrupada",
        snowflake_conn_id="snowflake_default",
        sql="""
            -- Cria (ou substitui) a tabela leve (Transient) para o Streamlit ler
            CREATE OR REPLACE TRANSIENT TABLE PROJETO_FINANCEIRO.PUBLIC.ANALISE_GRAFICO_TEMP AS
            SELECT 
                -- Lógica de limpar o nome (a partir do 5º caractere)
                TRIM(SUBSTR(TITULO, 5)) as NOME_EMPRESA,
                -- Soma dos valores
                SUM(VALOR) as TOTAL_VALOR,
                -- Contagem (útil para tooltips no gráfico)
                COUNT(*) as QTD_TITULOS
            FROM PROJETO_FINANCEIRO.PUBLIC.HISTREC_NDO
            GROUP BY 1
            ORDER BY 2 DESC;
        """
    )
