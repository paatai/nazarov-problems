# Curated by Paata Ivanisvili
# N197: own implementation, written from the text only, of the recursion in Section 3 of T. Correia, DOI 10.5281/zenodo.25269244.
# Exact integers. Usage: python3 recursion.py d [D C]   (d = 3, 4, 5, 6; default D, C as in the text; needs gmpy2)
import sys, time
from itertools import combinations_with_replacement as cwr
from math import comb, factorial
from gmpy2 import mpz, f_div
U=mpz(10)**22; V=U*U; L=mpz(2520); K=9
C=[[comb(n,k) for k in range(20)] for n in range(20)]
def lists(k):
    if k<=2: return [J for J in cwr(range(1,10),k)]
    if k==3: return [J for J in cwr(range(3,8),3) if J[2]>=4]
    if k==4: return [J for J in cwr(range(3,8),4) if J[2]+J[3]>=8]
def mult(J):
    r=factorial(len(J))
    for v in set(J): r//=factorial(J.count(v))
    return r
LST={k:[(J,mult(J)) for J in lists(k)] for k in (1,2,3,4)}
def choose(x,z,d,delta):
    M=delta*z
    if 20*x[1]>M: return 1,True,min(x[1],M)
    if 10*x[2]>M: return 2,True,min(x[2],M)
    j=max(i for i in range(1,K+1) if 10*x[i]>M)
    if d>=4 and j<=d:
        if 10*x[3]>M: return 3,True,min(x[3],M)
        if d>=5 and 10*x[4]>M: return 4,True,min(x[4],M)
    return j,False,min(x[j],3*M)
def step(x,z,d,delta):
    k,star,t=choose(x,z,d,delta)
    S=z*z; T=sum(i*x[i] for i in range(1,K+1)); assert T<=S
    num=T-k*t; e=L*(-((-num)//(L*z))); 
    assert 0<e<z
    q,r=divmod(T-z*e,k); assert r==0; a=q; assert 0<a<=x[k]
    g=z-e
    y=[mpz(0)]+[x[i]-(a if i==k else 0) for i in range(1,K+1)]
    zp=[mpz(1)]; ep=[mpz(1)]; gp=[mpz(1)]
    for i in range(1,K+1): zp.append(zp[-1]*z); ep.append(ep[-1]*e); gp.append(gp[-1]*g)
    f=[]; used=[mpz(0)]*(K+1); rew=mpz(0); xn=[mpz(0)]*(K+1)
    if star:
        # l_i = i y_i e^(i-1) / (z^2 z^(i-1)) = i y_i e^(i-1)/z^(i+1)
        ln=[mpz(0)]+[i*y[i]*ep[i-1] for i in range(1,K+1)]
        for J,mu in LST[k]:
            n=a*mu; s=0
            for j in J: n*=ln[j]; s+=j+1
            if n==0: continue
            fj=L*(n//(z**s*L))
            if fj==0: continue
            f.append((J,fj)); rew+=fj
            for j in J: used[j]+=fj
            if k>=2:
                m=J[0]+J[1]-2
                if m==0: rew+=fj
                elif m<=K: xn[m]+=fj
        fs=sum(fj for _,fj in f); assert fs<=a
    W={}
    for i in range(1,K+1):
        if y[i]==0: continue
        for h in range(i+1):
            n=y[i]*C[i][h]*gp[h]*ep[i-h]
            if h==1: n-=used[i]*zp[i]; assert n>=0
            w=L*(n//(zp[i]*L))
            if w:
                W[i,i-h]=w
                if h==i: rew+=w
                else: xn[i-h]+=w
    return k,star,a,e,W,f,xn,rew
def run(d,D,CC,verbose=True):
    delta=U//D; z=d*U; x=[mpz(0)]*(K+1); x[d]=L*(d*V//L)
    hist=[]; base=mpz(0); t0=time.time()
    while CC*z>U:
        hist.append((z,x)); k,star,a,e,W,f,xn,rew=step(x,z,d,delta)
        base+=rew; z=e; x=xn
    T0=len(hist)
    print('d',d,'rounds',T0,'base',dec(base,d*V),'left',dec(sum(x),d*V),'%.0fs'%(time.time()-t0),flush=True)
    # reversal
    Y=[[mpz(0)]*(K+1) for _ in range(K+1)]
    for i in range(1,K+1): Y[i][0]=x[i]
    xpost=x; bonus=mpz(0)
    for z,x in reversed(hist):
        k,star,a,e,W,f,xn,rew=step(x,z,d,delta)
        assert xn==xpost
        P=[None]*(K+1)
        for j in range(1,K+1):
            if xn[j]:
                s=sum(Y[j][:j+1]); assert s<=xn[j]
                P[j]=[V*Y[j][c]//xn[j] for c in range(j+1)]
        N=[[mpz(0)]*(K+1) for _ in range(K+1)]
        H=mpz(0)
        for (i,j),w in W.items():
            if j==0: N[i][i]+=w; continue
            p=P[j]
            for c in range(j): N[i][c]+=w*p[c]//V
            N[i][i]+=w*p[j]//V
            if not star and i>j: H+=(i-j)*w*sum(p[:j])//V
        if star:
            fs=mpz(0)
            for J,fj in f:
                fs+=fj
                if k==1: N[1][1]+=fj; N[J[0]][0]+=fj; continue
                i,j=J[0],J[1]; m=i+j-2
                if m>K:
                    N[k][k]+=fj
                    for r in J: N[r][0]+=fj
                    continue
                if m==0:
                    N[i][i]+=fj; N[j][j]+=fj; N[k][0]+=fj
                    for r in J[2:]: N[r][0]+=fj
                    continue
                p=P[m]; q=fj*p[m]//V
                N[i][i]+=q; N[j][j]+=q; N[k][0]+=q
                for r in J[2:]: N[r][0]+=q
                if k>2:
                    q=fj*sum(p[:m])//V
                    N[k][k]+=q
                    for r in J: N[r][0]+=q
                    continue
                for c in range(m):
                    if p[c]==0: continue
                    for l in range(max(0,c-(j-1)),min(c,i-1)+1):
                        q=fj*p[c]*C[i-1][l]*C[j-1][c-l]//(V*C[m][c])
                        if l==i-1: N[i][i]+=q; N[2][0]+=q; N[j][c-l+1]+=q
                        elif c-l==j-1: N[j][j]+=q; N[2][0]+=q; N[i][l+1]+=q
                        else: N[2][2]+=q; N[i][l]+=q; N[j][c-l]+=q
            N[k][0]+=a-fs
        else:
            A=z*(z-e); b=V*H//A; assert b<=V; Vk=V**k
            bp=mpz(1)
            for j in range(k+1):
                q=a*C[k][j]*b**j*(V-b)**(k-j)//Vk
                N[k][j]+=q
                if j==k: bonus+=q
        Y=N; xpost=x
    tot=base+bonus
    print('   bonus',dec(bonus,d*V),'total',dec(tot,d*V),'%.0fs'%(time.time()-t0),flush=True)
    return tot
def dec(n,m,p=16):
    return '0.%0*d'%(p,int(n*mpz(10)**p//m))
if __name__=='__main__':
    d=int(sys.argv[1]); D,CC=(40000,200) if d==3 else (4000,60)
    if len(sys.argv)>2: D,CC=int(sys.argv[2]),int(sys.argv[3])
    run(d,D,CC)
