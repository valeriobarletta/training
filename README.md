# Airflow AI Agents - Training Repository

A hands-on training repository for using **Claude Code AI agents** with Apache Airflow. These agents can write, run, debug, and iterate on your Airflow DAGs automatically.

## Skills Catalog

| Skill | Command | Description |
|---|---|---|
| Author & Test DAGs | `/data:authoring-dags` | Writes, tests, and iterates on DAGs until they pass |
| Debug Failing Pipelines | `/data:debugging-dag` | Pulls logs, traces root cause, delivers a code fix |
| Trace Data Lineage | `/data:annotating-task-lineage` | Maps upstream and downstream task dependencies |
| Migrate Airflow 2 to 3 | `/data:migrating-airflow-2-to-3` | Identifies breaking changes and rewrites your DAGs |
| dbt with Cosmos | `/data:cosmos-dbt-core` | Turns dbt Core projects into Airflow DAGs |
| Human-in-the-Loop | `/data:airflow-hitl` | Approval gates with Airflow 3.1 |
| Manage Local Env | `/data:managing-astro-local-env` | Start, stop, troubleshoot Airflow with Astro CLI |

## Installation

Install all skills with a single command:

```bash
npx skills add astronomer/agents --skill '*'
```

Or install individual skills:

```bash
npx skills add astronomer/agents --skill 'data:authoring-dags'
npx skills add astronomer/agents --skill 'data:debugging-dag'
npx skills add astronomer/agents --skill 'data:annotating-task-lineage'
npx skills add astronomer/agents --skill 'data:migrating-airflow-2-to-3'
npx skills add astronomer/agents --skill 'data:cosmos-dbt-core'
npx skills add astronomer/agents --skill 'data:airflow-hitl'
npx skills add astronomer/agents --skill 'data:managing-astro-local-env'
```

## Repository Structure

```
.
├── README.md
├── requirements.txt
├── dags/
│   ├── example_etl_dag.py              # Starter DAG for authoring-dags skill
│   ├── example_failing_dag.py          # Intentionally broken DAG for debugging-dag skill
│   ├── example_lineage_dag.py          # Multi-task DAG for annotating-task-lineage skill
│   ├── example_hitl_dag.py             # Human-in-the-loop DAG for airflow-hitl skill
│   ├── migration_examples/
│   │   └── airflow2_dag.py             # Airflow 2.x DAG for migrating-airflow-2-to-3 skill
│   └── dbt/
│       └── example_cosmos_dag.py       # Cosmos + dbt DAG for cosmos-dbt-core skill
├── include/
│   └── dbt_project.yml                 # Sample dbt project config for cosmos-dbt-core
└── tests/
    └── test_dags.py                    # DAG validation tests
```

## Getting Started

### Prerequisites

- Python 3.9+
- [Astro CLI](https://www.astronomer.io/docs/astro/cli/install-cli) (recommended)
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) CLI

### Quick Start

1. **Clone this repo** and install dependencies:
   ```bash
   git clone <this-repo>
   cd training
   pip install -r requirements.txt
   ```

2. **Install the Airflow AI agent skills**:
   ```bash
   npx skills add astronomer/agents --skill '*'
   ```

3. **Start a local Airflow environment** (using Astro CLI):
   ```bash
   astro dev start
   ```

4. **Try a skill** - open Claude Code and run:
   ```
   /data:authoring-dags
   ```

## Training Exercises

### 1. Author & Test DAGs (`/data:authoring-dags`)

Open `dags/example_etl_dag.py` and ask the agent to extend it with new tasks, add error handling, or build a DAG from scratch. The agent writes, tests, and iterates until all tests pass.

### 2. Debug Failing Pipelines (`/data:debugging-dag`)

Run `dags/example_failing_dag.py` - it has intentional bugs. Use the debugging skill to let the agent pull logs, trace the root cause, and deliver a fix.

### 3. Trace Data Lineage (`/data:annotating-task-lineage`)

Use `dags/example_lineage_dag.py` to have the agent map upstream and downstream dependencies across your tasks and datasets.

### 4. Migrate Airflow 2 to 3 (`/data:migrating-airflow-2-to-3`)

Point the agent at `dags/migration_examples/airflow2_dag.py` - an Airflow 2.x style DAG. The agent identifies breaking changes and rewrites it for Airflow 3.

### 5. dbt with Cosmos (`/data:cosmos-dbt-core`)

Explore `dags/dbt/example_cosmos_dag.py` and `include/dbt_project.yml` to see how the agent turns dbt Core projects into native Airflow DAGs using Cosmos.

### 6. Human-in-the-Loop (`/data:airflow-hitl`)

Use `dags/example_hitl_dag.py` to add approval gates. The agent configures pause/resume logic using Airflow 3.1 features.

### 7. Manage Local Env (`/data:managing-astro-local-env`)

Use the skill to start, stop, and troubleshoot your local Airflow development environment with Astro CLI.

## Contributing

This is free and open-source. Contributions are welcome! Visit the [astronomer/agents](https://github.com/astronomer/agents) repository to contribute new skills or improve existing ones.

## Resources

- [Astronomer Agents GitHub](https://github.com/astronomer/agents)
- [Apache Airflow Documentation](https://airflow.apache.org/docs/)
- [Astro CLI Documentation](https://www.astronomer.io/docs/astro/cli/install-cli)
- [Claude Code Documentation](https://docs.anthropic.com/en/docs/claude-code)
- [Cosmos (dbt + Airflow)](https://www.astronomer.io/cosmos/)
