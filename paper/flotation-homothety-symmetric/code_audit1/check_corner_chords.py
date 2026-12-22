"""Lemma 4.1 key fact: in a strictly convex K=-K a point m != 0 of int K is the midpoint of exactly one chord.
Counts chords with midpoint m: zeros in [0,pi) of rho_m(a)-rho_m(a+pi) (radial function about m)."""
import numpy as np
def count(rad,m,n=20001):
    a=np.linspace(0,np.pi,n)[:-1]+1e-5
    d=rad(m,a)-rad(m,a+np.pi); s=np.sign(d); return int(np.sum(s[1:]*s[:-1]<0)+(s[0]*(-s[-1])<0))
def lens(m,a):   # |x-(.5,0)|<=1, |x+(.5,0)|<=1
    u=np.stack([np.cos(a),np.sin(a)],1); r=[]
    for c in ((.5,0),(-.5,0)):
        w=m-np.array(c); b=u@w; r.append(-b+np.sqrt(b*b-(w@w-1)))
    return np.minimum(*r)
def lpb(p):
    def f(m,a):
        u=np.stack([np.cos(a),np.sin(a)],1); lo=np.zeros(len(a)); hi=np.full(len(a),5.)
        for _ in range(60):
            c=(lo+hi)/2; x=m+c[:,None]*u; ins=(np.abs(x)**p).sum(1)<1; lo=np.where(ins,c,lo); hi=np.where(ins,hi,c)
        return lo
    return f
rng=np.random.default_rng(3)
for nm,f,ins in (('lens',lens,lambda x:np.hypot(x[0]-.5,x[1])<.98 and np.hypot(x[0]+.5,x[1])<.98),('l_4',lpb(4.),lambda x:(abs(x)**4).sum()<.95),('l_1.2',lpb(1.2),lambda x:(abs(x)**1.2).sum()<.95)):
    cs=[]; 
    while len(cs)<60:
        m=rng.uniform(-1,1,2)
        if ins(m) and np.linalg.norm(m)>.02: cs.append(count(f,m))
    print(nm,'number of chords with a given midpoint:',sorted(set(cs)))
# corner of the lens: midpoint lambda*p, p=(0,sqrt(3)/2)
print('lens, midpoints on the segment to the corner:',[count(lens,np.array([0,l*np.sqrt(3)/2])) for l in (.1,.3,.5,.7,.9)])
def square(m,a):
    u=np.stack([np.cos(a),np.sin(a)],1); return np.min((np.sign(u)-m)/u,axis=1)
print('square (not strictly convex), midpoint (.5,0):',count(square,np.array([.5,0.])),'(a whole interval of directions has rho(a)=rho(a+pi))')
