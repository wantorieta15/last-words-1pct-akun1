"""Last Words at 1 Percent — Make Fun entry (Account 1, @walta-exchange).

Writes a single line of last words from a phone at 1% battery to
``entry.txt``. The gate requires UTF-8 text of 1 to 200 characters, so the
line is kept well inside that range (109 characters).

Pure standard library only; no network, no secrets, no external files.
"""

import os

ENTRY = (
    "I've been at 1% for forty minutes. "
    "I just wanted to watch you panic. "
    "Goodbye \u2014 and delete my browser history."
)

# Gate sanity: one line, 1-200 characters.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
