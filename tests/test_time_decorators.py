import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils.decorators import time_decorators


def sample_function():
    return 42


def test_debug_timing_prints_when_debug(monkeypatch, capsys):
    monkeypatch.setattr(time_decorators, "is_debug", 1)

    @time_decorators.debug_timing
    def inner():
        return sample_function()

    result = inner()
    captured = capsys.readouterr()
    assert "func:inner  took:" in captured.out
    assert result == 42


def test_debug_timing_no_output_without_debug(monkeypatch, capsys):
    monkeypatch.setattr(time_decorators, "is_debug", 0)

    @time_decorators.debug_timing
    def inner():
        return sample_function()

    inner()
    captured = capsys.readouterr()
    assert captured.out == ""
