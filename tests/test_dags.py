"""
DAG validation tests.

These tests verify that all DAGs in the dags/ directory can be loaded
without import errors and follow basic best practices.

Use with: pytest tests/test_dags.py
"""

import importlib
import os
import sys
from pathlib import Path

import pytest


DAGS_DIR = Path(__file__).parent.parent / "dags"


def get_dag_files():
    """Collect all Python files in the dags directory."""
    dag_files = []
    for root, _, files in os.walk(DAGS_DIR):
        for f in files:
            if f.endswith(".py") and not f.startswith("__"):
                dag_files.append(Path(root) / f)
    return dag_files


@pytest.mark.parametrize("dag_file", get_dag_files(), ids=lambda p: p.name)
def test_dag_imports(dag_file):
    """Verify each DAG file can be imported without errors."""
    module_name = f"dag_test_{dag_file.stem}"
    spec = importlib.util.spec_from_file_location(module_name, dag_file)
    assert spec is not None, f"Could not create module spec for {dag_file}"
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except Exception as e:
        pytest.fail(f"Failed to import {dag_file.name}: {e}")


def test_no_dag_id_duplicates():
    """Check that no two DAG files define the same dag_id."""
    dag_ids = {}
    for dag_file in get_dag_files():
        with open(dag_file) as f:
            content = f.read()
        # Simple regex-free check for dag_id definitions
        for line in content.splitlines():
            if "dag_id=" in line or "dag_id =" in line:
                # Extract the dag_id value
                parts = line.split("dag_id")
                if len(parts) > 1:
                    value_part = parts[1].strip().lstrip("=").strip().strip(",")
                    # Remove quotes
                    dag_id = value_part.strip("\"'")
                    if dag_id and dag_id not in ("", ")"):
                        if dag_id in dag_ids:
                            pytest.fail(
                                f"Duplicate dag_id '{dag_id}' found in "
                                f"{dag_file.name} and {dag_ids[dag_id]}"
                            )
                        dag_ids[dag_id] = dag_file.name
