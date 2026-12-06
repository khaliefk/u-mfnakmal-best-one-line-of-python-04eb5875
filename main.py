import os

LINE = "print('\\n'.join((solve:=lambda g:g if(i:=g.find('0'))<0 else next((r for d in set('123456789')-{g[p] for p in range(81) if p//9==i//9 or p%9==i%9 or (p//27==i//27 and p%9//3==i%9//3)} if (r:=solve(g[:i]+d+g[i+1:]))),''))('530070000600195000098000060800060003400803001700020006060000280000419005000080079')[i:i+9] for i in range(0,81,9)))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
