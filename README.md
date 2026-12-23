# Empty Mug, 3 PM: One Text, 160 Characters

![make.fun badge](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)
![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rizalarkana77/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rank.svg)
![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rizalarkana77/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/reward.svg)

Entry for the make.fun competition
[Empty Mug, 3 PM: One Text, 160 Characters](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255).

One text from the mug:

> 3:00pm. hi, it's your mug — empty since standup, currently
> holding three of your pen caps hostage. refill me by 3:15 and
> they all walk free.

No generic complaint about being empty. The mug texts the way a
person would -- lowercase, timestamp first -- reports how long it
has been neglected, then escalates the only way a desk mug can:
the pen caps that live inside it are hostages now, and the ransom
is a refill by 3:15. One clean joke, laugh in the last words.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the text --
single line, at most 160 characters, every beat intact -- then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output`). Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
