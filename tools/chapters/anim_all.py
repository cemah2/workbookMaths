#!/usr/bin/env python
"""Rebuild every animated figure (GIF) of the fiches: ``python tools/chapters/anim_all.py`` (≈ 1 min on CPU).

Each ``anim_<id>.py`` script writes the GIF files of one chapter (docstring of ``anim_kit.py``).
"""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    sys.path.insert(0, str(HERE))
    scripts = sorted(p for p in HERE.glob("anim_*.py") if p.name not in ("anim_kit.py", "anim_all.py"))
    failed = []
    for script in scripts:
        try:
            runpy.run_path(str(script), run_name="__main__")
        except SystemExit as exc:          # each script ends with SystemExit(main())
            if exc.code not in (0, None):
                failed.append(script.name)
    print(f"{len(scripts)} scripts run" + (f", failed: {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
