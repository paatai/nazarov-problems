# Curated by Paata Ivanisvili
"""On which intervals of anc/lower_table.txt does the verified lower bound of blind_reconstruction_A4.md (Proposition 3, code_blind_A4/planar_lower.txt) imply the table?
Both functions are piecewise linear, so the break points suffice. (That bound starts at rho0 = 0.5778, which is an a priori bound there, Lemma 1(b).)"""
import os, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'../../../targets/central-section-perimeters-3/code_blind_A4/planar_lower.txt')
L=[list(map(float,l.split()[:4])) for l in open(D) if 'verified' in l]; x=[L[0][0]]+[r[1] for r in L]; y=[L[0][2]]+[r[3] for r in L]
T=[list(map(float,l.split())) for l in open(os.path.join(H,'../anc/lower_table.txt')) if l[0]!='#' and l.strip()]; ok=[]
for i,(a,b,c,l,k) in enumerate(T):
    p=[max(a,.5778)]+[t for t in x if max(a,.5778)<t<b]+[min(b,x[-1])]; ok.append(all(np.interp(t,x,y)>=l+k*(t-c)+1e-9 for t in p))
print('intervals of the table that follow:',' '.join(str(i) for i,o in enumerate(ok) if o))
