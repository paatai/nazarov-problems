# Curated by Paata Ivanisvili
# hostile audit of N129 Theorem P, Section 3: (i) test of the quoted theorem of Tikhonov-Yuditskii by linear programming: K = union of arcs, |K| given,
# best value of sup|P| over the circle for |P|<=1 on K against T_N(1/sin(|K|/4)); (ii) folding inequality |E*| >= h delta/m, 2m <= hL, and (4)(L/delta) >= cot(|E*|/8);
# (iii) optional sharper form: 2/sin(|E*|/4) <= 4L/delta for hL >= 2 pi/3
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(5)
def TN(N,y): return .5*((y+np.sqrt(y*y-1))**N+(y-np.sqrt(max(y*y-1,0)))**N)
def basis(N,t):
    w=[N/2-j for j in range(N//2+1)]; c=[]
    for o in w: c+= [np.ones_like(t)] if o==0 else [np.cos(o*t),np.sin(o*t)]
    return np.array(c).T
worst=0
for k in range(160):
    N=int(rng.integers(1,7)); q=int(rng.integers(1,5)); p=np.sort(rng.random(2*q))*2*np.pi*rng.uniform(.3,1); arcs=[(p[2*i],p[2*i+1]) for i in range(q) if p[2*i+1]-p[2*i]>.02]
    if not arcs: continue
    s=sum(b-a for a,b in arcs); g=np.concatenate([(a+b)/2-(b-a)/2*np.cos(np.pi*np.arange(41)/40) for a,b in arcs]); A=basis(N,g); best=0
    for x in np.linspace(0,2*np.pi,60,endpoint=False):
        r=linprog(-basis(N,np.array([x]))[0],A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(g)),bounds=(None,None),method='highs')
        if r.status==0: best=max(best,-r.fun)
    v=best/TN(N,1/np.sin(s/4))
    if v>worst: worst=v; arg=(N,len(arcs),round(s,3))
print('(i) max of LP value / T_N(1/sin(|K|/4)) =',worst,arg,'(discretization may give values slightly above 1 for one arc)')
mn=9; mn2=9; mn3=9
for k in range(200000):
    hL=2+10**rng.uniform(-9,2.5) if rng.random()<.7 else 2*np.pi*int(rng.integers(1,9))*(1+10**rng.uniform(-12,-1)*rng.choice([-1,1])); m=int(np.ceil(hL/2/np.pi)); mn=min(mn,hL/(2*m)); d=rng.random() # delta/L
    Es=min(hL*d/m,2*np.pi); mn2=min(mn2,(4/d)*np.tan(Es/8))
    h3=max(hL,2*np.pi/3); m3=int(np.ceil(h3/2/np.pi)); E3=h3*d/m3; mn3=min(mn3,(4/d)*np.sin(E3/4)/2)
print('(ii) min hL/(2m) =',mn,' min (4L/delta) tan(|E*|/8) with the smallest possible |E*| =',mn2,'; (iii) min (4L/delta) sin(|E*|/4)/2 =',mn3)
# folding: random compact E, measured |E*|
bad=0
for k in range(3000):
    h=rng.uniform(1,40); q=int(rng.integers(1,6)); p=np.sort(rng.random(2*q)); G=np.arange(200001)/200000*2*np.pi; M=np.zeros(len(G)-1,bool); d=0
    for i in range(q):
        a,b=p[2*i]*h,p[2*i+1]*h; d+=(b-a)/h
        for j in range(int(a/2/np.pi),int(b/2/np.pi)+1): lo=max(a-2*np.pi*j,0); hi=min(b-2*np.pi*j,2*np.pi); M[int(np.floor(lo/2/np.pi*200000)):int(np.ceil(hi/2/np.pi*200000))]=True
    if M.mean()*2*np.pi<h*d/np.ceil(h/2/np.pi)-1e-9: bad+=1
print('folding violations',bad)
