# Curated by Paata Ivanisvili
import mpmath as mp, numpy as np
exec(open('pswf.py').read().split("print('C chi")[0])
exec(open('verify.py').read().split("for C in (0.7,2.0,5.0):")[0].split("mp.mp.dps=30\n",1)[1])
mp.mp.dps=20
for C in (0.7,2.0,5.0,9.0):
    chi,F,psi,lam,c,nu=setup(C); mp.mp.dps=20
    a=lambda x:F(x)/2
    b=lambda x: mp.quad(lambda t: psi(t)*mp.sin(2*mp.pi*t*x),[0,c/2,c])
    def nu1(x): return (mp.quad(lambda s:(F(s)-F(x))/(x-s) if s!=x else 0,[-1,-0.5,x/2,x,(1+x)/2,1])+F(x)*mp.log((1+x)/(1-x)))/(2*mp.pi)
    row=[]
    for x in (0.02,0.1,0.3,0.5,0.7,0.9,0.98):
        x=mp.mpf(x);A,B,N=a(x),b(x),nu1(x); d=N-B
        row.append((float(x),mp.nstr(d,3),mp.nstr(1-lam+2*B*d/(A*A+B*B),4)))
    print('C=%.1f 1-lam=%s'%(C,mp.nstr(1-lam,3)),'(x, d, m-1):',row,flush=True)
