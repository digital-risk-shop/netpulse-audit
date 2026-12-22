# NETPULSE // AUDIT

```text
 _   _ _____ _____ ____  _   _ _     ____  _____
| \ | | ____|_   _|  _ \| | | | |   / ___|| ____|
|  \| |  _|   | | | |_) | | | | |   \___ \|  _|
| |\  | |___  | | |  __/| |_| | |___ ___) | |___
|_| \_|_____| |_| |_|    \___/|_____|____/|_____|

        [ CONFIG HYGIENE // LOCAL AUDIT ]
```

**A defensive, zero-runtime-dependency Python CLI** for checking exported network configuration files for legacy protocol exposure. Inspect the file. Review the findings. Decide what to fix.

> **AUTHORIZED USE ONLY**
> Use this tool only on configuration files you own or are explicitly authorized to inspect. NetPulse Audit reads local files; it does not scan networks, exploit systems, or test credentials.

## What it checks

NetPulse searches configuration text for these legacy or weak protocol tokens:

`wps` · `wep` · `tkip` · `sslv3` · `tlsv1.0` · `telnet`

It reports matching lines in a readable summary or as JSON. This is a simple text check, not a configuration parser: review each result in context, since a token may appear in a comment or unrelated value.

## Get started

### 1. Check your Python version

Python **3.10 or newer** is required.

```bash
python3 --version
```

On Windows, use `python --version` if `python3` is not available.

### 2. Get the project

Clone the repository and enter its directory:

```bash
git clone https://github.com/digital-risk-shop/netpulse-audit.git
cd netpulse-audit
```

Alternatively, download the repository as a ZIP and open a terminal in the extracted folder.

### 3. Create and activate a virtual environment

```bash
python3 -m venv .venv
```

Activate it in your shell:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

If `python3` is not the command on your system, substitute `python`.

### 4. Install NetPulse Audit

```bash
python -m pip install -e .
```

The project has no third-party runtime dependencies.

### 5. Audit a configuration file

Replace the example path with the path to your exported configuration:

```bash
netpulse-audit check-config path/to/router.conf
```

For structured output:

```bash
netpulse-audit check-config path/to/router.conf --json
```

### 6. Review and act on the results

The human-readable output identifies the matching line, token, and a short snippet. Check each finding against the device or service documentation before changing settings. NetPulse reports potential legacy exposure; it does not modify configuration files or determine whether a setting is safe in your environment.

## Use on an Android phone

You can run NetPulse locally on Android with **Termux**. Install Termux from F-Droid or the official Termux GitHub releases, then open it and run:

```bash
pkg update
pkg install python git
termux-setup-storage
```

Approve the storage permission prompt if you want to inspect a file in your phone's shared storage. Then download and install NetPulse:

```bash
git clone https://github.com/digital-risk-shop/netpulse-audit.git
cd netpulse-audit
python -m pip install -e .
```

For example, to check a file in your Downloads folder:

```bash
netpulse-audit check-config ~/storage/downloads/router.conf
```

Change `router.conf` to the actual filename. If you saved it somewhere else, use that file's path instead. Add `--json` for JSON output.

**Protect your configuration:** network exports can contain sensitive details. Keep them in trusted local storage, avoid pasting them into chats or public issues, and delete temporary copies when you are finished. NetPulse processes the file on your device.

### iPhone and iPad

Native iOS/iPadOS setup is not currently tested or officially documented. Shell apps differ in Python version, package installation, and access to files. If you use one, confirm it supports Python 3.10+, editable local installs, and access to the configuration file; otherwise, run the audit on a trusted computer.

## Output and exit codes

- `0` — Audit completed with no findings.
- `1` — One or more legacy-token findings were detected.
- `2` — The requested file could not be found.

JSON output includes the total line count, finding count, matching line numbers, tokens, and snippets.

## Development

Run the test suite from the repository root:

```bash
python -m pip install pytest
python -m pytest
```

## License

MIT License — see [LICENSE](LICENSE).
