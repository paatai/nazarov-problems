# Curated by Paata Ivanisvili
# Theorem 3 in the dangerous regime: small gap, unequal lengths
import numpy as np
from flux2 import gram, ratio
for S in ([(0,1.)],[(0,.7),(.75,1.05)],[(0,.5),(.52,1.02)]):
    for l1,g in ((.6,.003),(.6,.02),(.8,.003),(.8,.05),(.5,.003)):
        for t in (8.,16.):
            T=[(0,l1),(round(l1+g,4),round(1+g,4))]; h=.01 if t<10 else .008; c=(S[0][0]+S[-1][1])/2; X=(S[-1][1]-S[0][0])*1.3; xg=c+np.arange(-X,X+h/2,h)+h/7; o,N=gram(S,T,t,xg); W1,W2,La,a=o.T; ab=La-(W1+W2)/2; k=np.argmax(a)
            # W_i does not decay inside the window for tiny gaps, so the Hilbert transform is taken of ab only (ab = 0 far away)
            print("S",S,"T",T,"t",int(t),"flux quotient ab %.3f a %.3f | max ab %.3f max a %.3f | at x_0: W1 %.3f W2 %.3f Lam/2 %.3f"%(ratio(ab,xg,1.,h)[0],ratio(a,xg,1.,h)[0],ab.max(),a.max(),W1[k],W2[k],La[k]/2),flush=True)
