#!/usr/bin/env python3
"""件数監査の入口 (互換ラッパー)。
旧版は BANDS 等の件数をハードコードしていたため実数とずれた (台帳の残件)。
2026-12-07 (Astra P1-3) から、正本は validate_site.py (実データから全件照合)。
このファイルは validate_site.py へ委譲するだけにし、数字を二重に持たない。"""
import subprocess, sys
from pathlib import Path

if __name__ == "__main__":
    sys.exit(subprocess.call([sys.executable, str(Path(__file__).parent / "validate_site.py")]))
