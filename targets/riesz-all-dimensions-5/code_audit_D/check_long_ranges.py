# Curated by Paata Ivanisvili
# own test for the audit of n041 D: products (line) x nu_1 for s = 1+b: the field is c*k_b*nu_1, k_b(t)=sign(t)|t|^(-b), 0<b<1. nu_1 is a hierarchical measure on R:
# letter F = both halves (dimension 1; together with the line: 2-dimensional range), E = one half (dimension 0; with the line: 1-dimensional range).
# Long ranges (up to 11 steps) and deep dips of the density D(r)=nu_1(B(x,r))r^(-b). Quotient sum a_k^2/(energy+Lambda^2).
import numpy as np
def test(word,b):
    A=np.ones(1); a=[]; m=1.; n=2**len(word); l=float(n)
    for c in word: A=np.kron(A,[1,1.] if c=='F' else [1,0.])
    A/=A.sum()
    for c in word+' ':
        a.append(m*l**(-b)); l/=2; m/=2 if c=='F' else 1
    g=np.concatenate([np.arange(0,n+1),np.arange(-n+1,0)]).astype(float); k=np.sign(g)*np.abs(np.where(g==0,1,g))**(-b); F=np.fft.irfft(np.fft.rfft(A,2*n)*np.fft.rfft(k),2*n)[:n]
    a=np.array(a); return (F*F*A).sum(),(a*a).sum(),a.max()**2,a.min()/a.max()
for b in (.1,.3,.5,.7,.9):
    print('s=%.1f'%(1+b)); worst=0
    for w in ('EF'*10,'E'*5+'F'*5+'E'*5+'F'*5,'F'*5+'E'*5+'F'*5+'E'*5,'E'*10+'F'*10,'F'*10+'E'*10,'F'*11+'E'*11,'EEF'*7,'EFF'*7,'E'*3+'F'*8+'E'*8+'F'*3,'EEEFFFFFFEEEEEEFFFFF'):
        E,A2,L2,d=test(w,b); worst=max(worst,A2/(E+L2)); print('   %-23s quotient %.3f, energy/sum %.4f, min D/max D %.1e'%(w,A2/(E+L2),E/A2,d))
    rng=np.random.default_rng(1); q=[]
    for _ in range(200):
        p=rng.uniform(.2,.9); w=''.join('F' if rng.random()<p else 'E' for _ in range(16)); E,A2,L2,d=test(w,b); q.append(A2/(E+L2))
    print('   200 random words of length 16: largest quotient %.3f; (1/(1-4^-min(b,1-b))=%.2f is the value for one maximum with geometric sides)'%(max(q),1/(1-4**-min(b,1-b))))
