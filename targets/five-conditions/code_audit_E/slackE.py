# Curated by Paata Ivanisvili
# Example 2' of the report: the elementary inequalities of its proof, checked for m <= 20000 (sums to 60000 terms plus the integral as a bound for the rest)
import numpy as np
K=np.arange(60000.0); e=np.exp(-np.sqrt(K)/2); M=60000; rest=(4*np.sqrt(M)+8)*np.exp(-np.sqrt(M)/2)
S=np.cumsum(e[::-1])[::-1]+rest; m=np.arange(20001); print('S(m) <= 13 sqrt(m+1) e^{-sqrt m/2}: largest ratio %.4f'%(S[m]/(13*np.sqrt(m+1)*e[m])).max(),'; S(m) <= (4 sqrt m+9)e^{..}: %.4f'%(S[m]/((4*np.sqrt(m)+9)*e[m])).max())
T=np.cumsum((1/(K+1)**2)[::-1])[::-1]+1/M; print('sum_{k>=m}(k+1)^-2 <= 2/(m+1): %.4f'%(T[m]*(m+1)/2).max())
P=np.cumsum(np.exp(np.sqrt(K)/2)/np.sqrt(K+1)); l=np.arange(20001); print('sum_{k<=l} e^{sqrt k/2}/sqrt(k+1) <= 4 e^{sqrt(l+1)/2}: %.4f'%(P[l]/(4*np.exp(np.sqrt(l+1)/2))).max())
Aw=K/(K+2); Av=2*np.exp(np.sqrt(K)-np.sqrt(K+1))-1; print('|A^w A^v| for k>=3: min %.4f; k=0,1,2: '%(Aw*Av)[3:].min(),(Aw*np.abs(Av))[:3].round(4))
worst=9
for mm in list(range(12,200))+[300,1000,5000,14000]:
    r=int(np.floor(np.sqrt(mm))); assert r*r>=mm/2
    j=np.arange(2*mm,4*mm); g=np.concatenate([np.zeros(mm),(Aw*Av*np.exp(np.sqrt(K)/2)/(K+1))[mm:4*mm]]); G=np.cumsum(g)[j]; vR=np.exp(-np.sqrt(j))-np.exp(-np.sqrt(j+1))
    assert (G>=0.06*r/mm*np.exp(np.sqrt(j)/2)).all() and (vR>=np.exp(-np.sqrt(j))/(8*np.sqrt(mm))).all()
    worst=min(worst,((G**2*vR).sum())*np.sqrt(mm))
print('int over the R_j, 2m<=j<4m, times sqrt m: at least %.4f (4e-4 claimed)'%worst)
