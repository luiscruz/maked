import os
from unittest.mock import patch, MagicMock

from click.testing import CliRunner

from maked.main import cli


runner = CliRunner()


def test_no_content():
    result = runner.invoke(cli, input="")
    assert result.exit_code == 1
    assert "No content received." in result.output


def test_no_front_matter():
    result = runner.invoke(cli, input="# Just a markdown file\n")
    assert result.exit_code == 1
    assert "No YAML front matter found." in result.output


def test_missing_maked_key():
    result = runner.invoke(cli, input="---\ntitle: hello\n---\n")
    assert result.exit_code == 1
    assert "No 'maked' field found" in result.output


def test_invalid_yaml():
    result = runner.invoke(cli, input="---\n: bad: yaml:\n---\n")
    assert result.exit_code == 1
    assert "Error parsing YAML front matter." in result.output


def test_executes_command():
    mock_result = MagicMock(returncode=0)
    with patch("maked.main.subprocess.run", return_value=mock_result) as mock_run:
        result = runner.invoke(cli, input="---\nmaked: 'echo hello'\n---\n")
        assert result.exit_code == 0
        mock_run.assert_called_once_with("echo hello", shell=True, cwd=None)


def test_propagates_command_exit_code():
    mock_result = MagicMock(returncode=42)
    with patch("maked.main.subprocess.run", return_value=mock_result):
        result = runner.invoke(cli, input="---\nmaked: 'exit 42'\n---\n")
        assert result.exit_code == 42


def test_dry_run():
    with patch("maked.main.subprocess.run") as mock_run:
        result = runner.invoke(cli, ["--dry-run"], input="---\nmaked: 'echo hello'\n---\n")
        assert result.exit_code == 0
        assert "Command: echo hello" in result.output
        mock_run.assert_not_called()


def test_closing_delimiter_without_trailing_newline():
    mock_result = MagicMock(returncode=0)
    with patch("maked.main.subprocess.run", return_value=mock_result):
        result = runner.invoke(cli, input="---\nmaked: 'echo hello'\n---")
        assert result.exit_code == 0


def test_version():
    result = runner.invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert "version" in result.output


def test_runs_in_file_directory(tmp_path):
    subfolder = tmp_path / "docs"
    subfolder.mkdir()
    doc = subfolder / "report.md"
    doc.write_text("---\nmaked: 'echo hello'\n---\n")
    mock_result = MagicMock(returncode=0)
    with patch("maked.main.subprocess.run", return_value=mock_result) as mock_run:
        with runner.isolated_filesystem():
            result = runner.invoke(cli, [str(doc)])
        assert result.exit_code == 0
        mock_run.assert_called_once_with("echo hello", shell=True, cwd=str(subfolder))


def test_relative_path_resolves_from_file_directory(tmp_path):
    subfolder = tmp_path / "docs"
    subfolder.mkdir()
    (subfolder / "sibling.txt").write_text("hi\n")
    doc = subfolder / "report.md"
    doc.write_text("---\nmaked: 'test -f sibling.txt'\n---\n")
    with runner.isolated_filesystem():
        assert not os.path.exists("sibling.txt")
        result = runner.invoke(cli, [os.path.relpath(doc)])
    assert result.exit_code == 0
