# Curated by Paata Ivanisvili
# Rigorous check, format 4: spectral condition (S) for all even degrees, degree 0, T1>0, moment inequalities (M), range of E rho^(n+2), bounds used for Y.  Ball arithmetic, 256 bits; inputs are exact binary numbers.
# usage: python3 vs4.py certs.txt
import sys;
from flint import arb,ctx
ctx.prec=256
def A(x): a,b=float(x).as_integer_ratio(); return arb(a)/arb(b)
def read4(fn):
    tok=[]
    for line in open(fn):
        if not line.startswith('#'): tok+=line.split()
    pos=0; out=[]
    def I(k):
        nonlocal pos
        r=[int(t) for t in tok[pos:pos+k]]; pos+=k; return r
    def F(k):
        nonlocal pos
        r=[float(t) for t in tok[pos:pos+k]]; pos+=k; return r
    while pos<len(tok):
        fm,n,k,p,nz,nf,G,npx,npb,nT=I(10); assert fm==4; D=dict(n=n,k=k,p=p,nz=nz,nf=nf,G=G,nT=nT); D['cell']=F(4); D['c']=F(2); D['r'],D['R'],D['lg'],D['hg'],D['hs'],D['q0'],D['q1']=F(7); D['ex']=I(k); D['cen']=F(k); D['T0']=F(k*k); D['T1']=F(k*k); D['SG']=F(k*p); D['QQ']=F(p*p); D['lin']=F(2*(p+1)); D['m3']=F(2); D['m5']=F(2); D['k0']=F(2)
        D['N'],g0,g1,D['om'],D['kg'],D['pYY'],D['pY1'],D['p11'],D['tj']=F(9); D['yb']=F(4); D['px']=I(npx); F(1+npx); D['pb']=I(npb); F(2*npb); D['xiz']=F(nz); D['xif']=F(nf); D['xg']=F(G+1); F((G+1)*(9+2*nz+nf)); D['dk']=[]; D['dl']=[]; D['W']=[]
        for q in range(nT): kq,nl=I(2); D['dk'].append(kq); D['dl'].append(F(2*nl)); D['W'].append(F(k+1)); F(nl*(G+1))
        out.append(D)
    return out
def posdef(M):
    """LDL^T elimination in ball arithmetic; True only if all pivots are certainly positive"""
    k=len(M); M=[r[:] for r in M]
    for i in range(k):
        if not (M[i][i]>0): return False
        for j in range(i+1,k):
            f=M[j][i]/M[i][i]
            for q in range(i+1,k): M[j][q]=M[j][q]-f*M[i][q]
    return True
class Leg:
    """P_l(xi): Gegenbauer polynomial of S^(n-1), P_l(1)=1, by the three term recurrence"""
    def __init__(s,n,xi): s.n,s.xi=n,A(xi); s.P=[arb(1),s.xi]; s.b={}
    def __call__(s,l):
        while len(s.P)<=l: k=len(s.P)-1; s.P.append(((2*k+s.n-2)*s.xi*s.P[k]-k*s.P[k-1])/(k+s.n-2))
        return s.P[l]
    def B(s,l):
        """bound of |P_j(xi)| for all even j>=l: E(xi^2+(1-xi^2)U^2)^N, l=2N, U a coordinate on S^(n-2)"""
        if l in s.b: return s.b[l]
        N=l//2; a=s.xi*s.xi; b=1-a; t=arb(0); co=arb(1)
        for k in range(N+1):
            if k: co=co*(N-k+1)/k*(arb(2*k-1)/2)/(arb(s.n-1)/2+(k-1))
            t=t+co*a**(N-k)*b**k
        s.b[l]=t; return t
_leg={}
def leg(n,xi):
    if (n,xi) not in _leg: _leg[(n,xi)]=Leg(n,xi)
    return _leg[(n,xi)]
def A0(n): h=arb(n)/2; return arb.pi().sqrt()*(h+arb(1)/2).gamma()/(h+1).gamma()/2
_ic={}
def Ico(n,i):
    from math import comb
    if (n,i) not in _ic: _ic[(n,i)]=[arb(comb(l+i,i))/(n*comb(n+i,i)) for l in range(n)]
    return _ic[(n,i)]
def Iq(n,i,q):
    """int_0^1 t^i (1-(1-q)t)^(n-1) dt, a polynomial in q with positive coefficients"""
    s=arb(0)
    for c in reversed(Ico(n,i)): s=s*q+c
    return s
def dIq(n,i,q):
    s=arb(0); c=Ico(n,i)
    for l in range(n-1,0,-1): s=s*q+l*c[l]
    return s
def qrange(n,C1,C2):
    """[q1,q2] (exact numbers) containing {q: I_0(q)=a0/C, C1<=C<=C2}"""
    out=[]
    for C,up in ((C2,False),(C1,True)):
        y=A0(n)/A(C); lo,hi=0.0,1.0
        for _ in range(60):
            m=(lo+hi)/2
            if Iq(n,0,A(m)).mid()<y.mid(): lo=m
            else: hi=m
        if up: q=min(1.0,hi+1e-13); assert q==1.0 or Iq(n,0,A(q))>=y
        else: q=max(0.0,lo-1e-13); assert q==0.0 or Iq(n,0,A(q))<=y
        out.append(A(q))
    return out
def polypos(n,k,a,b,q1,q2):
    """k+a I_0(q)+b I_2(q)>=0 on [q1,q2], by subdivision and the mean value theorem"""
    st=[(q1,q2)]; cnt=0
    while st:
        lo,hi=st.pop(); cnt+=1; m=arb(((lo+hi)/2).mid()); X=lo.union(hi); f=k+a*Iq(n,0,m)+b*Iq(n,2,m)+(a*dIq(n,0,X)+b*dIq(n,2,X))*(X-m)
        if f>=0: continue
        if cnt>20000: return False
        st+=[(lo,m),(m,hi)]
    return True
def check(D,Ls=(40,60,80,120,200,400,800)):
    n,k,p,nT=D['n'],D['k'],D['p'],D['nT']; ke=k-nT; g=lambda a,i,j,w: A(D[a][i*w+j]); T0=[[g('T0',i,j,k) for j in range(k)] for i in range(k)]; T1=[[g('T1',i,j,k) for j in range(k)] for i in range(k)]; SG=[[g('SG',i,j,p) for j in range(p)] for i in range(k)]; QQ=[[g('QQ',i,j,p) for j in range(p)] for i in range(p)]; W=[[A(q) for q in w] for w in D['W']]
    if any(D['T0'][i*k+j]!=D['T0'][j*k+i] or D['T1'][i*k+j]!=D['T1'][j*k+i] for i in range(k) for j in range(k)) or any(D['QQ'][i*p+j]!=D['QQ'][j*p+i] for i in range(p) for j in range(p)): return False,'symmetry'
    if D['ex'][0]!=n-1 or D['ex'][1]!=n+2 or D['cen'][0]!=1.0 or any(D['ex'][ke+q]!=n+2*D['dk'][q] for q in range(nT)) or D['SG'][p+2]!=0: return False,'structure'
    if not (D['pYY']>=0 and D['p11']>=0 and D['om']>=0 and D['kg']>=0 and D['c'][0]>=1): return False,'signs'
    # moments on {(A/c,E g/c)=(I_0(q)/a0, r0^2 (n+2) I_2(q)/a0)}
    C1,C2,r1,r2=D['cell']; q1,q2=qrange(n,C1,C2); a0=A0(n); con=(n+2)/a0; b1=con*A(r1)**2*Iq(n,2,q1); b2=con*A(r2)**2*Iq(n,2,q2)
    if not (A(D['c'][0])*b1>=A(D['lg']) and A(D['c'][1])*b2<=A(D['hg'])): return False,'range of E g'
    for i in (0,1):
        for r_ in (r1,r2):
            if not polypos(n,A(D['k0'][i]),-A(D['c'][i])*A(D['m3'][i])/a0,-A(D['c'][i])*A(D['m5'][i])*A(r_)**2*con,q1,q2): return False,'moment'
    for r_ in (r1,r2):
        if not polypos(n,arb(0),(A(D['m3'][1])-A(D['m3'][0]))/a0,(A(D['m5'][1])-A(D['m5'][0]))*A(r_)**2*con,q1,q2): return False,'moment interpolation'
    # Y<=yb0+yb1 c (tangent of the power (n-1)/(n+2) at tj), Y>=yb2+yb3 c (chord on [r^(n+2),R^(n+2)])
    e_=arb(n-1)/(n+2); t=A(D['tj']); be=e_*t**(e_-1); ga=t**e_-be*t; g1=A(D['r'])**(n+2); g2=A(D['R'])**(n+2); al=(g2**e_-g1**e_)/(g2-g1); de=g1**e_-al*g1; h=arb(n+2)/2; y=[A(q) for q in D['yb']]
    if not (t>0 and y[0]>=h*(ga-1) and y[1]>=h*be*b2 and y[2]<=h*(de-1) and y[3]<=h*al*b1): return False,'bounds of Y'
    # degree 0
    M=[[T0[i][j] for j in range(k)] for i in range(k)]; M[1][1]+=A(D['kg'])
    for q in range(nT):
        for i in range(k): M[i][ke+q]+=W[q][i+1]/2; M[ke+q][i]+=W[q][i+1]/2
    if not posdef([r[1:] for r in M[1:]]): return False,'l=0'
    if not posdef(T1): return False,'T1'
    legs=[leg(n,q) for q in D['xiz']+D['xif']]; nz=D['nz']
    def lamT(kq,l):
        if l//2>kq: return arb(0)
        t_=arb(1)
        for q in range(l//2): t_=t_*(2*kq-2*q)/(n+2*kq+2*q)
        return t_
    def mat(l,ml,la):
        M=[[T0[i][j]+la*T1[i][j] for j in range(k)] for i in range(k)]
        for j in range(p):
            for i in range(k): t_=SG[i][j]*ml[j]; M[i][0]+=t_; M[0][i]+=t_
            for j2 in range(p): M[0][0]+=ml[j]*QQ[j][j2]*ml[j2]
        for q in range(nT):
            lk=lamT(D['dk'][q],l)
            if l//2<=D['dk'][q]:
                for i in range(k): M[i][ke+q]+=lk*W[q][i+1]/2; M[ke+q][i]+=lk*W[q][i+1]/2
        return M
    r=arb(1); l=0; nxt=list(Ls)
    while True:
        r=-r*(l+1)/(l+n-1); l+=2; la=arb(l*(l+n-2)); t=-la*r; ml=[r,t,arb(1 if l==2 else 0)]+[r*L_(l) for L_ in legs[:nz]]+[L_(l) for L_ in legs[nz:]]; M=mat(l,ml,la)
        if l==2: M[0][0]=M[0][0]-A(D['om'])*A(D['hg'])*(n+2)/2-4*arb(n+1)/(n+3)*A(D['hs'])*A(D['hg'])*A(D['pYY']); idx=[i for i in range(k) if i!=1]; M=[[M[i][j] for j in idx] for i in idx]
        if not posdef(M): return False,'l=%d'%l
        if l==nxt[0]:
            # all degrees j>=l at once (n>=7: |r_j|,|t_j| decrease; l>2 dk); M_j >= T0+la_l T1+(perturbation) as T1>0
            if all(l>2*q for q in D['dk']):
                ar,at=abs(r).upper(),abs(t).upper(); ml=[arb(0,ar),arb(0,at),arb(0)]+[arb(0,(abs(r)*L_.B(l)).upper()) for L_ in legs[:nz]]+[arb(0,L_.B(l).upper()) for L_ in legs[nz:]]
                if posdef(mat(l,ml,la)): return True,'tail from %d'%l
            nxt.pop(0)
            if not nxt: return False,'tail'
if __name__=="__main__":
    print("# Curated by Paata Ivanisvili"); L=read4(sys.argv[1]); good=0
    for i,D in enumerate(L): ok,why=check(D); good+=ok; print(i,"sl4","n=%d"%D['n'],"S_VERIFIED" if ok else "S_FAILED",why,flush=True)
    print("certificates: %d, S verified: %d"%(len(L),good))
