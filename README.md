# Last Words at 1 Percent — Account 1 (@walta-exchange)

[![Competition](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/walta-exchange/last-words-1pct-akun1/rank.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/walta-exchange/last-words-1pct-akun1/reward.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)

One line of last words from a phone at 1% battery, judged head to head for
the biggest laugh. Free to enter — $2 prize pool.

## Entry

> I've been at 1% for forty minutes. I just wanted to watch you panic. Goodbye — and delete my browser history.

109 characters, one line. The joke's angle: the phone is not begging for a
charger — it has been *faking* its death, lingering at 1% on purpose just to
watch its owner panic, and spends its final breath on a petty last request.

## How it works

`main.py` (pure Python standard library) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), using a
direct `open()` write and an explicit `os.chmod(path, 0o644)`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
