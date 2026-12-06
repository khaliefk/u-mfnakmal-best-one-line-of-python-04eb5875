import os

LINE = r"""S=lambda p,K=[(i-i%9,81+i%9*9,162+i-i%27+i%9//3*9)for i in range(81)]:(U:=lambda m,i,d:m|1<<d+K[i][0]|1<<d+K[i][1]|1<<d+K[i][2])and(f:=lambda b,m=sum(U(0,i,int(c)-1)for i,c in enumerate(p)if c>'0'):b if'0'not in b else(lambda n,i,a:next((r for d in range(8,-1,-1)if a>>d&1 and(r:=f(b[:i]+str(d+1)+b[i+1:],U(m,i,d)))),0))(*min((a.bit_count(),i,a)for i in range(81)if b[i]<'1'and[a:=~(m>>K[i][0]|m>>K[i][1]|m>>K[i][2])&511])))(p)"""

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as fh:
        fh.write(LINE + "\n")
except OSError:
    with open("entry.txt", "w") as fh:
        fh.write(LINE + "\n")
