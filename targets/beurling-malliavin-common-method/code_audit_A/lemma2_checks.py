# Curated by Paata Ivanisvili
# Independent checks (evidence only) of Lemma 2: random families with |c| <= theta |x_c| over many scales, both signs, clusters of very different sizes.
import numpy as np
rng=np.random.default_rng(17); worst=dict(l1a=0,l1b=0,l2=0,l3=0,l4=9e9)
def fam(e1):
    th=e1/4*rng.uniform(.05,1); n=rng.integers(3,40)
    x=rng.choice([-1,1],n)*10**rng.uniform(.5,9,n); x[:n//3]=x[0]*(1+rng.uniform(-3,3,n//3)*th)       # some clusters close together
    c=np.maximum(abs(x)*th*10**rng.uniform(-4,0,n),1e-3); return x,np.minimum(c,th*abs(x)),th
def lstar(t,x,c,e1):
    t=np.atleast_1d(t)[:,None]; A=2*c*(1+e1*abs(t-x)/c)**-1.5; B=np.where(t*x>0,np.minimum(1,(t/x)**2),0); return (A*B).max(1)
def grid(x,c,extra=()):
    g=[np.concatenate([-np.logspace(-3,12,2500)[::-1],np.logspace(-3,12,2500)])]
    for a,b in zip(x,c): s=b*np.logspace(-3,10,260); g+= [a+s,a-s]
    for a,b in extra: s=b*np.logspace(-3,10,400); g+=[a+s,a-s]
    return np.unique(np.concatenate(g))
for T in range(160):
    e1=float(rng.choice([1/16,.02,.005])); x,c,th=fam(e1); Sg=(c**2/x**2).sum(); de=35*e1**-1.5*Sg
    g=grid(x,c); L=lstar(g,x,c,e1); ell=np.maximum(1,L)
    worst['l1a']=max(worst['l1a'],(ell/np.maximum(1,2*th*abs(g))).max())
    i=rng.integers(0,len(g),4000); j=np.clip(i+rng.integers(1,60,4000),0,len(g)-1); d=abs(g[i]-g[j]); ok=d>1e-9*abs(g[i])
    worst['l1b']=max(worst['l1b'],(abs(ell[i]-ell[j])[ok]/d[ok]).max()/(4*e1))
    w=np.diff(g); m=(g[1:]+g[:-1])/2; f=lambda t:lstar(t,x,c,e1)
    worst['l2']=max(worst['l2'],(w*np.where(abs(m)>1e-3,f(m)/np.where(m==0,1,m)**2,0)).sum()/de)
    for _ in range(4):
        X=float(rng.choice([x[rng.integers(len(x))]*(1+rng.uniform(-2,2)*th),rng.choice([-1,1])*10**rng.uniform(-1,9)])); K=10**rng.uniform(0,6); lx=max(1,f(X)[0])
        gg=grid(x,c,[(X,K*lx)]); mm=(gg[1:]+gg[:-1])/2; ww=np.diff(gg); s=abs(mm-X)>K*lx
        I=(ww[s]*f(mm[s])/(mm[s]-X)**2).sum(); worst['l3']=max(worst['l3'],I/(4*de+320*K**-.4))
    for a,b in zip(x,c):
        t=a+b*np.linspace(-1.5,1.5,31); worst['l4']=min(worst['l4'],(f(t)/b).min())
print("(l1) max l/max{1,2 theta|x|} = %.3f (claim <=1);  Lipschitz constant / (4 eps_1) = %.3f (claim <=1)"%(worst['l1a'],worst['l1b']))
print("(l2) integral/delta = %.3f (claim <=1);  (l3) integral/(4 delta+320 K^-2/5) = %.4f (claim <=1);  (l4) min l_*/|c| = %.3f (claim >=1.6)"%(worst['l2'],worst['l3'],worst['l4']))
