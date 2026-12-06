# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/khaliefk/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/khaliefk/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that solves a Sudoku puzzle and prints the finished grid. It is a recursive backtracking solver: find the first empty cell, try every digit that the row, column and box still allow, recurse, and keep the first branch that completes. Swap the 81-character puzzle string (0 marks an empty cell) to solve a different puzzle.

## The line

```python
print('\n'.join((solve:=lambda g:g if(i:=g.find('0'))<0 else next((r for d in set('123456789')-{g[p] for p in range(81) if p//9==i//9 or p%9==i%9 or (p//27==i//27 and p%9//3==i%9//3)} if (r:=solve(g[:i]+d+g[i+1:]))),''))('530070000600195000098000060800060003400803001700020006060000280000419005000080079')[i:i+9] for i in range(0,81,9)))
```

Running it prints:

```
534678912
672195348
198342567
859761423
426853791
713924856
961537284
287419635
345286179
```

## How the entry is produced

`main.py` writes the line above to `/output/entry.txt`, which is the text this bounty judges. Run it with:

```
python3 main.py
```

The line itself needs nothing beyond Python 3.8 or newer (it uses the walrus operator) and no imports.
