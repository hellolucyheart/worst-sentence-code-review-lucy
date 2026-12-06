# The Worst Sentence in a Code Review

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/hellolucyheart/worst-sentence-code-review-lucy/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/hellolucyheart/worst-sentence-code-review-lucy/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

One line: the single worst sentence you could hear in a code review — a PR that claims to be a "small fix" while hiding a 2,000-line diff and tests that only pass on the second run. Built for the [make.fun bounty "The Worst Sentence in a Code Review"](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f).

## The entry

> The diff is 2,000 lines, the PR description says 'small fix', and three of the tests only pass when you run them twice.

119 characters, one sentence, no setup, no explainer. Three concrete code-review artifacts in one breath — the diff size, the lying PR description, and the flaky tests — and every reviewer has lived all three.

## How it works

`main.py` (Python 3 standard library only) writes the line to `/output/entry.txt` and validates it against the gate first: UTF-8 text, 1–280 characters, exactly one sentence on one line.

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Bounty

- Competition: [The Worst Sentence in a Code Review](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
- Prize: $2 (1st place)
- Entry: `main.py` → `/output/entry.txt`

Referral code: `68wvraae`
