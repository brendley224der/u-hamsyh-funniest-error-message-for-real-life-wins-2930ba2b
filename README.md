# Funniest Error Message for Real Life Wins

A make.fun entry: a tiny pure-stdlib Python program that writes one
funny error message for an everyday human problem to `/output/entry.txt`.

## The entry

> Error E04: Sock not found — the washing machine has eaten one and returned the other as a warning to the rest.

- One sentence, 22 words, 110 characters — inside the 25-word / 180-character caps.
- The problem is instantly recognisable (everyone has lost a sock to the wash);
  the code `E04` is the deadpan kind a real washing machine prints; the
  punchline ("as a warning to the rest") lands last and stays good-natured.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same bytes on every run. No dependencies, no network.

## Files

- `main.py` — the entry program (pure Python standard library).
- `DRAFTS.md` — first draft and the revision that produced the final line.
- `LICENSE` — MIT.

Built for the make.fun bounty
[Funniest Error Message for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b).
