# netpulse-audit

A fast, zero-dependency, defensive Python CLI for auditing exported network configuration files for legacy protocol exposure and hygiene issues.

> **Authorized Use Only:** This tool is strictly for defensive auditing of systems and configuration files you own or have explicit permission to inspect. It contains no scanning, exploitation, or bypass functionality.

## Features
- Detects deprecated or weak protocol tokens (`wps`, `wep`, `tkip`, `sslv3`, `tlsv1.0`, `telnet`).
- Supports both human-readable terminal summaries and structured JSON output for CI pipelines.
- Zero external runtime dependencies (Python standard library only).

## Installation
```bash
pip install -e .
```

## Usage
Check a configuration file:
```bash
netpulse-audit check-config path/to/config.conf
```

Output as JSON:
```bash
netpulse-audit check-config path/to/config.conf --json
```

## Exit Codes
- `0` — Audit completed with no findings.
- `1` — One or more legacy protocol findings detected.

## Development & Testing
```bash
pytest
```

## License
MIT License — see [LICENSE](LICENSE).
