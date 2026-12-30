# Curated by Paata Ivanisvili
# Rigorous check of the spectral condition (S) for all even degrees and of the moment inequalities (M). Ball arithmetic, 256 bits; the inputs are exact binary numbers.
# usage: python3 vs3.py certs.txt
import sys;
from flint import arb,ctx,fmpq
from fractions import Fraction as Fr
ctx.prec=256
def A(x): 
    a,b=float(x).as_integer_ratio(); return arb(a)/arb(b)
def read(fn):
    tok=[]; 
    for line in open(fn):
        if line.startswith('#'): continue
        tok+=line.split()
    pos=0; out=[]
    def I(k):
        nonlocal pos
        r=[int(t) for t in tok[pos:pos+k]]; pos+=k; return r
    def F(k):
        nonlocal pos
        r=[float(t) for t in tok[pos:pos+k]]; pos+=k; return r
    while pos<len(tok):
        cov,n,k,p,nz,nf,G,npx,npb,nT=I(10); D=dict(nT=nT,cov=cov,n=n,k=k,p=p,nz=nz,nf=nf,G=G); D['cell']=F(4); D['c']=F(2); D['r'],D['R']=F(2); D['lg'],D['hg']=F(2); D['sl']=(cov==3); D['cov']=1 if cov==3 else cov; D['ex']=I(k); D['cen']=F(k); D['T0']=F(k*k); D['T1']=F(k*k); D['SG']=F(k*p); D['QQ']=F(p*p); D['lin']=F(2*(p+1)); D['m3']=F(2); D['m5']=F(2); D['k0']=F(2)
        D['N'],a,b,D['om'],D['kg']=F(5); D['gY']=[a,b]; D['px']=I(npx); D['psi0']=F(1)[0]; D['psi']=F(npx); D['pb']=I(npb); D['bb']=F(npb); D['y0']=F(npb); D['xiz']=F(nz); D['xif']=F(nf); D['xg']=F(G+1); D['mult']=F((G+1)*(7+2*nz+nf)); D['dk']=[]; D['dl']=[]; D['Tm']=[]
        for q in range(nT):
            kq,nl=I(2); D['dk'].append(kq); D['dl'].append(F(2*nl)); D['Tm'].append(F(nl*(G+1)))
        D['near']=(cov==2)
        if cov==2: D['cov']=0; D['isp']=I(1)[0]; D['sp']=F(6)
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
def sym(lo): return arb(0,lo)   # ball around 0 of radius lo
class Leg:
    """P_l(xi): Gegenbauer polynomial of S^(n-1), P_l(1)=1, by the three term recurrence"""
    def __init__(s,n,xi): s.n,s.xi=n,A(xi); s.P=[arb(1),s.xi]
    def __call__(s,l):
        while len(s.P)<=l:
            k=len(s.P)-1; s.P.append(((2*k+s.n-2)*s.xi*s.P[k]-k*s.P[k-1])/(k+s.n-2))
        return s.P[l]
    def B(s,l):
        """bound of |P_j(xi)| for all even j>=l: E(xi^2+(1-xi^2)U^2)^N, l=2N, U a coordinate on S^(n-2)"""
        N=l//2; a=s.xi*s.xi; b=1-a; t=arb(0); co=arb(1); 
        for k in range(N+1):
            if k: co=co*(N-k+1)/k*(arb(2*k-1)/2)/(arb(s.n-1)/2+(k-1))
            t=t+co*a**(N-k)*b**k
        return t
def upper(x): return x.upper() if hasattr(x,'upper') else x
_leg={}
def leg(n,xi):
    if (n,xi) not in _leg: _leg[(n,xi)]=Leg(n,xi)
    return _leg[(n,xi)]
_B={}
def Bd(n,xi,l):
    if (n,xi,l) not in _B: _B[(n,xi,l)]=leg(n,xi).B(l)
    return _B[(n,xi,l)]
def A0(n):
    h=arb(n)/2; return arb.pi().sqrt()*(h+arb(1)/2).gamma()/(h+1).gamma()/2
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
        if up: 
            q=min(1.0,hi+1e-13); assert q==1.0 or Iq(n,0,A(q))>=y
        else: 
            q=max(0.0,lo-1e-13); assert q==0.0 or Iq(n,0,A(q))<=y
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
    n,k,p=D['n'],D['k'],D['p']; cov=D['cov']; g=lambda a,i,j,w: A(D[a][i*w+j]); T0=[[g('T0',i,j,k) for j in range(k)] for i in range(k)]; T1=[[g('T1',i,j,k) for j in range(k)] for i in range(k)]; SG=[[g('SG',i,j,p) for j in range(p)] for i in range(k)]; QQ=[[g('QQ',i,j,p) for j in range(p)] for i in range(p)]
    for i in range(k):
        for j in range(k):
            if D['T0'][i*k+j]!=D['T0'][j*k+i] or D['T1'][i*k+j]!=D['T1'][j*k+i]: return False,'symmetry'
    c0,c1=[Fr(q) for q in D['c']]
    # moments
    F=lambda x: Fr(x)
    if D['sl']:
        C1,C2,r1,r2=D['cell']; q1,q2=qrange(n,C1,C2); a0=A0(n); con=(n+2)/a0
        if not (con*A(D['c'][0])*A(r1)**2*Iq(n,2,q1)>=A(D['lg']) and con*A(D['c'][1])*A(r2)**2*Iq(n,2,q2)<=A(D['hg'])): return False,'range of E g'
        for i in (0,1):
            for r_ in (r1,r2):
                if not polypos(n,A(D['k0'][i]),-A(D['c'][i])*A(D['m3'][i])/a0,-A(D['c'][i])*A(D['m5'][i])*A(r_)**2*con,q1,q2): return False,'moment'
        for r_ in (r1,r2):
            if c1>c0 and not polypos(n,arb(0),(A(D['m3'][1])-A(D['m3'][0]))/a0,(A(D['m5'][1])-A(D['m5'][0]))*A(r_)**2*con,q1,q2): return False,'moment interpolation'
        hg=A(D['hg'])
    elif cov:
        C1,C2,u,v=[Fr(q) for q in D['cell']]; 
        if not (F(D['lg'])<=c0*u*u/C2 and F(D['hg'])>=c1*v*v/C1): return False,'range of E g'
        
        for i,c in enumerate((c0,c1)):
            for Cc in (C1,C2):
                for s in (u,v):
                    if not F(D['k0'][i])*Cc>=c*(F(D['m3'][i])+F(D['m5'][i])*s*s): return False,'moment'
        for s in (u,v):
            if c1>c0 and not (F(D['m3'][1])-F(D['m3'][0]))+(F(D['m5'][1])-F(D['m5'][0]))*s*s>=0: return False,'moment interpolation'
        hg=A(D['hg'])
    else:
        al1,al2=[Fr(q) for q in D['cell'][:2]]
        if D['near']:   # A in [1, al2 c]
            if not (c0==1 and F(D['m3'][0])<=0 and D['k0'][0]==D['m3'][0] and F(D['k0'][1])>=F(D['m3'][1]) and F(D['k0'][1])>=F(D['m3'][1])*al2*c1 and all(q==1.0 for q in D['cen'])): return False,'moment (near)'
        for i,c in enumerate((c0,c1) if not D['near'] else ()):
            for al in (al1,al2):
                if not F(D['k0'][i])>=c*al*F(D['m3'][i]): return False,'moment'
        if not D['near'] and c1>c0 and not F(D['m3'][1])>=F(D['m3'][0]): return False,'moment interpolation'
        if D['m5']!=[0.0,0.0] or D['om']!=0 or D['kg']!=0 or D['gY']!=[0.0,0.0]: return False,'balanced structure'
    # degree 0
    M=[[T0[i][j] for j in range(1,k)] for i in range(1,k)]
    if cov: M[0][0]=M[0][0]+A(D['kg'])
    nT=D['nT']; bs=[0]*(p-nT)+list(range(k-nT,k))     # base function of each pointwise variable
    if nT and any(D['ex'][k-nT+q]!=n+2*D['dk'][q] for q in range(nT)): return False,'exponent'
    for j in range(p-nT,p):       # the variables T_k-cen have the mean of the function g_D
        for i in range(1,k): M[i-1][bs[j]-1]+=SG[i][j]; M[bs[j]-1][i-1]+=SG[i][j]
        for j2 in range(p-nT,p): M[bs[j]-1][bs[j2]-1]+=QQ[j][j2]
    if not posdef(M): return False,'l=0'
    if not posdef(T1): return False,'T1'
    legs=[leg(n,q) for q in D['xiz']+D['xif']]; nz=D['nz']
    def mat(l,ml,la):
        M=[[T0[i][j]+la*T1[i][j] for j in range(k)] for i in range(k)]
        for j in range(p):
            for i in range(k): t_=SG[i][j]*ml[j]; M[i][bs[j]]+=t_; M[bs[j]][i]+=t_
            for j2 in range(p): M[bs[j]][bs[j2]]+=ml[j]*QQ[j][j2]*ml[j2]
        return M
    def lamT(kq,l):
        if l//2>kq: return arb(0)
        t_=arb(1)
        for q in range(l//2): t_=t_*(2*kq-2*q)/(n+2*kq+2*q)
        return t_
    r=arb(1); l=0; nxt=list(Ls)
    while True:
        r=-r*(l+1)/(l+n-1); l+=2; la=arb(l*(l+n-2)); t=-la*r
        ml=[r,t]+([arb(1 if l==2 else 0)] if cov else [])+[r*L_(l) for L_ in legs[:nz]]+[L_(l) for L_ in legs[nz:]]+[lamT(q,l) for q in D['dk']]
        M=mat(l,ml,la)
        if l==2:
            if cov: M[0][0]=M[0][0]-A(D['om'])*hg*(n+2)/2; idx=[i for i in range(k) if i!=1]
            else: idx=[i for i in range(k) if i!=0]
            M=[[M[i][j] for j in idx] for i in idx]
        if not posdef(M): return False,'l=%d'%l
        if l==nxt[0]:
            # all degrees j>=l at once (n>=7: |r_j|,|t_j| decrease); M_j >= T0+la_l T1+(perturbation) as T1>0
            ar,at=abs(r).upper(),abs(t).upper(); ml=[arb(0,ar),arb(0,at)]+([arb(0)] if cov else [])+[arb(0,(abs(r)*Bd(n,q,l)).upper()) for q in D['xiz']]+[arb(0,Bd(n,q,l).upper()) for q in D['xif']]+[lamT(q,l).union(arb(0)) for q in D['dk']]
            if posdef(mat(l,ml,la)): return True,'tail from %d'%l
            nxt.pop(0)
            if not nxt: return False,'tail'
if __name__=="__main__":
    print("# Curated by Paata Ivanisvili"); L=read(sys.argv[1]); good=0
    for i,D in enumerate(L):
        ok,why=check(D); good+=ok; print(i,"near" if D["near"] else (("sl" if D["sl"] else "cov") if D['cov'] else "bal"),"n=%d"%D['n'],"S_VERIFIED" if ok else "S_FAILED",why,flush=True)
    print("certificates: %d, S verified: %d"%(len(L),good))
