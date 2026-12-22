# Curated by Paata Ivanisvili
# continuation of the branch K_2 (fourfold symmetry) of N115 in the amplitude eps: per(K_2)=per(K_1(a)), c fixed
import sys
src=open('pair_aspect3.py').read()
src=src[:src.index("z=np.append(eps*h0,a0)")]
sys.argv=['x','0.003',sys.argv[1],sys.argv[2],sys.argv[3]]
exec(src)
def jac(z):
    a=z[-1]; P,J=per(a,z[:-1],True); da=1e-5
    col=(Out@((per(a+da,z[:-1])-per(a+da,None))-(per(a-da,z[:-1])-per(a-da,None))))/(2*da)
    JJ=np.zeros((len(idx)+1,len(idx)+1)); JJ[:-1,:-1]=Out@J; JJ[:-1,-1]=col; JJ[-1,:-1]=h0/nrm; return JJ
def F(z,eps): return np.append(Out@(per(z[-1],z[:-1])-per(z[-1],None)),(h0@z[:-1])/nrm-eps)
z=np.append(1e-3*h0,a0); eps=1e-3; de=1e-3; prev=None; t1=time.time()
while eps<float(sys.argv[4]) and time.time()-t1<400:
    zz=z.copy(); ok=False
    if prev is not None: zz=z+(z-prev[0])*(eps-prev[1]-0)/(prev[2]) if prev[2]>0 else z
    for it in range(8):
        f=F(zz,eps)
        if not np.isfinite(f).all() or abs(f).max()>1: break
        if abs(f).max()<1e-11: ok=True; break
        zz=zz-np.linalg.solve(jac(zz),f)
    if not ok: de/=2; eps=last+de; 
    else:
        h=np.tensordot(zz[:-1],Bas,1); R=cone(zz[-1])(Zh)[0]*(1+h); Rt=dt(R); Rtt=dt(Rt); N=R*R+2*Rt*Rt-R*Rtt; q=((ell[:,None]*dt(R*ct))**2+dt(R*st)**2)
        sg=np.linalg.slogdet(Out@per(zz[-1],zz[:-1],True)[1])[0]
        print("eps %.5f a %.6f max|h| %.4f min curvature numerator %.4f sign %+d residual at nodes %.1e"%(eps,zz[-1],abs(h).max(),N.min(),sg,abs(per(zz[-1],zz[:-1])-per(zz[-1],None)).max()),flush=True)
        prev=(z,last if prev is not None else 0,eps-(last if prev is not None else 0)); z=zz; last=eps; de=min(de*1.5,.01); eps+=de
    if de<1e-6: print("stopped"); break
