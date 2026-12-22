# Proposition 5.1 (h = 0), Lemmas 8.1 and 8.2, Proposition 8.3, Remark 11.1
from graphs import *
from fractions import Fraction as Fr
T0=time.time()
print('--- Prop 5.1, p<2, h=0: F scaled to max F = 1; quotient 1/(n^p D lam^(p-1))')
for p in (1.3,1.5,1.7,1.9):
    o=[]
    for name,gs in {'path':[path(10),path(30)],'clique+path':[cliqpath(6,6),cliqpath(14,14)],'cliques':[manycl(4,3,12),manycl(6,4,20)]}.items():
        w=0
        for g in gs:
            F,e=newton(g,p,np.zeros(g.n),1.0,np.zeros(g.n)+g.nI**2.0); 
            if e>1e-5: w=max(w,-1); continue
            w=max(w,F.max()**(p-1)/(g.nI**p*g.D))
        o.append('%s %.3f'%(name,w))
    print('p=%.1f  '%p+'  '.join(o),flush=True)
print('--- Lemmas 8.1, 8.2 with greedy orders (Gamma_1: h=0; Gamma_2: values 0,1)')
def gamma(m,L,two):
    e=[(a,b) for a in range(m) for b in range(a)]; pr=0
    for j in range(L): e.append((pr,m+j)); pr=m+j
    B=[m+L-1]
    if two:
        pr=0
        for j in range(L): e.append((pr,m+L+j)); pr=m+L+j
        B.append(m+2*L-1)
    return G(m+L*(2 if two else 1),B,e)
rng=np.random.default_rng(2)
for two,p in ((0,1.4),(0,2),(0,2.6),(0,4),(1,1.3),(1,1.6)):
    m=13; L=6; g=gamma(m,L,two); mp=m-1; b=mp//5
    for order in ('greedy','clique-greedy','random','cyclic'):
        f=np.ones(g.n); f[m+L-1]=0
        Ys=[];mus=[];viol=[0,0,0]; T=500 if 'greedy' in order else 2500
        for t in range(T+1):
            Y=f[1:m].min(); Q=sum(float(phi(np.array(f[0]-f[x]),p)) for x in g.N[0] if x>=m); mu=(10*max(Q,0)/mp**2)**(1/(p-1))
            viol[0]=max(viol[0],-Q,f[0]-Y); viol[1]=max(viol[1],int((f[1:m]>Y+mu*(1+1e-9)+1e-12).sum())-mp/10)
            Ys.append(Y);mus.append(mu)
            if t>=b: viol[2]=max(viol[2],Ys[t-b]-Y-mu)
            if order=='random': u=g.I[int(rng.integers(g.nI))]
            elif order=='cyclic': u=g.I[t%g.nI]
            else:
                dec=[(f[w]-g.M(f,w,p))*(5 if (order!='greedy' and 0<w<m) else 1) for w in g.I]; u=g.I[int(np.argmax(dec))]
            f[u]=g.M(f,u,p)
        print('Gamma_%d p=%.1f %-13s sign %.0e  count-m\'/10 %.1f  Y(t)-Y(t+b)-mu %.0e  last Y %.3f'%(two+1,p,order,viol[0],viol[1],viol[2],Ys[-1]),flush=True)
print('--- Prop 8.3: worst M_{t+s}/M_t over adversarial orders, s=floor(n^3/256)')
for n in (7,8,10,14,20,28):
    s=n**3//256; w=9
    for order in range(5):
        f=np.ones(n+1); f[0]=0; M=[1.0]
        for t in range(min(60*s,60000)):
            nb=np.empty(n+1); nb[1:n]=.5*(f[:n-1]+f[2:]); nb[n]=f[n-1]; dec=f[1:]-nb[1:]
            j=np.arange(1,n+1)
            if order==0: u=1+int(np.argmax(dec))
            elif order==1: u=1+int(np.argmax(dec*j))
            elif order==2: u=1+int(np.argmax(dec*j*j))
            elif order==3: u=n-(t%n)
            else: u=1+(t%n)
            f[u]=nb[u]; M.append(f[n])
        M=np.array(M); w=min(w,(M[s:]/M[:-s]).min())
    print('n=%d s=%d min ratio %.4f (claim >= 0.75)'%(n,s,w))
print('--- Remark 11.1: E_1 H_0 and t_B for multiplicities 1,2,4,...')
for n in (3,6,10):
    c=[Fr(2)**i for i in range(n)]; P=[[Fr(0)]*(n+1) for _ in range(n+1)]
    h=[None]*(n+1); # E_j H_{j-1} = (1/c_{j}) * sum_{k>=j} deg(k)
    dg=[None]+[c[k-1]+(c[k] if k<n else 0) for k in range(1,n+1)]
    st=[sum(dg[j:])/c[j-1] for j in range(1,n+1)]; print('n=%d  E_1 H_0=%s  t_B=E_n H_0=%s  2^(n+1)-3=%d'%(n,st[0],sum(st),2**(n+1)-3))
print('time %.0f s'%(time.time()-T0))
