# Independent numerical tests of the identity for A=x^4 with general q (Section 8.2) and of the resulting criterion.
import numpy as np, mpmath as mp
from common import *
mp.mp.dps=60
def P6(Y,W,V,Q,S,Z): return (4*Y**2+Q**2)**3/16+32*(V+Q*S/4)**2+8*(Z-Y*S)**2+80*Y**2*W**2+16*Y*Q*W*S+12*Q**2*W**2+12*Y**2*S**2+5*Q**2*S**2
def G(Y,W,Q,S):
    f=lambda a,b: mp.mpf(a)/b
    return (-f(8,5)*Y**5+12*Y**4*W+3*Y**4-f(3,2)*Y**3*Q**2+4*Y**3*Q*S-16*Y**3*W+f(4,3)*Y**3+6*Y**2*Q**2*W+f(3,2)*Y**2*Q**2-4*Y**2*Q*S-f(11,16)*Y*Q**4+5*Y*Q**3*S-4*Y*Q**2*W+f(1,2)*Y*Q**2
      -Y*Q*S-16*Y*W**2-4*Y*W-3*Y*S**2+4*Y+Q**4*W-f(1,8)*Q**4+f(11,8)*Q**3*S+f(3,2)*Q**2*W-f(1,2)*Q**2-2*Q*W*S+Q*S+32*W**3+12*W**2+14*W*S**2-12*W-S**2)
def D(Y,W,V,Q,S,Z):
    """density computed from matrices: per-bond grouping of closed walks, evaluated through the site densities of a chain"""
    q=[2*S-Q,Q,4*Z-2*S-Q]; y=[2*W-Y,Y,4*V-2*W-Y]; p=[1+y[i]-q[i]**2/8 for i in range(3)]; u=[a*a for a in p]
    h=lambda k,*z: mp.mpf(1) if k==0 else (z[0]**k if len(z)==1 else sum(z[0]**i*h(k-i,*z[1:]) for i in range(k+1)))
    J6=2*u[0]**3+6*u[0]**2*u[1]+6*u[0]*u[1]**2+6*u[0]*u[1]*u[2]+3*u[0]**2*h(2,q[0],q[0],q[1],q[1])+6*u[0]*u[1]*h(2,q[0],q[1],q[1],q[2])+6*u[0]*h(4,q[0],q[1])+q[0]**6
    J4=2*u[0]**2+4*u[0]*u[1]+4*u[0]*h(2,q[0],q[1])+q[0]**4; J2=2*u[0]+q[0]**2
    return J6/6-J4/2-J2-4*mp.log(p[0])+mp.mpf(5)/3
rng=np.random.default_rng(3)
print('(a) [D - G + G(shifted) - P6]/t^7 for (Y,W,V,Q,S,Z)=(t Y0,t^2 W0,t^3 V0,...), t=10^-2,10^-3,10^-4')
for k in range(4):
    c=[mp.mpf(float(x)) for x in rng.uniform(-1,1,6)]; out=[]
    for e in (2,3,4):
        t=mp.mpf(10)**-e; Y,W,V,Q,S,Z=t*c[0],t**2*c[1],t**3*c[2],t*c[3],t**2*c[4],t**3*c[5]
        r=D(Y,W,V,Q,S,Z)-G(Y,W,Q,S)+G(4*V-2*W-Y,2*V-W,4*Z-2*S-Q,2*Z-S)-P6(Y,W,V,Q,S,Z); out.append(mp.nstr(r/t**7,8))
    print('   ',out)
print('(b) sum of D_n equals the coefficient side of the sum rule for finite perturbations:')
A=[0,0,0,0,1.0]
for k in range(3):
    M=60; p=np.ones(M); q=np.zeros(M); p[20:30]=1+rng.uniform(-.4,.4,10); q[20:30]=rng.uniform(-.8,.8,10)
    s=mp.mpf(0); yy=lambda n: p[n]-1+q[n-1]**2/8
    for n in range(5,45):
        Y=yy(n+1);W=(yy(n)+yy(n+1))/2;V=(yy(n)+2*yy(n+1)+yy(n+2))/4;Q=q[n];S=(q[n-1]+q[n])/2;Z=(q[n-1]+2*q[n]+q[n+1])/4
        s+=D(*[mp.mpf(float(x)) for x in (Y,W,V,Q,S,Z)])
    print('   ',float(s)-H_partial(A,p,q)[-1])
print('(c) c_n=.15 n^-g cos(n^b), r_n=.3 n^-g sin(n^b): p=1+(-1)^n c_n + eps_n, q=(-1)^n r_n;  partial sums S_K, sum P6, and the four norms')
n=np.arange(1,400001,dtype=float); sg=np.where(np.arange(1,400001)%2==0,1.,-1.); K=[1000,10000,100000,399000]
def seqs(p,q):
    y=p[1:]-1+q[:-1]**2/8          # y[i] = y_{i+1}
    # index n (0-based site n>=1): Y=y_{n+1}=y[n], y_n=y[n-1], y_{n+2}=y[n+1]
    m=np.arange(1,len(q)-2); Y=y[m];W=(y[m-1]+y[m])/2;V=(y[m-1]+2*y[m]+y[m+1])/4;Q=q[m];S=(q[m-1]+q[m])/2;Z=(q[m-1]+2*q[m]+q[m+1])/4
    return Y,W,V,Q,S,Z
for g,b,corr in ((.2,.3,True),(.2,.3,False),(.2,.6,True),(.13,.3,True),(.3,.6,False),(.22,.92,True)):
    c=.15*n**-g*np.cos(n**b); r=.3*n**-g*np.sin(n**b); p=1+sg*c-(r**2/8 if corr else 0); q=sg*r
    H=H_partial(A,p,q); Y,W,V,Q,S,Z=seqs(p,q); s6=np.cumsum(P6(Y,W,V,Q,S,Z))
    print(f'  g={g} b={b} corrected={corr}: S_K increments {np.diff([H[k] for k in K])}  sum P6 increments {np.diff([s6[k] for k in K])}')
    print(f'       sum V^2 {np.diff([np.cumsum(V**2)[k] for k in K])} sum Z^2 {np.diff([np.cumsum(Z**2)[k] for k in K])} sum y^6+q^6 {np.diff([np.cumsum(Y**6+Q**6)[k] for k in K])}')
