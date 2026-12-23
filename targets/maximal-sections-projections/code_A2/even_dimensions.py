# Curated by Paata Ivanisvili
# Remark 1 of constructor_A2.md (numerical evidence only): even d, limiting problem Var_t g(St) = 1/(1-S^2) as a system of ordinary
# differential equations for x_i = A_{d-2i} g (averages), started from g_* = A log z + sum a_k z^{2k}. Printed: W^2 and W^2/q_2 along (0, 0.97].
from mpmath import mp, mpf, gamma, psi, sqrt, log, binomial, exp
import sys
mp.dps=40
def series(d,K):
    h=mpf(1)/2; b=mpf(d-1)/2
    m=lambda dd,k: gamma(k+h)*gamma(mpf(dd-1)/2)/(gamma(h)*gamma(k+mpf(dd-1)/2)) if dd>2 else mpf(1)
    VL=(psi(1,h)-psi(1,b))/4
    A=1/sqrt(VL)
    mk=[m(d,k) for k in range(K+1)]
    C=[mk[k]*((psi(0,k+h)-psi(0,h))-(psi(0,k+b)-psi(0,b)))/2 for k in range(K+1)]
    a=[mpf(0)]*(K+1)
    for n in range(1,K+1):
        s=mpf(0)
        for j in range(1,n): s+=a[j]*a[n-j]*(mk[n]-mk[j]*mk[n-j])
        a[n]=(1-s)/(2*A*C[n])
    return A,a,m
def run(d,S0=None,Smax=0.97,N=4000):
    al=(d-2)//2
    A,a,m=series(d,60)
    S0=mpf(S0 or 0.3/d**0.5)
    # x_i = m_{d-2i}(S), i=0..al-1  (m_4 is the last), x_al=g
    def EL(dd): return (psi(0,mpf(1)/2)-psi(0,mpf(dd-1)/2))/2
    x=[]
    for i in range(al):
        dd=d-2*i
        x.append(A*(log(S0)+EL(dd))+sum(a[k]*m(dd,k)*S0**(2*k) for k in range(1,61)))
    # P(theta)=prod_{j=1}^{al}(1+theta/(2j-1)); q2=P(theta) q ; q=1/(1-S^2)=sum S^{2k} -> q2=sum S^{2k}/m_k
    # W^2: via recursion B: B_d=q+x0^2 ... use general formula with derivatives theta^k x0
    p=[mpf(1)]
    for j in range(1,al+1):
        c=mpf(1)/(2*j-1); p=[ (p[k] if k<len(p) else 0)+(c*p[k-1] if k>0 else 0) for k in range(len(p)+1)]
    # theta^k q as polynomial in y=1/(1-S^2): theta y = 2 y(y-1)
    polys=[[mpf(0),mpf(1)]]
    for k in range(al):
        P=polys[-1]; Q=[mpf(0)]*(len(P)+1)
        for i,ci in enumerate(P):
            if i>0:
                Q[i+1]+=2*i*ci; Q[i]-=2*i*ci
        polys.append(Q)
    q2poly=[mpf(0)]*(al+2)
    for k in range(al+1):
        for i,ci in enumerate(polys[k]): q2poly[i]+=p[k]*ci
    # u_k=theta^k x0 as linear comb of x: represent operator matrix on x (excluding g): u_k for k<=al-1 involve x_0..x_k
    rows=[[mpf(1)]+[mpf(0)]*(al)]
    for k in range(1,al):
        r=rows[-1]; n=[mpf(0)]*(al+1)
        for i,ci in enumerate(r):
            if ci!=0:
                lam=d-3-2*i
                n[i+1]+=ci*lam; n[i]-=ci*lam
        rows.append(n)
    B=[[int(binomial(k,i)) for i in range(k+1)] for k in range(al+1)]
    def Wof(S,x):
        y=1/(1-S*S); q2=mpf(0)
        for c in reversed(q2poly): q2=q2*y+c
        u=[mpf(0)]+[sum(rows[k][i]*x[i] for i in range(k+1)) for k in range(1,al)]
        s=q2
        for k in range(2,al+1):
            s+=p[k]*sum(B[k][i]*u[i]*u[k-i] for i in range(1,k))
        return s,q2
    def F(l,x):
        S=exp(l); W2,q2=Wof(S,x)
        W=sqrt(W2) if W2>0 else mpf(0)
        g=x[0]+W; xx=list(x)+[g]
        return [(d-3-2*i)*(xx[i+1]-xx[i]) for i in range(al)]
    l=log(S0); L=log(mpf(Smax)); h=(L-l)/N
    out=[]; nxt=0; mn=None
    for n in range(N+1):
        S=exp(l); W2,q2=Wof(S,x)
        r=W2/q2
        if mn is None or r<mn[0]: mn=(r,S)
        if n%(N//10)==0: out.append((float(S),float(W2),float(r)))
        if W2<=0: out.append(('STOP',float(S),float(W2))); break
        k1=F(l,x); k2=F(l+h/2,[a_+h/2*b_ for a_,b_ in zip(x,k1)]); k3=F(l+h/2,[a_+h/2*b_ for a_,b_ in zip(x,k2)]); k4=F(l+h,[a_+h*b_ for a_,b_ in zip(x,k3)])
        x=[a_+h/6*(b1+2*b2+2*b3+b4) for a_,b1,b2,b3,b4 in zip(x,k1,k2,k3,k4)]; l+=h
    print(d,'min W^2/q2 = %.4f at S=%.3f'%(float(mn[0]),float(mn[1])))
    print('   ',' '.join('S=%s W2=%s r=%s'%tuple(('%.3g'%v if not isinstance(v,str) else v) for v in o) for o in out)); sys.stdout.flush()
for d in [4,6,8,10,12,16,20]:
    run(d,N=2000)
