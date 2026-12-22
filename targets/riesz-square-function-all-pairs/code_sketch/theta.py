# theta_l(tau) = A((l+s)/2)-A((l-1)/2)+A((l+d-s)/2)-A((l+d+1)/2), A(a)=arg Gamma(a+i tau/2) (continuous branch)
import numpy as np
from scipy.special import loggamma
def k(l,tau,s,d):
    z=(loggamma((l+s+1j*tau)/2)+loggamma((l-1-1j*tau)/2)-loggamma((l+d-s-1j*tau)/2)-loggamma((l+d+1+1j*tau)/2))
    return np.exp(z)
taus=np.concatenate([np.linspace(1e-4,1,400),np.linspace(1,60,6000),np.geomspace(60,5000,2000)])
def minratio(s,d,L=60):
    worst=1e9;arg=None
    for l in range(L):
        kk=k(l,taus,s,d)
        r=np.sin(np.angle(kk))      # sign of Im k
        i=np.argmin(r)
        if r[i]<worst: worst=r[i];arg=(l,taus[i])
    return worst,arg
if __name__=="__main__":
    for d in range(2,13):
        row=[]
        for s in np.arange(1.05,d,0.25):
            w,a=minratio(s,d,40)
            row.append((round(float(s),2),round(float(w),5),a[0],round(float(a[1]),3)))
        bad=[r for r in row if r[1]<-1e-9]
        print('d',d,'number of s tested',len(row),'bad:',bad[:12])
