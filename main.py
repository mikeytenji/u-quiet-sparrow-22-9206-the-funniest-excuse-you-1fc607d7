import os
from pathlib import Path

ENTRY = "My alarm sent a 7 AM calendar invite. I declined and proposed noon."


def main():
    if not (1 <= len(ENTRY) <= 120):
        raise ValueError("entry length out of range")
    if chr(10) in ENTRY or chr(13) in ENTRY:
        raise ValueError("entry must be one line")
    if not ENTRY.strip():
        raise ValueError("entry must not be whitespace only")
    for ch in ENTRY:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    repo_dir = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(raw)
    if not out.is_absolute():
        out = repo_dir / out
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
