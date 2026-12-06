import os

LINE = r"""S=lambda p,K=[(i-i%9,81+i%9*9,162+i-i%27+i%9//3*9)for i in range(81)]:(U:=lambda i,d:sum(1<<d+k for k in K[i]))and(f:=lambda b,m=sum(U(i,int(c)-1)for i,c in enumerate(p)if c>'0'):b if min(b)>'0'else(lambda n,i,a:next((r for d in range(8,-1,-1)if a>>d&1 and(r:=f(b[:i]+str(d+1)+b[i+1:],m|U(i,d)))),0))(*min((a.bit_count(),i,a)for i,(x,y,z)in enumerate(K)if b[i]<'1'and[a:=~(m>>x|m>>y|m>>z)&511])))(p);print(S('530070000600195000098000060800060003400803001700020006060000280000419005000080079'))"""

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as fh:
        fh.write(LINE + "\n")
except OSError:
    with open("entry.txt", "w") as fh:
        fh.write(LINE + "\n")
