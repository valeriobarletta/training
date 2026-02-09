"""
Example Failing DAG - Training exercise for /data:debugging-dag skill.

This DAG has intentional bugs for the debugging agent to find and fix.
Run it and watch it fail, then use the skill to diagnose and repair.

Try:
  /data:debugging-dag "The example_failing_pipeline DAG is failing, help me fix it"
"""

from datetime import datetime, timedelta

from airflow.decorators import dag, task


@dag(
    dag_id="example_failing_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={
        "owner": "training",
        "retries": 0,
    },
    tags=["training", "debugging"],
)
def example_failing_pipeline():
    @task()
    def fetch_api_data():
        """Fetch data from an API endpoint."""
        import requests

        # Bug 1: Wrong URL - this endpoint doesn't exist
        response = requests.get(
            "https://api.example.com/v1/nonexistent-endpoint",
            timeout=10,
        )
        response.raise_for_status()
        return response.json()

    @task()
    def process_records(data: dict):
        """Process the fetched records."""
        # Bug 2: KeyError - wrong key name
        records = data["results"]  # Should be "items" based on API schema
        processed = []
        for record in records:
            processed.append(
                {
                    "id": record["id"],
                    # Bug 3: TypeError - trying to add string and int
                    "score": record["base_score"] + " points",
                    "processed_at": datetime.now().isoformat(),
                }
            )
        return processed

    @task()
    def save_results(processed: list):
        """Save processed results."""
        # Bug 4: ZeroDivisionError when list is empty
        avg_score = sum(r["score"] for r in processed) / len(processed)
        print(f"Average score: {avg_score}")
        print(f"Saved {len(processed)} records")

    raw = fetch_api_data()
    processed = process_records(raw)
    save_results(processed)


example_failing_pipeline()
