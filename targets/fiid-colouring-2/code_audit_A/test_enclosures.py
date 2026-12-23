# Curated by Paata Ivanisvili
# generates random test data for verify.cpp (mode "test") and checks the enclosures with the independent Python implementation
import sys, subprocess, numpy as np; sys.path.insert(0,'/agent/repos/nazarov-problems/targets/fiid-colouring-2/code_audit_A'); from formulas_check import *
rng=np.random.default_rng(1)
for d,q in ((7,3),(10,4)):
    L=open('/tmp/n193aud/par_%d.txt'%d).read().split('\n')[1:101]; F=lambda a,i:(float.fromhex(a[i])+float.fromhex(a[i+1]))/2
    num=[(F(a,1),F(a,3),F(a,5),F(a,7),F(a,9),F(a,11)) for a in (l.split() for l in L)]; c=[int(x)/1000 for x in open('/agent/repos/nazarov-problems/targets/fiid-colouring-2/code_audit_A/thresholds_%d.txt'%d).read().split()]; S=Sys(d,q,c,num); live=np.where(S.H1>1e-300)[0]; live=np.array([k for k in range(S.NC) if not (k<4*S.J and k%4==1 and c[k//4]<=2)])
    worst=0; bad=0; gap=0
    for trial in range(12):
        t=float(np.round(rng.random()**3*2**20)/2**20); ta=t; tb=float(min(1,ta+np.round(rng.random()*.02*2**20)/2**20)); x=rng.random(S.NC)**rng.choice([.3,1,3]); lo=x*(1-.1*rng.random(S.NC)); hi=np.minimum(1,x*(1+.1*rng.random(S.NC))); v=rng.random(S.NC)*10+.1
        with open('/tmp/n193aud/x.txt','w') as f: f.write(' '.join('%.17g' % z for z in [t,ta,tb]+list(x[live])+list(lo[live])+list(hi[live])+list(v[live])))
        o=subprocess.run(['/tmp/n193aud/verify','/tmp/n193aud/par_%d.txt'%d,'test','/tmp/n193aud/x.txt'],capture_output=True,text=True).stdout.split('\n'); A=np.array([list(map(float,l.split())) for l in o if len(l.split())==3])
        g=S.G(x,t)[live]; assert len(A)==len(live),(len(A),len(live)); bad+=np.sum((A[:,0]>g+2e-13*(1+abs(g)))|(A[:,1]<g-2e-13*(1+abs(g)))); worst=max(worst,(A[:,1]-A[:,0]).max())
        for _ in range(3):
            xx=lo+(hi-lo)*rng.random(S.NC); s=ta+(tb-ta)*rng.random(); e=1e-6; Mv=((S.G(xx+e*v,s)-S.G(xx-e*v,s))/(2*e))[live]; bad+=np.sum(Mv>A[:,2]+1e-6*(1+abs(Mv))); gap=max(gap,np.max(Mv/A[:,2]))
    print("d=%d: 12 random points: G inside the enclosures, largest width %.1e; (M v)/(bound on the box) at random points of the boxes <= %.3f; violations %d"%(d,worst,gap,bad))
