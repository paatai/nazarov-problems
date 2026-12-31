# Curated by Paata Ivanisvili
# n017 B10. (A') as (A) in check_tree.py, for eps too large (2^-9) and small enough (2^-16) after H, M; the size of the error is (2^M H)^3 eps^2 (n=2). (D) growth in J (K=4^J, exact transition probabilities (1.1), Monte Carlo over words): |T#f|/|f| for f=sum t_k, and the square-function ratio of the family
# {1_S |y1-c_S|^a sgn(y1-c_S)}_S, all words S at the same time (for odd functions only the diagonal terms F_S(f_S) contribute up to O(eps)); a=1 must grow like J^(1/q), a != 1 must stay bounded.
# (E) inequality (2.2): sup over tau and all sets D' of digits, |t-tau|>=1/4, of sum v_t/(sum v_t^2)^(1/2), v_t=|t|^-1|t-tau|^a, for J=5,...,40.
import numpy as np
from check_tree import Tree
rng=np.random.default_rng(7)
for p in (1.5,1.2):
    for (eps,H,M) in ((2.**-9,2.**7,1),(2.**-16,2.**7,1),(2.**-16,2.**7,3)):
        T=Tree(1,4,p,eps); q=T.q; N=3; rows=[];rs=[]; ys=T.y[T.ok]; sy=T.sig[T.ok]
        for k in range(4):
            sk=T.eps**k; blk=T.d**(4-k)
            for a in np.where(T.lev[k]>0)[0]:
                e=np.zeros(len(T.y)); e[a*blk:(a+1)*blk]=np.repeat(T.dig,blk//T.d); z=T.c[k][a]-ys
                for i in range(1,M+1): D=2.**i*H*sk; r=np.sqrt(D*D+z*z); rows.append(M**(-1/p)*T.th*T.lev[k][a]**(-1/q)*(D/r)**N*z/sk*sy**(1/q)); rs.append(-M**(-1/p)*T.th*T.lev[k][a]**(-1/q)*e[T.ok]*sy**(1/q))
        E=abs(np.array(rows)-np.array(rs)); f=np.ones(E.shape[1])
        for _ in range(300): g=E @ f; h=E.T @ g**(p-1); f=h**(q-1); f/=(f**p).sum()**(1/p)
        print("(A') p=%.1f J=1 K=4 M=%d H=2^7 eps=2^%d: norm of |R_1-T#| = %.5f   (2^M H)^3 eps^2 = %.1e"%(p,M,np.log2(eps),((E @ f)**p).sum()**(1/p),(2.**M*H)**3*eps**2),flush=True)
for p in (1.5,1.2):
    q=p/(p-1)
    for J in (1,2,3,4,5,6):
        K=4**J; n=4000 if J<5 else (1500 if J==5 else 400); al=np.array((0,.5,1.,q-1,3.)); t2=2.**np.arange(J+1); w=4.**-np.arange(1,J+1); lim=2*K*w; cnt=np.zeros((n,J+1)); tot=np.zeros(n); h2=np.zeros((n,len(al))); num=np.zeros(len(al)); P=t2[:,None]**(1+al)[None]; Q=t2[:,None]**(2*al)[None]
        for k in range(K):
            ok=cnt[:,1:]<lim; pi=np.concatenate([1-(ok*w).sum(1,keepdims=True),ok*w],1); num+=((pi @ P)**p).mean(0)
            i=np.minimum((rng.random(n)[:,None]>np.cumsum(pi,1)).sum(1),J); tot+=rng.choice([-1.,1.],n)*t2[i]; h2+=Q[i]; cnt[np.arange(n),i]+=1
        th=(K*J)**-(1/p-.5); nf=(abs(tot)**p).mean()**(1/p); r=th*num**(1/p)/((h2**(p/2)).mean(0)**(1/p))
        print('(D) p=%.1f J=%d K=%5d: |T#f|/|f| = %.3f  (J^(1/q)=%.2f);  families a=0,.5,1,q-1,3: %s'%(p,J,K,th*num[2]**(1/p)/nf,J**(1/q),' '.join('%.3f'%x for x in r)),flush=True)
for al in (0.,.5,.9,1.,1.1,2.,5.):
    o=[]
    for J in (5,10,20,40):
        t=np.concatenate([2.**np.arange(J+1),-2.**np.arange(J+1)]); b=0
        for tau in np.concatenate([[0],2.**np.linspace(-3,J+3,8*J)]):
            d=abs(t-tau); g=d>=.25; v=np.sort((d[g]/tau if tau>0 else d[g])**al/abs(t[g]))[::-1]; v=v/v[0]; c=np.cumsum(v)/np.sqrt(np.cumsum(v*v)); b=max(b,c.max())
        o.append('%.2f'%b)
    print('(E) alpha=%.1f: sup of (2.2) for J=5,10,20,40: %s'%(al,' '.join(o)),flush=True)
