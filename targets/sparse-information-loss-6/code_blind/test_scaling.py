# Curated by Paata Ivanisvili
# test: t*I_t/(P|F|^(q-1)) (from test_lemma1.py with eps=0) equals the normalized form I_1 of form.py in the frame e_1=V/|V|
import test_lemma1 as L, form, numpy as np
from mpmath import mpf
from poly import TABQ
L.eps=mpf(0); L.Pp[(0,0,0,0)]=L.Pp.get((0,0,0,0),mpf(0))+25
P,V,pi,D,Pt,Q,S,s,I=L.run(TABQ); f=lambda a:np.array([[float(x) for x in r] for r in a]) if isinstance(a[0],list) else np.array([float(x) for x in a])
P=float(P);V=f(V);pi=f(pi);D=f(D);Pt=float(Pt);S=float(S);t=float(s);nV=np.linalg.norm(V);F=np.hypot(P,nV)
O=np.linalg.qr(np.column_stack([V/nV,np.eye(3)[:,1:]]))[0]; O[:,0]*=np.sign(O[:,0] @ V)
v=form.I1(np.array([t*Pt/P]),(O.T @ D @ O*t/P)[None],(O.T @ pi*t/P)[None],np.array([t*t*S/P]),np.array([P/F]),np.array([nV/F]))[0]
print('P = %.3f, normalized form %.12f, from (2.2) %.12f'%(P,v,t*float(I)/(P*F**-0.5)))
