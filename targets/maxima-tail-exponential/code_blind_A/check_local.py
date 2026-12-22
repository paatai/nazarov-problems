"""Numerical check (not part of the proof) of the sign conditions (L1)-(L5) for the local models.
V=-|z|^2/2+Re int P ; V_x=-x+Re P, V_y=-y-Im P ; in a frame turned by th: P -> e^{i th}P(e^{i th} zeta)."""
import numpy as np
TAU=60.0
def lam(z):
    z=np.asarray(z,complex); out=np.empty_like(z); a=z.real<=0
    out[a]=np.log1p(np.exp(z[a])); b=~a; out[b]=z[b]+np.log1p(np.exp(-z[b])); return out
p=lambda s:2*lam(s-TAU)-lam(s-2*TAU)
T=lambda z:1/(z*z+400)
def P(z,ths,root=False):
    r=-T(z)
    if not root: r=r-lam(-z)
    for t in ths: r=r+np.exp(-1j*t)*p(np.exp(-1j*t)*z)
    return r
def grad(zeta,th,ths,root=False):
    """(V_xi,V_eta) in the frame zeta=e^{-i th} z"""
    q=np.exp(1j*th)*P(np.exp(1j*th)*zeta,ths,root); return -zeta.real+q.real,-zeta.imag-q.imag
d=np.pi/180
types={'Y':[60*d,-60*d],'bend+':[30*d],'bend-':[-30*d]}
ok=True
def rep(name,val,cond):
    global ok; ok&=bool(cond); print(f"{name:58s} {val:12.4e} {'ok' if cond else 'FAIL'}")
for nm,ths in types.items():
    x=np.concatenate([np.linspace(-400,-10,3000),np.linspace(-10,0.4,2000)]); y=np.linspace(-1,1,81)
    X,Y=np.meshgrid(x,y); z=X+1j*Y; vx,vy=grad(z,0,ths)
    rep(nm+' trunk: max V_x*(x^2+400) <0',(vx*(X**2+400)).max(),(vx<0).all())
    for s in(1,-1):
        vx,vy=grad(x+1j*s,0,ths); rep(nm+f' trunk side y={s}: max s*V_y <0',(s*vy).max(),(s*vy<0).all())
    for th in ths:
        xi=np.concatenate([np.linspace(0,12,6001),np.linspace(12,600,20001)]); e=np.exp(1j*th)
        other=[t for t in ths if t!=th]
        def covered(z):
            c=(z.real<0.4)&(abs(z.imag)<1)
            for t in other:
                q=np.exp(-1j*t)*z; c|=(q.real>0)&(abs(q.imag)<.75)
            return c
        for s in(.75,-.75):
            z=xi+1j*s; vxi,ve=grad(z,th,ths); m=~covered(e*z)
            rep(nm+f' child {th/d:4.0f} side eta={s}: max',(np.sign(s)*ve[m]).max(),(np.sign(s)*ve[m]<0).all())
        eta=np.linspace(-.75,.75,61); XI,ET=np.meshgrid(xi,eta); z=XI+1j*ET; vxi,ve=grad(z,th,ths)
        w=e*z; vx,_=grad(w,0,ths); good=(vxi<0)|((abs(w.imag)<=np.pi/2)&(vx<0))
        rep(nm+f' child {th/d:4.0f}: no critical point',float((~good).sum()),good.all())
        far=XI>=50; rep(nm+f' child {th/d:4.0f}: max V_xi*(xi^2+400), xi>=50',(vxi*(XI**2+400))[far].max(),(vxi[far]<0).all())
        z0=1j*eta*1.0; rep(nm+f' child {th/d:4.0f}: start xi=0 covered',0,covered(e*z0).all())
# root
xi=np.linspace(0.1,600,40001); eta=np.linspace(-.75,.75,31); XI,ET=np.meshgrid(xi,eta); vxi,ve=grad(XI+1j*ET,0,[0.0],True)
rep('root: V_xi<0 for xi>=0.1',(vxi*(XI**2+400)).max(),(vxi<0).all())
for s in(.75,-.75):
    _,ve=grad(xi+1j*s,0,[0.0],True); rep(f'root side eta={s}',(np.sign(s)*ve).max(),(np.sign(s)*ve<0).all())
t=np.linspace(0,2*np.pi,2001); z=.75*np.exp(1j*t); a,b=grad(z,0,[0.0],True); rep('root circle: outward derivative',(a*np.cos(t)+b*np.sin(t)).max(),((a*np.cos(t)+b*np.sin(t))<0).all())
print('ALL OK' if ok else 'SOME FAIL')
