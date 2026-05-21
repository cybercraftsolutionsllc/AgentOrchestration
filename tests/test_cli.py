import sys

import pytest

from src.cli.main import MAX_LOG_TAIL_LINES, cli


class TestCliLogs:
    def test_logs_tail_rejects_values_above_documented_max(self, monkeypatch, capsys):
        monkeypatch.setattr(
            sys,
            "argv",
            ["ao", "logs", "agent-123", "--tail", str(MAX_LOG_TAIL_LINES + 1)],
        )

        with pytest.raises(SystemExit) as exc_info:
            cli()

        assert exc_info.value.code == 2
        assert (
            f"logs --tail must be {MAX_LOG_TAIL_LINES} or less"
            in capsys.readouterr().err
        )

    def test_logs_tail_allows_documented_max(self, monkeypatch, capsys):
        monkeypatch.setattr(
            sys,
            "argv",
            ["ao", "logs", "agent-123", "--tail", str(MAX_LOG_TAIL_LINES)],
        )

        cli()

        assert "Fetching logs for agent: agent-123" in capsys.readouterr().out
