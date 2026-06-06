from datetime import datetime
from pathlib import Path
from airflow.models import DAG
from cosmos import DbtDag, ProjectConfig, ProfileConfig, ExecutionConfig
from cosmos.constants import ExecutionMode

DBT_PROJECT_PATH = Path("/opt/airflow/dbt/snowflake_data_project")

profile_config = ProfileConfig(
    profile_name="snowflake_data_project",
    target_name="dev",
    profiles_yml_filepath=Path("/opt/airflow/.dbt/profiles.yml")
)

dbt_snowflake_dag = DbtDag(
    project_config=ProjectConfig(DBT_PROJECT_PATH),
    profile_config=profile_config,
    
    execution_config=ExecutionConfig(
        execution_mode=ExecutionMode.LOCAL,
        dbt_executable_path="/home/airflow/dbt_venv/bin/dbt"
    ),
    
    dag_id="dbt_snowflake_orchestration",
    start_date=datetime(2026, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["dbt", "snowflake"],
)