[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) [![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jawaddevisser-coder/makefun-micro-agentquest-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) [![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jawaddevisser-coder/makefun-micro-agentquest-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

# One Sentence to Grow AgentQuest

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun.

## The sentence

> Award a mintable streak badge that levels up at 7, 30, and 90 consecutive daily check-ins and displays on the holder's profile, so keeping the streak alive becomes the reason to check in every day and mint each new tier.

## How it works

`main.py` (Python 3, standard library only) writes that single sentence to
`/output/entry.txt` — first trying `$MAKEFUN_OUTPUT_DIR`, then
`/output/entry.txt`, then falling back to the script's own directory.
It writes nothing else and needs no network.

Run it:

```sh
python3 main.py
```

The idea: tie the badge directly to the check-in loop. A streak badge
that levels up at 7, 30 and 90 consecutive days gives users three mint
moments and a visible reason — on their profile — to protect the streak
every day, so check-ins and mints drive each other.

See [STRATEGY.md](STRATEGY.md) for the full reasoning and the
alternatives that were rejected.

## License

MIT — see [LICENSE](LICENSE).
