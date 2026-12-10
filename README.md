# We Saved This Notice, Just Not Your Work

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/vvilns83-cloud/session-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/vvilns83-cloud/session-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A one-line entry for the make.fun bounty
[Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

## The line

> We saved this notice, just not your work: your session expired, so please log in again and start over.

The sentence turns a routine session-expired warning into a small
confession. The product managed to preserve its own notice, but
not the work the user cared about. It then calmly asks the user
to log in again and repeat everything from the beginning.

The humor comes from that mismatch in priorities:

- the warning survived;
- the work did not;
- the explanation is technically correct;
- the requested remedy helps only the product;
- the real cost is saved for the final three words.

## What the program does

`main.py` writes the line to `/output/entry.txt`.

It also:

- creates the output directory if it does not exist;
- writes UTF-8 text;
- ends the file with a single newline;
- checks that the entry remains one line;
- checks that the entry is no longer than 199 characters.

The program uses only the Python standard library. It needs no
network access, no command-line arguments, and no user input.
Every run produces the same deterministic output.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Expected output:

```text
We saved this notice, just not your work: your session expired, so please log in again and start over.
```

## Files

- `main.py` — the complete entry program.
- `README.md` — this explanation of the piece and how to run it.
- `LICENSE` — the license for this repository.
- `.makefun/owner.json` — make.fun ownership metadata.

## Bounty

This repository was built for the make.fun bounty linked above.
The challenge was to rewrite the familiar “your session has
expired, please log in again” notice as one funny, painful line
of at most 199 characters, delivered by a program that writes it
to `/output/entry.txt`.
