# Curated by Paata Ivanisvili
import subprocess,sys
from mk3 import *
fn=sys.argv[1]; sm,hw,v,H,A=load3(fn); rng=np.random.default_rng(3); pts=[]
for i in range(24):
    c=int(rng.integers(0,2)); m=int(rng.integers(-12,-2)) if c else int(rng.integers(-12,10)); al=round(rng.uniform(-2,2),3); be=round(rng.uniform(0,4),3) if i%3 else 0.
    if max(abs(al),be**.5)<1: al=1.5
    pts.append((round(sm+rng.uniform(-hw,hw),6),c,m,al,be))
pts.append((1.35,0,-3,1.,0.))
open('pts.txt','w').write(''.join('%.6f %d %d %.3f %.3f\n'%p for p in pts)); o=subprocess.run(['./verify_A',fn,'P','pts.txt'],capture_output=True,text=True).stdout.strip().split('\n')
def Spy(s,c,m,al,be):
    l=2.**m; Y=np.array([[c,l*al,l*l*be]]); return Ev3(fn,s).S(Y)[0]
for p,l in zip(pts,o):
    x=list(map(float,l.split())); v0=Spy(*p); s,c,m,al,be=p; h=1e-4
    du=(Spy(s,c,m,al+h,be)-Spy(s,c,m,al-h,be))/2/h; dv=(Spy(s,c,m,al,be+h)-Spy(s,c,m,al,be))/h; ds=(Spy(s+h,c,m,al,be)-Spy(s-h,c,m,al,be))/2/h
    # order of coefficients: k=0: 1,u,v,u2,uv,v2 ; k=1 ...
    print(p,'py %.8f cpp %.8f wid %.1e | du %.5f %.5f dv %.5f %.5f ds %.5f %.5f'%(v0,x[0],x[1],du,x[2],dv,x[3],ds,x[7]))
