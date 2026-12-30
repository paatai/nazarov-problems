# Curated by Paata Ivanisvili
# Third program (indep_verify_S.cpp, its modes "evali" and "cells") against own_M.py: values at random points, polynomial +- remainder on random cells.
import random,subprocess,mpmath as mp
from own_M import Cert
random.seed(3); c=Cert('/tmp/mr/run/cert_S_1333_1400.txt'); IJ=[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]; EXE='/tmp/mr/run/indep_verify_S'; CF='/tmp/mr/run/cert_S_1333_1400.txt'
def val(reg,u,v,s):
    mp.mp.dps=60 if reg==3 else int(80+abs(u)*2.2)
    M,H=c.mid((u,v),s) if reg==3 else c.hat(reg,mp.exp(mp.mpf(u)),mp.mpf(v),s); return [M[i][j] for i,j in IJ]+[H]
pts=[]
for reg in range(4):
    for _ in range(40):
        s=random.uniform(1.333,1.4)
        if reg<3: pts.append((reg,-.9-random.choice([random.random(),6*random.random(),60*random.random()]),random.random()*3.14159,s))
        else:
            while True:
                a,b=random.uniform(-2.2,2.2),random.uniform(0,2.2)
                if a*a+b*b>.17 and (a-1)**2+b*b>.17: break
            pts.append((3,a,b,s))
out=subprocess.run([EXE,CF,'evali'],input='\n'.join('%d %.17g %.17g %.17g'%p for p in pts)+'\n',capture_output=True,text=True).stdout.strip().split('\n'); bad=0;tot=0;wid=0;miss=0
for p,o in zip(pts,out):
    if o.startswith('wide'): miss+=1; continue
    o=list(map(float,o.split())); w=val(*p)
    for e in range(11):
        tot+=1; ok=o[2*e]-1e-40<=w[e]<=o[2*e+1]+1e-40; bad+=not ok; wid=max(wid,o[2*e+1]-o[2*e])
        if not ok: print('NOT INSIDE',p,e,o[2*e],o[2*e+1],mp.nstr(w[e],17))
print('points',len(pts),'entries',tot,'outside',bad,'not evaluated',miss,'largest width %.1e'%wid)
L=subprocess.run([EXE,CF,'cells','30','5'],capture_output=True,text=True).stdout.strip().split('\n'); Q=8; mon=[(d-j,j) for d in range(Q+1) for j in range(d+1)]; bad=tot=0; wid=0; ends=0; i=0
while i<len(L):
    h=L[i].split(); reg,end=int(h[1]),int(h[2]); U,hu,V,hv,s0,hs=map(float,h[3:9]); E=[list(map(float,x.split())) for x in L[i+1:i+12]]; i+=12; ends+=end
    for _ in range(5):
        x,y,z=[random.uniform(-1,1) for _ in range(3)]; u=mp.mpf(U)+mp.mpf(hu)*x if not end else mp.mpf(U)-random.choice([0,random.random(),40*random.random(),300*random.random()]); v=mp.mpf(V)+mp.mpf(hv)*y; s=mp.mpf(s0)+mp.mpf(hs)*z
        if reg==3 and v<0: continue
        w=val(reg,u,v,s)
        if end: zz=float(mp.exp(u)); x=(2*zz/float(mp.exp(mp.mpf(U)))-1)
        for e in range(11):
            r=E[e][0]; p=sum(mp.mpf(E[e][1+45*k+q])*mp.mpf(x)**mon[q][0]*mp.mpf(y)**mon[q][1]*mp.mpf(z)**k for k in range(4) for q in range(45)); tot+=1; ok=abs(p-w[e])<=r+1e-40; bad+=not ok; wid=max(wid,r)
            if not ok: print('NOT INSIDE',reg,end,U,hu,V,hv,s0,hs,'e',e,mp.nstr(p,15),r,mp.nstr(w[e],15))
print('cells',len(L)//12,'of them end cells',ends,'entries',tot,'outside',bad,'largest remainder %.1e'%wid)
