# Curated by Paata Ivanisvili
import json, sympy as sp
from fractions import Fraction as Fr
from assemble_all import DATA, decompose
from full import nullspace_forms, lp_add, beta
P,Q,R=sp.symbols('P Q R')
sos=json.load(open("sos13.json")); out={}
for s,(H,K,c) in DATA.items():
    F=nullspace_forms(H,K); L={}
    for cf,f in zip(c,F): L=lp_add(L,{k:Fr(cf)*v for k,v in f.items()})
    W=decompose(L,H,K); W[0]=sp.expand(W[0]+sum(P**i*Q**(H-1-i) for i in range(H))-R**(H-1))
    b=dict(beta(L)); b[(H,0)]=b.get((H,0),0)+1; b[(1,0)]=b.get((1,0),0)-1
    d={"H":H,"K":K,"beta":{"%d,%d"%k:str(v) for k,v in sorted(b.items()) if v!=0},
       "W":[[[list(m),str(cc)] for m,cc in sp.Poly(w,P,Q,R).terms()] for w in W]}
    if s==5: d["cert"]={"type":"coefficients","n0":1}
    if s==7: d["cert"]={"type":"coefficients","n0":2}
    if s==9: d["cert"]={"type":"discriminant","n0":1}
    if s==11: d["cert"]={"type":"discriminant","n0":2}
    if s==13:
        assert c==sos["c"]; sc=Fr(sos["scale"]); nr=Fr(sos["nr"]); bl=[]
        for (sh,g),G in zip(sos["blocks"],sos["G"]):
            w=[i+2*j for i,j in g]
            bl.append({"factor":sh,"monomials":g,"G":[[str(nr*Fr(G[a][b])/sc**(w[a]+w[b]+sh[0]+2*sh[1])) for b in range(len(g))] for a in range(len(g))]})
        d["cert"]={"type":"sos","n0":5,"blocks":bl}; assert sos["x0"]==2
    out[str(s)]=d
json.dump(out,open("/agent/repos/nazarov-problems/targets/riesz-null-forms-integer/code_A/forms_alldim.json","w"),indent=0)
