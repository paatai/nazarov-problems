# Curated by Paata Ivanisvili
# N028M paper audit 1. The pair of the first run of own1.py with ratio < 1 (bumps at the distance 40.6): the ratio of Theorem E on longer periods.
import subprocess,sys,re
src=open(__file__.replace('own2.py','own1.py')).read().split("f1=lambda")[0]
for P,N in ((80,1024),(160,2048),(320,4096)):
    sys.argv=['x',str(P),str(N),'0','0']; ns={}; exec(src+"\nmix=lambda p: sum(c*pk(a,s) for a,s,c in p)\nf=mix([(34.84,.657,1.)]); g=mix([(-5.77,.625,1.)])\nd=L1(D(f,g)); r=(np.pi/2)*d/((g*np.hypot(f,H(f))).sum()*dx); m=L1(maxf(f,g))/d",ns); print("P=%d: (pi/2)||D||/int g|F| = %.4f, ||M||/||D|| = %.4f"%(P,ns['r'],ns['m']))
