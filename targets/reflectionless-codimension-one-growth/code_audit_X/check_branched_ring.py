# Curated by Paata Ivanisvili
# Test of (2.7), (2.2)/Weiss monotonicity and (2.9) on a genuinely branched non-flat solution in R^3:
# oblate spheroidal coordinates rho^2=(1+s^2)(1-t^2), z=s t, s>=0,
# V = arctan s + (1/2) P2(t) [(3 s^2+1) arctan s + 3 s]  (Z_2-harmonic, branched along the unit circle, V=-Re(s+it)^3+... there),
# u=|V|.  supp mu = unit disc + two surfaces of revolution meeting it along the circle at 120 degrees;
# the density vanishes like dist^{1/2} at the circle (no lower mass bound there), |grad u| ~ |x| at infinity.
import numpy as np
def st(x):
    r2=x[0]**2+x[1]**2+x[2]**2; q=r2-1; D=np.sqrt(q*q+4*x[2]**2)
    s=np.sqrt(np.where(q>0,(q+D)/2,2*x[2]**2/np.maximum(D-q,1e-300))); t=np.sqrt(np.maximum(s*s-q,0))*np.where(x[2]>=0,1,-1)
    return s,t
def V_grad(x):
    s,t=st(x); A=np.arctan(s); P=(3*t*t-1)/2; B=(3*s*s+1)*A+3*s
    V=A+P*B/2; Vs=1/(1+s*s)+P/2*(6*s*A+(3*s*s+1)/(1+s*s)+3); Vt=1.5*t*B
    N=s*s+t*t+1e-300
    # ds=(s(x dx+y dy+z dz)+t dz)/N, dt=(s dz-t(x dx+y dy+z dz))/N
    a=(Vs*s-Vt*t)/N; b=(Vs*t+Vt*s)/N
    return V,[a*x[0],a*x[1],a*x[2]+b]
def uF(x):
    V,g=V_grad(x); sg=np.where(V>=0,1.,-1.); return np.abs(V),[sg*c for c in g]
def sphere(n):
    ct,w=np.polynomial.legendre.leggauss(n); ph=(np.arange(2*n)+.5)*np.pi/n
    CT,PH=np.meshgrid(ct,ph,indexing='ij'); ST=np.sqrt(1-CT**2)
    return [ST*np.cos(PH),ST*np.sin(PH),CT], w[:,None]*np.pi/n
NU,WW=sphere(500); NB,WB=sphere(90); RG,WR=np.polynomial.legendre.leggauss(60)
def pt(z,r,nu): return [z[i]+r*nu[i] for i in range(3)]
def test(z,e,rho):
    z=np.array(z,float); e=np.array(e,float)/np.linalg.norm(e); uz=float(uF([np.array([c]) for c in z])[0][0])
    u,F=uF(pt(z,rho,NU)); ut=u-uz; nh=sum(e[i]*NU[i] for i in range(3)); Fe=sum(e[i]*F[i] for i in range(3)); Fn=sum(NU[i]*F[i] for i in range(3))
    F2=sum(f*f for f in F); Fp2=F2-Fe**2; Fpn=Fn-Fe*nh; psi=ut-rho*nh*Fe; I=lambda f: float(np.sum(WW*f))*rho**2
    tilt=dirr=0.
    for r,w in zip((RG+1)/2*rho,WR/2*rho):
        _,G=uF(pt(z,r,NB)); g2=sum(f*f for f in G); ge=sum(e[i]*G[i] for i in range(3)); tilt+=w*r*r*float(np.sum(WB*(g2-ge**2))); dirr+=w*r*r*float(np.sum(WB*g2))
    M=-uz*I(Fn); W=dirr-I(ut**2)/rho       # M = omega_d int u~ dmu, u=0 on the support
    L=2*tilt+2*M+W+I(psi**2)/rho; R=I(rho*Fp2*nh**2+2*psi*Fpn)
    return L,R,tilt,M,W/rho**3
if __name__=='__main__':
    # sanity: harmonic, by finite differences at random points
    rng=np.random.default_rng(1); p=rng.normal(size=(3,6)); h=1e-3
    lap=sum(V_grad([p[j]+(h if j==i else 0) for j in range(3)])[0]+V_grad([p[j]-(h if j==i else 0) for j in range(3)])[0]-2*V_grad(list(p))[0] for i in range(3))/h**2
    print('Laplacian of V at 6 random points:',np.round(lap,5))
    for name,z,e,rho in [('z on the circle',(1,0,0),(0,0,1),.5),('z on the circle',(0,1,0),(1,2,3),.9),('z on the disc',(.3,.2,0),(0.2,0,1),.6),
                         ('z on the disc, large ball',(.3,.2,0),(0.2,0,1),2.5),('z off the support',(.8,.1,.35),(1,-1,2),.7),('z off the support',(1.5,.4,-.2),(0,1,1),1.6)]:
        L,R,t,M,W=test(z,e,rho); print(f"(2.7) {name:26s} rho={rho}: lhs={L:.5f} rhs={R:.5f} diff={L-R:+.1e}  [tilt={t:.4f} M={M:.4f} W={W:.4f}]")
    print('Weiss energy W_z(rho), z in the support (must be >=0 and nondecreasing):')
    for z in [(1,0,0),(.3,.2,0)]:
        print('  z=',z,[round(test(z,(0,0,1),r)[4],4) for r in (.05,.1,.2,.4,.8,1.6,3.2)])
