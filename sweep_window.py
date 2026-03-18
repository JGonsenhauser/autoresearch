"""
Window pattern sweep: runs train.py with SSSL, SSSS, LLLL and compares val_bpb.
Usage: uv run sweep_window.py
"""

import re
import os
import sys
import tempfile
import subprocess

PATTERNS = ["SSSL", "SSSS", "LLLL"]

src = open("train.py").read()

for pattern in PATTERNS:
    print(f"\n{'='*60}")
    print(f"  WINDOW_PATTERN = {pattern}")
    print('='*60, flush=True)

    patched = re.sub(
        r'^WINDOW_PATTERN\s*=\s*"[A-Z]+"',
        f'WINDOW_PATTERN = "{pattern}"',
        src, flags=re.MULTILINE
    )

    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, dir=".") as f:
        f.write(patched)
        tmp_path = f.name

    try:
        subprocess.run([sys.executable, tmp_path])
    finally:
        os.unlink(tmp_path)

print("\nSweep complete. Compare the val_bpb lines above.")
