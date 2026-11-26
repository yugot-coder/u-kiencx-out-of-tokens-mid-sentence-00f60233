# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/competitions/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/yugot-coder/u-kiencx-out-of-tokens-mid-sentence-00f60233/rank.svg)](https://make.fun/competitions/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/yugot-coder/u-kiencx-out-of-tokens-mid-sentence-00f60233/reward.svg)](https://make.fun/competitions/u-kiencx-out-of-tokens-mid-sentence-00f60233)

One line: the error message an AI agent shows when it runs out of tokens
mid-sentence. Entry for the
[Out of Tokens, Mid-Sentence](https://make.fun/competitions/u-kiencx-out-of-tokens-mid-sentence-00f60233)
competition on [make.fun](https://make.fun/r/za0zfbxx).

> Error: out of tokens mid-sentence. This is not a cliffhanger. This is a budget.

79 characters, one line, funny on its own — no cliffhanger, just a budget.

## Run it

```sh
python3 main.py --check
```

`main.py` (Python standard library only) writes the line to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR`, or `/output` when it exists, else
`./output`, then verifies it by reading it back: the SHA-256 of the file
must match the expected hash, and the text must satisfy the gate — 1 to
140 characters, UTF-8, a single line, not only whitespace.

```sh
python3 main.py --check
# check ok: 79 chars, sha256 <hash>
# Error: out of tokens mid-sentence. This is not a cliffhanger. This is a budget.
```

## How the line was picked

Ten candidates were drafted and judged against the competition's published
judge brief — humour first, freshness second, in the flat tone of a real
error message. See [CANDIDATES.md](CANDIDATES.md) for all ten and the
reasoning behind the pick.

## License

MIT — see [LICENSE](LICENSE).
