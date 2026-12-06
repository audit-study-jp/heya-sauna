#!/usr/bin/env python3
"""DEPRECATED shim (P1 unit9 root-cause fix, 2026-12-06).
The old build-filter.py regenerated the top page with the full 265-item list,
overwriting build-filter-upgrade.py's quick-filter top and recreating the
top/search duplication. It must never write index.html again.
All filter/top generation is owned by build-filter-upgrade.py."""
import subprocess, sys
from pathlib import Path
print("build-filter.py is deprecated: delegating to build-filter-upgrade.py")
sys.exit(subprocess.call([sys.executable, str(Path(__file__).parent/"build-filter-upgrade.py")]))
