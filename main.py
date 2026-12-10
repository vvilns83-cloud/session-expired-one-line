"""Your Session Has Expired: The One-Line Version That Hurts.

Design notes
------------
The joke is built from a familiar product failure:

1. The system remembered something.
2. Unfortunately, that something was only the expiration notice.
3. The user's actual work was not preserved.
4. The user is then politely asked to log in and begin again.

That contrast is the whole piece.  A normal session-expired message
pretends that nothing important happened.  This version admits the
real priority of the software: the warning survived, the work did
not, and the inconvenience has been transferred to the person who
can least afford it.

The line is deliberately written like a calm interface message.
There is no shouting, no technical jargon, and no apology strong
enough to repair the damage.  The politeness makes the loss feel
more absurd, because the product sounds pleased with the one thing
it managed to save.

Structure of the sentence:

- "We saved this notice" creates a brief moment of hope.
- "just not your work" immediately removes that hope.
- "your session expired" supplies the official explanation.
- "please log in again" adds the familiar, useless instruction.
- "and start over" states the real cost without decoration.

The program itself is intentionally tiny.  It creates the output
directory when needed and writes exactly one line, followed by a
newline, to ``/output/entry.txt``.  Keeping the implementation
small mirrors the constraint of the bounty: one program, one file,
and one line that has to carry the entire joke.

No network access, user input, randomness, or third-party package
is required.  Every run produces the same deterministic result.
"""

from pathlib import Path


# The complete entry.  It must remain a single line and stay within
# the bounty's 199-character limit.
ENTRY_LINE = (
    "We saved this notice, just not your work: your session expired, "
    "so please log in again and start over."
)

# The bounty runner reads the finished line from this location.
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(output_path: Path = OUTPUT_PATH) -> None:
    """Write the one-line entry to ``output_path``.

    Parent directories are created when they do not already exist,
    which makes the program safe to run in a fresh output area.
    The text is encoded as UTF-8 and terminated with one newline.
    """

    # Fail loudly during development if a future edit breaks the
    # bounty format: exactly one line, no more than 199 characters.
    if "\n" in ENTRY_LINE or len(ENTRY_LINE) > 199:
        raise ValueError("ENTRY_LINE must be one line of at most 199 characters")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")


def main() -> None:
    """Run the entry program."""

    write_entry()


if __name__ == "__main__":
    main()
