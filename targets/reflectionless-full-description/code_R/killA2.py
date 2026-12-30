# Curated by Paata Ivanisvili
import mpmath as mp
def E(xi,s,th,J=80):
    xi=mp.mpf(xi); s=mp.mpf(s); b=s-1; nu=s/2
    c=mp.sqrt(mp.pi)*mp.gamma(nu)/mp.gamma(nu+mp.mpf(1)/2)
    cs=mp.pi/(mp.gamma(s+1)*mp.sin(mp.pi*s/2))            # int_R (1-cos u)|u|^{-1-s}du, 0<s<2
    pref=4*mp.sqrt(mp.pi)/2/mp.gamma(nu+mp.mpf(1)/2)*(xi/2)**nu
    # g(v)=pref*v^{1-nu}K_nu(xi v);  d/dv[v^{1-nu}K_nu(xi v)] = v^{-nu}[(1-2nu)K_nu(z)-z K_{nu-1}(z)], z=xi v
    dg=lambda v: pref*v**(-nu)*((1-2*nu)*mp.besselk(nu,xi*v)-xi*v*mp.besselk(nu-1,xi*v))
    tot=cs*xi**s-2*c*b*mp.zeta(b+1)
    for j in range(1,J):
        if xi*j>60: break
        tot-=2*mp.cos(th*j)*dg(mp.mpf(j))
    return tot
if __name__=="__main__":
    print("formula s=1.5: E(1)=%s E(3)=%s (quadrature -5.4935623, 9.8407894)"%(mp.nstr(E(1,1.5,mp.pi),8),mp.nstr(E(3,1.5,mp.pi),8)))
    for s in (1.1,1.3,1.5,1.7,1.9):
        a,b=mp.mpf('0.3'),mp.mpf(8); f=lambda x:E(x,s,mp.pi); assert f(a)<0<f(b)
        for _ in range(60):
            m=(a+b)/2
            if f(m)<0: a=m
            else: b=m
        xs=[mp.mpf(k)/10 for k in range(4,120)]; v=[f(x) for x in xs]
        print("s",s,"xi0 %s"%mp.nstr(a,10),"slope",mp.nstr((f(a+mp.mpf('1e-6'))-f(a-mp.mpf('1e-6')))/mp.mpf('2e-6'),5),"increasing on [.4,12]:",all(v[i]<v[i+1] for i in range(len(v)-1)),"| E(xi,theta=0)>0 on [.4,12]:",all(E(x,s,0)>0 for x in xs[::5]))
