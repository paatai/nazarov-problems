# Curated by Paata Ivanisvili
# Tools for the audit of paper/szego-all-weights: minimizers sigma_s, V(s), Psi_A(s), g_A(s), T(s,u), D(s,u) in closed form (mpmath).
from mpmath import mp, mpf, mpc, sqrt, log, findroot, quad, matrix
import mpmath as M, itertools
mp.dps=30
def polymul(a,b):
    r=[mpf(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def peval(p,x):
    r=0
    for c in reversed(p): r=r*x+c
    return r
def catalan_moment(j): return mpf(0) if j%2 else M.binomial(j,j//2)/(j//2+1)
class Weight:
    def __init__(self,zeros):                 # zeros of B with multiplicity, A=B^2
        self.x=[mpf(z) for z in zeros]; self.k=len(zeros); B=[mpf(1)]
        for z in self.x: B=polymul(B,[-z,mpf(1)])
        self.B=B; self.A=polymul(B,B); k=self.k
        self.nu=[sum(a*catalan_moment(i+j) for i,a in enumerate(self.A)) for j in range(2*k+6)]
        # A = sum a_j P_j (P_j orthonormal for sigma_0): a_j = int A P_j
        P=[[mpf(1)],[mpf(0),mpf(1)]]
        for n in range(2,2*k+6):
            q=[mpf(0)]+P[-1]; r=P[-2]
            P.append([q[i]-(r[i] if i<len(r) else 0) for i in range(len(q))])
        self.P=P
        self.a=[sum(c*sum(a*catalan_moment(i+j) for i,a in enumerate(self.A)) for j,c in enumerate(P[n])) for n in range(2*k+1)]
        # b(z)=z^k B(z+1/z)
        b=[mpf(0)]*(2*k+1)
        for i,c in enumerate(B):              # c (z+1/z)^i z^k
            for l in range(i+1): b[k+i-2*l]+=c*M.binomial(i,l)
        self.b=b
        # cos-moments of nu: nuhat_j = int cos(j phi) dnu ; cos(j phi)=T_j(x/2)
        T=[[mpf(1)],[mpf(0),mpf(1)/2]]
        for n in range(2,2*k+4):
            q=[mpf(0)]+T[-1]; T.append([q[i]-(T[-2][i] if i<len(T[-2]) else 0) for i in range(len(q))])
        self.nh=[sum(c*self.nu[i] for i,c in enumerate(T[j])) for j in range(2*k+3)]
        self.logA=sum(self.Llog(z) for z in self.x)*1   # int log A dnu = sum over zeros of B of int log|x-z|^2 dnu
    def zeta(self,lam):
        lam=mpc(lam); w=sqrt(lam*lam-4); z1=(lam-w)/2; z2=(lam+w)/2
        return z1 if abs(z1)<=abs(z2) else z2
    def S(self,lam):                           # int dnu/(lam-x)
        z=self.zeta(lam); return sum(a*z**(j+1) for j,a in enumerate(self.a))
    def Llog(self,lam):                        # int log|x-lam|^2 dnu
        z=self.zeta(lam); r=-2*log(abs(z))*self.nh[0]
        for j in range(1,2*self.k+3): r-=4*(z**j).real*self.nh[j]/j
        return r
    def F(self,y):
        y=mpf(y); s=1 if y>0 else -1
        return quad(lambda t: peval(self.A,s*(2+t*t))*sqrt((2+t*t)**2-4)*2*t,[0,sqrt(abs(y)-2)]) if abs(y)>2 else mpf(0)
def moments(ent,n):                             # ent = q0,p1,q1,p2,...  first n moments c_0..c_n
    N=n//2+2; q=[mpf(0)]*(N+1); p=[mpf(1)]*(N+2)
    for i,e in enumerate(ent):
        if i%2==0:
            if i//2<=N: q[i//2]=mpf(e)
        elif i//2+1<=N: p[i//2+1]=mpf(e)
    v=[mpf(0)]*(N+1); v[0]=mpf(1); c=[mpf(1)]
    for _ in range(n):
        w=[ (p[i]*v[i-1] if i>0 else 0)+q[i]*v[i]+(p[i+1]*v[i+1] if i<N else 0) for i in range(N+1)]
        v=w; c.append(v[0])
    return c
def rho_poly(r,lams):
    p=[mpf(r)]
    for l in lams: p=polymul(p,[abs(mpc(l))**2,-2*mpc(l).real,mpf(1)])
    return p
class State: pass
import numpy as np
from scipy.optimize import minimize
_rng=np.random.default_rng(0)
def solve4(W,s):
    """one zero x0 in (-2,2) of multiplicity 4 (k=2): search in the coefficients of a monic complex quadratic in X=(x-x0)/sqrt(eps)"""
    k=2; x0=W.x[0]; c=moments(s,4)
    def L(p): return sum(a*c[i] for i,a in enumerate(p))
    eps=float(max(abs(mpf(e)-(i%2)) for i,e in enumerate(s)))+1e-16; sg=mpf(eps)**mpf('0.5'); sf=float(sg)
    nh=[float(x) for x in W.nh]; cf=np.array([float(x) for x in c]); xf=float(x0)
    # shifted moments of the state minus those of sigma_0, to avoid cancellation: Phi(rho)-Phi(A)
    c0=[catalan_moment(j) for j in range(5)]
    dm=[float(sum(M.binomial(j,l)*(-x0)**(j-l)*(c[l]-c0[l]) for l in range(j+1))/sg**0) for j in range(5)]
    m0=[float(sum(M.binomial(j,l)*(-x0)**(j-l)*c0[l] for l in range(j+1))) for j in range(5)]
    def zet(l):
        w=np.sqrt(l*l-4+0j); z1=(l-w)/2; z2=(l+w)/2; return z1 if abs(z1)<=abs(z2) else z2
    base=[-2*np.log(abs(zet(complex(xf,1e-300))))*nh[0]-4*sum((zet(complex(xf,0))**j).real*nh[j]/j for j in range(1,7))]*2
    def roots(v): return np.roots([1.0,complex(v[1],v[2]),complex(v[3],v[4])])
    def obj(v):
        R=roots(v); r=np.exp(v[0]*eps); val=nh[0]*v[0]*eps; p=np.array([r])
        for q in R:
            l=complex(xf+sf*q.real,sf*abs(q.imag)+1e-300); z=zet(l); val+=-2*np.log(abs(z))*nh[0]-4*sum((z**j).real*nh[j]/j for j in range(1,7))-base[0]
            p=np.convolve(p,[sf*sf*abs(q)**2,-2*sf*q.real,1.0])
        d=np.array(p); return -(val-float(np.dot(p,np.array(m0)+np.array(dm)))+float(np.dot([0,0,0,0,1.0],m0)))/eps**2
    c_=[]
    for tr in range(24):
        v=np.array([_rng.normal(),*(_rng.normal(size=4)*(2.0 if tr%2 else .7))])
        o=minimize(obj,v,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,xatol=1e-10,fatol=1e-14,adaptive=True))
        o=minimize(obj,o.x,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,xatol=1e-11,fatol=1e-15,adaptive=True))
        c_.append((o.fun,o.x))
        c_.sort(key=lambda t:t[0])
        if len(c_)>5 and abs(c_[0][0]-c_[2][0])<1e-7*(1+abs(c_[0][0])): break
    for fun,x in c_[:4]:
        R=roots(x); base_g=[M.exp(mpf(x[0])*eps)]
        for boost in (1,mpf('0.1'),mpf('0.01'),mpf('1e-3'),mpf('1e-4'),mpf(10)):
            g=list(base_g)
            for q in R: g+=[x0+sg*mpf(q.real),log(sg*max(abs(mpf(q.imag)),mpf('1e-7'))*(boost if abs(q.imag)<.05*max(abs(R)) else 1))]
            def eqs(*v):
                r=v[0]; ls=[mpc(v[1],M.exp(v[2])),mpc(v[3],M.exp(v[4]))]; out=[(L(rho_poly(r,ls))-W.nu[0])/eps]
                for i in (0,1):
                    l=ls[i]; o=ls[1-i]; p=polymul([mpc(r)],[abs(o)**2,-2*o.real,mpf(1)]); p=[-y for y in polymul(p,[-l.conjugate(),mpc(1)])]
                    e=(W.S(l)-sum(a*c[j] for j,a in enumerate(p)))/eps; out+=[e.real,e.imag]
                return out
            try: sol=findroot(eqs,g,tol=mpf(10)**(-2*mp.dps+22),maxsteps=80)
            except Exception: continue
            v=[sol[i] for i in range(5)]; r=v[0]; ls=[mpc(v[1],M.exp(v[2])),mpc(v[3],M.exp(v[4]))]
            if not (0<r<4) or max(abs(l-x0) for l in ls)>1.2 or abs(ls[0]-ls[1])<mpf('1e-10')*sg: continue
            st=State(); st.r=r; st.lams=ls; st.tau=[mpf(0)]*2; st.pat=(0,0); st.vec=v
            st.V=W.nh[0]*log(r)+sum(W.Llog(l) for l in ls)-W.logA+W.nu[0]-L(rho_poly(r,ls)); return st
    return None
def solve(W,s,guess=None,tol=None):
    """maximiser rho_s of Phi_s, certified: ell>=0 on squares, ell(rho)=0 (Lemma 3.3)"""
    k=W.k; c=moments(s,2*k)
    if k==2 and W.x[0]==W.x[1] and abs(abs(W.x[0])-2)>mpf('1e-9'):
        best=solve4(W,s)
        if best is None: raise RuntimeError('no certified solution for '+str([str(M.nstr(e,6)) for e in s]))
        return finish(W,s,best,c)
    def L(p): return sum(a*c[i] for i,a in enumerate(p))
    def Phi(r,lams): return W.nh[0]*log(r)+sum(W.Llog(l) for l in lams)-W.logA+W.nu[0]-L(rho_poly(r,lams))
    def quotient(r,lams,i):
        l=mpc(lams[i]); p=[mpc(r)]
        for j,m in enumerate(lams):
            if j!=i: p=polymul(p,[abs(mpc(m))**2,-2*mpc(m).real,mpf(1)])
        return [-x for x in polymul(p,[-l.conjugate(),mpc(1)])]
    edge=[abs(abs(x)-2)<mpf('1e-9') for x in W.x]
    scale=float(max(abs(mpf(e)-(i%2)) for i,e in enumerate(s)))+1e-14
    mult=[W.x.count(x) for x in W.x]
    sc=[scale**(1.0/m) if not e else scale**(2.0/3) if m==1 else scale**(1.0/3) for e,m in zip(edge,mult)]
    # double precision objective (closed form)
    a_=np.array([float(x) for x in W.nh]); cf=np.array([float(x) for x in c]); xx=[float(x) for x in W.x]
    def zet(l):
        w=np.sqrt(l*l-4+0j); z1=(l-w)/2; z2=(l+w)/2; return z1 if abs(z1)<=abs(z2) else z2
    def obj(v):
        r=np.exp(v[0]*scale); val=a_[0]*v[0]*scale; p=np.array([r])
        for i in range(k):
            l=complex(xx[i]+sc[i]*v[1+2*i],sc[i]*v[2+2*i]); z=zet(l); val+=-2*np.log(abs(z))*a_[0]-4*sum((z**j).real*a_[j]/j for j in range(1,2*k+3))
            p=np.convolve(p,[abs(l)**2,-2*l.real,1.0])
        return -(val-float(W.logA)+float(W.nu[0])-float(np.dot(p,cf)))/scale**1.0
    cands=[]
    starts=[]
    for tr in range(14):
        v=[_rng.normal()]
        for i in range(k): v+=[_rng.normal()*(1.5 if tr%2 else .5),_rng.normal()*(1.0 if tr%3 else .1)]
        starts.append(v)
    for v in starts:
        try: o=minimize(obj,v,method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,xatol=1e-9,fatol=1e-15,adaptive=True))
        except Exception: continue
        cands.append((o.fun,o.x))
    cands.sort(key=lambda t:t[0]); best=None
    for fun,x0 in cands[:8]:
        l0=[mpc(xx[i]+sc[i]*x0[1+2*i],abs(sc[i]*x0[2+2*i])) for i in range(k)]; r0=M.exp(mpf(x0[0])*scale)
        pats=[tuple(1 if (edge[i] and abs(l0[i].real)>2 and l0[i].imag<sc[i]*mpf(tt)) else 0 for i in range(k)) for tt in ('1e-3','10','0')]
        for pat in dict.fromkeys(pats):
            def unpack(v):
                r=v[0]; ls=[];j=1
                for pt in pat:
                    if pt: ls.append(mpc(v[j],0)); j+=1
                    else: ls.append(mpc(v[j],v[j+1])); j+=2
                return r,ls
            def eqs(*v):
                r,ls=unpack(v); out=[L(rho_poly(r,ls))-W.nu[0]]
                for i,pt in enumerate(pat):
                    e=W.S(ls[i])-sum(a*c[j] for j,a in enumerate(quotient(r,ls,i))); out.append(e.real)
                    if not pt: out.append(e.imag)
                return out
            g=[r0]
            for i,pt in enumerate(pat): g+= [l0[i].real] if pt else [l0[i].real,max(l0[i].imag,mpf(sc[i])*mpf('1e-6'))]
            try: sol=findroot(eqs,g,tol=mpf(10)**(-2*mp.dps+16),maxsteps=60)
            except Exception: continue
            v=[sol[i] for i in range(len(g))]; r,ls=unpack(v)
            if r<=0 or any((not pt) and abs(l.imag)<mpf('1e-20') for pt,l in zip(pat,ls)): continue
            if any(pt and abs(l.real)<=2 for pt,l in zip(pat,ls)): continue
            if any(abs(l-W.x[i])>mpf('0.9') for i,l in enumerate(ls)): continue
            ls=[mpc(l.real,abs(l.imag)) for l in ls]
            if any(abs(ls[i]-ls[j])<mpf(10)**(-10)*sc[i] for i in range(k) for j in range(i)): continue
            # masses and certificate: ell(h)=L(h)-int h/rho dnu = sum tau h(b); compute ell on 1,x,..,x^{2k} by partial fractions
            taus=[];ok=True
            for i,pt in enumerate(pat):
                if pt:
                    b=ls[i].real; h=[mpf(r)]
                    for j,m_ in enumerate(ls):
                        if j!=i: h=polymul(h,[abs(m_)**2,-2*m_.real,mpf(1)])
                    dS=-M.diff(lambda y:W.S(y).real,b); t=(L(h)-dS)/peval(h,b); taus.append(t); ok=ok and t>=-mpf('1e-18')
                else: taus.append(mpf(0))
            if not ok: continue
            best=State(); best.V=Phi(r,ls);best.r=r;best.lams=ls;best.tau=taus;best.pat=pat;best.vec=v; break
        if best is not None: break
    if best is None: raise RuntimeError('no certified solution for '+str([str(M.nstr(e,6)) for e in s]))
    return finish(W,s,best,c)
def minus_m(st,x):                             # -m_s(x)= int dsigma_s/(x-t)
    W=st.W;k=W.k;rp=st.rho;val=mpf(0)
    for i in range(1,2*k+1):
        val+=rp[i]*sum(mpf(x)**(i-1-l)*st.c[l] for l in range(i))
    return (val+W.S(x).real)/peval(rp,mpf(x))
def num_m(st,x):                             # -m_s(x)= int dsigma_s/(x-t)
    W=st.W;k=W.k;rp=st.rho;val=mpf(0)
    for i in range(1,2*k+1):
        val+=rp[i]*sum(mpf(x)**(i-1-l)*st.c[l] for l in range(i))
    return val+W.S(x).real
def g(st):                                     # g_A(s) = sum F(b)-F(a)
    W=st.W;tot=mpf(0)
    for pt,l,t in zip(st.pat,st.lams,st.tau):
        if pt and t>mpf('1e-25'):
            b=l.real; sg=1 if b>0 else -1
            f=lambda x: num_m(st,x)      # numerator; zero of m between 2 and b
            lo=sg*(2+mpf('1e-28'));
            if f(lo)*sg>0 and f(b*(1-mpf('1e-26')) if False else b-sg*(abs(b)-2)*mpf('1e-20'))*sg<0:
                a=M.findroot(f,(lo,b-sg*(abs(b)-2)*mpf('1e-20')),solver='anderson',tol=mpf('1e-30'),verify=False)
                tot+=W.F(b)-W.F(a)
            else: tot+=W.F(b)
    return tot
def T(W,ent):                                  # ent=(s,u), 2k+2 entries
    k=W.k; n=2*k+2; c=moments(ent,n); c0=[catalan_moment(j) for j in range(n+1)]
    def lg(c):                                 # log(1+c1 y+...) coefficients
        l=[mpf(0)]*(n+1)
        for m in range(1,n+1): l[m]=c[m]-sum(j*l[j]*c[m-j] for j in range(1,m))/m
        return l
    h=[x-y for x,y in zip(lg(c),lg(c0))]
    # A(z) sqrt(z^2-4) = z^{2k+1} * Arev(1/z) * sqrt(1-4/z^2)
    sq=[mpf(0)]*(n+1)
    for i in range(0,n//2+1): sq[2*i]=M.binomial(mpf(1)/2,i)*(-4)**i
    Ar=list(reversed(W.A)); Q=[sum(Ar[i]*sq[j-i] for i in range(min(j,2*k)+1)) for j in range(n+1)]   # coefficient of z^{2k+1-j}
    val=sum(h[j]*Q[2*k+2-j] for j in range(1,n+1))      # j + (2k+1-..): need -j+(2k+1-i)=-1 -> i=2k+2-j
    return val-2*W.nu[0]*log(mpf(ent[1]))
def D(W,s,u,stats=False):
    s=list(s);u=list(u); a=solve(W,s); b=solve(W,(s+u)[2:]); d=T(W,s+u)+b.V-a.V
    return (d,a,b) if stats else d

def finish(W,s,best,c):
    k=W.k
    rp=rho_poly(best.r,best.lams); cc=list(c)
    for j in (1,2): cc.append((W.nu[j]-sum(rp[i]*cc[i+j] for i in range(2*k)))/rp[2*k])
    best.rho=rp; best.c=cc; best.s=list(s); best.W=W
    pr=mpf(1)
    for i in range(k): pr*=mpf(s[2*i+1])
    base=moments(list(s)+[mpf(0),mpf(1)],2*k+2); qk=(cc[2*k+1]-base[2*k+1])/pr**2
    b2=moments(list(s)+[qk,mpf(1)],2*k+2); p2=1+(cc[2*k+2]-b2[2*k+2])/pr**2
    best.psi=(qk,sqrt(p2)); return best
