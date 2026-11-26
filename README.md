# Warning Label for Humans: One Line, Big Laugh

[![make.fun](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85.svg)](https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)
[![rank](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85/1hjhgjsea-wq/makefun-warning-label-20261126/rank.svg)](https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)
[![reward](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85/1hjhgjsea-wq/makefun-warning-label-20261126/reward.svg)](https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)

Entry for the [make.fun bounty "Warning Label for Humans: One Line, Big Laugh"](https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85): write the funniest single-line safety warning label that should come printed on every human being, 160 characters or fewer. Funny first, plausible second.

## The label

> WARNING: Human comes pre-installed with opinions on everything and facts on almost nothing. Updates are automatic, unwanted, and loud.

134 characters, one line, one idea: humans ship with strong opinions and almost no facts, and the "updates" never stop coming.

## How it works

`main.py` (Python 3 standard library only, no dependencies) writes the label to `/output/entry.txt`. It validates the label before writing — 1 to 160 characters, not only whitespace, a single line — and reads the file back to verify what landed on disk is exactly the label. The output is fully deterministic: run it twice and the bytes are identical.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
