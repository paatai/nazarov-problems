# Curated by Paata Ivanisvili
# walk on {0..M}, up q, down 1: nonzero spectrum q+1-2 sqrt q cos(k pi/(M+1)), i.e. in [(sqrt q-1)^2,(sqrt q+1)^2].
# f with levels in the TOP BAND [D, top], D = 4 sqrt q = top - bottom:  then |l1-l2| <= bottom <= j <= top <= l1+l2 for every level j of every product f_{l1} f_{l2} (j = 0 only for l1 = l2).
# So every certificate that uses only levels, pair products with the triangle rule, Gamma and exchange applies to this chain.   p = 4: value of [E f^3Nf + (lam/2) E f^2 N f^2]/(D E f^4), lam = 3 (C = 1.5)
import numpy as np, math, sys, time, hyp, hyp2
q=float(sys.argv[1]);p=4.;s=math.sqrt(q);bot=(s-1)**2;top=(s+1)**2;D=4*s*(1+1e-9);kp=q+1-q**.25-q**.75
print('q %g: gap %.4f, top %.4f, D = %.4f, 2D-top = %.3f (>=0 needed); limit M->oo of the value: lam 0: %.4f, lam 3: %.4f'%(q,bot,top,D,2*D-top,kp/D,(kp+1.5*bot)/D))
for M in [int(a) for a in sys.argv[2].split(',')]:
    t0=time.time();S=hyp2.setup(M,q,D,p);ev=S['ev'];nz=ev[1:];v0,_=hyp.best(S,0.,12);v3,u=hyp.best(S,1.5,12)
    print('  M %4d: levels of f %d, orth err %.0e, gap %.4f top %.4f: value lam=0 %.4f, lam=3 %.4f   [%.0fs]'%(M,S['L'],S['err'],nz.min(),nz.max(),v0,v3,time.time()-t0),flush=True)
