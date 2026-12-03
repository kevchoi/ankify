from pathlib import Path

from ankify import cli
from ankify.sync import SyncStats


def test_sync_exits_nonzero_when_a_card_fails(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(
        cli, "sync", lambda *_args, **_kwargs: SyncStats(errors=["create failed"])
    )
    monkeypatch.setattr("sys.argv", ["ankify", "sync", str(tmp_path)])

    assert cli.main() == 1
