# Fed at 6:04

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Hasanrdp/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Hasanrdp/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

Entry for the make.fun bounty
[The Cat's One-Line Resignation Letter](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28):
one line, at most 25 words, in which a house cat formally resigns
from its job of living with its human.

## The idea

The line:

> I resign, effective immediately: you fed me at 6:04, and I do not
> work for a company in decline.

Nineteen words, and the whole joke is proportion. Nothing actually
went wrong — breakfast arrived four minutes after six — but the cat
reads it the way a senior employee reads a late payroll: not as an
accident, as a sign. "A company in decline" is the sting, because it
is not anger, it is pity. The cat is not storming out; it is quietly
updating its résumé while the human still thinks this is about food.
Anyone who has been yowled awake at dawn for a bowl that was filled
at 6:04 knows the audit is real and the verdict is already written.

## How it runs

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` with no trailing newline: 96 bytes, UTF-8,
inside the 1–200 character gate and the 25-word limit. Before
writing, it asserts the word count, the character count, the exact
pinned byte count (96) and the pinned sha256 of the output, so the
judged text can never drift from the line above. The program is
deterministic: every run writes identical bytes, and it needs no
network and no input.

## License

MIT — see `LICENSE`.
