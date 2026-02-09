"""
Example Cosmos + dbt DAG - Training exercise for /data:cosmos-dbt-core skill.

This DAG demonstrates how to use Astronomer Cosmos to render a dbt Core
project as native Airflow tasks. Use the skill to configure Cosmos for
your own dbt project.

Try:
  /data:cosmos-dbt-core "Set up Cosmos to run my dbt project in include/"
  /data:cosmos-dbt-core "Add a dbt test task after each model run"
"""

from datetime import datetime
from pathlib import Path

from airflow.decorators import dag
from cosmos import DbtDag, DbtTaskGroup, ProjectConfig, ProfileConfig, RenderConfig
from cosmos.profiles import PostgresUserPasswordProfileMapping


# Path to the dbt project in the include/ directory
DBT_PROJECT_PATH = Path("/usr/local/airflow/include")


@dag(
    dag_id="example_cosmos_dbt",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={"owner": "training", "retries": 2},
    tags=["training", "dbt", "cosmos"],
)
def example_cosmos_dbt():
    """
    Render a dbt project as an Airflow DAG using Cosmos.

    Cosmos automatically converts each dbt model into an Airflow task,
    preserving the dependency graph defined in your dbt project.
    """

    dbt_tasks = DbtTaskGroup(
        group_id="dbt_transforms",
        project_config=ProjectConfig(
            dbt_project_path=DBT_PROJECT_PATH,
        ),
        profile_config=ProfileConfig(
            profile_name="default",
            target_name="dev",
            profile_mapping=PostgresUserPasswordProfileMapping(
                conn_id="postgres_default",
                profile_args={
                    "schema": "public",
                },
            ),
        ),
        render_config=RenderConfig(
            # Only render models in the "staging" and "marts" directories
            select=["path:models/staging", "path:models/marts"],
        ),
    )

    dbt_tasks


example_cosmos_dbt()
