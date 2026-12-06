# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/khaliefk/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/khaliefk/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that solves a Sudoku puzzle. The line defines `S`, which takes an 81-character puzzle string and returns the solved 81-character string, or 0 when the puzzle has no solution. An empty cell can be written as `0` or as `.`, and the two can be mixed in one puzzle. The givens in the puzzle string need to be valid, as in a normal Sudoku puzzle.

Running the line also prints a demo. The last part of the line calls `S` on the example puzzle below and prints its solution, so executing the line shows the solver working instead of only defining it. `S` stays defined afterwards, ready for other puzzles.

The search picks its next cell by MRV, short for minimum remaining values. At each step it works out the candidate digits for every empty cell and branches on the cell with the fewest candidates. Ties go to the smallest cell index, and digits are tried from 9 down to 1, so repeated runs produce the same result. Branching on the most constrained cell first keeps hard puzzles fast, where a first-empty-cell search can spend a long time in dead branches.

Row, column and box occupancy live in one big integer. The integer holds 27 masks of 9 bits each, one mask per row, column and box, and a set bit means that digit is already used there. `K` precomputes the three shift offsets for each of the 81 cells into that integer. `U(i,d)` builds the three bits that placing digit `d` at cell `i` sets, and the search ORs those bits into the occupancy integer as it goes. A cell's candidates come from OR-ing its three masks and taking the complement within 9 bits, and `int.bit_count()` counts those candidates for the MRV choice.

The dot notation needs no separate parsing pass. Three comparisons do the work: givens are picked out with `c>'0'`, empty cells with `b[i]<'1'`, and the finished board is recognised with `min(b)>'0'`. Both `0` and `.` fall on the empty side of each comparison, and every digit falls on the filled side.

## The line

```python
S=lambda p,K=[(i-i%9,81+i%9*9,162+i-i%27+i%9//3*9)for i in range(81)]:(U:=lambda i,d:sum(1<<d+k for k in K[i]))and(f:=lambda b,m=sum(U(i,int(c)-1)for i,c in enumerate(p)if c>'0'):b if min(b)>'0'else(lambda n,i,a:next((r for d in range(8,-1,-1)if a>>d&1 and(r:=f(b[:i]+str(d+1)+b[i+1:],m|U(i,d)))),0))(*min((a.bit_count(),i,a)for i,(x,y,z)in enumerate(K)if b[i]<'1'and[a:=~(m>>x|m>>y|m>>z)&511])))(p);print(S('530070000600195000098000060800060003400803001700020006060000280000419005000080079'))
```

The line is 493 characters. Executing it prints the demo solution as one 81-character string:

```
534678912672195348198342567859761423426853791713924856961537284287419635345286179
```

The same puzzle written with dots, `53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79`, returns the same solution. To print the finished grid in rows instead, use:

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
