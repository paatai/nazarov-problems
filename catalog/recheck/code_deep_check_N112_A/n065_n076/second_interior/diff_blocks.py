# Curated by Paata Ivanisvili
"""diagnosis only: compares block by block the linear forms of the two programs for one window"""
import sys, json; sys.path.insert(0,'/tmp/w65/rel/interior/code')
import model as H, algebra as al
from slices import Heat
import model2 as M
from slices2 import Flow
from consts import *
n,Q,P=int(sys.argv[1]),sys.argv[2],sys.argv[3]; fine=len(sys.argv)>4 and sys.argv[4]=='fine'
hd=H.Data(n,Q,P,heat=Heat(n)); hd.fine=fine; hm=H.build(hd)
pl={'%s|%d'%k:v for k,v in hd.cz.items() if v is not None}
S=M.System(M.Num(n,Q,P,Flow(n)),fine,pl)
print('blocks',len(hm.blocks),len(S.bl)); ren={}
def hn(k):
    if k==1 or isinstance(k,str): return k
    if k[0]=='g': return ('q',al.canon(k[1],k[2]))
    if k[0]=='t': return ('t',tuple(k[1:]))
    return k
def fl(c): return float(c.p)/float(c.q) if isinstance(c,fmpq) else float(c)
worst=[]
for i,((la,A),(lb,B)) in enumerate(zip(hm.blocks,S.bl)):
    assert len(A)==len(B),(i,la,lb,len(A),len(B)); R=len(A); t=[max(1e-40,max([abs(fl(v))*(1 if k==1 else fl(hm.var[k])) for k,v in A[r][r].items()]+[1e-300])) for r in range(R)]; w=(0,None)
    for x in range(R):
        for y in range(R):
            f={k:fl(v) for k,v in A[x][y].items()}; g={}
            for k,v in B[x][y].items(): g[hn(k)]=g.get(hn(k),0)+fl(v)
            for k in set(f)|set(g):
                d=abs(f.get(k,0)-g.get(k,0))*(1 if k==1 else fl(hm.var[k]))/(t[x]*t[y])**.5
                if d>w[0]: w=(d,(x,y,k,f.get(k,0),g.get(k,0)))
    worst.append((w[0],i,la,lb,w[1]))
worst.sort(key=lambda z:-z[0])
for z in worst[:14]: print('%.3g'%z[0],z[1:])
bd=[(abs(fl(hm.var[k])/float(S.bd[j])-1),j,fl(hm.var[k]),float(S.bd[j])) for j in S.bd for k in [hn(j)] if k in hm.var]; bd.sort(key=lambda z:-z[0]); print('coordinates',len(hm.var),len(S.bd),'missing',[k for k in hm.var if k not in {hn(j) for j in S.bd}][:5]); print(bd[:6]); print('Vmax',float(hm.Vmax),float(S.Vm))
