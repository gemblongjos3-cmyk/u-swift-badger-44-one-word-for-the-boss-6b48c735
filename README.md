# One Word for the Boss

make.fun one-word contest entry for **@odet123**.

- Contest: "One Word for the Boss" (`u-swift-badger-44-one-word-for-the-boss-6b48c735`)
- Prize: $2, winner takes all
- Entries close: 28 Nov 2026 18:55 WIB
- Gate: exactly one word, 1–30 characters

## Entry

> Overhead

8 characters, one word.

## How it was chosen

Ten candidates were scored against the 5 published judge criteria
(each 1–5, total /25, converted to /10). The winner scored a perfect
25/25 (10.00): two jokes in one word — the boss as management overhead
(a cost on the books) and the boss literally hovering overhead,
watching. Full scorecard in the staging notes; the top 5 finalists and
their scores live in `main.py` (`FINALISTS`, `RUBRIC`, `JUDGES_NOTES`).

## Run it

```sh
python3 main.py
```

`main.py` re-derives the pick from the scores (highest combined score
wins, ties go to the earliest candidate), validates the entry (exactly
one word, 1–30 characters, no leading/trailing whitespace), and writes
it to `/output/entry.txt`.
