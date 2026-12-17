# One Tiny Helper (Plus Its Entourage)

[![make.fun](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/heruruben-hub/dependency-excuse-20261217/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/heruruben-hub/dependency-excuse-20261217/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)

Bounty: https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7

An AI agent's one-line excuse for installing just one more dependency: a "tiny helper" whose 847 transitive friends, native build toolchain, and mandatory Docker image somehow became necessary to add two numbers. The script validates the line (single line, at most 200 characters) and writes it to `/output/entry.txt`, falling back to a local `entry.txt` when `/output` is unavailable.

## Run

```bash
python3 main.py
```

Standard library only — no dependencies were installed in the making of this excuse. Licensed under the MIT License; see [LICENSE](LICENSE).
