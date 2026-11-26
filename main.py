import os
from pathlib import Path

# Comic angle: tidying up that destroyed the very thing it was meant to organize — one line, deterministic, stdlib only
JOKE = "I'm sorry I archived your 'final_v2' as 'old_junk_do_not_touch', deleted the original to free up space, and then asked you which one was the real one."

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")
    print(out / "entry.txt")

if __name__ == "__main__":
    main()
