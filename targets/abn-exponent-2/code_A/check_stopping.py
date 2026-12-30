# Curated by Paata Ivanisvili
# Check of Lemma 6 / 6': v = sup_tau E int_0^tau (alpha 1_G - beta 1_{G^c}) dt for the Cauchy process, solved as an obstacle problem
# (v >= 0, Lambda v >= f, equality where v > 0) by policy iteration on a grid; compare max v with ((alpha+beta)/2pi) gamma(alpha/(alpha+beta)) |G|.
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
gam=lambda q:2*np.arctanh(np.sin(np.pi*q/2))
def lam_uniform(N,dx):
    k=np.arange(N); w=np.zeros(N); w[1:]=1/(k[1:]-.5)-1/(k[1:]+.5); w/=np.pi*dx
    # second-order correction of the local part, as in lp_fine.py: (w_cell/2pi) f''
    w[1]+=1/(2*np.pi*dx); diag=2/(np.pi*dx*.5)+1/(np.pi*dx)
    i=np.arange(N); L=-w[np.abs(i[:,None]-i[None,:])]; L[i,i]=diag; return L
def value(G,alpha,beta,X,dx):
    N=int(round(2*X/dx)); x=-X+dx*(np.arange(N)+.5); L=lam_uniform(N,dx); inG=np.zeros(N,bool)
    for a,b in G: inG|=(x>a)&(x<b)
    f=np.where(inG,alpha,-beta); act=inG.copy()
    for it in range(200):
        v=np.zeros(N); ii=np.where(act)[0]; v[ii]=np.linalg.solve(L[np.ix_(ii,ii)],f[ii])
        new=np.where(act,v>0,(L @ v-f)<0)
        if (new==act).all(): break
        act=new
    return v.max(), v.min(), it, act.sum()*dx, inG.sum()*dx
rng=np.random.default_rng(5)
for name,al,be in (("U' h=.25",np.pi,2*np.pi*.25),("U' h=.06",np.pi,2*np.pi*.06),("G h/s=.5",np.pi,np.pi*.5),("G h/s=.05",np.pi,np.pi*.05)):
    B=(al+be)/(2*np.pi)*gam(al/(al+be))
    for dx in (.04,.02):
        r=[value([(-.5,.5)],al,be,8.,dx)]
        print(name,"dx",dx,"| interval |G|=1: v_max %.4f, formula %.4f, ratio %.4f, continuation length %.2f"%(r[0][0],B,r[0][0]/B,r[0][3]),flush=True)
    worst=(0,None)
    for t in range(25):
        n=int(rng.integers(2,6)); l=rng.uniform(.05,1,n); l/=l.sum(); g=rng.uniform(.01,.8,n-1)*rng.choice([1,.15],n-1); G=[];p=0.
        for k in range(n): G.append((p,p+l[k])); p+=l[k]+(g[k] if k<n-1 else 0)
        G=[(a-p/2,b-p/2) for a,b in G]; m,mn,it,al_,g_=value(G,al,be,8.,.02); worst=max(worst,(m/(B*g_),n))
    print("   25 random unions with |G|=1: largest ratio max v/(formula |G|) = %.4f (n=%s)"%worst,flush=True)
