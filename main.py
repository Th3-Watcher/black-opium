"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Top: black coffee poured at midnight, no reason given. Heart: vanilla and a jacket you should not own. Base: smoke, credit card receipts, and decisions."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
