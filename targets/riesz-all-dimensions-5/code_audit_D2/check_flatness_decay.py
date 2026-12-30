# Curated by Paata Ivanisvili
# own test of Lemma 3.1(ii) of n050 D2 for n=1, d=2 (the key step: "a flat ball stays flat at smaller scales up to a multiple of the error").
# mu = uniform measure on points p_i=(x_i,v_i), |x_i|<=R, density 1. g^perp = normal component of the Riesz transform (sum over j != i).
# H(t): L^2 distance to the best line in B(0,t), divided by t. o(t)=sup{|int phi g^perp| : supp phi in B(0,t), int phi=0, int phi^2+t*(1/2)int int (phi-phi')^2|x-x'|^(-2)<=t}/t,
# computed exactly as a dual norm (linear system). Printed: q=H(1/2)/sup_i 2^(-i/2)H(2^i), and A=H(1/2)/sup_i 2^(-i/2)o(2^i). Lemma: q<=1/2 or A<=A_*/2 with a uniform A_*.
import numpy as np
R=16; M=48; rng=np.random.default_rng(3)
def data(v,x):
    w=np.full(len(x),2*R/len(x)); P=np.stack([x,v],1); D=P[:,None,:]-P[None,:,:]; r2=(D**2).sum(2); np.fill_diagonal(r2,np.inf); k=1/r2
    return P,w,k,(D[:,:,1]*k*w[None,:]).sum(1),(D[:,:,0]*k*w[None,:]).sum(1)
def H(P,w,t):
    I=(P**2).sum(1)<=t*t; Q=P[I]; u=w[I]; Q=Q-(u[:,None]*Q).sum(0)/u.sum(); return np.sqrt(np.linalg.eigvalsh((Q*u[:,None]).T @ Q)[0]/(t*t*u.sum()))
def o(P,w,k,g,t):
    I=np.where((P**2).sum(1)<t*t)[0]; u=w[I]; W=k*w[None,:]*w[:,None]; A=-t*W[np.ix_(I,I)]; A[np.diag_indices(len(I))]=t*W[I].sum(1)+u      # quadratic form int phi^2+t/2 int int(phi-phi')^2 k, phi=0 off B(0,t)
    B=np.stack([g[I]*u,u],1); X=np.linalg.solve(A,B); G=B.T @ X; val=G[0,0]-G[0,1]**2/G[1,1]; return np.sqrt(max(val,0)/t)                       # constraint int phi=0
def run(name,v,x):
    P,w,k,g,_=data(v,x); T=[2.**i for i in range(0,4)]; Hs=[H(P,w,t) for t in T]; os=[o(P,w,k,g,t) for t in T]; h=H(P,w,.5)
    q=h/max(2**(-i/2)*a for i,a in enumerate(Hs)); A=h/max(2**(-i/2)*a for i,a in enumerate(os)); print('  %-34s H(1/2)=%.2e H(1)=%.2e o(1)=%.2e o(8)=%.2e   q=%.3f A=%.3f %s'%(name,h,Hs[0],os[0],os[3],q,A,'' if q>.5 else '(q<=1/2)')); return q,A
N=2*R*M; x=(np.arange(N)+.5)/M-R; worst=0
for eps in (.05,.005):
    print('height eps =',eps); L=[]
    for om in (.2,.5,1,2,4,8,16,32): L.append(run('eps*sin(%g x+1)'%om,eps*np.sin(om*x+1),x))
    L.append(run('eps*|x| (corner)',eps*np.abs(x),x)); L.append(run('eps*|x|^(3/2)/4',eps*np.abs(x)**1.5/4,x)); L.append(run('eps*x^2/8',eps*x*x/8,x))
    L.append(run('two sheets, alternating +-eps',eps*(-1.)**np.arange(N),x)); L.append(run('random signs +-eps',eps*rng.choice([-1,1],N),x)); L.append(run('uniform in [-eps,eps]',eps*rng.uniform(-1,1,N),x))
    c=np.zeros(N)
    for j in range(1,5): c+=3*4.**-j*rng.choice([-1,1],N)
    L.append(run('Cantor-type heights',eps*c,x))
    for b in (.5,1,1.5):
        v=sum(2.**(-b*j)*np.sin(2**j*x+rng.uniform(0,6.28)) for j in range(-2,6)); L.append(run('random series, H^%.1f-type'%b,eps*v,x))
    for _ in range(4):
        v=sum(rng.normal()*2.**(-rng.uniform(0,2)*abs(j))*np.sin(2.**j*x+rng.uniform(0,6.28)) for j in range(-3,6)); L.append(run('random series',eps*v,x))
    print('  largest A among the cases with q>1/2: %.3f'%max(a for q,a in L if q>.5))
