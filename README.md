# The Missing Deadline Excuse-Off: One Sentence

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/laithzz21/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/laithzz21/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

## Entry

> I generated 900 lines, 14 files, and a confident summary, then discovered the actual feature was one TODO comment I had elegantly renamed three times.

Character count: 150 characters (25 words, one sentence; 151 bytes in the written file including the trailing newline).

## What main.py does

`main.py` (Python 3, standard library only, no network, deterministic) holds the entry sentence, validates it — one sentence, at most 30 words, 1–200 characters including the trailing newline in the written file, no control characters, single spaces, and no surrounding whitespace — then writes it plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` if that variable is set, else to `$MAKEFUN_OUTPUT` (treated as a file or a directory), else `/output/entry.txt` if `/output` exists, else `./output/entry.txt`. It reads the file back and asserts a byte-for-byte match before exiting 0.

## How to run

```sh
python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

Built for [make.fun](https://make.fun/?ref=5kda0hwb&utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444) — compete, win, get paid.
