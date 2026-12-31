# Curated by Paata Ivanisvili
# Hostile audit 2 of N027 (b): numerical test of the facts of Section 5 that the proof of Theorem 9 uses:
# (2.1), h concave in a and in b, S_b>=0, (W3) monotone in t, (W4) t*(a,b')>=tau(a), (F1), (F2), h=ab/4-kappa a^2 b/16+O(a^3).
# r is represented by Chebyshev interpolation on the pieces [m_j,m_{j+1}], m_j=Q(1-kappa^j).
import numpy as np, sys
from numpy.polynomial import chebyshev as Ch, legendre as Le
def run(Q,J):
    k=1-1/Q; mj=[Q*(1-k**j) for j in range(J+2)]; n=20; xg,wg=Le.leggauss(24)
    pieces=[None]*(J+2)         # piece j: r on [m_j,m_{j+1}]
    pieces[0]=np.zeros(1)
    def r(u):
        u=np.asarray(u,float); out=np.zeros_like(u)
        for j in range(1,J+1):
            s=(u>=mj[j])&(u<=mj[j+1]+1e-14)
            if s.any() and pieces[j] is not None: out[s]=Ch.chebval(2*(u[s]-mj[j])/(mj[j+1]-mj[j])-1,pieces[j])
        return out
    def quad(f,lo,hi,nsub=6):      # integral over [lo,hi], split at the m_j and geometrically towards hi
        pts=[lo]+[t for t in mj if lo<t<hi]+[hi]; I=0
        for p,q in zip(pts[:-1],pts[1:]):
            e=[p]+[q-(q-p)*2.0**-i for i in range(1,nsub)]+[q]
            for a,b in zip(e[:-1],e[1:]): x=(a+b)/2+(b-a)/2*xg; I+=(b-a)/2*np.dot(wg,f(x))
        return I
    def solve(m):
        lo=float(r(np.array([m]))[0])+1e-13; hi=lo+1
        F=lambda R:quad(lambda x:1/(R-r(x)),0,m)-0.5
        while F(hi)>0: hi=lo+2*(hi-lo)
        for _ in range(80):
            md=(lo+hi)/2
            if F(md)>0: lo=md
            else: hi=md
        return (lo+hi)/2
    th=np.cos(np.pi*(np.arange(n)+0.5)/n)
    for j in range(1,J+1):
        u=mj[j]+(mj[j+1]-mj[j])*(th+1)/2; v=np.array([solve((x-1)/k) if x>1 else 0 for x in u]); pieces[j]=Ch.chebfit(th,v,n-1)
    cJ=float(r(np.array([mj[J+1]-1e-12]))[0]); amax=float(r(np.array([mj[J]]))[0])
    def A(a):
        lo,hi=1.0,mj[J+1]
        for _ in range(60):
            md=(lo+hi)/2
            if r(np.array([md]))[0]<a: lo=md
            else: hi=md
        return (lo+hi)/2
    tau=lambda a:(A(a)-1)/k
    def S(a,b):
        N,M=A(a) if a>0 else 1.0,tau(b)
        if N<=M: return 1-quad(lambda x:1/(b-r(x)),0,N)
        return 0.5-quad(lambda x:(b-r(x))/(r(1+k*x)-r(x))**2,M,N)
    def h(a,b):
        if min(a,b)<=0: return min(a,b)
        if a>b: a,b=b,a
        cut=[0]+sorted(t for t in [float(r(np.array([m]))[0]) for m in mj[2:J+1]]+[float(r(np.array([min(tau(b),mj[J+1])]))[0])] if 1e-9<t<a-1e-9)+[a]; I=0   # S(.,b) has kinks there
        for p,q in zip(cut[:-1],cut[1:]):
            x=(p+q)/2+(q-p)/2*xg; I+=(q-p)/2*np.dot(wg,[S(t,b) for t in x])
        return I
    rng=np.random.default_rng(1); w={'S_b':9,'h_bb(max)':-9,'W4':9,'conc a':-9,'exp':0}
    for _ in range(40):
        a,b=np.sort(rng.uniform(0.02,min(amax,cJ)*0.93,2)); e=1e-2*b
        if b-a<3*e: continue
        w['S_b']=min(w['S_b'],(S(a,b+e)-S(a,b-e))/(2*e)); w['h_bb(max)']=max(w['h_bb(max)'],(h(a,b+e)+h(a,b-e)-2*h(a,b))/e**2)
        w['conc a']=max(w['conc a'],S(a+e,b)-S(a,b)); bp=rng.uniform(-1,min(amax,cJ)*0.93); t=(a+bp)/2-h(a,bp); w['W4']=min(w['W4'],t-tau(a))
    for b in (0.3,1.0,2.0):
        for a in (0.02,0.01): w['exp']=max(w['exp'],abs((a*b/4-h(a,b))/(k*a*a)-b/16)/a)
    print("Q",Q,"pieces",J,"r at the end %.4f"%cJ,{q:float('%.3g'%v) for q,v in w.items()},"check (2.1): %.1e"%max(abs(quad(lambda x:1/(r(np.array([1+k*m]))[0]-r(x)),0,m)-0.5) for m in (0.5,1.1,min(1.15,mj[J]))))
for Q,J in ((2,5),(1.2,3),(5,8)): run(Q,J)
