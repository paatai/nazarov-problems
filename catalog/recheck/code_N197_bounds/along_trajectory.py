# Curated by Paata Ivanisvili
# N197: compares the simulation with the one-step predictions of the recursion along the simulated trajectory (floating point).
# Usage: ./simulation 3 1000000 400 1 60 trace > trace.txt; python3 along_trajectory.py trace.txt
import sys
from math import comb, factorial, sqrt
from itertools import combinations_with_replacement as cwr
K=9
def lists(k):
    if k<=2: return list(cwr(range(1,10),k))
    if k==3: return [J for J in cwr(range(3,8),3) if J[2]>=4]
    return [J for J in cwr(range(3,8),4) if J[2]+J[3]>=8]
def mult(J):
    r=factorial(len(J))
    for v in set(J): r//=factorial(J.count(v))
    return r
LST={k:[(J,mult(J)) for J in lists(k)] for k in (1,2,3,4)}
R=[];n=None
for l in open(sys.argv[1]):
    f=l.split()
    if f[0] in 'RE' and len(f[0])==1: R.append((f[0],int(f[1]),int(f[2]),float(f[3]),float(f[4]),int(f[5]),[0]+[int(v) for v in f[6:]]))
    elif f[0]=='d': d=int(f[1]); n=int(f[3]); fin=l
def step(k,star,q,S,x):
    a=q*x[k]; T=sum(i*x[i] for i in range(1,10)); A=k*a+S-T; r=(S-A)/S; g=A/S
    y=[0]+[x[i]-(a if i==k else 0) for i in range(1,10)]; fl=[]; used=[0]*10; rew=0; xn=[0]*10
    if star:
        L=[0]+[i*y[i]*r**(i-1)/S for i in range(1,10)]
        for J,mu in LST[k]:
            w=a*mu
            for j in J: w*=L[j]
            if w==0: continue
            fl.append((J,w)); rew+=w
            for j in J: used[j]+=w
            if k>=2:
                m=J[0]+J[1]-2
                if m==0: rew+=w
                elif m<=K: xn[m]+=w
    W={}
    for i in range(1,10):
        for h in range(i+1):
            w=y[i]*comb(i,h)*g**h*r**(i-h)-(used[i] if h==1 else 0)
            W[i,i-h]=max(w,0)
            if h==i: rew+=W[i,0]
            else: xn[i-h]+=W[i,i-h]
    return a,A,fl,W,xn,rew
base=0; dev=[0]*10
for t in range(len(R)-1):
    _,k,star,q,S,b,cn=R[t]; x=[c/n for c in cn]
    a,A,fl,W,xn,rew=step(k,star,q,S,x); base+=rew
    for i in range(1,10): dev[i]+=R[t+1][6][i]/n-xn[i]
act=(R[-1][5]-R[0][5])/n
print(fin.strip()); print('base: actual %.7f, sum of one-step predictions %.7f, difference %.2e = %.2f/sqrt(n)'%(act,base,act-base,(act-base)*sqrt(n)))
print('sum of (x_i actual - predicted)*sqrt(n):',' '.join('%.2f'%(v*sqrt(n)) for v in dev[1:]))
Y=[[0]*10 for _ in range(10)]
for i in range(1,10): Y[i][0]=R[-1][6][i]/n
bon=0
for t in range(len(R)-2,-1,-1):
    _,k,star,q,S,b,cn=R[t]; x=[c/n for c in cn]; xp=[c/n for c in R[t+1][6]]
    a,A,fl,W,xn,rew=step(k,star,q,S,x)
    P=[None]*10
    for j in range(1,10):
        s=sum(Y[j]); P[j]=[Y[j][c]/s for c in range(j+1)] if s>0 else [1]+[0]*j
    N=[[0]*10 for _ in range(10)]; H=0
    for (i,j),w in W.items():
        if j==0: N[i][i]+=w; continue
        for c in range(j): N[i][c]+=w*P[j][c]
        N[i][i]+=w*P[j][j]
        if not star: H+=(i-j)*w*(1-P[j][j])
    if star:
        fs=0
        for J,w in fl:
            fs+=w
            if k==1: N[1][1]+=w; N[J[0]][0]+=w; continue
            i,j=J[0],J[1]; m=i+j-2
            if m>K: N[k][k]+=w; [N[r].__setitem__(0,N[r][0]+w) for r in J]; continue
            if m==0: N[i][i]+=w; N[j][j]+=w; N[k][0]+=w; continue
            u=w*P[m][m]; N[i][i]+=u; N[j][j]+=u; N[k][0]+=u
            for r in J[2:]: N[r][0]+=u
            if k>2:
                u=w*(1-P[m][m]); N[k][k]+=u
                for r in J: N[r][0]+=u
                continue
            for c in range(m):
                for l in range(max(0,c-(j-1)),min(c,i-1)+1):
                    u=w*P[m][c]*comb(i-1,l)*comb(j-1,c-l)/comb(m,c)
                    if l==i-1: N[i][i]+=u; N[2][0]+=u; N[j][c-l+1]+=u
                    elif c-l==j-1: N[j][j]+=u; N[2][0]+=u; N[i][l+1]+=u
                    else: N[2][2]+=u; N[i][l]+=u; N[j][c-l]+=u
        N[k][0]+=a-fs
    else:
        p=H/A
        for j in range(k+1): N[k][j]+=a*comb(k,j)*p**j*(1-p)**(k-j)
        bon+=a*p**k
    Y=N
ab=float(fin.split('bonus')[1].split()[0])
print('bonus: actual %.7f, predicted along the trajectory %.7f, difference %.2f/sqrt(n)'%(ab,bon,(ab-bon)*sqrt(n)))
