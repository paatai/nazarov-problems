# Curated by Paata Ivanisvili
# as crit.py, but with the harmonic measure w_b of C\E at b=0; criticality: d/db G(b) = -1, G = log|p| - (harmonic extension of log|p| from E)
import numpy as np, sys
from crit import *
import crit
def wmap(t,a):
    z=(2*t-1-a)/(1-a); return z+np.sign(z)*np.sqrt(np.maximum(z*z-1,0))
def g0(t,a,z=0.0):
    w=wmap(t,a); w0=wmap(np.array(z),a); return np.log(np.abs((1-w*w0)/(w-w0)))
def buildb(a,s,**kw):
    P=build(a,s,**kw); t=P['t']; n=P['n']; d=P['d']
    w0=float(wmap(np.array(0.0),a)); ginf=np.log(abs(w0))
    out=(t<a-1e-15)|(t>1+1e-15)
    e=1e-4*a
    Kb=np.zeros(n); dK=np.zeros(n)
    def KK(x,z): 
        r=np.log(abs(float(wmap(np.array(z),a))))-np.where((x>a)&(x<1),0,g0(np.where((x>a)&(x<1),2.0,x),a,z)); return r
    for j in range(n):
        lo,hi=t[j],t[j+1]
        if lo>=a-1e-15 and hi<=1+1e-15: Kb[j]=ginf; dK[j]=(np.log(abs(float(wmap(np.array(e),a))))-np.log(abs(float(wmap(np.array(-e),a)))))/(2*e); continue
        x=(lo+hi)/2+d[j]/2*gx; w=gw/2
        if abs(lo-1)<1e-15: u=(gx+1)/2; x=lo+d[j]*u**2; w=gw/2*2*u
        elif abs(hi-a)<1e-15: u=(gx+1)/2; x=hi-d[j]*u**2; w=gw/2*2*u
        if lo<0<hi:   # cell around 0: -g(0,t) ~ log|t| ; subtract
            f=lambda u:u*np.log(np.abs(u))-u if u!=0 else 0
            Kb[j]=(f(hi)-f(lo))/d[j]+(w*(KK(x,0.0)-np.log(np.abs(x)))).sum()
            h=1e-3*(hi-lo)
            def val(z):
                return ((f(hi-z)-f(lo-z))/d[j]+(w*(KK(x,z)-np.log(np.abs(x-z)))).sum())
            dK[j]=(val(h)-val(-h))/(2*h)
        else:
            Kb[j]=(w*KK(x,0.0)).sum(); h=min(1e-3*min(abs(lo) if lo!=0 else 1,abs(hi) if hi!=0 else 1),1e-3*a)
            dK[j]=((w*KK(x,h)).sum()-(w*KK(x,-h)).sum())/(2*h)
    th=np.arccos(np.clip((2*P['xm']-1-a)/(1-a),-1,1)); dn=(w0*w0-1)/(1+w0*w0-2*w0*np.cos(th)); P['wm']=dn/dn.sum(); P['Kb']=Kb; P['dK']=dK; P['ginf']=ginf
    return P
def evb(P,dS):
    s=P['s']; h=P['A'] @ dS; om=s/2/np.pi+dS[P['iE']]/P['d'][P['iE']]; B=np.pi*om+s/2; q=h*h+B*B
    F0=P['A0'] @ dS; D=P['Kb'] @ dS; c=(P['wm']*np.log(q)/2).sum()-0.5*np.log(F0**2+s*s/4)
    g=(P['wm']*h/q) @ P['A']; g[P['iE']]+=P['wm']*B/q*np.pi/P['d'][P['iE']]; g-=F0/(F0*F0+s*s/4)*P['A0']
    return D,c,F0,g
def runb(P,mode='eq',iters=80,rng=None,extra=None):
    n=P['n']; s=P['s']; d=P['d']; bg=s/2/np.pi; N=n+1; iv=N+2
    G=lil_matrix((n,iv)); Diff=lil_matrix((n,iv)); up=lil_matrix((2*N,iv)); hu=np.zeros(2*N)
    for j in range(n): G[j,j]=1; G[j,j+1]=-1; Diff[j,j]=-1; Diff[j,j+1]=1
    for j in range(N): up[j,j]=1; up[j,N]=-1; hu[j]=1; up[N+j,j]=-1; up[N+j,N]=1
    G=csr_matrix(G); Diff=csr_matrix(Diff); up=csr_matrix(up)
    def lp(c_lin,c_val,dS0,rad,ob=None):
        rows=[G,up]; h=[bg*d,hu]
        r1=(csr_matrix(-(P['Kb'][None,:])) @ Diff).tolil(); r1[0,N+1]=1; rows.append(csr_matrix(r1)); h.append([0.0])
        if c_lin is not None:
            r2=(csr_matrix(-(c_lin[None,:])) @ Diff).tolil(); r2[0,N+1]=1; rows.append(csr_matrix(r2)); h.append([c_val-c_lin @ dS0])
        if rad is not None: rows+=[Diff,-Diff]; h+=[dS0+rad,-dS0+rad]
        Aeq=beq=None
        if mode=='eq': Aeq=csr_matrix(P['dK'][None,:]) @ Diff; beq=[-1.0]
        o=np.zeros(iv); o[N+1]=-1
        if ob is not None: o=np.zeros(iv); o[:]=-(csr_matrix(ob[None,:]) @ Diff).toarray()[0]
        bn=[(None,None)]*iv; bn[0]=(0,0)
        if ob is not None: bn[N+1]=(-50,50)
        return linprog(o,A_ub=vstack(rows),b_ub=np.concatenate(h),A_eq=Aeq,b_eq=beq,bounds=bn,method='highs')
    r=lp(None,None,None,None)
    if r.status!=0: return None
    D0=P['Kb'] @ np.diff(r.x[:N]); starts=[np.diff(r.x[:N])]
    if rng is not None:
        for _ in range(4):
            w=np.cumsum(rng.normal(size=n)*np.sqrt(np.minimum(d,0.3))); rr=lp(None,None,None,None,ob=P['Kb']*rng.random()+w*rng.random())
            if rr.status==0: starts.append(np.diff(rr.x[:N]))
    best=None
    for dS in starts:
        D,c,F0,g=evb(P,dS); cur=min(D,c); rad=0.2
        for k in range(iters):
            r=lp(g,c,dS,rad)
            if r.status!=0: rad/=2; continue
            dn=np.diff(r.x[:N]); Dn,cn,Fn,gn=evb(P,dn)
            if min(Dn,cn)>cur+1e-9: dS=dn; D,c,F0,g=Dn,cn,Fn,gn; cur=min(D,c); rad=min(rad*1.5,.5)
            else: rad/=2.5
            if rad<1e-7: break
        if best is None or cur>best[0]: best=(cur,D,c,F0,dS.copy())
    return D0,best
if __name__=="__main__":
    a=float(sys.argv[1]); rng=np.random.default_rng(1)
    for s in [float(x) for x in sys.argv[2].split(',')]:
        P=buildb(a,s); l4=np.log(4/(1-a))
        for mode in ['none','eq']:
            out=runb(P,mode=mode,rng=rng)
            if out is None: print(a,s,mode,'infeasible'); continue
            D0,b=out; print(f"delta={1-a:.3f} s={s:6.3f} {mode:5s} g-log4/d={P['ginf']-l4:+.4f} LP D: {D0-l4:+.4f}  joint min(D,cost): {b[0]-l4:+.4f}  (D {b[1]-l4:+.4f}, cost {b[2]-l4:+.4f}, -Q(b)={-b[3]:.3f}, -G'={-(P['dK'] @ b[4]):.3f})",flush=True)
