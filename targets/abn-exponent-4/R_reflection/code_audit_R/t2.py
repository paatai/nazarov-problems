# Curated by Paata Ivanisvili
from gram import *
S=[(0,1),('1.12','1.3')]; Sig=[(0,'0.62'),('0.9','1.28')]
LS=1.18; LG=1.0
for T in (10,20,30):
    t=T/(LS*LG); g=Gram(S,Sig,t)
    print(f"T={T}")
    for c,adm in (('0.65','adm'),('0.75','adm'),('0.9','adm'),('1.0','adm'),('1.05','adm'),('0.55','NOT'),('1.15','NOT'),('1.21','adm')):
        out=[]
        for dx in ('0.02','0.05','0.1','0.2','0.3','0.5'):
            cc=A(c); d=A(dx); r=relmax(g.K(cc+d),g.K(cc-d))/(2*t); out.append(f"{r:.4f}")
        print(f"   c={c} {adm}: rho(dx=.02,.05,.1,.2,.3,.5) = "+" ".join(out),flush=True)
