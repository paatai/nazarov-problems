# Curated by Paata Ivanisvili
# Counterexample to inequality (S) of constructor_A.md (Proposition 4): K = {6}, three atoms, mass 11.934. 200, 400 and 1000 bits.
from recheck import *
w=[0.167,0.673,0.16]; s=sum(w); x=[0.3556,0.9791,0.5985]; K=[6]
for prec in (200,400,1000):
    ctx.prec=prec
    for M in (11.934,):
        atoms=[(M*a/s,b) for a,b in zip(w,x)]; c2,I=minimizer_hp(atoms,K); lc,_=cost_hp(atoms,K)
        print("prec %d M=%.3f: cost^2 = %.10f, int|v|^2 dmubar = %.10f, Psi_1 = %.10f, ratio %.6f; log cost %.6f, log D(M,1) %.6f" % (prec,M,c2,I,Psi(1,c2),I/Psi(1,c2),lc,logD(M,1)))
