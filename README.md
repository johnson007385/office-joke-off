# The One-Sentence Office Joke-Off

Entry for make.fun competition `u-pucuys-the-one-sentence-office-joke-off-58c79c87`.

`main.py` writes one original office-life joke — a single sentence, under
200 characters — to `/output/entry.txt`. Fully deterministic: no randomness,
no wall-clock, no network, no environment secrets (keyless entry).

## The joke

> HR said my attitude was a problem, so I forwarded the complaint to myself and marked it resolved.

Why this line: the setup is plainly office life (HR, an attitude complaint),
the turn is surprising (the employee forwards the complaint to *themselves*
and closes the ticket), the phrasing is original rather than a stock office
cliche, and it reads clearly in one sentence at 98 characters.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
