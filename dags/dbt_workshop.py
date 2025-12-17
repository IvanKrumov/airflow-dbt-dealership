from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator

DBT_PROJECT_DIR = "/opt/airflow/dbt_project/sql_workshop"
DBT_PROFILES_DIR = "/opt/airflow/.dbt"

default_args = {
    'owner': 'data_team',
    'depends_on_past': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='dbt_sql_workshop',
    default_args=default_args,
    description='Run dbt transformations',
    schedule_interval=None,
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['dbt', 'dealership'],
) as dag:

    start = EmptyOperator(task_id='start')

    # Skip debug task - connection is already tested and working!
    
    dbt_run = BashOperator(
        task_id='dbt_run',
        bash_command=f'cd {DBT_PROJECT_DIR} && dbt run --profiles-dir {DBT_PROFILES_DIR}',
    )

    dbt_test = BashOperator(
        task_id='dbt_test',
        bash_command=f'cd {DBT_PROJECT_DIR} && dbt test --profiles-dir {DBT_PROFILES_DIR}',
    )

    end = EmptyOperator(task_id='end')

    start >> dbt_run >> dbt_test >> end