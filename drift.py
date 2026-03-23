#!/usr/bin/env python3
import hashlib, json, sys
from pathlib import Path

def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
if __name__=='__main__':
    if len(sys.argv)<3: print('Usage: drift.py baseline|check manifest.json'); raise SystemExit(1)
    mode, manifest = sys.argv[1], json.loads(Path(sys.argv[2]).read_text())
    if mode == 'baseline':
        result={p:sha(p) for p in manifest}; print(json.dumps(result, indent=2))
    else:
        baseline=manifest; diffs={p:{'expected':h,'actual':sha(p)} for p,h in baseline.items() if Path(p).exists() and sha(p)!=h}
        print(json.dumps(diffs, indent=2))
