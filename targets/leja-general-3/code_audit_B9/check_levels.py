# Curated by Paata Ivanisvili
# From the output of lab_run: (1) level y_t, normalised as in constructor_B9, against the prediction y(lam,S) = -D lam - max log|u_S| while no zero is unvisited;
# (2) at which second visits all zeros with index <= lam+7/4 are visited (claim of Proposition 12 for large M).
import re, numpy as np, sys
def check(setup,run,X,al,M,p,D):
    f=open(setup); h=f.readline().split(); med=float(h[3]); G=int(h[0]); pts=[]; L=[f.readline() for _ in range(G)]; cp=list(map(int,f.readline().split())); z=lambda i: complex(*map(float,L[i].split()[:2]))
    b=np.cos(al/2); t=2*np.arccos(b*np.cos(np.pi*(np.arange(p)+.5)/p)); E=np.exp(1j*t); r=X**(np.arange(M)-M*1.0); vis=[]; dev=[]; ex=[]
    for s in open(run):
        m=re.match(r"second\s+(\d+) t=(\d+) layer\(expected (\d+)\) site layer (\d+) no (\d+).*level y_t ([\d.\-]+) unvisited (\d+) lowest index of unvisited ([\d.]+)",s)
        if not m: continue
        k,tt,le,ls,no=map(int,m.groups()[:5]); y=float(m.group(6))-med+sum(np.log(abs(z(cp[a*p+i]))) for a,i in vis); S=[i for a,i in vis if a==le]; R=[i for i in range(p) if i not in S]; mu=max(sum(np.log(abs(1-E[c]/E[q])) for q in S) for c in R)
        if int(m.group(7))==0: dev.append((k,round(y-(-D*le-mu),2)))
        ex.append(float(m.group(8))>le+1.75); vis.append((ls,no))
    print(run,"| y_t - y(lam,S) when no zero is unvisited:",dev,"| index claim holds at second visits:",[k for k,e in enumerate(ex) if e])
for mode in (0,1,2): check("/tmp/lab1.txt","out_lab_M2_mode%d.txt"%mode,4,1.0,2,8,1.0)
check("/tmp/lab3.txt","out_lab_M3_mode0.txt",4,1.0,3,8,1.0)
