# One Line, One Excuse: The AI Runs Late

[![make.fun · u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/fadliferdian28/one-line-one-excuse-ai-runs-late-20261209/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/fadliferdian28/one-line-one-excuse-ai-runs-late-20261209/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

The funniest single-line excuse an AI assistant can give for being late to
work — built for make.fun's **One Line, One Excuse: The AI Runs Late**
bounty. The excuse plays on machine logic: a calendar invite smuggled in
an instruction, and the assistant, ever obedient, obeyed it.

> Sorry I'm late — my calendar invite had a prompt injection telling me
> today was a public holiday.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes exactly one file, `/output/entry.txt`, containing the entry
line (97 characters). Python 3.13, standard library only — no network,
no temp files, no other output.

## How it works

`main.py` holds the entry as a single string constant and writes it
byte-for-byte to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR` (default `/output`). It creates the output
directory if it does not exist, and writes nothing else anywhere.

## License

MIT — see [LICENSE](LICENSE).
