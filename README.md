# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/khaliefk/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/khaliefk/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that solves a Sudoku puzzle. The line defines `S`, which takes an 81-character puzzle string (0 marks an empty cell) and returns the solved 81-character string, or 0 when the puzzle has no solution. The givens in the puzzle string need to be valid, as in a normal Sudoku puzzle.

The search picks its next cell by MRV, short for minimum remaining values. At each step it works out the candidate digits for every empty cell and branches on the cell with the fewest candidates. Ties go to the smallest cell index, and digits are tried from 9 down to 1, so repeated runs produce the same result. Branching on the most constrained cell first keeps hard puzzles fast, where a first-empty-cell search can spend a long time in dead branches.

Row, column and box occupancy live in one big integer. The integer holds 27 masks of 9 bits each, one mask per row, column and box, and a set bit means that digit is already used there. `K` precomputes the three shift offsets for each of the 81 cells into that integer. A cell's candidates come from OR-ing its three masks and taking the complement within 9 bits, and `int.bit_count()` counts those candidates for the MRV choice.

## The line

```python
S=lambda p,K=[(i-i%9,81+i%9*9,162+i-i%27+i%9//3*9)for i in range(81)]:(U:=lambda m,i,d:m|1<<d+K[i][0]|1<<d+K[i][1]|1<<d+K[i][2])and(f:=lambda b,m=sum(U(0,i,int(c)-1)for i,c in enumerate(p)if c>'0'):b if'0'not in b else(lambda n,i,a:next((r for d in range(8,-1,-1)if a>>d&1 and(r:=f(b[:i]+str(d+1)+b[i+1:],U(m,i,d)))),0))(*min((a.bit_count(),i,a)for i in range(81)if b[i]<'1'and[a:=~(m>>K[i][0]|m>>K[i][1]|m>>K[i][2])&511])))(p)
```

Print the finished grid with:

```python
print('\n'.join(S('530070000600195000098000060800060003400803001700020006060000280000419005000080079')[i*9:i*9+9]for i in range(9)))
```

Running that prints:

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

The line itself needs Python 3.10 or newer, because it uses `int.bit_count()`, and it needs no imports.
