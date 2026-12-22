# Curated by Paata Ivanisvili
# Independent computation for Section 11 (version 2). Unknown: the pi-periodic odd function w = w0 + z, z with
# poles at the complex times p_1(t), p_2(t). Both separatrices are closed by a Newton iteration for the
# coefficients a_{ik} (Lemma 11.4). Then the map T, the body K and its chords on tangent lines are computed.
import sys, time
from flint import arb, acb, arb_mat, ctx
ctx.prec = 300
PI = arb.pi()
def mid(x): return x.mid() if isinstance(x, arb) else acb(x.real.mid(), x.imag.mid())
class Problem:
    def __init__(s, N, p, kappa, eta0, xi1, K, nodes=26):
        s.N=N; s.beta=mid(PI*p/N); s.kappa=arb(kappa); s.K=K
        s.nc=mid(N*s.beta.cos()**2); s.tb=mid(s.beta.tan()); s.cb=mid(s.beta.cos())
        s.lam=mid(s.kappa.exp()); s.c0=mid(2*(s.kappa/2).sinh()**2)       # w0 = c0 sin 2 theta
        s.vk1=mid(arb(4)/3*s.tb/N)
        se=arb(eta0).sin(); A0=se.atanh(); A1=(se/arb(xi1).cosh()).atanh()
        s.gap=mid(s.vk1*(A0-A1)); s.H1=mid(arb(eta0)/s.kappa); s.H2=mid(s.H1-s.vk1*(A0+A1)/2)
        s.b=[[arb(0)]*K for _ in range(2)]
        # Gauss-Legendre nodes on [0,1]
        gl=[arb.legendre_p_root(nodes,j,weight=True) for j in range(nodes)]
        s.t=[mid((1+x)/2) for x,_ in gl]; s.wt=[mid(w/2) for _,w in gl]
        s.p=[[mid(acb(arb(xi1)/s.kappa+t,-s.H1)) for t in s.t],[mid(acb(t,-s.H2)) for t in s.t]]
        # poles: c = S_i(p_i(t)) with the pendulum approximation S(x)=2 arctan exp(kappa x); s_j = sin^2 c
        s.sq=[[mid(1/((acb(s.kappa)*q).cosh())**2) for q in P] for P in s.p]
        # amplitudes of the basis function (i,k): (i/2pi) * (i*b) e_k(p_i(t)) dt, scaled by exp(-2 pi k H_i)
        s.H=[s.H1,s.H2]
        s.bas=[[[mid(acb(-1)/(2*PI)*(acb(0,2*PI*(k+1))*acb(q.real,0)).exp()*w/sq) for q,w,sq in zip(s.p[i],s.wt,s.sq[i])] for k in range(K)] for i in range(2)]
        s.update()
    def update(s):
        s.nod=[]
        for i in range(2):
            for j in range(len(s.t)):
                a=acb(0)
                for k in range(s.K): a=a+s.bas[i][k][j]*s.b[i][k]
                s.nod.append((mid(a),s.sq[i][j]))
        s.zero=all(b==0 for B in s.b for b in B)
    def z_basis(s,i,k,th):                      # odd part of f+f^dagger for the basis function
        S=th.sin(); X=S*S; r=acb(0)
        for a,sq in zip(s.bas[i][k],s.sq[i]): r=r+a/(X-sq)
        return mid(S*th.cos()*X*2*r.real)
    def w(s,th):
        S=th.sin(); C=th.cos(); v=2*s.c0*S*C
        if s.zero or abs(S.mid())<arb(10)**(-32): return mid(v)
        X=S*S; r=acb(0)
        for a,sq in s.nod: r=r+a/(X-sq)
        return mid(v+S*C*X*2*r.real)
    def e(s,t,fam): 
        if fam==1: return -s.e(-t,0)
        r=t/s.N; return mid(s.nc*r.sin()/(s.cb*(s.beta+r).cos()))          # tan(beta+r)-tan(beta), no cancellation
    def ei(s,y,fam):
        if fam==1: return -s.ei(-y,0)
        r=y/s.nc; return mid(s.N*(r/(1+s.tb*s.tb+s.tb*r)).atan())
    def orbit(s,x,fam,more=1):
        # points S^u(x-1), S^u(x), ..., S^u(x+more) on the unstable curve of 0
        n0=int(62*2.302585/float(s.kappa))+2+max(0,int(float(x.mid())))
        sig=mid(2*(s.kappa*(x-n0)).exp()); a=mid(sig/s.lam); b=sig; pm=s.e(b-a,fam)
        for n in range(n0+more):
            pm=mid(pm+s.w(b)); a,b=b,mid(b+s.ei(pm,fam))
            if n==n0-1: out=[a,b]
            elif n>=n0: out.append(b)
        return out
    def S(s,x,fam): return s.orbit(x,fam,0)[1]
    def dS(s,x,fam):
        h=arb(10)**(-30); return mid((s.S(x+h,fam)-s.S(x-h,fam))/(2*h))
    def solve(s,val,x,fam):
        for it in range(12):
            f=s.S(x,fam)-val
            if abs(f)<arb(10)**(-62): break
            if it<3: d=s.dS(x,fam)
            x=mid(x-f/d)
        return x
    def center(s,fam): return s.solve(mid(PI/2),arb(0),fam)
    def mismatch(s,fam,m):
        # M(x)=(p_u-p_s) S'(x) at x=xc+j/m : sine coefficients
        xc=s.center(fam); M=[]; pts=[]
        for j in range(m):
            x=mid(xc+arb(j)/m); o=s.orbit(x,fam,1); th=o[1]; d=s.dS(x,fam)
            Y=s.solve(mid(PI-th),mid(2*xc-x),fam); oY=s.orbit(Y,fam,0)
            pu=s.e(o[2]-o[1],fam); ps=s.e(oY[1]-oY[0],fam); M.append(mid((pu-ps)*d))
        sn=[mid(2*sum(M[j]*(2*PI*(k+1)*j/m).sin() for j in range(m))/m) for k in range(s.K)]
        cs=[mid(2*sum(M[j]*(2*PI*k*j/m).cos() for j in range(m))/m) for k in range(s.K)]
        return xc,sn,cs,M
    def response(s,fam,xc,m):
        # sine coefficients of P_l[z_basis] at the current orbits
        R=int(24*2.302585/float(s.kappa))
        rows=[[arb(0)]*(2*s.K) for _ in range(s.K)]
        for j in range(m):
            x=mid(xc+arb(j)/m); h=arb(10)**(-30)
            A=s.orbit(mid(x-R),fam,R); B=s.orbit(mid(x-R+h),fam,R)     # x-R-1,...,x
            left=[(A[n],mid((B[n]-A[n])/h)) for n in range(1,len(A))]
            x2=mid(2*xc-x); A=s.orbit(mid(x2-R),fam,R); B=s.orbit(mid(x2-R+h),fam,R)
            right=[(mid(PI-A[n]),mid((B[n]-A[n])/h)) for n in range(1,len(A)-1)]   # S(x+1..)=pi-S(2xc-x-1..)
            for i in range(2):
                for k in range(s.K):
                    v=sum(s.z_basis(i,k,th)*d for th,d in left+right)
                    for q in range(s.K): rows[q][i*s.K+k]+=2*v*(2*PI*(q+1)*j/m).sin()/m
        return [[mid(v) for v in r] for r in rows]
def solve_problem(N,p,kappa,eta0,xi1,K,its=6,m=None,verbose=True):
    P=Problem(N,p,kappa,eta0,xi1,K); m=m or 2*K+2; hist=[]
    J=None
    for it in range(its):
        res=[P.mismatch(f,m) for f in (0,1)]
        size=max(abs(float(v)) for r in res for v in r[3]); hist.append(size)
        if verbose: print(f'  Newton step {it}: max|M| = {size:.3e}   sine coefficients fam1 {[f"{float(v):.2e}" for v in res[0][1][:3]]} fam2 {[f"{float(v):.2e}" for v in res[1][1][:3]]}',flush=True)
        if size<1e-52: break
        if J is None or it<=2:
            rows=[]
            for f in (0,1): rows+=P.response(f,res[f][0],m)
            # row scaling exp(2 pi q H_l): then the matrix of Lemma 11.4 is close to the identity
            sc=[mid((2*PI*(q+1)*P.H[f]).exp()) for f in (0,1) for q in range(K)]
            J=arb_mat([[mid(rows[a][b]*sc[a]) for b in range(2*K)] for a in range(2*K)])
            if it==0 and verbose:
                nJ=[[float(J[a,b]) for b in range(2*K)] for a in range(2*K)]
                print('  scaled matrix, diagonal:',[round(nJ[a][a],4) for a in range(2*K)])
                print('  largest entries off the diagonal: same family %.2e, other family %.2e'%(max(abs(nJ[a][b]) for a in range(2*K) for b in range(2*K) if a!=b and a//K==b//K),max(abs(nJ[a][b]) for a in range(2*K) for b in range(2*K) if a//K!=b//K)))
        rhs=arb_mat([[mid(-res[f][1][q]*sc[f*K+q])] for f in (0,1) for q in range(K)])
        sol=J.solve(rhs)
        for i in range(2):
            for k in range(K): P.b[i][k]=mid(P.b[i][k]+sol[i*K+k,0])
        P.update()
    P.xc=[P.center(0),P.center(1)]
    return P,hist
class Body:
    def __init__(s,P): s.P=P
    def T(s,th):                                 # the lift T on R
        P=s.P; k=int(((th+PI)/(2*PI)).floor().unique_fmpz()); th0=mid(th-2*PI*k); fam=0
        if th0<0: fam=1; a=mid(-th0)
        else: a=th0
        if a<arb(10)**(-60) or abs(a-PI)<arb(10)**(-60): return th
        xc=P.xc[fam]; g=mid((a/2).tan().log()/P.kappa)
        if a<=PI/2: x=P.solve(a,mid(g),fam); o=P.orbit(x,fam,1); nxt=o[2]
        else:
            x=P.solve(mid(PI-a),mid(-g),fam); o=P.orbit(x,fam,0); nxt=mid(PI-o[0])     # S(y+1)=pi-S(2xc-y-1)
        return mid(2*PI*k+(nxt if fam==0 else -nxt))
    def R(s,u):
        P=s.P; th=mid(arb(P.N)*u/2); return mid((P.beta+(s.T(th)-th)/P.N).tan())
    def pt(s,u): r=s.R(u); return mid(acb(1,r)*acb(u.cos(),u.sin()))
    def chord(s,phi):                             # length of K on the line <x,e^{i phi}>=1, by geometry only
        f=lambda u: mid((s.pt(u)*acb(phi.cos(),-phi.sin())).real-1)
        n=24; us=[mid(phi+arb(1)/7+2*PI*j/n) for j in range(n+1)]; vs=[f(u) for u in us]; roots=[]
        for a,b,fa,fb in zip(us,us[1:],vs,vs[1:]):
            if fa*fb<0:
                for _ in range(6): 
                    c=mid((a+b)/2); fc=f(c)
                    if fa*fc<0: b,fb=c,fc
                    else: a,fa=c,fc
                x0,x1,f0,f1=a,b,fa,fb
                for _ in range(14):
                    if f1==f0: break
                    x2=mid(x1-f1*(x1-x0)/(f1-f0)); x0,f0=x1,f1; x1=x2; f1=f(x1)
                    if abs(f1)<arb(10)**(-50): break
                roots.append(x1)
        assert len(roots)==2,(len(roots))
        return mid(abs(s.pt(roots[0])-s.pt(roots[1])))
if __name__=='__main__':
    print('ok')
