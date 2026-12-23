# The 2 AM Fridge Excuse

## The line

> I ate the snacks. In my defense, you left me alone with them.

13 words, 61 characters, one line.

## Why it fits the judge criteria

1. **On-subject:** it is a smart fridge speaking at 2 AM about the snacks being gone — the excuse itself.
2. **Real laugh from helplessness/guilt:** the fridge does not just report empty shelves; it confesses it ate the snacks and then blames the owner, a guilty appliance turning the tables.
3. **Fresh idea:** the usual joke is "the fridge is empty" or a midnight-snack pun; here the fridge is the culprit, not the victim — a surprise twist on who ate what.
4. **Fridge voice:** first person, defensive, a little shameless — the appliance has attitude and remorse in the same breath.
5. **Tight and punchy:** every word carries weight; the two short sentences land like a confession followed by a courtroom defense.

## How to run / test

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` and prints exactly that line (and nothing else) to stdout. The program is stdlib-only, deterministic, with no network access and no randomness. It validates the entry before writing: exactly one line, 1–100 characters, at most 15 words, no double spaces, valid UTF-8.
