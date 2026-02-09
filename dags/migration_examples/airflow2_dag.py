"""
Airflow 2.x Style DAG - Training exercise for /data:migrating-airflow-2-to-3 skill.

This DAG uses Airflow 2.x patterns and deprecated APIs. Use the migration
skill to identify breaking changes and rewrite it for Airflow 3.

Try:
  /data:migrating-airflow-2-to-3 "Migrate dags/migration_examples/airflow2_dag.py to Airflow 3"
"""

from datetime import datetime, timedelta

# Airflow 2.x imports (some are deprecated in Airflow 3)
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.utils.dates import days_ago
from airflow.models import Variable

# Deprecated: using classic DAG context manager instead of @dag decorator
default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "email": ["alerts@example.com"],
    "email_on_failure": True,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
    # Deprecated in Airflow 3: execution_timeout at default_args level
    "execution_timeout": timedelta(hours=1),
}

# Deprecated: using days_ago for start_date
dag = DAG(
    dag_id="airflow2_legacy_pipeline",
    default_args=default_args,
    description="A legacy Airflow 2.x pipeline to be migrated",
    schedule_interval="0 6 * * *",  # Deprecated: use schedule= instead
    start_date=days_ago(1),  # Deprecated: use explicit datetime
    catchup=False,
    tags=["training", "migration", "legacy"],
)


def extract_data(**kwargs):
    """Extract data using Airflow 2.x XCom push pattern."""
    data = {"records": [1, 2, 3, 4, 5], "source": "legacy_db"}
    # Deprecated: using ti.xcom_push explicitly
    kwargs["ti"].xcom_push(key="extracted_data", value=data)
    print(f"Extracted {len(data['records'])} records")


def transform_data(**kwargs):
    """Transform data using Airflow 2.x XCom pull pattern."""
    ti = kwargs["ti"]
    # Deprecated: using ti.xcom_pull with explicit key
    data = ti.xcom_pull(task_ids="extract", key="extracted_data")
    transformed = {
        "records": [r * 2 for r in data["records"]],
        "source": data["source"],
        "transformed": True,
    }
    ti.xcom_push(key="transformed_data", value=transformed)
    print(f"Transformed {len(transformed['records'])} records")


def load_data(**kwargs):
    """Load data using Airflow 2.x patterns."""
    ti = kwargs["ti"]
    data = ti.xcom_pull(task_ids="transform", key="transformed_data")
    print(f"Loading {len(data['records'])} records from {data['source']}")
    # Deprecated: accessing execution_date directly
    execution_date = kwargs["execution_date"]
    print(f"Execution date: {execution_date}")


def quality_check(**context):
    """Run quality checks using **context pattern."""
    # Deprecated: using **context instead of **kwargs
    ti = context["ti"]
    data = ti.xcom_pull(task_ids="transform", key="transformed_data")
    assert len(data["records"]) > 0, "No records found!"
    print("Quality check passed")


# Deprecated: using PythonOperator instead of @task decorator
extract = PythonOperator(
    task_id="extract",
    python_callable=extract_data,
    provide_context=True,  # Deprecated in Airflow 2.x+, removed in 3
    dag=dag,
)

transform = PythonOperator(
    task_id="transform",
    python_callable=transform_data,
    provide_context=True,
    dag=dag,
)

load = PythonOperator(
    task_id="load",
    python_callable=load_data,
    provide_context=True,
    dag=dag,
)

quality = PythonOperator(
    task_id="quality_check",
    python_callable=quality_check,
    provide_context=True,
    dag=dag,
)

# Deprecated: using BashOperator with string template for cleanup
cleanup = BashOperator(
    task_id="cleanup",
    bash_command='echo "Cleanup complete for {{ ds }}"',
    dag=dag,
)

# Define dependencies using bit-shift operators (still supported but verbose)
extract >> transform >> [load, quality] >> cleanup
