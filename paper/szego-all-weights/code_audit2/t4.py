# Curated by Paata Ivanisvili
# A=(2-x)^2: the problem on [-2,2] (Theorem 1.4).  D^bullet(s,u) <= C|u-Psi^bullet|^2 ?   |Psi-Psi^bullet| against |s-s0|^2 and g_A
from core import *
import random
mp.dps=30; random.seed(11); W=Weight([2]); x0=mpf(2)
def S0(h):
    h=mpf(h); z=2+abs(h)
    return (z-sqrt(z*z-4))/2 if h>=0 else mpf(1)
W.S0=S0
def solveb(s):
    q,p=s; c1=q; c2=q*q+p*p; e1=2-c1; e2=4-4*c1+c2                                # moments of t=2-x
    M1=mpf(2);M2=mpf(5)
    # case (ii): rho=r t (t+h), mass tb>=0 at t=0:  r e1=int t^2/(t+h), r(e2+h e1)=M2, tb=1-(1/r)int t/(t+h)
    J0=lambda h: W.S0(h)
    I2=lambda h: M1-h+h*h*J0(h); I1=lambda h:1-h*J0(h)
    try:
        h=findroot(lambda h:I2(h)*(e2+h*e1)-M2*e1,(2*max(5*0+2*(e2-5)/1-5*(e1-2),mpf('1e-12'))/2,),solver='secant',tol=mpf('1e-48'),maxsteps=80)
        h=h.real if isinstance(h,mpc) else h; r=M2/(e2+h*e1)
        if h>=0 and h<1 and r>0:
            tb=1-I1(h)/r
            if tb>=0:
                rho=[r*x for x in polymul([x0,mpf(-1)],[x0+h,mpf(-1)])]; lams=(mpf(2),2+h)
                V=log(r)*W.nu[0]+sum(W.Llog(mpc(l))/2 for l in lams)-W.logA
                return finishb(s,rho,V,'mass')
    except (ValueError,ZeroDivisionError): pass
    # case (i): roots t=-a,-b (real, >=0) or complex pair; unknown r,P=a+b,Q=ab:  equations L(rho/(x-l))=S for both roots
    def F(r,P,Q):
        d=sqrt(mpc(P*P/4-Q)); l1=2+P/2+d; l2=2+P/2-d; g=lambda l:W.S(l)                    # S(l)=int dnu/(l-x)
        # rho=r(x-l1)(x-l2); rho/(l1-x) = -r(x-l2)
        E1=-r*(c1-l2)-g(l1); E2=-r*(c1-l1)-g(l2)
        return [r*(c2-(l1+l2)*c1+l1*l2).real-W.nu[0],((E1+E2)/2).real,((E1-E2)/(2*d)).real]
    e=max(abs(q),abs(p-1))
    for P0 in (2*e,e,4*e,.3*e,0,-e,-2*e,8*e):
        for Q0 in (P0**2/4*mpf('.9'),P0**2/4*mpf('1.3')+e*e/50,e*e,P0**2/4*mpf('.5'),P0**2/8+e**mpf('2.5'),e**mpf('1.5')):
            try: v=findroot(lambda r,P,Q:F(r,P,Q),(1,P0,Q0),tol=mpf('1e-44'),maxsteps=60)
            except Exception: continue
            r,P,Q=v
            if r<=0 or Q<-mpf('1e-25'): continue
            if P*P/4-Q>0 and P<0: continue
            if max(abs(P),abs(Q))>1: continue
            d=sqrt(mpc(P*P/4-Q)); l1=2+P/2+d; l2=2+P/2-d
            rho=[r*(l1*l2).real,-r*(l1+l2).real,r]
            V=log(r)*W.nu[0]+(W.Llog(l1)+W.Llog(l2))/2-W.logA
            return finishb(s,rho,V,'free')
    raise RuntimeError('b')
def finishb(s,rp,V,kind):
    q,p=s; c=[mpf(1),q,q*q+p*p]
    for j in (1,2): c.append((W.nu[j]-sum(rp[i]*c[i+j] for i in range(2)))/rp[2])
    base=moments([q,p,mpf(0),mpf(1)],4); q1=(c[3]-base[3])/p**2; b2=moments([q,p,q1,mpf(1)],4); p2=1+(c[4]-b2[4])/p**2
    return V,(q1,sqrt(p2)),kind
def mk(e,v): return [e*v[0],1+e*v[1]/2]
worst=-mpf(10)**9; low=mpf(10)**9; neg=0; kinds={}; cnt=0; fail=0; r1=0
for tr in range(60):
    e=mpf(10)**(-random.uniform(1.2,3.5)); th=random.uniform(0,6.2831853); s=mk(e,(M.cos(th),M.sin(th)))
    try:
        V,psi,k=solveb(s); st=solve(W,s); el=e**mpf(random.choice([1,1.5,2,2.5])); a=random.uniform(0,6.28); u=[psi[0]+el*M.cos(a),psi[1]+el*M.sin(a)]
        V2,_,k2=solveb(u)
    except RuntimeError: fail+=1; continue
    D_=T(W,s+u)+V2-V; ratio=D_/el**2; worst=max(worst,ratio); low=min(low,ratio); neg+=D_<0; kinds[k]=kinds.get(k,0)+1; cnt+=1
    if V<st.V-mpf('1e-22'): print('V^bullet<V !',V-st.V)
    r1=max(r1,sqrt((psi[0]-st.psi[0])**2+(psi[1]-st.psi[1])**2)/e**2)
print('A=(2-x)^2: %d tests (%d failed), kinds %s: max D^b/|u-Psi^b|^2 = %s, min = %s, D^b<0 in %d cases; max |Psi-Psi^b|/|s-s0|^2 = %s'%(cnt,fail,kinds,M.nstr(worst,4),M.nstr(low,4),neg,M.nstr(r1,4)))
# states with a small h=b-2 and a mass tau>>h: |Psi-Psi^b|^2 / g_A(s)
for tau,h in (('1e-2','1e-2'),('1e-2','1e-3'),('1e-2','1e-4'),('1e-2','1e-5')):
    tau=mpf(tau);h=mpf(h); I=lambda f:quad(lambda th:f(2-2*M.cos(th))*2/M.pi*M.sin(th)**2,[0,mpf('1e-6'),mpf('1e-4'),mpf('1e-2'),mpf('.2'),M.pi])
    r=I(lambda t:t*t/(t+h)**2)/(1-tau); c1=I(lambda t:(2-t)*t*t/(t+h)**2)/r+tau*(2+h); c2=I(lambda t:(2-t)**2*t*t/(t+h)**2)/r+tau*(2+h)**2
    s=[c1,sqrt(c2-c1**2)]; st=solve(W,s); V,psi,k=solveb(s); d2=(psi[0]-st.psi[0])**2+(psi[1]-st.psi[1])**2
    c3=moments(s+[st.psi[0],st.psi[1]],4)[3]-moments(s+[psi[0],psi[1]],4)[3]
    print('  [%s] (e3-e3^b)/(-h^2-3h tau) = %s;'%(k,M.nstr(-c3/(-h*h-3*h*tau),5)),end='')
    print('  tau=%s h=%s: solver b-2=%s, |Psi-Psi^b|^2/g_A = %s, |Psi-Psi^b|/(h^2+h tau) = %s'%(M.nstr(tau,2),M.nstr(h,2),M.nstr(st.lams[0].real-2,5),M.nstr(d2/g(st),4),M.nstr(sqrt(d2)/(h*h+h*tau),4)))
