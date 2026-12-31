# Curated by Paata Ivanisvili
# Own test of Section 6 and 7 on a surface with known kernels: X = {|z|>1} (exterior disc), x0 = infinity.
# For A = sum A_l q^-l, q = 1/z:  r = sum A_l z^l;  P_A (Re P Neumann) = A(z) + conj(A)(1/z),  Q_A = A(z) - conj(A)(1/z)
# so S_A = A(z), K_A = conj(A)(1/z) = sum conj(A_l) q^l,  <g,h> = int g' conj(h') = pi sum l g_l conj(h_l).
# (1) kernel identity and Lemma 7.1 for t = z + e/z + d/z^2 ;  (2) (G_N) = Grunsky : largest singular value <=1 iff univalent
import numpy as np, sympy as sp, cmath, random
q,u,v=sp.symbols('q u v')
def polys(t_series, n, order):
    # polynomial F_n with F_n(t(q)) = q^-n + O(q^0)
    w=sp.symbols('w')
    F=0; rest=q**(-n)
    cur=sp.Integer(0)
    coeffs=[0]*(n+1)
    target={-n:1}
    P=sp.expand(sp.series(sp.Integer(1),q,0,order).removeO())
    powers=[sp.Integer(1)]
    for k in range(1,n+1):
        powers.append(sp.expand(powers[-1]*t_series))
    expr=sp.Integer(0)
    for k in range(n,0,-1):
        c=sp.expand(expr).coeff(q,-k)
        a=(1 if k==n else 0)-c
        coeffs[k]=a
        expr=sp.expand(expr+a*powers[k])
    return coeffs,expr
def grunsky(e,d,N):
    t=1/q+e*q+d*q**2
    G=np.zeros((N,N),dtype=complex)
    for n in range(1,N+1):
        c,ex=polys(t,n,N+2)
        for l in range(1,N+1):
            G[l-1,n-1]=complex(sp.N(ex.coeff(q,l)))*np.sqrt(l)/np.sqrt(n)
    return G
for e,d in [(sp.Rational(1,2),0),(sp.Rational(3,10),sp.Rational(1,5)),(sp.Rational(3,10),sp.Rational(7,20)),(sp.Rational(1,5),sp.Rational(2,5)),(sp.Rational(1,5),sp.Rational(41,100)),(sp.Rational(11,10),0)]:
    G=grunsky(e,d,10)
    s=np.linalg.svd(G,compute_uv=False)[0]
    # univalence of z+e/z+d/z^2 on |z|>1:  1 = e/(zw) + d (z+w)/(z^2 w^2) has no solution with |z|,|w|>1
    ee=float(e);dd=float(d)
    bad=False
    for k in range(400):
        for rr in np.linspace(1.0005,1.6,40):
            zz=rr*cmath.exp(2j*cmath.pi*k/400)
            # in w: z^2 w^2 - e z w - d(z+w)=0
            for w in np.roots([zz**2,-ee*zz-dd,-dd*zz]):
                if abs(w)>1.0005 and abs(w-zz)>1e-6: bad=True
            # derivative zero
    print('t=z+%s/z+%s/z^2: symmetric %.1e, largest singular value (N=10) %.5f, two points with equal values: %s'%(e,d,np.abs(G-G.T).max(),s,bad))
