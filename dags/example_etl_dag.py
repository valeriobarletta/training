"""
Example ETL DAG - Training exercise for /data:authoring-dags skill.

This DAG demonstrates a basic Extract-Transform-Load pattern.
Use the authoring-dags skill to extend it with new tasks, add error
handling, or ask the agent to build a completely new DAG from scratch.

Try:
  /data:authoring-dags "Add a data quality check task after the transform step"
  /data:authoring-dags "Create a new DAG that pulls weather data from an API"
"""

from datetime import datetime, timedelta

from airflow.decorators import dag, task


@dag(
    dag_id="example_etl",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={
        "owner": "training",
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["training", "etl"],
)
def example_etl():
    @task()
    def extract():
        """Extract data from source."""
        raw_data = {
            "customers": [
                {"id": 1, "name": "Alice", "amount": 150.00},
                {"id": 2, "name": "Bob", "amount": 230.50},
                {"id": 3, "name": "Charlie", "amount": 89.99},
            ]
        }
        return raw_data

    @task()
    def transform(raw_data: dict):
        """Transform raw data - compute totals and clean up."""
        customers = raw_data["customers"]
        total_revenue = sum(c["amount"] for c in customers)
        transformed = {
            "customer_count": len(customers),
            "total_revenue": round(total_revenue, 2),
            "avg_order_value": round(total_revenue / len(customers), 2),
            "customers": [
                {**c, "name": c["name"].upper()} for c in customers
            ],
        }
        return transformed

    @task()
    def load(transformed_data: dict):
        """Load transformed data to destination."""
        print(f"Loading {transformed_data['customer_count']} customers")
        print(f"Total revenue: ${transformed_data['total_revenue']}")
        print(f"Avg order value: ${transformed_data['avg_order_value']}")
        # In a real DAG, this would write to a database or data warehouse
        return {"status": "success", "rows_loaded": transformed_data["customer_count"]}

    raw = extract()
    transformed = transform(raw)
    load(transformed)


example_etl()
