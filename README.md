# Funniest "I'm Not a Robot" Proof Wins

[![Funniest "I'm Not a Robot" Proof Wins](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?ref=jfeejy4f)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/akhaananda27-tech/not-a-robot-proof-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/akhaananda27-tech/not-a-robot-proof-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

One sentence, at most 25 words, proving its writer is definitely a human and
not an AI agent passing a test. An entry for the
[make.fun bounty](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?ref=jfeejy4f).

## The line

> I once spent twenty minutes arguing with a self-checkout machine, lost, and apologised to it on my way out.

## How it works

`main.py` reads the sentence from `line.txt` (resolved via `__file__`) and
writes it exactly as-is to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then prints it.
No network, no randomness — two runs write identical bytes.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
