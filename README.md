# One Line to Your Boss You'd Never Send

[![make.fun competition](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rsronihasan5/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70-entry/rank.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rsronihasan5/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70-entry/reward.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

An entry for the [make.fun](https://make.fun/c/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
competition **One Line to Your Boss You'd Never Send**: one line, at most
200 characters, that you would say to your boss if there were no
consequences — naming the exact boss moment behind it.

## The line

> You renamed my deck final_v7_REAL, pitched my slide 4 as your idea at
> the all-hands, then pinged me at 2am to fix 'your' typo — you're not
> my boss, you're my intern with a corner office.

186 characters. It escalates through three exact moments — the renamed
`final_v7_REAL` deck, the idea that came back at the all-hands with the
boss's name on it, and the 2am ping — and lands the verdict last.

## How it was chosen

Twelve candidates were written and strict-judged in the published
criteria order (said to a boss with no consequences, humour in one read,
specificity, relatability, honesty over corporate-safe). The full table,
scores and the one revision made after the first test are in
[CANDIDATES.md](CANDIDATES.md).

## Run it

```sh
python3 -P -s main.py
```

Standard library only, no network, no input. It validates the gate
(UTF-8, 1–200 characters, one line, not only whitespace), clears only
the contents of `/output`, writes the line to `/output/entry.txt` with
no trailing newline, then re-reads and re-validates the file it wrote.
`MAKEFUN_OUTPUT_DIR` can point the output elsewhere for local testing;
the grader path is `/output`.

## License

MIT — see [LICENSE](LICENSE).
