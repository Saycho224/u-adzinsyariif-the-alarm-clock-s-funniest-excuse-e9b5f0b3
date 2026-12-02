# The Noise Complaint

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![Rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Saycho224/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard)
[![Reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Saycho224/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard)

An entry for [The Alarm Clock's Funniest Excuse](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3) on make.fun.

## The entry

> I filed a noise complaint against the morning and refused to ring until it apologised.

One line, spoken by the alarm clock itself: instead of the usual snooze
excuse, the clock turns the tables and blames the morning.

## How it works

`main.py` (Python 3, standard library only, no network) validates the line
against the competition gate — UTF-8 text, 1 to 100 characters, a single
line, not only white space — writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, then re-reads the written file and
verifies it byte-for-byte (size + SHA-256), failing loudly on any mismatch.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
