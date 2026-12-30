# Curated by Paata Ivanisvili
# Test of Lemma 1(b) of constructor_A5.md: |W(tau_m)| <= 2 + C a L min(m,L+1-m)^(-3/2).
import numpy as np
print("   L      a     max|W(tau_m)|   max (|W|-2)_+ min(m,..)^1.5/(aL)   min w_l")
for L in (4,16,64,256,1024):
    for a in (0.5,0.2,0.05,1/(2*np.log2(L)) ):
        b=np.cumprod(np.concatenate(([1.0],1-a/np.arange(1,L))))
        w=b*b[::-1]; m=np.arange(1,L+1); t=(m-a/2)/(L+1-a)
        W=np.abs(np.exp(2j*np.pi*np.outer(t,np.arange(L))) @ w)
        mm=np.minimum(m,L+1-m)
        print(f"{L:5d} {a:7.4f} {W.max():12.4f} {np.max(np.maximum(W-2,0)*mm**1.5/(a*L)):20.4f} {w.min():22.4f}")
