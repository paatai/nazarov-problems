# Curated by Paata Ivanisvili
# Numerical check (evidence only) of the two lower bounds in the proof of constructor_A4.md, Lemma 1.4(a), m=2, for K=exp(-|x|^2/2) and the isotropic plane wave.
# v_t = Var[F(0) | F^t(u)-F(0), grad F(0), grad F^t(u)], and det Cov(Y1,Y2^t) / ((1-t)(1-t+u^2)^m), m=2, u=(u1,0)
import mpmath as mp
mp.mp.dps=60
def field(name):
    if name=='gauss':   # K=exp(-|x|^2/2)
        def K(a,b,x,y):  # d_x^a d_y^b K at (x,y)
            f=lambda s,k: mp.diff(lambda z: mp.exp(-z*z/2),s,k) if k else mp.exp(-s*s/2)
            return f(x,a)*f(y,b)
        return K
    if name=='wave':    # isotropic plane wave J_0(|x|) via 64 equidistributed directions (exact up to tiny aliasing for small |x|)
        n=64; dirs=[(mp.cos(mp.pi*(2*j+1)/n),mp.sin(mp.pi*(2*j+1)/n)) for j in range(n)]
        def K(a,b,x,y):
            s=mp.mpf(0)
            for (c,d) in dirs:
                th=c*x+d*y; k=(a+b)%4
                val=[mp.cos(th),-mp.sin(th),-mp.cos(th),mp.sin(th)][k]
                s+=c**a*d**b*val
            return s/n
        return K
def run(name):
    K=field(name)
    # variables: 0:F(0),1:F1(0),2:F2(0),3:F(u),4:F1(u),5:F2(u); Cov(D^p F(x),D^q F(y))=(-1)^{|p|} D^{p+q}K(y-x)
    D=[(0,0),(1,0),(0,1)]
    res=[]
    for u in [mp.mpf('1'),mp.mpf('0.3'),mp.mpf('0.1'),mp.mpf('0.03'),mp.mpf('0.01'),mp.mpf('0.001')]:
        for t in [mp.mpf(0),mp.mpf('0.5'),mp.mpf('0.9'),mp.mpf('0.99'),1-mp.mpf(10)**-4,1-mp.mpf(10)**-6,1-mp.mpf(10)**-9,1-mp.mpf(10)**-12]:
            C=mp.matrix(6)
            for i in range(3):
                for j in range(3):
                    p,q=D[i],D[j]; sg=(-1)**(p[0]+p[1])
                    C[i,j]=sg*K(p[0]+q[0],p[1]+q[1],mp.mpf(0),mp.mpf(0)); C[3+i,3+j]=C[i,j]
                    C[i,3+j]=t*sg*K(p[0]+q[0],p[1]+q[1],u,mp.mpf(0)); C[3+j,i]=C[i,3+j]
            det=mp.det(C); ratio=det/((1-t)*(1-t+u*u)**2)
            # v_t = l^2/(y0^T C^-1 y0), y0=(1,0,0,1,0,0)
            y=mp.matrix([1,0,0,1,0,0]); z=mp.lu_solve(C,y); v=1/(z[0]+z[3])
            res.append((float(u),float(1-t),float(v),float(ratio)))
    print(name,'min v_t = %.4f, max v_t = %.4f; min det ratio = %.5f, max = %.4f'%(min(r[2] for r in res),max(r[2] for r in res),min(r[3] for r in res),max(r[3] for r in res)))
    print('  argmin v_t: u=%g, 1-t=%g'%min(res,key=lambda r:r[2])[:2],' argmin det: u=%g, 1-t=%g'%min(res,key=lambda r:r[3])[:2])
run('gauss'); run('wave')
