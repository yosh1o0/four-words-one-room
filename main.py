"""Four-words-one-room writer: reads nothing, calls no network,
writes exactly one line to /output/entry.txt and exits.

The line is exactly four words, said out loud to a room and regretted
in the same breath: a stranger's baby, judged on arrival. Verified:
under the competition's 140-character gate, identical on every run."""

from os import environ
from pathlib import Path

WORDS = ("That", "baby", "looks", "old.")
SENTENCE = " ".join(WORDS)


def write_entry() -> Path:
    folder = Path(environ.get("ENTRY_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(SENTENCE + "\n", encoding="utf-8")
    return target


write_entry()
