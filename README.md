# Pipeline Airflow: Oracle to Snowflake

Este projeto implementa um pipeline de dados (ETL/ELT) orquestrado pelo **Apache Airflow**, que extrai dados financeiros de um banco **Oracle**, carrega para o **Snowflake**, e realiza transformações para análises gráficas.

## 📋 Visão Geral do Projeto

O objetivo é automatizar o fluxo de dados financeiros para permitir análises ágeis. O fluxo consiste em:
1.  **Extração & Carga (EL)**: Busca dados da tabela `HISTREC_NDO` no Oracle e insere no Snowflake (`test_analisys_financial`).
2.  **Transformação (T)**: Cria tabelas agregadas (Data Marts) no Snowflake otimizadas para leitura por ferramentas de BI ou Streamlit (`graph_transformation`).

## 🛠 Tecnologias Utilizadas

*   **Apache Airflow 2.10.3**: Orquestrador de tarefas.
*   **Docker & Docker Compose**: Ambiente de execução.
*   **Oracle Database**: Fonte dos dados (Source).
*   **Snowflake**: Data Warehouse (Target).
*   **Python**: Linguagem das DAGs.

## 📂 Estrutura do Projeto

```text
.
├── config/              # Configurações do Airflow
├── dags/                # Definição dos pipelines (DAGs)
│   ├── test_analisys_financial.py  # DAG de ingestão (Oracle -> Snowflake)
│   └── graph_transformation.py     # DAG de transformação (Snowflake -> Snowflake)
├── dockerfile           # Imagem customizada do Airflow com Client Oracle
├── docker-compose.yaml  # Definição dos serviços (Airflow, Postgres, Redis)
├── logs/                # Logs de execução
└── plugins/             # Plugins customizados do Airflow
```

## 🚀 Como Executar

### Pré-requisitos
*   Docker e Docker Compose instalados.
*   Credenciais de acesso ao Oracle e Snowflake.

### Passo a Passo

1.  **Configurar Variáveis de Ambiente** (Opcional/Recomendado):
    Crie um arquivo `.env` na raiz se necessário (ex: `AIRFLOW_UID`). O arquivo `docker-compose.yaml` já possui configurações padrão para desenvolvimento.

2.  **Iniciar o Ambiente**:
    Execute o comando abaixo para construir a imagem (com drivers Oracle) e subir os containers:
    ```bash
    docker-compose up -d --build
    ```

3.  **Acessar a Interface do Airflow**:
    Acesse [http://localhost:8080](http://localhost:8080).
    *   **Usuário**: `airflow`
    *   **Senha**: `airflow`

4.  **Configurar Conexões (Connections)**:
    No Airflow, vá em `Admin` -> `Connections` e configure:
    *   `oracle_financial`: Conexão com o banco Oracle.
    *   `snowflake_default`: Conexão com o Snowflake.

5.  **Ativar as DAGs**:
    Na home do Airflow, ative as DAGs `test_analisys_financial` e `analise_grafica_financeira`.

## 📝 Detalhes das DAGs

### 1. `test_analisys_financial`
*   **Tipo**: Extração Full (Snapshot dos últimos 100 registros para teste).
*   **Origem**: Oracle (`HISTREC_NDO`).
*   **Destino**: Snowflake (`PROJETO_FINANCEIRO.PUBLIC.HISTREC_NDO`).
*   **Operadores**: `PythonOperator`, `OracleHook`, `SnowflakeHook`.

### 2. `analise_grafica_financeira`
*   **Tipo**: Transformação (Criação de Tabela Transiente).
*   **Lógica**: Agrupa valores por empresa e conta títulos.
*   **Destino**: Tabela `ANALISE_GRAFICO_TEMP` (Otimizada para leitura).
*   **Schedule**: Diário às 07:30 (`30 7 * * *`).

## 🐳 Dockerfile Customizado
O projeto utiliza uma imagem estendida do Airflow (`dockerfile`) para incluir:
*   `libaio1` e `unzip` (dependências do Oracle).
*   Oracle Instant Client 19.21.
*   Bibliotecas Python: `apache-airflow-providers-oracle`, `apache-airflow-providers-snowflake`.
