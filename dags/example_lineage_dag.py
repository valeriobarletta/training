"""
Example Lineage DAG - Training exercise for /data:annotating-task-lineage skill.

This DAG has multiple branching paths and dataset dependencies to
demonstrate data lineage tracing. Use the skill to map upstream and
downstream task dependencies.

Try:
  /data:annotating-task-lineage "Map the lineage for the example_data_lineage DAG"
"""

from datetime import datetime

from airflow.decorators import dag, task
from airflow.datasets import Dataset


# Define datasets for lineage tracking
raw_orders = Dataset("s3://data-lake/raw/orders")
raw_customers = Dataset("s3://data-lake/raw/customers")
clean_orders = Dataset("s3://data-lake/clean/orders")
clean_customers = Dataset("s3://data-lake/clean/customers")
order_summary = Dataset("s3://data-lake/analytics/order_summary")
customer_segments = Dataset("s3://data-lake/analytics/customer_segments")
executive_report = Dataset("s3://data-lake/reports/executive")


@dag(
    dag_id="example_data_lineage",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={"owner": "training"},
    tags=["training", "lineage"],
)
def example_data_lineage():
    @task(outlets=[raw_orders])
    def ingest_orders():
        """Ingest raw order data from source systems."""
        print("Ingesting orders from transactional DB")
        return {"table": "orders", "rows": 15000}

    @task(outlets=[raw_customers])
    def ingest_customers():
        """Ingest raw customer data from CRM."""
        print("Ingesting customers from CRM API")
        return {"table": "customers", "rows": 5000}

    @task(outlets=[clean_orders])
    def clean_order_data(order_info: dict):
        """Deduplicate and validate order records."""
        print(f"Cleaning {order_info['rows']} order records")
        return {"table": "clean_orders", "rows": 14800}

    @task(outlets=[clean_customers])
    def clean_customer_data(customer_info: dict):
        """Standardize and validate customer records."""
        print(f"Cleaning {customer_info['rows']} customer records")
        return {"table": "clean_customers", "rows": 4950}

    @task(outlets=[order_summary])
    def build_order_summary(orders: dict, customers: dict):
        """Join orders with customers and compute summary metrics."""
        print(f"Joining {orders['rows']} orders with {customers['rows']} customers")
        return {"table": "order_summary", "rows": 14800}

    @task(outlets=[customer_segments])
    def segment_customers(customers: dict, orders: dict):
        """Segment customers based on purchase behavior."""
        print(f"Segmenting {customers['rows']} customers")
        return {"table": "customer_segments", "rows": 4950}

    @task(outlets=[executive_report])
    def generate_report(summary: dict, segments: dict):
        """Generate executive report from summary and segments."""
        print(f"Generating report from {summary['rows']} summary rows")
        print(f"Including {segments['rows']} customer segments")
        return {"report": "executive_daily", "status": "generated"}

    @task()
    def send_notification(report: dict):
        """Send notification that report is ready."""
        print(f"Report '{report['report']}' is {report['status']}")

    # Define the DAG topology
    orders_raw = ingest_orders()
    customers_raw = ingest_customers()

    orders_clean = clean_order_data(orders_raw)
    customers_clean = clean_customer_data(customers_raw)

    summary = build_order_summary(orders_clean, customers_clean)
    segments = segment_customers(customers_clean, orders_clean)

    report = generate_report(summary, segments)
    send_notification(report)


example_data_lineage()
