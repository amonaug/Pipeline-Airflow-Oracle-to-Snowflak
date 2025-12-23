FROM apache/airflow:2.10.3

USER root

RUN apt-get update && apt-get install -y libaio1 unzip curl && apt-get clean


WORKDIR /opt/oracle
RUN curl -o instantclient.zip https://download.oracle.com/otn_software/linux/instantclient/1921000/instantclient-basic-linux.x64-19.21.0.0.0dbru.zip && \
    unzip instantclient.zip && \
    rm instantclient.zip


ENV LD_LIBRARY_PATH=/opt/oracle/instantclient_19_21:$LD_LIBRARY_PATH

USER airflow

RUN pip install --no-cache-dir apache-airflow-providers-oracle apache-airflow-providers-snowflake \
    --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-2.10.3/constraints-3.12.txt"