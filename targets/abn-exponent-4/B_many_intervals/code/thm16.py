# Curated by Paata Ivanisvili
# Theorem 16 (three equal intervals, |S|=1, b=1/3, gaps g1<=g2): all numerical inputs
import mpmath as mp, numpy as np
from thm13b import maxu, Dlow
mp.mp.dps=40
Th=lambda t:(2/mp.pi)*(1+t)*mp.log(mp.cot(mp.pi*t/(4*(1+t))))
r=lambda t:((1+2*t)/mp.pi)*mp.log(mp.cot(mp.pi*t/(2*(1+2*t))))
g=mp.mpf('.0042'); G=mp.mpf('.0374')
print('(i)  Theta(3*.0042)=',mp.nstr(Th(3*g),8),' must be <=3')
L=1+g
print('(ii) worst case g1=.0042,g2=.0374: L*r(g2/L)=',mp.nstr(L*r(G/L),8),' and l2-L/4+L*r/2=',mp.nstr(mp.mpf(2)/3+g-L/4+L*r(G/L)/2,8),' both must be <=1;  g1=0: r(.0374)=',mp.nstr(r(G),8))
def comb_n(S,n):
    e=np.array([x for s in S for x in s],dtype=np.longdouble); t=(2*np.arange(1,n+1,dtype=np.longdouble)-1)*np.pi/(2*n); k=len(S)
    A=np.zeros((k,k));rr=np.zeros(k)
    for j,(a,b) in enumerate(S):
        x=(a+b)/2+(b-a)/2*np.cos(t); f=np.ones(n,dtype=np.longdouble)
        for y in e:
            if y!=a and y!=b: f=f/np.sqrt(np.abs(x-y))
        for m in range(k): A[j,m]=np.sum(f*x**m)
        rr[j]=-np.sum(f*x**k)
    c=np.linalg.solve(A,rr); H=[]
    for j,(a,b) in enumerate(S):
        x=np.linspace(0,1,400001)[1:-1]; xx=a+(b-a)*np.sin(np.pi*x/2)**2; f=xx**k+sum(c[m]*xx**m for m in range(k))
        for y in e:
            if y!=a and y!=b: f=f/np.sqrt(np.abs(xx-y))
        H.append(np.abs(np.cumsum(f)*np.pi/400000).max())
    return max(H)
print('(iii) rows: g2 in (lo,hi], g1<=min(.0042,g2); s=lower bound for sigma(S)=sigma(.33,lo/1.0042)-min(.0042,hi)')
for lo,hi in (('.02','.0374'),('.008','.02'),('.002','.008'),('1e-6','.002')):
    lo=mp.mpf(lo);hi=mp.mpf(hi);h=lo/L; m=min(g,hi); s0=1-2*maxu(mp.mpf('.33'),mp.mpf('.67'),h); c=1-2*comb_n([(-.33,0.),(float(h),float(h)+.67)],20000); s=mp.floor((s0-m)*1000)/1000; e=hi+m
    b=max((Dlow(mp.mpf(i)/1000,s,e),i) for i in range(5,140)); print('  (%s,%s]: sigma(.33,%s)=%s (check %.6f) use s=%s v=%.3f D=%.5f need e/(1+e)=%.5f ratio %.3f'%(mp.nstr(lo,3),mp.nstr(hi,4),mp.nstr(h,6),mp.nstr(s0,8),c,mp.nstr(s,4),b[1]/1000,float(b[0]),float(e/(1+e)),float(b[0]/(e/(1+e)))))
# true values of sigma for the three-interval set itself, as a plausibility check of the lower bound s
for g1,g2 in ((.0042,.0374),(.0042,.0201),(.0042,.0081),(.002,.0021)):
    for order in (0,1):
        a,b=(g1,g2) if order==0 else (g2,g1); S=[(0,1/3.),(1/3.+a,2/3.+a),(2/3.+a+b,1.+a+b)]; print('  sigma of the three-interval set, gaps (%.4f,%.4f): %.5f'%(a,b,1-2*comb_n(S,20000)))
# (iii) smallest gaps g2<=1e-6
s0=lambda h:mp.atan(1/mp.log(mp.mpf('1.025')/h))/(4*mp.pi)
h=mp.mpf('1e-6'); s=s0(h/L)-h; print('g2=1e-6: sigma_0-g1=',mp.nstr(s,6),' D(s/4,s,2g2)=',mp.nstr(Dlow(s/4,s,2*h),6),' 0.48 s^1.5=',mp.nstr(mp.mpf('.48')*s**1.5,6),' need',mp.nstr(2*h,4))
