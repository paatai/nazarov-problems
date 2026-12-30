# Curated by Paata Ivanisvili
"""Own test of Proposition 7.2 / Lemma 7.3 (C6): B-hat is built from my own tree (tree_solver.py) as a Legendre transform, then
E/(c phi(sqrt3) T^5) = G(a)+G(b)-2G(m)-2psi is minimized over all pairs a in zone i, b>a, b<a+2/a (grid + local refinement)."""
import numpy as np
from tree_solver import *
from scipy.optimize import minimize
T0=s3-1; zs=[1.122770573915569,.911681063291608,.828953032168515,.805908181495183,.800795211585342]
Gs=[.190178666010,.128879948623,.0946247860933,.0847341510139,.0825371950023,.0820864208146]
zcs=[1.03,.78,.69,.66,.655]; prev=None; T=T0; Z=[];R=[]
for i in range(4):
    z=Zone(T,Gs[i],prev,zcs[i],zs[i]+.012); rho=float(Sc(T).M(1.,1-2*zs[i])); xi=np.linspace(.055,.29 if i==0 else .20,6001); z.tree(xi,6,Gs[i])
    V=np.array([z.val[u] for u in z.val]).max(0); z.V=CubicSpline(xi,V); z.xi=xi; z.rho=rho; z.Tz=T; Z.append(z)
    g1=float(z.GS(rho))/rho**5; pl=z.next(rho,.9955,1.0012); prev=(pl[0],(lambda Y,G=pl[1],c=Gs[i+1]-g1: G(Y)+c),pl[2],pl[3]); T*=rho
# G of B-hat in unit T_i as a function of the coordinate; zones 0..3, beyond coordinate of a_4: B-hat replaced by the lower bound G>=0 (only relevant for b)
def Gz(i,Y):
    z=Z[i]; S=z.S; Y=np.atleast_1d(np.asarray(Y,float)); q=np.linspace(z.xi[0],z.xi[-1],1201)[None,:]
    f=S.lch(q)*S.that(Y)[:,None]-z.V(q); j=np.clip(f.argmax(1),1,1199); q0=q[0]; a=f[np.arange(len(Y)),j-1]; b=f[np.arange(len(Y)),j]; c=f[np.arange(len(Y)),j+1]
    tree=b+np.where(2*b-a-c>0,(c-a)**2/(8*np.maximum(2*b-a-c,1e-300)),0)
    onI=(Y<=z.x.max())&(Y>=z.rho*.9962); GI=np.where(onI,z.GS(np.clip(Y,z.x.min(),z.x.max())),1e9)     # H_{i+1} on dom_1
    # to the left of q_{i+1} the transform is right; on I_{i+1} (exponents below the grid) the function H_{i+1} itself
    lamI=np.where(onI,z.lamS(np.clip(Y,z.x.min(),z.x.max())),9.); xiq=.0926 if i>3 else {0:.153577,1:.122455,2:.10107,3:.09463}[i]
    return np.where(onI&(lamI<xiq),GI,tree)
def G(i,Y):      # coordinate Y in unit T_i, also for points in later zones
    Y=np.atleast_1d(np.asarray(Y,float)); out=np.zeros_like(Y); f=1.; todo=Y>0
    for k in range(i,4):
        r=Z[k].rho; sel=todo&(Y*f>r*.9999) if k<3 else todo&(Y*f>r*.9999); out[sel]=Gz(k,Y[sel]*f)/f**5 if sel.any() else 0; todo=todo&~sel; f=f/r
    return out
psic=lambda T,A,B: ((Phi(s3-T*A)+Phi(s3-T*B))/2-Phi((2*s3-T*(A+B))/np.sqrt(4+T*T*(A-B)**2)))/(ph3*T**5)
for i in range(3):
    S=Z[i].S; T=Z[i].Tz; best=[]
    for Ya in np.linspace(Z[i].rho*1.0005,1.0,161):
        a=s3-T*Ya; bmax=a+2/a; b=np.concatenate([np.linspace(a,s3,400)[1:],np.linspace(s3,min(bmax,a+2*T*1.35*max(Ya,.2)+.0),600)[1:]]); b=b[b<bmax]; Yb=(s3-b)/T
        A=np.full_like(Yb,Ya); m=S.M(A,Yb); ok=m>0; E=np.full_like(Yb,9.); E[ok]=(G(i,np.array([Ya]))[0]+G(i,Yb[ok])-2*G(i,m[ok])-2*psic(T,A[ok],Yb[ok]))
        rY=(Yb<Z[i].rho*.9962)                                    # b beyond r_{i+1}: "far" pairs
        j=np.where(rY,E,9).argmin(); best.append((E[j],Ya,Yb[j],float(m[j]))); jn=np.where(~rY,E,9).argmin()
        if jn>=0 and (~rY).any(): best.append((E[jn],Ya,Yb[jn],float(m[jn])))
    best.sort(); far=[q for q in best if q[2]<Z[i].rho*.9962]
    print("zone",i,"min E near pairs %.2e"%min(q[0] for q in best if q[2]>=Z[i].rho*.9962)," min E far pairs %.3e at (Ya,Yb,m)=(%.4f,%.4f,%.4f)"%far[0], " far pairs with a not within 0.02 of a_i: min E %.3e at Ya=%.3f Yb=%.3f"%min((q[0],q[1],q[2]) for q in far if Z[i].rho*1.06<q[1]<.98))
