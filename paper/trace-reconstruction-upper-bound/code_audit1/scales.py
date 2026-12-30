# Curated by Paata Ivanisvili
# N203, paper audit 1: Lemma 6.1 with the real constants of Section 5.1 (beta, eta_0 chosen as large as allowed), in logarithms, for many n and q.
import math
rho=1/2.002; d0=1-4*rho**2; c1=d0/2; C4=3+(4+rho)**2*(1+8*rho**2/d0); K=math.sqrt(30*1024/c1); beta=min(.25,math.sqrt(.002/C4)/K); eta0=min(.5,beta*K/50000)
leta=min(math.log(eta0),math.log(.25),-1,-3005/3000*math.log(4)); al=.001; worst=0; wj=0; gap=1e9
for ln in (math.log(2),1,5,50,1e3,1e6,1e12,1e30,1e100):            # log n
    for lq in [0.0,-1e-9,-.01,-.7,-3]+[-ln*t for t in (.01,.1,.5,.9,1,1.1,5)]:     # log q
        lqs=max(lq,-ln); ell=1-lqs; Y=1+ln/ell; A0=ell+math.log(Y); N=math.ceil(math.log2(Y))+3003; lD=N*math.log(4); lth=leta+lqs-al*math.log(Y)
        assert 1<=Y and ell*Y<=4*ln+1e-9*ln
        S=math.log(4)
        for j in range(1,N+1):
            S1=lth+S+min(0,lD+S); assert S1<=min(0,math.log(eta0)+S)+1e-9*(1+abs(S1)); S=S1
            if j<=1000: wj=max(wj,-S/(2.0**j*A0))
            if S<-1e290: break
        assert S<=-ln, (ln,lq,S); gap=min(gap,(-S)/ln)
print('eta_0=%.2e; S_N <= 1/n in all cases (smallest log(1/S_N)/log n = %.3g); largest log(1/S_j)/(2^j A_0) = %.2f'%(eta0,gap,wj))
