# Curated by Paata Ivanisvili
"""Independent rigorous check of the covering of Part 4 (contact triangles, d=4).  usage: ./store3 cells.txt i m | python3 verify3.py T-file...
Reads a stream: cells (A in pi/24576*[a0,a1], eta in pi/24576*[e0,e1]), inner triangle Q, and for directions nu the Gram matrices of a certificate.
For every direction: all Gram matrices are positive definite (Rump's criterion: the floating point Cholesky factorization of A-cI succeeds, c = 2(n+2)u tr A) and
  M - nu.x = S + sum_k (4 Psi_k + (x-q_k).grad Psi_k) + r,  |r| <= rho on the half ball; coefficients in double precision with the a priori error bound gamma*(sum of absolute values).
Then the recursion on the hemisphere is repeated with the verified bounds M+rho: cone over (a,b,c) is fine if |w| < T, w.a = bound(a) etc., or if it lies in a chord cone (Lemma 23)."""
import sys,struct,numpy as np,scipy.sparse as sp
U=2.0**-53; DEN=24576; C4=0.68964
def mons(k): return [(a,b,c) for a in range(k+1) for b in range(k+1-a) for c in range(k+1-a-b)] if k>=0 else []
class Op:
    def __init__(o,n):
        o.n=n; o.idx={m:i for i,m in enumerate(sorted(mons(2*n),key=lambda m:(sum(m),m)))}; R=len(o.idx)
        ONE={(0,0,0):1}; B={(0,0,0):1,(2,0,0):-1,(0,2,0):-1,(0,0,2):-1}; T={(0,0,1):1}; BT={(a,b,c+1):v for (a,b,c),v in B.items()}
        o.blocks=[(ONE,n),(B,n-1),(T,n-1),(BT,n-2)]; o.sizes=[len(mons(k)) for _,k in o.blocks]; ent=[[],[],[],[]]; col=0     # ent: S, field0, field_x, field_y
        for loc,k in o.blocks:
            b=mons(k)
            for i in range(len(b)):
                for j in range(i+1):
                    f=1 if i==j else 2
                    for m,v in loc.items():
                        q=tuple(b[i][l]+b[j][l]+m[l] for l in range(3)); ent[0].append((o.idx[q],col,f*v)); ent[1].append((o.idx[q],col,f*v*(4+sum(q))))
                        for a in (0,1):
                            if q[a]: e=list(q); e[a]-=1; ent[2+a].append((o.idx[tuple(e)],col,-f*v*q[a]))
                    col+=1
        o.N=col; o.L=[sp.csr_matrix(([x[2] for x in E],([x[0] for x in E],[x[1] for x in E])),shape=(R,col)) for E in ent]; o.A=[abs(M) for M in o.L]; o.lin=[o.idx[(1,0,0)],o.idx[(0,1,0)],o.idx[(0,0,1)]]
    def bound(o,q,Q,nu):
        """q: 4 vectors (S, Psi_1..3) of lower triangles; returns a rigorous upper bound for V_3(Q;nu)"""
        for v in q:
            p=0
            for n in o.sizes:
                k=n*(n+1)//2; A=np.zeros((n,n)); A[np.tril_indices(n)]=v[p:p+k]; A=A+np.tril(A,-1).T; p+=k; c=2*(n+2)*U*np.trace(A)*1.01+1e-300; np.linalg.cholesky(A-c*np.eye(n))
        r=o.L[0] @ q[0]; s=o.A[0] @ abs(q[0])
        for j in range(3):
            v=q[1+j]; a=abs(v); r=r+(o.L[1] @ v+Q[2*j]*(o.L[2] @ v)+Q[2*j+1]*(o.L[3] @ v)); s=s+(o.A[1] @ a+abs(Q[2*j])*(o.A[2] @ a)+abs(Q[2*j+1])*(o.A[3] @ a))
        err=4e4*U*s                                   # fewer than 10^4 operations per coefficient
        M=r[0]+err[0]; r=r.copy(); r[0]=0
        for l in range(3): r[o.lin[l]]+=nu[l]
        return (M+np.sum(abs(r))+np.sum(err[1:]))*(1+1e-13)
def main():
    f=sys.stdin.buffer; ops={}; rd=lambda k:struct.unpack('<%dd'%k,f.read(8*k)); cells=[]; bnd=None; nn=0; worst=0
    while True:
        t=f.read(1)
        if t in (b'',b'Z'): break
        if t==b'C': h=rd(12); a0,a1,e0,e1,n=[int(x) for x in h[:5]]; Q=h[5:11]; bnd={}
        elif t==b'N':
            d=rd(4); n=int(d[3]); o=ops.setdefault(n,None) or ops.update({n:Op(n)}) or ops[n]; v=np.frombuffer(f.read(8*o.N*4),dtype='<f8'); nu=d[:3]; l=np.sqrt(nu[0]**2+nu[1]**2+nu[2]**2); bnd[nu]=o.bound([v[i*o.N:(i+1)*o.N] for i in range(4)],Q,[x/l for x in nu])*l*(1+1e-14); nn+=1
        elif t==b'E':
            T=C4*np.sin(np.pi*a0/DEN)*(1-1e-14); cones=[]
            if np.pi/2-np.pi*a0/DEN<=.02: cones.append((1.,0.,1.7320508,.1))
            if np.pi*(a1-e0)/DEN/2<=.02 and (a1-a0)+(e1-e0)<=250: m3=np.pi*((e0+e1)/2-DEN+(a0+a1)/2)/DEN/2; cones.append((-np.cos(m3),-np.sin(m3),1.7,.09))
            st=dict(leaf=0,miss=0,w=0.)
            def rec(a,b,c,dep):
                for nx,ny,t3,tb in cones:
                    if all(d[2]<=t3*(d[0]*nx+d[1]*ny) and abs(-d[0]*ny+d[1]*nx)<=tb*(d[0]*nx+d[1]*ny) for d in (a,b,c)): st['leaf']+=1; return True
                if all(d in bnd for d in (a,b,c)):
                    w=np.linalg.solve(np.array([a,b,c]),[bnd[a],bnd[b],bnd[c]]); nw=np.linalg.norm(w)
                    if nw<T*(1-1e-9): st['leaf']+=1; st['w']=max(st['w'],nw/T); return True
                if dep>22: return False
                ang=lambda p,q:np.dot(p,q)/np.sqrt(np.dot(p,p)*np.dot(q,q)); x,y,z=ang(a,b),ang(b,c),ang(a,c)
                if y<=x and y<=z: a,c=c,a
                elif z<=x and z<=y: b,c=c,b
                m=tuple((p+q)/2 for p,q in zip(a,b)); return rec(a,m,c,dep+1) and rec(m,b,c,dep+1)
            X,Y,TT,MX,MY=(1.,0.,0.),(0.,1.,0.),(0.,0.,1.),(-1.,0.,0.),(0.,-1.,0.)
            ok=rec(X,Y,TT,0) and rec(Y,MX,TT,0) and rec(MX,MY,TT,0) and rec(MY,X,TT,0); worst=max(worst,st['w']); cells.append((a0,a1,e0,e1,Q,ok)); print("%s cell %d %d %d %d degree %d nodes %d leaves %d max |w|/T %.6f Q %s"%("OK" if ok else "BAD",a0,a1,e0,e1,2*n,len(bnd),st['leaf'],st['w']," ".join(x.hex() for x in Q)),flush=True)
        elif t==b'F': pass
    print("# cells %d bad %d certificates %d max |w|/T %.6f"%(len(cells),sum(not c[5] for c in cells),nn,worst))
main()
