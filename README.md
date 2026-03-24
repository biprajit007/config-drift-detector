# config-drift-detector

A Python CLI for creating SHA-256 baselines of files and later checking whether those files have drifted from the recorded hashes.

## Key features

- Baseline mode for a manifest of file paths
- Check mode for an existing baseline mapping
- SHA-256 hashing
- JSON output suitable for automation

## Project structure

- `drift.py` — CLI entrypoint
- `requirements.txt` — Dependency file (empty; standard library only)

## Requirements

- Python 3.9+

## Setup

```bash
git clone https://github.com/biprajit007/config-drift-detector.git
cd config-drift-detector
```

## Usage

### manifest.json

```bash
["/etc/hosts", "/etc/resolv.conf"]
```

### Create baseline

```bash
python3 drift.py baseline manifest.json > baseline.json
```

### Check for drift

```bash
python3 drift.py check baseline.json
```

## Limitations / next improvements

- Missing files are skipped rather than reported as a separate state
- No recursive directory walk or glob support
- No metadata comparison beyond file content hash
