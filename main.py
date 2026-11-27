import os

LINE = "Calendread — the dread that arrives the moment you open next week's calendar."
MAX_CHARS = 140

if len(LINE) > MAX_CHARS:
    raise ValueError("entry line must be 140 characters or fewer")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
