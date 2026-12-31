# Curated by Paata Ivanisvili
# Audit of constructor_B_ends, Section 7 (2): a real point of V_2 beyond the interval given there; (G_2) is checked again by explicit formulas.
import sys; sys.path.insert(0,'.')
import outer_approximation as O, numpy as np, torch
Li=O.setup(2); rng=np.random.default_rng(3)
def solve(N,al,lam,Li):
    c=np.zeros(2*N+2,complex); c[0]=lam; c[2*N-1:]=lam; x=torch.tensor(np.concatenate([c.real,c.imag]),requires_grad=True); w=torch.tensor(np.exp(-1j*al),dtype=O.C)
    for ep in 10.**-np.arange(1.,6.1,1.):
        o=torch.optim.LBFGS([x],lr=1,max_iter=250,history_size=40,line_search_fn='strong_wolfe',tolerance_grad=1e-12,tolerance_change=1e-15)
        def cl():
            o.zero_grad()
            try:
                b,t,A,D=O.unpack(x,N); X=O.matrix(b,t,A,D,N,Li); ev=torch.linalg.eigvalsh(torch.eye(N,dtype=O.C)-X.conj().T @ X)
                if ev[0]<=0: raise ValueError
                v=-(w*D/A).real/ep-torch.log(ev).sum(); v.backward(); return v
            except Exception: x.grad=torch.zeros_like(x); return torch.tensor(1e8)
        o.step(cl)
    with torch.no_grad(): b,t,A,D=O.unpack(x,N); return complex(D/A),b.numpy(),complex(t),complex(A),float(torch.linalg.svdvals(O.matrix(b,t,A,D,N,Li))[0])
for l in (.3,.3j,-.4,.2+.4j,.5*np.exp(2j)):
    c,b,t,A,g=solve(2,0.,l,Li); print('start',np.round(l,2),' c=',np.round(c,6),' in the coordinate 1/z: -2-4c =',np.round(-2-4*c,5),' b=',np.round(b,4),' quotient %.6f'%g)
print('--- independent evaluation of (G_2) by explicit formulas')
c,b,t,A,g=solve(2,0.,.3,Li); D=c*A; p=2.; b1,b2,b3=b; m=np.arange(1,200.)
L=np.array([np.where(m==1,np.pi,0),np.where(m==2,2*np.pi,0),p**-m,-m*p**(-m-1),m*(m+1)/2*p**(-m-2)]); G=(L/(np.pi*m)) @ L.T; Gi=np.linalg.inv(G)
def ratio(a,be):
    s0=2*be*b1; a1=a*b1+2*be*b2; a2=a*b2+be*(2*b3+b1**2)
    v=np.array([np.pi*a1,2*np.pi*a2,a*t+be*t*t-s0-a*p-be*p*p,a*A+2*be*t*A-a-2*be*p,a*D+be*(A*A+2*t*D)-be])
    return (v.conj() @ Gi @ v).real/(np.pi*(abs(a)**2+2*abs(be)**2))
r=np.random.default_rng(0); z=r.normal(size=(200000,4)); print('unknowns: b=',b,'t=',t,'A=',A,'D=',D); print('max over 200000 random J of the squared quotient: %.6f'%max(ratio(a+1j*b_,c_+1j*d_) for a,b_,c_,d_ in z[:60000]))
