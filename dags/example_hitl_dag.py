"""
Example Human-in-the-Loop DAG - Training exercise for /data:airflow-hitl skill.

This DAG demonstrates approval gates where a human must approve
before the pipeline continues. Use the skill to add or modify
approval workflows using Airflow 3.1 features.

Try:
  /data:airflow-hitl "Add an approval gate before the deploy step"
  /data:airflow-hitl "Set up a human review step for data quality results"
"""

from datetime import datetime, timedelta

from airflow.decorators import dag, task


@dag(
    dag_id="example_hitl_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={
        "owner": "training",
        "retries": 1,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["training", "hitl", "approval"],
)
def example_hitl_pipeline():
    @task()
    def run_ml_training():
        """Train a model and produce metrics."""
        metrics = {
            "accuracy": 0.94,
            "precision": 0.91,
            "recall": 0.89,
            "f1_score": 0.90,
            "model_version": "v2.3.1",
        }
        print(f"Model trained with accuracy: {metrics['accuracy']}")
        return metrics

    @task()
    def validate_model(metrics: dict):
        """Run validation checks on model metrics."""
        checks = {
            "accuracy_check": metrics["accuracy"] > 0.85,
            "precision_check": metrics["precision"] > 0.80,
            "recall_check": metrics["recall"] > 0.80,
        }
        all_passed = all(checks.values())
        result = {
            **metrics,
            "validation_checks": checks,
            "auto_approved": all_passed,
        }
        print(f"Validation {'passed' if all_passed else 'failed'}: {checks}")
        return result

    # TODO: Use /data:airflow-hitl to add an approval gate here
    # The agent can add a pause/resume mechanism so a human can
    # review the model metrics before deployment proceeds.

    @task()
    def deploy_model(validation_result: dict):
        """Deploy the model to production."""
        print(f"Deploying model {validation_result['model_version']}")
        print(f"Auto-approved: {validation_result['auto_approved']}")
        return {"status": "deployed", "version": validation_result["model_version"]}

    @task()
    def notify_stakeholders(deploy_result: dict):
        """Send deployment notification."""
        print(f"Model {deploy_result['version']} {deploy_result['status']}")

    metrics = run_ml_training()
    validated = validate_model(metrics)
    deployed = deploy_model(validated)
    notify_stakeholders(deployed)


example_hitl_pipeline()
