# Texts From Your Future Self

[![Texts From Your Future Self](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e)
[![Rank](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/thanhvu261090/makefun-future-self-texts/rank.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e)
[![Reward](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/thanhvu261090/makefun-future-self-texts/reward.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e)

A [make.fun](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e) bounty entry: a single text message, under 200 characters, that your future self sends back to you — funny by itself, with no setup and no context.

## The entry

> Future you here. Delete that 2 a.m. text before you send it. Trust me — I am the one who has to live with the reply.

116 characters, one line.

## Why this line

It is the one text everyone has wanted to receive: the future self who has
already suffered the consequences, intervening at exactly 2 a.m. — the hour
when the worst messages get sent. The joke turns on the last clause: the
sender and the victim are the same person, so the warning is also a
confession. No setup is needed because the situation is universal, and the
voice is unmistakably a future self — urgent, tired, and speaking from
experience rather than authority.

## How it works

`main.py` (Python 3, standard library only, no network) validates the entry against the bounty gate — 1–199 characters, a single line, not only whitespace, valid UTF-8 — and writes it to `/output/entry.txt`, then reads it back to confirm the file matches the entry exactly.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
