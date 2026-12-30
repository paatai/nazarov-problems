# Curated by Paata Ivanisvili
# Second paper audit N149 (paper III): Lemma 4.6 / (4.11): t^{-(2m+1)} H_W(alpha^t) -> w_0 sum_k int D_m(zeta_k) for several waves,
# D_1=|q'|^2+|q|^4, D_2=|q''|^2+6|q|^2|q'|^2+((|q|^2)')^2+2|q|^6; and Lemma 4.1: int |z^N-omega|^{2r}|b_t|^2 dm = O(t^{2r+1}).
import numpy as np
xs=np.linspace(-6,6,120001); h=xs[1]-xs[0]
d=lambda u:np.gradient(u,h,edge_order=2)
def D(m,q):
    r=abs(q)**2; q1=d(q)
    if m==1: return np.sum(abs(q1)**2+r**2)*h
    q2=d(q1); return np.sum(abs(q2)**2+6*r*abs(q1)**2+d(r)**2+2*r**3)*h
amp=[lambda x:1.1*np.exp(-x**2)*np.exp(0.7j*x), lambda x:(0.8-0.5j*x)*np.exp(-(x-0.4)**2/1.5), lambda x:0.9j*np.exp(-(x+0.3)**2)*np.cos(x)]
def run(N,m,th0,ts):
    zs=amp[:N]; th=[th0+2*np.pi*k/N for k in range(N)]
    w0=(N**2/2)**m
    pred=w0*sum(D(m,z(xs)) for z in zs)
    out=[];orders=[]
    for t in ts:
        n=np.arange(int(-6/t),int(6/t)+1)
        al=t*sum(z(t*n)*np.exp(-1j*tk*n) for z,tk in zip(zs,th))
        M=int(2**np.ceil(np.log2(len(n)*8)))
        ph=2*np.pi*np.arange(M)/M; z=np.exp(1j*ph)
        b=np.zeros(M,complex); a=np.ones(M,complex)
        for A in al[::-1]:
            r=1/np.sqrt(1-abs(A)**2); b,a=r*(z*b+A*a),r*(np.conj(A)*z*b+a)
        W=(1-np.cos(N*(ph-th0)))**m
        out.append(np.mean(W*np.log1p(abs(b)**2))/t**(2*m+1))
        om=np.exp(1j*N*th0)
        orders.append([np.mean(abs(z**N-om)**(2*r)*abs(b)**2)/t**(2*r+1) for r in (0,1,2,3,4)])
    print(f'N={N} m={m} theta0={th0}: predicted {pred:.5f}; H_W/t^{2*m+1} for t={ts}:',' '.join(f'{o:.5f}' for o in out))
    print('     int|z^N-w|^(2r)|b|^2 / t^(2r+1), r=0..4:',' | '.join(' '.join(f'{v:.4g}' for v in o) for o in orders))
for N,m in ((1,1),(1,2),(2,1),(2,2),(3,1),(3,2)):
    run(N,m,0.35,(0.1,0.05,0.025) if N<3 else (0.1,0.05,0.025,0.0125))
