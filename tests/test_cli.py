import json
from pathlib import Path

from netpulse_audit.cli import audit_text, main


def test_audit_text_detects_legacy_tokens():
    sample = "wifi_wps=enabled\ncipher=AES-256\ntls_min=TLSv1.0\n"
    result = audit_text(sample)
    assert result["line_count"] == 3
    assert result["finding_count"] == 2
    assert result["findings"][0]["tokens"] == ["wps"]
    assert result["findings"][1]["tokens"] == ["tlsv1.0"]


def test_audit_text_clean_config():
    sample = "cipher=AES-256-GCM\ntls_min=TLSv1.3\n"
    result = audit_text(sample)
    assert result["finding_count"] == 0


def test_cli_json_output(tmp_path: Path, capsys):
    cfg = tmp_path / "router.conf"
    cfg.write_text("security=WEP\n", encoding="utf-8")

    exit_code = main(["check-config", str(cfg), "--json"])
    captured = capsys.readouterr()
    payload = json.loads(captured.out)

    assert exit_code == 1
    assert payload["finding_count"] == 1
    assert payload["findings"][0]["tokens"] == ["wep"]


def test_cli_missing_file(tmp_path: Path):
    exit_code = main(["check-config", str(tmp_path / "missing.conf")])
    assert exit_code == 2
