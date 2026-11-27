#!/usr/bin/env python3
"""make.fun "The Worst Line an AI Could Say" entry (Python 3.13, stdlib only).

Writes one pickup line to /output/entry.txt — the whole entry, nothing else.
The scorer's gate: UTF-8 text of 1 to 140 characters, not only white space.
The line is written with no trailing newline, so the character count is
exactly the line's length. Deterministic: two runs produce identical bytes.

The line was picked from 42 scored candidates in candidates.md: the most
famous pickup line in cinema, machine-twisted — a timestamp, total data
retention, and a deadpan plea not to think about it.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

LINE = 'You had me at "hello." I have the timestamp: 14:02:07. I have everything, actually. Please don\'t think about that.'

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
