import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from rfinit.cli.app import app

LOCAL_UV = Path(sys.executable).with_name("uv")
UV_BIN = shutil.which("uv") or (str(LOCAL_UV) if LOCAL_UV.exists() else None)

def _golden_args(tmp_path: Path) -> list[str]:
    config_path = tmp_path / "rfinit-test-config.yaml"
    config_path.write_text("vscode_settings: false\n", encoding="utf-8")
    return [
        "create",
        "sample-project",
        "--non-interactive",
        "--config",
        str(config_path),
        "--intent",
        "test-automation",
        "--type",
        "web",
        "--library",
        "browser",
        "--ci",
        "github",
        "--reporting",
        "default",
        "--package-manager",
        "uv",
    ]


def test_create_non_interactive_web_browser_layout(tmp_path: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(app, [*_golden_args(tmp_path), "--destination", str(tmp_path)])
    assert result.exit_code == 0, result.stdout
    generated_root = tmp_path / "sample-project"
    assert (generated_root / "tests" / "ui" / "smoke.robot").exists()
    assert (generated_root / "pages" / "example_page.robot").exists()
    assert (generated_root / "locators" / "example.yaml").exists()
    assert (generated_root / "config" / "environments.yaml").exists()
    assert (generated_root / ".github" / "workflows" / "robot.yml").exists()
    pyproject = (generated_root / "pyproject.toml").read_text(encoding="utf-8")
    assert "robotframework-browser" in pyproject
    assert "playwright>=" not in pyproject


def test_interactive_prompts_are_shown_when_not_explicit(tmp_path: Path) -> None:
    runner = CliRunner()
    config_path = tmp_path / "interactive-config.yaml"
    config_path.write_text("vscode_settings: false\n", encoding="utf-8")
    result = runner.invoke(
        app,
        ["create", "prompt-demo", "--config", str(config_path), "--destination", str(tmp_path)],
        input=(
            "Test Automation\n"
            "web\n"
            "Browser (Playwright)\n"
            "uv\n"
            "default\n"
            "github\n"
            "y\n"
            "y\n"
            "y\n"
            "abort\n"
        ),
    )
    assert result.exit_code == 0, result.stdout
    assert "What are you building?" in result.stdout
    assert "Automation domain" in result.stdout
    assert "Browser (Playwright)" in result.stdout


def test_generated_ci_yaml_for_browser_golden_path(tmp_path: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(app, [*_golden_args(tmp_path), "--destination", str(tmp_path)])
    assert result.exit_code == 0, result.stdout
    workflow_path = tmp_path / "sample-project" / ".github" / "workflows" / "robot.yml"
    workflow = yaml.safe_load(workflow_path.read_text(encoding="utf-8"))
    run_step = workflow["jobs"]["test"]["steps"][-1]
    assert "rfbrowser init" in yaml.safe_dump(workflow)
    assert "tests/ui/" in run_step["run"]


def test_allure_scaffold_includes_dependency_and_docs(tmp_path: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            *_golden_args(tmp_path),
            "--destination",
            str(tmp_path),
            "--reporting",
            "allure",
        ],
    )
    assert result.exit_code == 0, result.stdout
    root = tmp_path / "sample-project"
    pyproject = (root / "pyproject.toml").read_text(encoding="utf-8")
    gitignore = (root / ".gitignore").read_text(encoding="utf-8")
    workflow = yaml.safe_load(
        (root / ".github" / "workflows" / "robot.yml").read_text(encoding="utf-8")
    )
    assert "allure-robotframework" in pyproject
    assert "output/allure/" in gitignore
    assert (root / "reporting" / "ALLURE.md").exists()
    assert "allure_robotframework" in yaml.safe_dump(workflow)


def test_custom_library_scaffold_is_generic(tmp_path: Path) -> None:
    runner = CliRunner()
    config_path = tmp_path / "custom-config.yaml"
    config_path.write_text("vscode_settings: false\n", encoding="utf-8")
    result = runner.invoke(
        app,
        [
            "create",
            "custom-demo",
            "--non-interactive",
            "--config",
            str(config_path),
            "--type",
            "web",
            "--library",
            "custom",
            "--package-manager",
            "uv",
            "--ci",
            "github",
            "--reporting",
            "default",
            "--destination",
            str(tmp_path),
        ],
    )
    assert result.exit_code == 0, result.stdout
    root = tmp_path / "custom-demo"
    pyproject = (root / "pyproject.toml").read_text(encoding="utf-8")
    assert (root / "tests" / "smoke.robot").exists()
    assert (root / "resources" / "keywords.resource").exists()
    assert not (root / "pages").exists()
    assert "robotframework-browser" not in pyproject
    assert "robotframework-seleniumlibrary" not in pyproject
    assert 'robotframework>=7.0.1"' in pyproject or "robotframework>=7.0.1" in pyproject


@pytest.mark.skipif(UV_BIN is None, reason="uv is required for runnable scaffold test")
def test_golden_path_project_runs_with_uv_and_robot(tmp_path: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(app, [*_golden_args(tmp_path), "--destination", str(tmp_path)])
    assert result.exit_code == 0, result.stdout

    project_root = tmp_path / "sample-project"
    assert UV_BIN is not None
    subprocess.run([UV_BIN, "sync"], cwd=project_root, check=True)
    subprocess.run([UV_BIN, "run", "rfbrowser", "init"], cwd=project_root, check=True)
    subprocess.run([UV_BIN, "run", "robot", "tests/ui/"], cwd=project_root, check=True)
