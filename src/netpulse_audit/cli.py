import argparse
import json
import sys
from pathlib import Path

LEGACY_TOKENS = ("wps", "wep", "tkip", "sslv3", "tlsv1.0", "telnet")


def audit_text(content: str) -> dict:
    """Scan configuration text for deprecated/legacy protocol tokens."""
    lines = content.splitlines()
    findings = []
    for idx, line in enumerate(lines, start=1):
        lower = line.lower()
        matched = [tok for tok in LEGACY_TOKENS if tok in lower]
        if matched:
            findings.append(
                {
                    "line": idx,
                    "tokens": matched,
                    "snippet": line.strip()[:120],
                }
            )
    return {
        "line_count": len(lines),
        "finding_count": len(findings),
        "findings": findings,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="netpulse-audit",
        description="Defensive CLI for auditing network configuration hygiene.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    check = sub.add_parser(
        "check-config",
        help="Audit a configuration file for legacy protocol tokens.",
    )
    check.add_argument("path", type=Path, help="Path to the configuration file.")
    check.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit findings as formatted JSON.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "check-config":
        if not args.path.is_file():
            print(f"Error: file not found: {args.path}", file=sys.stderr)
            return 2

        content = args.path.read_text(encoding="utf-8", errors="replace")
        result = audit_text(content)

        if args.as_json:
            print(json.dumps(result, indent=2))
        else:
            print(
                f"Findings: {result['finding_count']} across {result['line_count']} lines"
            )
            for item in result["findings"]:
                tokens = ", ".join(item["tokens"])
                print(f"  L{item['line']}: {tokens} -> {item['snippet']}")

        return 1 if result["finding_count"] > 0 else 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
