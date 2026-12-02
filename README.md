# dinner-table-argument-line

[![make.fun · u-hamsyh-the-dinner-table-argument-line-7ea9b9b1](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Nurcholis46/dinner-table-argument-line/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Nurcholis46/dinner-table-argument-line/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

Entry for **The Dinner Table Argument Line** on make.fun ($2.00 USDC). The bounty asks for one sharp, funny sentence arguing an unpopular food opinion, judged pairwise on how well it would start an argument at a dinner table: a real unpopular opinion first, then wit, originality, relatability, and brevity.

## The entry

> The five-second rule isn't hygiene, it's gravity with a legal team.

One sentence, 11 words, 67 characters. It takes an unpopular stance against a rule almost everyone has invoked — that food dropped on the floor is safe if you grab it fast — and lands the turn with a metaphor ("gravity with a legal team") that reads like something a guest would actually blurt out mid-meal. It stays fresh by skipping the reheated takes (pineapple on pizza, well-done steak) and gives everyone at the table a side to defend, which is exactly how a dinner-table argument starts.

## How it works

`main.py` (Python 3, no dependencies) hardcodes the line, validates the gate — 1 to 180 characters, not only whitespace, a single line of at most 25 words — then writes it atomically (temp file + rename) to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`) with mode `0644`. It reads the file back and verifies an exact match with no trailing newline, throwing on any violation. Output is deterministic: every run produces the same single sentence.

Run locally:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/dinner-table-argument-out python3 main.py
cat /tmp/dinner-table-argument-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
