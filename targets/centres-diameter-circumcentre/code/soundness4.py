# Curated by Paata Ivanisvili
"""Independent test of the certificates of Part 4 (not part of the proof): direct evaluation at random points of the half ball; gradient by complex steps.  usage: ./store3 cells.txt i m | python3 soundness4.py"""
import sys,struct,numpy as np,itertools
rng=np.random.default_rng(1); f=sys.stdin.buffer; rd=lambda k:struct.unpack('<%dd'%k,f.read(8*k))
mons=lambda k:[(a,b,c) for a in range(k+1) for b in range(k+1-a) for c in range(k+1-a-b)]
def val(blocks,x,n):   # x complex vector
    B=1-x @ x; T=x[2]; s=0
    for (k,loc),L in zip([(n,1),(n-1,B),(n-1,T),(n-2,B*T)],blocks):
        m=np.array([x[0]**a*x[1]**b*x[2]**c for a,b,c in mons(k)]); s=s+loc*(m @ (L @ m))
    return s
def read(n):
    out=[]
    for k in (n,n-1,n-1,n-2):
        N=len(mons(k)); A=np.zeros((N,N)); v=np.frombuffer(f.read(8*(N*(N+1)//2)),dtype='<f8'); A[np.tril_indices(N)]=v; out.append(A+np.tril(A,-1).T)
    return out
cnt=0; worst=0; mn=9; Mdiff=0
while True:
    t=f.read(1)
    if t in (b'',b'Z'): break
    if t==b'C': h=rd(12); n=int(h[4]); q=np.array(h[5:11]).reshape(3,2)
    if t==b'N':
        d=np.array(rd(4)[:3]); nu=d/np.linalg.norm(d); G=[read(n) for _ in range(4)]
        if rng.random()>.1: continue
        c0=None
        for _ in range(12):
            x=rng.normal(size=3); x*=rng.random()**.3/np.linalg.norm(x); x[2]=abs(x[2]); s=val(G[0],x.astype(complex),n).real; mn=min(mn,s)
            for k in range(3):
                p=np.array([q[k,0],q[k,1],0.]); ps=val(G[1+k],x.astype(complex),n).real; mn=min(mn,ps); dirv=x-p; der=val(G[1+k],x+1e-30j*dirv,n).imag/1e-30; s+=4*ps+der
            M=s+nu @ x; c0=M if c0 is None else c0; worst=max(worst,abs(M-c0))
        cnt+=1
print("certificates tested",cnt,"M(x) constant up to",worst,"smallest value of S and psi",mn)
