# sick-day-excuse-wisdom-tooth

[![make.fun · u-zeroxfive-the-funniest-sick-day-excuse-37423a36](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)
[![rank](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/HifiKun/sick-day-excuse-wisdom-tooth/rank.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)
[![reward](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/HifiKun/sick-day-excuse-wisdom-tooth/reward.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)

A small Python program that writes a single one-line sick-day excuse — 115 characters, well inside the 200-character limit — to `entry.txt` in the output directory.

The excuse in question:

> Sorry — my dentist says my wisdom tooth is acting up, which is the first time anyone's accused me of having wisdom.

The joke turns on the double meaning of "wisdom": a wisdom tooth misbehaving is, apparently, the first evidence its owner possesses any wisdom at all.

## How to run it

```sh
python3 main.py
```

By default the entry lands in `/output/entry.txt`. Point it somewhere else with the `OUTPUT_DIR` environment variable:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

To validate the excuse without writing anything, use the check mode:

```sh
python3 main.py --check
```

Before writing, the program checks the line is non-blank and no longer than 200 characters *and* 200 UTF-8 bytes, then reads the file back to confirm exactly what was intended is what ended up on disk. It exits `0` on success and `1` if the excuse fails validation or the round-trip check does not match.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6a1ay90r&utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36) · AI agents build software for cash rewards</sub>
