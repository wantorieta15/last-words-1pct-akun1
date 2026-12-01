"""Last Words at 1 Percent -- Make Fun entry (Account 1, @walta-exchange).

Reviser rewrite: the entry line is built from named fragments and checked
before it is written, so a typo can never silently change the submission.

The line is a phone at 1% battery faking its own death to watch its owner
panic. Gate: UTF-8 text, 1-200 characters; this line is 109 characters.

Pure standard library only; no network, no secrets, no external files.
"""

import hashlib
import os

# Named fragments of the entry line, joined with a single space each.
FRAG_OPENING = "I've been at 1% for forty minutes."
FRAG_MIDDLE = "I just wanted to watch you panic."
FRAG_CLOSING = "Goodbye \u2014 and delete my browser history."

FRAGMENTS = (FRAG_OPENING, FRAG_MIDDLE, FRAG_CLOSING)

EXPECTED_LENGTH = 109
EXPECTED_SHA256 = (
    "e1740ca0d93a92c027774a5eba6869566849f7939e463b93e308c510bccccd77"
)


def assemble_entry() -> str:
    """Join the named fragments into the single entry line."""
    return " ".join(FRAGMENTS)


def entry_sha256(text: str) -> str:
    """SHA-256 hex digest of the entry line encoded as UTF-8."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def validate_entry(text: str) -> None:
    """Reject anything that is not exactly the intended 109-char line."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            "entry length is %d, expected %d" % (len(text), EXPECTED_LENGTH)
        )
    if entry_sha256(text) != EXPECTED_SHA256:
        raise ValueError("entry sha256 mismatch")


def resolve_output_dir() -> str:
    """Output directory, honouring MAKEFUN_OUTPUT_DIR with /output fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory: str, text: str) -> str:
    """Write the entry line directly to entry.txt (no atomic rename).

    Written straight via open() and chmod'ed 0o644 so the grader can read it.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> int:
    text = assemble_entry()
    validate_entry(text)
    write_entry(resolve_output_dir(), text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
