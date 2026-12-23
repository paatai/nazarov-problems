# Curated by Paata Ivanisvili
import sys
from itertools import combinations_with_replacement
# map: darts 0..2E-1, twin d^1, nx[d] = next dart counterclockwise at the same vertex
def canon(nx):
    n=len(nx); pv=[0]*n
    for i,j in enumerate(nx): pv[j]=i
    best=None
    for S in (nx,pv):
        for r in range(n):
            idd=[-1]*n; o=[r]; idd[r]=0; s=[]
            i=0
            while i<len(o):
                d=o[i]; t=d^1; u=S[d]
                if idd[u]<0: idd[u]=len(o); o.append(u)
                if idd[t]<0: idd[t]=len(o); o.append(t)
                s.append(chr(65+idd[u])+chr(97+idd[t])); i+=1
            s=''.join(s)
            if best is None or s<best: best=s
    return best
def faces(nx):
    n=len(nx); seen=[0]*n; F=[]
    for d in range(n):
        if not seen[d]:
            f=[]; x=d
            while not seen[x]: seen[x]=1; f.append(x); x=nx[x^1]
            F.append(f)
    return F
def verts(nx):
    n=len(nx); seen=[0]*n; F=[]
    for d in range(n):
        if not seen[d]:
            f=[]; x=d
            while not seen[x]: seen[x]=1; f.append(x); x=nx[x]
            F.append(f)
    return F
# corner after dart d (between d and nx[d]) belongs to the face containing ... : face cycle uses x -> nx[x^1]; the corner entered at vertex of x^1, after x^1
def add_edge(nx,c1,c2):
    # insert new edge with ends in corner after dart c1 and corner after dart c2 (same face, c1!=c2)
    n=len(nx); nx=list(nx)+[0,0]; a,b=n,n+1
    nx[a]=nx[c1]; nx[c1]=a
    nx[b]=nx[c2]; nx[c2]=b
    return nx
def add_pendant(nx,c1):
    n=len(nx); nx=list(nx)+[0,0]; a,b=n,n+1
    nx[a]=nx[c1]; nx[c1]=a; nx[b]=b
    return nx
def trees(N):
    cur={canon([0,1]):[0,1]}
    for k in range(N-2):
        nw={}
        for nx in cur.values():
            for d in range(len(nx)):
                m=add_pendant(nx,d); nw.setdefault(canon(m),m)
        cur=nw
    return cur
def info(nx):
    V=verts(nx); vi={}
    for i,v in enumerate(V):
        for d in v: vi[d]=i
    E=len(nx)//2; mu={}; loops=0
    for e in range(E):
        a,b=vi[2*e],vi[2*e+1]
        if a==b: loops+=1
        else: mu[tuple(sorted((a,b)))]=mu.get(tuple(sorted((a,b))),0)+1
    return 'M=%d S=%d loops=%d mult=%s degG=%s degK=%s'%(len(faces(nx)),E,loops,''.join(map(str,sorted(mu.values(),reverse=True))),''.join(map(str,sorted(len(v) for v in V))),','.join(map(str,sorted(len(f) for f in faces(nx)))))
def enum(N,Mmax):
    lev=trees(N); allm=dict(lev)
    for M in range(2,Mmax+1):
        nw={}
        for nx in lev.values():
            for f in faces(nx):
                cs=[x^1 for x in f]      # corners of the face: after dart x^1
                for i in range(len(cs)):
                    for j in range(i+1,len(cs)):
                        m=add_edge(nx,cs[i],cs[j])
                        nw.setdefault(canon(m),m)
        lev=nw; allm.update(lev)
    return allm
if __name__=='__main__':
    N=int(sys.argv[1]); Mmax=int(sys.argv[2]) if len(sys.argv)>2 else 2*N-4
    A=enum(N,Mmax); A={c:m for c,m in A.items() if min(len(f) for f in faces(m))>=2}
    found=set()
    if len(sys.argv)>3:
        for fn in sys.argv[3:]:
            for l in open(fn):
                if 'code' in l: found.add(l.split('code')[1].replace('=',' ').split()[0])
    from collections import Counter
    c=Counter(); 
    for code,m in sorted(A.items(),key=lambda t:info(t[1])):
        i=info(m); c[(i.split()[0],i.split()[2]=='loops=0')]+=1
        if N<=4: print(('FOUND ' if code in found else '      ')+i,code)
    print(sorted(c.items()),'total',len(A),'found',len(found&set(A)),'found not in list',found-set(A))
