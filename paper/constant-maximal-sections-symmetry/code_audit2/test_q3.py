# Curated by Paata Ivanisvili. Attempt to refute (Q3) and (Q1) for SO(3): W by quadrature over w = g^T-row on S^2 (own code).
# For fixed v = middle vector: X = a + R cos(chi), Y = b + S cos(chi+phase); average over chi exactly, over v on a graded grid near e_2.
import numpy as np
r2,r6=np.sqrt(2),np.sqrt(6); dg=lambda t: np.cos(t)*np.array([1,0,-1])/r2+np.sin(t)*np.array([-1,2,-1])/r6
gx,gw=np.polynomial.legendre.leggauss(14)
def panels(e):
    x=[];w=[]
    for a,b in zip(e[:-1],e[1:]): x.append((b-a)/2*gx+(a+b)/2); w.append((b-a)/2*gw)
    return np.concatenate(x),np.concatenate(w)
# v in the octant; variables: v2 = 1-s, s graded at 0; angle phi in [0,pi/2] with panels
s,ws=panels(np.concatenate([[0],np.geomspace(1e-6,1,24)])); ph,wp=panels(np.linspace(0,np.pi/2,15))
S,P=np.meshgrid(s,ph,indexing='ij'); WW=np.outer(ws,wp)/(np.pi/2); V2=1-S; rr=np.sqrt(np.maximum(1-V2**2,0)); V=np.stack([rr*np.cos(P),V2,rr*np.sin(P)])
def quad(d): # invariants of the form diag(d) on the plane v^perp, relative to a fixed orthonormal frame (p1,p2)
    p1=np.stack([np.sin(P),0*P,-np.cos(P)]); p2=np.stack([V2*np.cos(P),-rr,V2*np.sin(P)])
    f=lambda x,y: sum(d[i]*x[i]*y[i] for i in range(3)); return f(p1,p1),f(p2,p2),f(p1,p2),f(V,V)
def W(th,tp,eps,tau):
    x,n=quad(dg(th)),quad(dg(tp)); c,sn=np.cos(eps)/r2,2*np.sin(eps)/r6
    # g.u = c(v1v1^T-v3v3^T)+ (sn)(3/2 vv^T -1/2): <x,.> = c*[(x11-x22)cos2b+2x12 sin2b] + 1.5*sn*x(v,v)
    ax,Ax,Bx=1.5*sn*x[3],c*(x[0]-x[1]),2*c*x[2]; an,An,Bn=1.5*sn*n[3],c*(n[0]-n[1]),2*c*n[2]
    R=np.hypot(Ax,Bx)+1e-300; Rn=np.hypot(An,Bn)+1e-300; co=(Ax*An+Bx*Bn)/R
    t=np.clip(-an/Rn,-1,1); Yp=(an*np.arccos(t)+Rn*np.sqrt(1-t*t))/np.pi
    t=np.arccos(np.clip((tau-ax)/R,-1,1)); Y1=(an*t+co*np.sin(t))/np.pi
    return float((WW*(Yp-Y1)).sum())
print('normalization',flush=True) if False else print('normalization',WW.sum(),' W(th,th;0,0)=%.2e'%W(.2,.2,0,0))
for k in (0.2,0.1,0.05,0.025,0.0125):
    th=np.pi/6-k; worst=0; pos=9
    for tp in np.linspace(-np.pi/6,np.pi/6,7):
        w0=W(th,tp,0,0)
        for rho in np.geomspace(k/3,0.8,9):
            for ang in np.linspace(0,np.pi,9)[:-1]:
                e,t=rho*np.cos(ang),rho*np.sin(ang)
                for tt in (t,-t):
                    if abs(e)<=.5: worst=min(worst,(W(th,tp,e,tt)-w0)/rho**2)
    print('kappa %.3f  min (W-W0)/rho^2 = %.4f   times kappa^1.5: %.4f   times kappa: %.4f'%(k,worst,worst*k**1.5,worst*k),flush=True)
