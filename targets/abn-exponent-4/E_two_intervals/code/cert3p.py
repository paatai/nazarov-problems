# Curated by Paata Ivanisvili
# certified check (ball arithmetic, python-flint) of the inequality Phi <= 1 of Lemma 9 (three-point inequality) for .55 <= sin(g) <= .69 (for sin(g) >= .69 the text has a proof).
# g = gamma, be = g/2, G = pi/2-g, psi in [0,G], th = psi+g:
#   X = 2 sin(pi/4+psi/2) sin^2((G-psi)/2) / sqrt(sin(be) cos(psi+be) sin(th)),   Z = 2 cos(be+psi/2) sin^2(psi/2) / sqrt(sin(be) sin(psi+be) cos(psi)),
#   Phi = X(1+Z)/(1-XZ) * cos(th)/cos(g) + tan(g)(1+X)/(1-XZ) * (1-sin(th)) cos(be+psi/2) sin(psi)/sqrt(sin(be) sin(psi+be) cos(psi)).
from flint import arb, ctx
ctx.prec=80; pi=arb.pi()
def iv(a,b): return arb((a+b)/2,(b-a)/2*(1+1e-12)+1e-18)
def upper(g1,g2,u1,u2):
    g=iv(g1,g2); G=pi/2-g; u=iv(u1,u2); psi=u*G; be=g/2; th=psi+g
    X=2*(pi/4+psi/2).sin()*((G-psi)/2).sin()**2/(be.sin()*(psi+be).cos()*th.sin()).sqrt()
    R=(be.sin()*(psi+be).sin()*psi.cos()).sqrt(); Z=2*(be+psi/2).cos()*(psi/2).sin()**2/R; D=1-X*Z
    if not D>0: return 9.,9.
    P=X*(1+Z)/D*th.cos()/g.cos()+g.tan()*(1+X)/D*(1-th.sin())*(be+psi/2).cos()*psi.sin()/R
    return float(P.upper()),float((X*Z).upper())
if __name__=='__main__':
    import math
    g0,g1=math.asin(.55)-1e-9,math.asin(.69)+1e-9; N=8; st=[(g0+(g1-g0)*i/N,g0+(g1-g0)*(i+1)/N,j/16,(j+1)/16) for i in range(N) for j in range(16)]; n=0; mx=0; mz=0
    while st:
        b=st.pop(); e,z=upper(*b); n+=1
        if e<.9: mx=max(mx,e); mz=max(mz,z); continue
        a1,a2,u1,u2=b; assert u2-u1>1e-5,(b,e)
        if (a2-a1)*2>(u2-u1): m=(a1+a2)/2; st+=[(a1,m,u1,u2),(m,a2,u1,u2)]
        else: m=(u1+u2)/2; st+=[(a1,a2,u1,m),(a1,a2,m,u2)]
    print('Phi < .9 verified on',n,'boxes; largest upper bound %.4f; XZ <= %.4f'%(mx,mz))
