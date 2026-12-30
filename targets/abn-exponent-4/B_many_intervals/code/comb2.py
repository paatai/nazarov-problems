# Curated by Paata Ivanisvili
# N=1 tropical quantities by solving the integral equation for exit times: u(x)= u_S(x), S finite union; u=Im W, W'(z)=P(z)/sqrt(prod(z-e)), P monic of degree M (one zero in each S_j? no: W'=dW/dz ->1)
import numpy as np
def comb(S):
    # W(z)=z+..., Im W=0 on S^c, Re W const on S_j (slits). So W' is imaginary on S, real on S^c, W'(z)=prod_j (z-x_j)/sqrt(prod(z-a_j)(z-b_j)), x_j in S_j (tips), Re W constant along S_j automatically; int over S_j of W' =0 (Im W returns to 0)
    M=len(S); n=100; t=(2*np.arange(1,n+1)-1)*np.pi/(2*n); e=np.array([x for s in S for x in s])
    def nodes(l,r):
        x=(l+r)/2+(r-l)/2*np.cos(t); g=np.ones(n)
        for y in e:
            if y!=l and y!=r: g=g/np.sqrt(np.abs(x-y))
        return x,g*np.pi/n
    A=np.zeros((M,M));rhs=np.zeros(M)
    for j,(l,r) in enumerate(S):
        x,g=nodes(l,r)
        for k in range(M): A[j,k]=np.sum(g*x**k)
        rhs[j]=-np.sum(g*x**M)
    co=np.linalg.solve(A,rhs); P=np.concatenate([[1.],co[::-1]]); z=np.sort(np.roots(P).real); Hs=[]
    for j,(l,r) in enumerate(S):
        # height = int_l^{x_j} |P|/sqrt|prod|, substitution x=l+(xj-l)s^2
        s,w=np.polynomial.legendre.leggauss(80); s=(s+1)/2;w=w/2; xj=z[j]; x=l+(xj-l)*s**2; g=np.abs(np.polyval(P,x))
        for y in e:
            if y!=l: g=g/np.sqrt(np.abs(x-y))
        Hs.append(np.sum(w*g*2*np.sqrt(xj-l)))
    cb=[]
    for y in e:
        g=abs(np.polyval(P,y))
        for q in e:
            if q!=y: g/=np.sqrt(abs(q-y))
        cb.append((2*g)**2)
    # hcap: W'=prod(1-x_j/z)/sqrt(prod(1-e/z)) = 1 + (sum e/2 - sum x)/z + ...; W = z + c0 - h/(2z)..: W' = 1 + h/(2 z^2)
    s1=e.sum()/2-z.sum(); p1=z.sum();p2=(z**2).sum(); logc2=-(p2)/2+(e**2).sum()/4; h=2*logc2 # log W' = sum log(1-x/z)-1/2 sum log(1-e/z) -> coefficient of z^-2
    return np.array(Hs),np.array(cb),h,s1
if __name__=="__main__":
    print(comb([(-1.,1.)])); rng=np.random.default_rng(0); best=[]
    for t in range(20000):
        M=int(rng.integers(2,4)); w=rng.dirichlet(np.ones(M)); g=np.exp(rng.uniform(-5,1.5,M-1)); x=0;S=[]
        for i in range(M): S.append((x,x+w[i])); x+=w[i]+(g[i] if i<M-1 else 0)
        try: H,c,h,s1=comb(S)
        except Exception: continue
        eps=1e-4; S2=S[:-1]+[(S[-1][0],S[-1][1]+eps)]; H2=comb(S2)[0]; j=int(np.argmax(H)); dH=(H2[j]-H[j])/eps
        best.append((4*H[j]*dH/c[-1], c[-1]/(2*H[j]), 2*dH, H[j]**2/h, c[-1],[tuple(np.round(q,4)) for q in S]))
    b=[z for z in best if np.isfinite(z[0])]
    for i,nm in enumerate(('q2=4H dH/c^2','q3=c^2/2H','q1=2dH','H^2/h','c^2 (<=|S|=1)')):
        z=max(b,key=lambda z:z[i]); print(nm,'max %.4f'%z[i],z[-1])
