# Curated by Paata Ivanisvili
# Integrator's test of the chord bound (Section 3.4 of the blind report, chord.h): 60 random chords of the unit circle and random directions.
# The certified upper bound of the program must not be smaller than the value that is computed with the function Lam of check_blind_constants.py and a search over the half-planes.
import os,subprocess,tempfile
import numpy as np
from math import *
W=os.path.dirname(os.path.abspath(__file__))+'/'; exec(open(W+'check_blind_constants.py',encoding='utf-8').read().split("print('c_4 from")[0])
X=os.path.join(tempfile.mkdtemp(),'chord_main'); subprocess.run(['g++','-O2','-I'+W+'../code_blind_part4','-o',X,W+'chord_main.cpp'],check=True)
rng=np.random.default_rng(11); rows=[]; ref=[]
while len(rows)<60:
    e=rng.uniform(0,.55); w=sqrt(1-e*e); z=rng.uniform(.2,1); az=rng.uniform(-pi,pi); nE=sqrt(1-z*z); nu=np.array([nE*cos(az),nE*sin(az),z])
    th=rng.uniform(-pi,pi); u=np.array([cos(th),sin(th)]); n=np.array([-sin(th),cos(th)]); q=-e*n-w*u; p=-e*n+w*u; nu_u,nu_n=float(np.dot(nu[:2],u)),float(np.dot(nu[:2],n))
    val=lambda ps:-e*nu_n+w*Lam(e*cos(ps)/w,nu_u,max(nu_n*cos(ps)+z*sin(ps),0.))
    P=np.linspace(0,pi,61); v=[val(x) for x in P]; k=int(np.argmax(v)); lo,hi=P[max(k-1,0)],P[min(k+1,60)]
    for _ in range(24):
        a,b=lo+(hi-lo)/3,hi-(hi-lo)/3
        if val(a)<val(b): lo=a
        else: hi=b
    ref.append(val(.5*(lo+hi))); rows.append([*q,*p,*nu])
o=np.array([float(x) for x in subprocess.run([X],input='\n'.join(' '.join('%.17g'%x for x in r) for r in rows)+'\n',capture_output=True,text=True).stdout.split()]); d=o-np.array(ref)
print('cases',len(rows),', certified',int((o<2).sum()),', program minus own value: smallest %.1e, median %.1e, largest %.1e'%(d.min(),np.median(d),d.max()))
