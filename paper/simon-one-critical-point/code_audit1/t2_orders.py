# Curated by Paata Ivanisvili
# Audit check 2: scaling of H_W on slowly varying waves (Lemmas 4.1, 4.4), of the single homogeneous parts H_{2j},
# and of H_A on x=t^2(u_+ + (-1)^j u_-) (Lemma 8.1), and values of the limit energies.
import numpy as np
def quadgrid(n):                      # nodes in (0,2pi), trapezoidal
    return 2*np.pi*(np.arange(n)+0.5)/n
def transfer(al,z):                   # al: array alpha_0..alpha_{K-1}; returns a,b at the points z (|z|=1)
    b=np.zeros_like(z); a=np.ones_like(z)
    for c in al[::-1]:
        r=1/np.sqrt(1-abs(c)**2); b,a=r*(z*b+c*a),r*(np.conj(c)*z*b+a)
    return a,b
def HW(al,N,m,th0,npts):
    th=quadgrid(npts); z=np.exp(1j*th); a,b=transfer(al,z)
    return np.mean((1-np.cos(N*(th-th0)))**m*np.log1p(abs(b)**2))
bump=lambda y: np.where(abs(y)<1,np.exp(-1/np.maximum(1-y*y,1e-12))*np.e,0)
def wave(t,N,th0,amps):
    n=np.arange(int(np.ceil(1.6/t))+1); X=t*n-0.8; s=0
    for k in range(N):
        s=s+amps[k](X)*np.exp(-1j*(th0+2*np.pi*k/N)*n)
    return t*s
A=[lambda X:0.9*bump(X/0.8)*np.exp(1.3j*X),lambda X:0.7*bump((X-0.05)/0.7)*(1+0.5j*X),lambda X:0.6*bump((X+0.1)/0.65)*np.exp(-0.7j*X)]
print("H_W(alpha^t)/t^(2m+1) and H_{2j}(alpha^t)/t^(2m+1), j=1..m+1 (from the values H_W(s alpha), Richardson in s)")
for N,m in [(1,1),(1,2),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3)]:
    for t in [1/20,1/40,1/80]:
        al=wave(t,N,0.4,A); npts=4*len(al)*max(4,m+2)
        h=HW(al,N,m,0.4,npts)
        # homogeneous parts: H_W(s al)=sum_j s^(2j) H_{2j}; fit by a polynomial in s^2 on Chebyshev nodes
        deg=m+5; s2=(1-np.cos(np.pi*(np.arange(deg)+0.5)/deg))/2
        vals=np.array([HW(np.sqrt(u)*al,N,m,0.4,npts) for u in s2])
        V=np.array([[u**(j) for j in range(1,deg+1)] for u in s2]); co=np.linalg.solve(V,vals)
        print(f" N={N} m={m} t=1/{round(1/t)}: H_W/t^{2*m+1} = {h/t**(2*m+1):.6f}; parts:",' '.join(f"{co[j]/t**(2*m+1):.4f}" for j in range(m+1)))
