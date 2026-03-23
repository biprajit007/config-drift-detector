# Config Drift Detector

Creates SHA256 baselines and compares current files against them.

## Features
- Baseline mode
- Drift check mode
- JSON in / JSON out

## Usage
```bash
python3 drift.py baseline manifest.json.example > baseline.json
python3 drift.py check baseline.json
```
