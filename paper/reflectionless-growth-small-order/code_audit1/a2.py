# Curated by Paata Ivanisvili
# (2) Lemma 3.7 at the end points: argument A of N_l computed from theta(x)=Im logGamma(x+iy); 0<A<pi, (3.14), (3.16); min of m_0/min(xi^2,|xi|^-d)
import mpmath as mp
mp.mp.dps=30
th_=lambda x,y: mp.im(mp.loggamma(mp.mpc(x,y)))
def A(l,y,s,d,th):
    a=(s+1)/2;p=(l-1-th)/2;q=(l+d-s+th)/2
    if p>0: return th_(p+a,y)-th_(p,y)-(th_(q+a,y)-th_(q,y)),p,q,a
    return th_(p+a,y)-th_(p+1,y)+mp.pi/2+mp.atan(abs(p)/y)-(th_(q+a,y)-th_(q,y)),p,q,a
if __name__!="__main__": raise SystemExit
bad=0;cnt=0;mn=mp.inf;mx=-mp.inf
for s,ds in ((mp.mpf('1.0001'),(2,3,7,50)),(mp.mpf('1.05'),(2,3,7,50)),(mp.mpf(2),(3,4,5,12,100,1000)),(mp.mpf('2.999'),(3,4,8,40)),(mp.mpf(3),(4,5,12,100,1000))):
    for d in ds:
        if d<=s: continue
        t0=min((s-1)/4,mp.atan(mp.mpf(2)/(d+2))/32)
        for th in (t0*mp.mpf('.999'),t0/10,t0/1000):
            for l in (0,1,2,3,10,100):
                for y in [mp.mpf(10)**(mp.mpf(j)/2) for j in range(-12,13)]:
                    a_,p,q,a=A(l,y,s,d,th); cnt+=1
                    ok=0<a_<mp.pi
                    if l<2: ok=ok and a_>=mp.atan(abs(p)/y)-mp.mpf(10)**-20
                    if l==0: ok=ok and a_<=mp.pi-mp.atan(y/(q+a))/2+mp.mpf(10)**-20
                    bad+=not ok
                    if not ok: print('violation',s,d,th,l,y,a_)
print('Lemma 3.7: %d cases, %d violations'%(cnt,bad))
def m0(xi,s,d,th):
    a=(s+1)/2;p=(-1-th)/2;q=(d-s+th)/2;y=xi/2;s1=s-2*th
    n=mp.gamma(p+a+1j*y)*mp.gamma(p-1j*y)/(mp.gamma(q+a+1j*y)*mp.gamma(q-1j*y))
    return mp.pi**(mp.mpf(d)/2)*mp.gamma((d+1-s1)/2)/((s1-1)*mp.gamma((s1-1)/2))*xi*mp.im(n)
for s,d in ((2,3),(2,4),(3,4),(3,5),(mp.mpf('1.01'),2)):
    s=mp.mpf(s);t0=min((s-1)/4,mp.atan(mp.mpf(2)/(d+2))/32); r=[]
    for th in (t0*mp.mpf('.99'),t0/100,t0/10000):
        r.append(min(m0(x,s,d,th)/min(x**2,x**-d) for x in [mp.mpf(10)**(mp.mpf(j)/4) for j in range(-24,13)]))
    print('s=%s d=%d: min m_0/min(xi^2,xi^-d) for theta=t0,t0/100,t0/1e4: %s'%(mp.nstr(s,4),d,[mp.nstr(x,4) for x in r]))
