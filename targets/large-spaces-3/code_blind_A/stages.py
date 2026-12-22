# Runs the construction of Lemmas 2, 3 and Proposition 3.1 against several oracles for property (D).
# An oracle returns f with sum|f_j|^2 <= 1 (consistent with ||f|| <= 1 and Bessel) and sum b_j|f_j| >= c; the rest of the mass is put where it hurts.
# In each step B is a SMALL set of bad indices (weight just above v), so that many steps are needed.  Evidence only.
import numpy as np, math
rng=np.random.default_rng(5)
def ph(n,cx): return np.exp(2j*np.pi*rng.random(n)) if cx else rng.choice([-1.,1.],n)
def oracle(kind,b,x,T,c,cx,t):
    m=len(b); B=b>0; f=np.zeros(m,complex if cx else float); u=np.where(x!=0,x/np.maximum(np.abs(x),1e-300),1)
    if kind=='sparse':              # all the mass on a random part of B that carries just c^2 of sum b^2
        idx=rng.permutation(np.flatnonzero(B)); k=np.searchsorted(np.cumsum(b[idx]**2),c*c)+1; S=idx[:k]
        f[S]=b[S]/np.linalg.norm(b[S]); return f*ph(m,cx)
    f=c*b*u                          # exactly c on B, in the direction of x
    out=~B; ax=np.abs(x)
    if kind=='worst': g=np.where(out,np.minimum(ax,np.maximum(T-ax,0)),0)   # here the mean of (T-|x+-h|)^2 grows by exactly |h|^2
    elif kind=='kill': g=np.where(out&(ax<2*T),ax,0)                          # tries to bring settled coordinates back to 0
    else: g=np.where(out,rng.random(m)<5/m,0)*1.                               # junk on few coordinates
    n=np.linalg.norm(g); J=math.sqrt(max(0,1-c*c))
    if n==0: return f
    s=J/n if kind=='few' else min(J/n,1/t)                                    # |h_j| <= g_j for 'worst' and 'kill'
    return f+s*g*(u if kind!='few' else ph(m,cx))*rng.choice([-1.,1.],m)
def run(a,z,c,kind,cx,maxst):
    K=4/c**2; x=z.astype(complex if cx else float).copy(); s=0; cost=0; steps=0; worst=np.inf; frac=0
    while True:
        V=math.exp(-1.5**s)
        assert (a[np.abs(x)<K**-s*a]**2).sum()<=V*(1+1e-12)
        if V<(a.min()*3/(8*math.sqrt(K)))**4: break
        al=K**(-s-1)*a; v=K**(-2*s-2)*math.exp(-1.5**(s+1)); T=K*al; D=lambda y:(np.maximum(T-np.abs(y),0)**2).sum(); D0=D(x); st=0
        while True:
            bad=rng.permutation(np.flatnonzero(np.abs(x)<al)); cs=np.cumsum(al[bad]**2)
            if len(bad)==0 or cs[-1]<=v: break
            bb=bad[:np.searchsorted(cs,v,side='right')+1]; w=(al[bb]**2).sum(); b=np.zeros(len(a)); b[bb]=al[bb]/math.sqrt(w); t=2*math.sqrt(w)/c
            f=oracle(kind,b,x,T,c,cx,t); assert w>v and (np.abs(f)**2).sum()<=1+1e-9 and (b*np.abs(f)).sum()>=c-1e-9
            h=t*f; Dx=D(x); Dp,Dm=D(x+h),D(x-h)
            assert (Dp+Dm)/2<=Dx-K*w+1e-12*(D0+Dx); worst=min(worst,(Dx-(Dp+Dm)/2)/(K*w))
            x=x+h if Dp<=Dm else x-h; st+=t; steps+=1
            if steps>maxst: return None
        assert st<=D0/math.sqrt(K*v)*(1+1e-9)+1e-12; cost+=st; frac=max(frac,st*math.sqrt(K*v)/D0 if D0>0 else 0); s+=1
    l=math.log(16/(3*c)); sg=math.log(K)/math.log(1.5)
    assert cost<=8/(3*c) and (np.abs(x)>=.5*(6*l*np.log(math.e/a))**(-sg)*a).all()
    return s,steps,cost,8/(3*c),worst,frac,(np.abs(x)/a).min()
if __name__=='__main__':
    m=400; j=np.arange(1,m+1.); fam={'flat':np.ones(m),'power':j**-.55,'dyadic':2.**(-np.floor(np.log2(j))/2)}; n=0
    print('oracle  a       z      field  c   stages steps   cost  bound  min mean gain/(Kw)  stage cost/bound  min|x_j|/a_j')
    for c in (1.,.7,.4):
        for kind in ('sparse','worst','kill','few'):
            for an,a in fam.items():
                a=a/np.linalg.norm(a)*math.exp(-.5)
                for zn in ('0','tiny','mixed'):
                    for cx in (False,True):
                        z=ph(m,cx)*{'0':0*j,'tiny':a*rng.random(m)*(c*c/4)**3,'mixed':a*10.**(-8*rng.random(m))}[zn]
                        r=run(a,z,c,kind,cx,60000); n+=1
                        if r is None: print('%-7s %-7s %-6s %-5s %.1f   more than 60000 steps, stopped (all steps correct)'%(kind,an,zn,'C' if cx else 'R',c)); continue
                        print('%-7s %-7s %-6s %-5s %.1f  %3d %6d  %6.3f %6.2f   %8.4f      %8.4f       %.2e'%((kind,an,zn,'C' if cx else 'R',c)+r))
    print('%d runs, all assertions of Lemma 2, Lemma 3 and Proposition 3.1 passed'%n)
