# Curated by Paata Ivanisvili
# own test for the audit of n041 D: is the term Lambda^2 mu(R^d) in Theorem 2 needed? Products (line) x nu_1, s=1+b (see check_long_ranges.py), and planar words (see check_hierarchical.py).
# The words end with F...F (S...S), so that the density tends to 0 at the smallest scales, as it must if the energy is finite. Printed: the smallest value of energy/sum a_k^2.
import numpy as np, itertools, random
def energy(word,b,Fk,n):
    A=np.ones(1); a=[]; m=1.; l=float(n)
    for c in word: A=np.kron(A,[1,1.] if c=='F' else [1,0.])
    A/=A.sum()
    for c in word+' ':
        a.append(m*l**(-b)); l/=2; m/=2 if c=='F' else 1
    F=np.fft.irfft(np.fft.rfft(A,2*n)*Fk,2*n)[:n]; a=np.array(a); return (F*F*A).sum()/(a*a).sum()
for b,tail in ((.3,8),(.5,5),(.7,5)):
    L=11; n=2**(L+tail); g=np.concatenate([np.arange(0,n+1),np.arange(-n+1,0)]).astype(float); Fk=np.fft.rfft(np.sign(g)*np.abs(np.where(g==0,1,g))**(-b))
    for l0 in (5,8,11):
        n0=2**(l0+tail); g0=np.concatenate([np.arange(0,n0+1),np.arange(-n0+1,0)]).astype(float); F0=np.fft.rfft(np.sign(g0)*np.abs(np.where(g0==0,1,g0))**(-b))
        r=min((energy(''.join(w)+'F'*tail,b,F0,n0),''.join(w)) for w in itertools.product('EF',repeat=l0)); print('s=%.1f, all %4d words of length %2d followed by F^%d: smallest energy/sum a_k^2 = %.4f for %s'%(1+b,2**l0,l0,tail,r[0],r[1]))
from check_hierarchical import test
random.seed(2); R=[]
for L in (4,6):
    R=[]
    for _ in range(120):
        w=''.join(random.choice('SSLDLP') for _ in range(L))+'SSSS'; E,A2,L2,a=test(w); R.append((E/A2,w))
    print('planar words, s=1.5, length %d followed by SSSS: smallest energy/sum a_k^2 = %.4f for %s'%((L,)+min(R)))
