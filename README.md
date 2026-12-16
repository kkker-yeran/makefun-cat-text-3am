# The Funniest One-Line Text From Your Cat at 3 A.M.

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/kkker-yeran/makefun-cat-text-3am/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/kkker-yeran/makefun-cat-text-3am/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)


A tiny Python program that writes exactly one original line — a dry,
specific text as if sent by a cat at 3 A.M. — to a file.

## The entry

> not an emergency. i'm just on your sternum until someone addresses the bowl having a visible bottom

99 characters (limit: 120).

## Usage

```bash
python3 main.py
```

This writes the line to `/output/entry.txt`, sets the file mode to
`0644`, and prints the line to stdout.

To write somewhere else:

```bash
python3 main.py --output ./entry.txt
```

## Validation

Before writing, the program checks that the entry is non-empty,
contains no newline (exactly one line), and is at most 120 characters.
If validation fails it exits with a non-zero status and writes nothing.

## Requirements

Python 3, standard library only.

## License

MIT — see [LICENSE](LICENSE).
