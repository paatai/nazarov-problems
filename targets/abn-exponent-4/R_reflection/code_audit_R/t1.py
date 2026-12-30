# Curated by Paata Ivanisvili
from gram import *
from abn_hp import delta
# consistency: sup_x of sum K vs delta ; reality test
S=[(0,1),('1.12','1.3')]; Sig=[(0,'0.62'),('0.9','1.28')]
LS=1.18; LG=1.0
for T in (6,12,18,24,30):
    t=T/(LS*LG); g=Gram(S,Sig,t)
    v=delta(S,[(0,A('0.62')*A(t)),(A('0.9')*A(t),A('1.28')*A(t))])[0]
    row=[]
    for x in ('-0.2','0.05','0.3','0.5','0.7','0.95','1.06','1.2','1.4'):
        K=g.K(x); r=relmax(conj(K),K)/(2*t); e1,e2=eigs(K); pe=float((K[0,0]+K[0,1]+K[1,0]+K[1,1]).real.log())
        row.append(f"x={x}: psi={r:.4f} (e1={e1/(2*t):.3f},e2={e2/(2*t):.3f},pe={pe/(2*t):.3f})")
    print(f"T={T} n={g.n} Phi={v:.4f}"); print("   "+"\n   ".join(row))
