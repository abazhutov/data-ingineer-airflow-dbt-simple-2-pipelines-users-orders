from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="orders_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@hourly",
    catchup=False,
) as dag:

    dbt_run = BashOperator(
        task_id="dbt_run_orders",
        bash_command="dbt run --select fct_orders",
    )

    dbt_test = BashOperator(
        task_id="dbt_test_orders",
        bash_command="dbt test --select fct_orders",
    )

    dbt_run >> dbt_test
2