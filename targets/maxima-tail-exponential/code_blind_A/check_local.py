"""Numerical check (not part of the proof) of Lemma 1, Lemma 2 and (2.1) of the report.
V=-|z|^2/2+Re int P ; V_x=-x+Re P, V_y=-y-Im P ; in a frame turned by th: P -> e^{i th}P(e^{i th} zeta)."""
import numpy as np
TAU=60.0
def lam(z):
    z=np.asarray(z,complex); out=np.empty_like(z); a=z.real<=0
    out[a]=np.log1p(np.exp(z[a])); b=~a; out[b]=z[b]+np.log1p(np.exp(-z[b])); return out
p=lambda s:2*lam(s-TAU)-lam(s-2*TAU)
T=lambda z:1/(z*z+400)
def P(z,ty):
    ths=types[ty]; r=-T(z)
    if ty=='leaf': return r+z
    if ty!='root': r=r-lam(-z)
    for t in ths: r=r+np.exp(-1j*t)*p(np.exp(-1j*t)*z)
    return r
def grad(zeta,th,ty):
    q=np.exp(1j*th)*P(np.exp(1j*th)*zeta,ty); return -zeta.real+q.real,-zeta.imag-q.imag
d=np.pi/180
types={'Y':[60*d,-60*d],'bend+':[30*d],'bend-':[-30*d],'leaf':[],'root':[0.0]}
def main():
    OK=[]
    def rep(name,val,cond):
        OK.append(bool(cond)); print(f"{name:66s} {val:12.4e} {'ok' if cond else 'FAIL'}")
    def grid(a,b): X,Y=np.meshgrid(a,b); return X+1j*Y
    for ty in('Y','bend+','bend-','leaf'):
        x=np.concatenate([np.linspace(-600,-10,4000),np.linspace(-10,0.4,2001)]); z=grid(x,np.linspace(-1,1,81))
        vx,vy=grad(z,0,ty); X,Y=z.real,z.imag
        rep(ty+' (1) trunk: max of V_x(x^2+400), must be <= -1/4',(vx*(X**2+400)).max(),(vx*(X**2+400)<=-.25).all())
        rep(ty+' (1) trunk: max of V_y sgn y+|y|, must be <= 0.01',(vy*np.sign(Y)+abs(Y)).max(),(vy*np.sign(Y)+abs(Y)<=.01).all())
        for th in types[ty]:
            e=np.exp(1j*th); n=f'{ty} child {th/d:4.0f}: '
            xi=np.concatenate([np.linspace(0,12,6001),np.linspace(12,600,20001)])
            for s in(.75,-.75):
                z=xi+1j*s; _,ve=grad(z,th,ty); w=e*z; out=~((w.real<.4)&(abs(w.imag)<1))
                rep(n+f'(2) side eta={s}: max, must be <= -0.1',(np.sign(s)*ve[out]).max(),(np.sign(s)*ve[out]<=-.1).all())
            z0=1j*np.linspace(-.75,.75,301); w=e*z0; c=(w.real<.4)&(abs(w.imag)<1)
            for t in types[ty]:
                if t!=th: q=np.exp(-1j*t)*w; c|=(q.real>0)&(abs(q.imag)<.75)
            rep(n+'(2) start line covered',0,c.all())
            z=grid(np.linspace(0,50,5001),np.linspace(-.75,.75,121)); vxi,_=grad(z,th,ty); vx,_=grad(e*z,0,ty)
            rep(n+'(3) xi<=50: max of min(V_x+0.1,V_xi+1), must be <= 0',np.minimum(vx+.1,vxi+1).max(),(np.minimum(vx+.1,vxi+1)<=0).all())
            ax,_=grad(np.linspace(1e-6,600,60001)+0j,th,ty); rep(n+'(3) axis: V_xi<0',ax.max(),(ax<0).all())
    for ty in('Y','bend+','bend-','root'):
        for th in types[ty]:
            z=grid(np.linspace(50,900,8501),np.linspace(-1,1,81)); vxi,ve=grad(z,th,ty); n=f'{ty} child {th/d:4.0f}: '
            rep(n+'(3) xi>=50: max of V_xi(xi^2+400), must be <= -1/10',(vxi*(z.real**2+400)).max(),(vxi*(z.real**2+400)<=-.1).all())
            g=ve*np.sign(z.imag)+abs(z.imag); rep(n+'(3) xi>=50: max of V_eta sgn eta+|eta|, <= 0.01',g.max(),(g<=.01).all())
    z=grid(np.linspace(0,50,5001),np.linspace(-.75,.75,121)); a,b=grad(z,0,'root'); g=np.hypot(a+z.real,b+z.imag); rep('root (4) |grad V+z| on the strip, xi<=50',g.max(),g.max()<=.01)
    z=grid(np.linspace(-1,1,401),np.linspace(-1,1,401)); z=z[abs(z)<=1]; a,b=grad(z,0,'root'); g=np.hypot(a+z.real,b+z.imag); rep('root (4) |grad V+z| on |z|<=1',g.max(),g.max()<=.01)
    # slope functions, wide domains, and (2.1) on whole edges
    def R(z,th,ty): q=np.exp(1j*th)*P(np.exp(1j*th)*z,ty); return z-q
    E=lambda s:-2*np.log1p(np.exp(TAU-s))+np.log1p(np.exp(2*TAU-s))
    def Rw(z,th,ty):
        r=E(z)+np.exp(1j*th)*T(np.exp(1j*th)*z)
        if ty!='root': r=r+np.exp(1j*th)*np.log1p(np.exp(-np.exp(1j*th)*z))
        for t in types[ty]:
            if t!=th: u=np.exp(1j*(th-t)); s=u*z; r=r-u*(2*np.log1p(np.exp(s-TAU))-np.log1p(np.exp(s-2*TAU)))
        return r
    def Qw(z,ty):
        r=T(z)
        if ty!='leaf': r=r+np.log1p(np.exp(z))
        for t in types[ty]: u=np.exp(-1j*t); s=u*z; r=r-u*(2*np.log1p(np.exp(s-TAU))-np.log1p(np.exp(s-2*TAU)))
        return r
    xi=np.linspace(190,20000,60001); f=np.linspace(-1,1,41); X,Fr=np.meshgrid(xi,f); Z=X+1j*Fr*(1.5+(X-180)/20)
    for ty in('Y','bend+','bend-','root'):
        for th in types[ty]: v=abs(Rw(Z,th,ty)); rep(f'{ty} child {th/d:4.0f}: Lemma 2, max |R||zeta|^2 on the wide domain',(v*abs(Z)**2).max(),v.max()<=1e-4)
    for ty in('Y','bend+','bend-','leaf'): v=abs(Qw(-Z.conj(),ty)); rep(ty+': Lemma 2, max |Q||z|^2 on the wide domain',(v*abs(Z)**2).max(),v.max()<=1e-4)
    L=1.0e4
    for a,th in[('Y',60*d),('bend+',30*d),('bend-',-30*d),('root',0.0)]:
        for b in('Y','bend+','leaf'):
            xi=np.concatenate([np.linspace(190,1000,3001),np.linspace(1000,L-1000,3001),np.linspace(L-1000,L-190,3001)]); z=grid(xi,np.linspace(-1,1,41))
            s=Rw(z,th,a)+Qw(z-L,b); de=np.minimum(z.real,L-z.real); m=(-s.real*(1+de)**2).max(); g=((-2*z.imag+s.imag)*np.sign(z.imag)+abs(z.imag)).max()
            rep(f'edge {a}->{b}: (2.1) max V_xi(1+d)^2; second bound {g:9.2e}',m,m<-.1 and g<=.02)
    print('ALL OK' if all(OK) else 'SOME FAIL')
if __name__=='__main__': main()
