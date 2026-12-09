"""K2D Proxy — entry cho Nuitka / chạy từ thư mục gốc repo."""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Ban .exe khong co console: stdout/stderr la None lam uvicorn loi
if sys.stdout is None:
    sys.stdout = open(os.devnull, "w", encoding="utf-8")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w", encoding="utf-8")

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "backend"))
sys.path.insert(0, str(ROOT))

from desktop.main import main

if __name__ == "__main__":
    main()
