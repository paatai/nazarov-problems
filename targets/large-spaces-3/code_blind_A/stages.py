# Runs the construction of Lemmas 2, 3 and Proposition 3.1 against several oracles for property (D).
# The oracle knows only: sum|f_j|^2<=1 (so ||f||<=1 is consistent with Bessel) and sum b_j|f_j|>=c.  Evidence only.
import numpy as np, math
rng=np.random.default_rng(5)
def ph(n,cx): return np.exp(2j*np.pi*rng.random(n)) if cx else rng.choice([-1.,1.],n)
def oracle(kind,b,x,T,c,cx):
    m=len(b); B=b>0; f=np.zeros(m,complex if cx else float)
    if kind=='sparse':              # mass on a random part of B that carries just c^2 of sum b^2
        idx=rng.permutation(np.flatnonzero(B)); k=np.searchsorted(np.cumsum(b[idx]**2),c*c)+1; S=idx[:k]
        f[S]=b[S]/np.linalg.norm(b[S]); return f*ph(m,cx)
    f=c*b*ph(m,cx)                   # exactly c on B, the rest of the mass is junk
    if kind=='far':  g=np.where(B,0,rng.random(m))
    elif kind=='close': g=np.where(B,0,(np.abs(x)<2*T)*np.abs(x))    # junk of the size of x_j on coordinates that are just settled
    else: g=np.where(B,0,(rng.random(m)<3/m)*1.)   # junk on few coordinates
    n=np.linalg.norm(g)
    return f+(math.sqrt(max(0,1-c*c))*g/n*ph(m,cx) if n>0 else 0)
def run(a,z,c,kind,cx):
    K=4/c**2; a=a/np.linalg.norm(a)*math.exp(-.5); x=z.astype(complex if cx else float).copy(); s=0; cost=0; steps=0; worst=np.inf
    while True:
        V=math.exp(-1.5**s)
        assert (a[np.abs(x)<K**-s*a]**2).sum()<=V*(1+1e-12)
        if V<(a.min()*3/(8*math.sqrt(K)))**4: break
        al=K**(-s-1)*a; v=K**(-2*s-2)*math.exp(-1.5**(s+1)); D=lambda y:(np.maximum(K*al-np.abs(y),0)**2).sum(); D0=D(x); st=0
        while True:
            B=np.abs(x)<al; w=(al[B]**2).sum()
            if w<=v: break
            b=np.where(B,al,0)/math.sqrt(w); f=oracle(kind,b,x,K*al,c,cx)
            assert (np.abs(f)**2).sum()<=1+1e-9 and (b*np.abs(f)).sum()>=c-1e-9
            h=2*math.sqrt(w)/c*f; Dx=D(x); Dp,Dm=D(x+h),D(x-h); new=min(Dp,Dm)
            assert new<=Dx-K*w+1e-12*(1+Dx), (Dx,new,K*w); worst=min(worst,(Dx-new)/(K*w))
            x=x+h if Dp<=Dm else x-h; st+=2*math.sqrt(w)/c; steps+=1
        assert st<=D0/math.sqrt(K*v)*(1+1e-9)+1e-12; cost+=st; s+=1
    l=math.log(16/(3*c)); sg=math.log(K)/math.log(1.5)
    low=.5*(6*l*np.log(math.e/a))**(-sg)*a
    assert cost<=8/(3*c) and (np.abs(x)>=low).all()
    return s,steps,cost,8/(3*c),worst,(np.abs(x)/a).min()
m=3000; j=np.arange(1,m+1.)
fam={'flat':np.ones(m),'power':j**-.55,'dyadic':2.**(-np.floor(np.log2(j))/2)}
print('kind    a       z      field  c    stages steps  cost  bound  min gain/(Kw)  min|x_j|/a_j')
for c in (1.,.6,.3):
    for kind in ('sparse','far','close','few'):
        for an,a in fam.items():
            for zn in ('0','small','one'):
                for cx in (False,True):
                    aa=a/np.linalg.norm(a)*math.exp(-.5)
                    z=ph(m,cx)*{'0':0*j,'small':aa*rng.random(m)*2,'one':rng.random(m)}[zn]
                    r=run(a,z,c,kind,cx)
                    if cx==(zn=='small'): print('%-7s %-7s %-6s %-5s %.1f  %3d %6d  %6.3f %6.2f   %8.3f    %.2e'%((kind,an,zn,'C' if cx else 'R',c)+r))
print('all assertions of Lemma 2, Lemma 3 and Proposition 3.1 passed')
