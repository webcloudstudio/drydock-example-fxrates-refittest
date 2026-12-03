import os

from cli import main
from cli.testing import cli_runner


def test_main_is_callable_and_returns_status() -> None:
    assert callable(main)
    assert isinstance(main(["--help"]), int)


def test_root_executable_exists_and_is_executable() -> None:
    assert os.path.isfile("fxrates")
    assert os.access("fxrates", os.X_OK)


def test_cli_runner_returns_exit_code_and_captured_streams() -> None:
    result = cli_runner("--help")
    assert isinstance(result, tuple)
    assert len(result) == 3
    assert isinstance(result[0], int)
    assert isinstance(result[1], str)
    assert isinstance(result[2], str)


def test_unknown_command_returns_failure() -> None:
    code, _, _ = cli_runner("unknown")
    assert code == 2
