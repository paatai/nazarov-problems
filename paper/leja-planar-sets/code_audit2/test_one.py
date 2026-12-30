# Curated by Paata Ivanisvili
# Lemma 3.3 on the square, the equilateral triangle, bent segments: constants c_2, B(x), and the gain c_1 (inf over x in Gamma, y, h)
import numpy as np, sys
from bem import Curve, avlog
class CurveY(Curve):
    def __init__(s,verts,closed,ys,nper=40,ratio=0.6,small=1e-7,mid=14):
        from scipy.linalg import lu_factor, lu_solve
        s.v=np.array(verts,complex);m=len(s.v);A=[];B=[]
        for i in range(m if closed else m-1):
            p,q=s.v[i],s.v[(i+1)%m];L=abs(q-p); pts=[0.,1.]
            for y in ys:
                tt=((y-p)/(q-p)); 
                if abs(tt.imag)<1e-12 and 0<tt.real<1: pts.append(tt.real)
            pts=sorted(pts); t=[0.]
            for a,b in zip(pts[:-1],pts[1:]):
                h=(b-a)/2; k=int(np.ceil(np.log(small/h)/np.log(ratio))); g=h*ratio**np.arange(k,-1,-1)
                # limit the panel size in the middle
                left=np.concatenate([a+g,(b-g[::-1])[1:]]); t+=list(left)+[b]
            t=np.array(t); 
            # split long panels
            w=[t[0]]
            for a,b in zip(t[:-1],t[1:]):
                n=int(np.ceil((b-a)*L/0.02)); w+=list(a+(b-a)*np.arange(1,n+1)/n)
            t=np.array(w); P=p+(q-p)*t; A.append(P[:-1]);B.append(P[1:])
        s.a=np.concatenate(A);s.b=np.concatenate(B);s.c=(s.a+s.b)/2;N=len(s.c);s.N=N
        M=np.zeros((N+1,N+1)); M[:N,:N]=avlog(s.c[:,None],s.a[None],s.b[None]); M[:N,N]=1; M[N,:N]=1
        s.lu=lu_factor(M); r=np.zeros(N+1); r[N]=1; sol=lu_solve(s.lu,r); s.mu=sol[:N]; s.logcap=-sol[N]
def run(name,verts,closed,frac=0.1):
    v=np.array(verts,complex); scale=1/max(abs(a-b) for a in v for b in v); v=v*scale; m=len(v)
    res=[]
    side=(v[0],v[1]) if closed else (v[1],v[2]); p,q=side; L=abs(q-p); e1=(q-p)/L
    other=(v[-1]-v[0])/abs(v[-1]-v[0]) if closed else (v[0]-v[1])/abs(v[0]-v[1])
    ev=(e1+other)/abs(e1+other); vert=p
    # normal pointing away from the angle at the vertex p
    nu=1j*e1
    if (nu*np.conj(ev)).real>0: nu=-nu
    for rho in (0.1,0.03,0.01,1e-3,1e-4):
        y=p+rho*e1; C=CurveY(v,closed,[y],small=min(1e-7,rho*1e-5)); z0=vert-rho*ev; z1=vert-.5*rho*ev
        m0,g0=C.hm(z0); m1,g1=C.hm(z1); X=np.concatenate([C.c,v]); 
        B=C.g(z0)[0]+np.log(abs(X-z0)/abs(X-z1)); Bmin=(B*(rho+abs(X-vert))/rho).min()
        for hh in (frac,frac/4,frac/32):
            h=hh*rho; mp,gp=C.hm(y+h*nu); mm,gm=C.hm(y-h*nu); r=(mp/m0).min()*rho/h; gr=C.g(y+h*nu)[0]/C.g(z0)[0]*rho/h
            c2=min(r,gr)/4; lam=.5*mp+.5*mm-c2*h/rho*(m0-m1); t=abs(X-y)
            pot=C.pot(lam,X); gain=(np.log(t)+.5*np.log1p(h*h/t**2)-pot)*(rho+t)/h; pot0=C.pot(.5*mp+.5*mm,X); gain0=(np.log(t)+.5*np.log1p(h*h/t**2)-pot0)*(rho+t)/h
            res.append((rho,hh,r,gr,c2,Bmin,gain.min(),gain0.min(),lam.min()/abs(lam).max(),lam.sum()))
    print(name,'  scale',scale); print('   rho     h/rho   inf w+/w0*rho/h  g+/g0*rho/h   c2     inf B(rho+|x-v|)/rho   gain c1   gain without change   min mass  total')
    for r in res: print('  %.0e  %.4f   %9.4f       %9.4f   %.4f     %9.4f          %9.5f    %9.6f       %.1e  %.6f'%r)
if __name__=='__main__':
    run('square',[0,1,1+1j,1j],True); run('equilateral triangle',[0,1,.5+np.sqrt(3)/2*1j],True)
    run('bent segment 60 deg',[np.exp(1j*np.pi/3),0,1],False); run('bent segment 120 deg',[np.exp(2j*np.pi/3),0,1],False); run('bent segment 10 deg',[np.exp(1j*np.pi/18),0,1],False)
