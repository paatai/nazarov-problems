# Curated by Paata Ivanisvili
# The corrections P1-P5 of the hostile audit of the third text as old/new pairs.  Usage: python3 apply_fixes_3.py <folder with constructor_3.md> <output folder>
# The audited text stays unchanged; the corrected one is written as constructor_3_v2.md.  Every old text must occur exactly once.
import sys,hashlib,os
S,O=sys.argv[1:3]; md=lambda b:hashlib.md5(b).hexdigest()
A=[
('P1a',"*Meaning.* Theorem K is question (a) up to logarithms for all sets without critical lags beyond a power of M.",
"*Meaning.* Theorem K is question (a) up to logarithms for all sets without critical lags beyond a power of M that satisfy the mild condition 4. (Condition 4 is superfluous: `audit_hostile_3.md`, A1, and Theorem J+ in `blind_reconstruction_3.md`, two different proofs.)"),
('P1b',"* **Not decided [open].** Sets with critical lags at arbitrarily large scales.",
"* **Not decided [open].** Sets with critical lags at arbitrarily large scales (and, with this text alone, functions that violate condition 4 of NL; by the audit, A1, this second kind does not occur)."),
('P2a',"> Then for every sufficiently large M of the sequence one of the two sets has a critical lag at a scale r >= exp(M^{c(K)}).",
"> Then for every sufficiently large M of the sequence one of the two sets has a critical lag at a scale r >= exp(M^{c(K)}).\n\n*Improvement of the audit (A2 there; checked by the integrator).* With Theorem 1 of `one-sided-distribution-3` for J = 4 + 2M^t dyadic intervals in place of Theorem L one gets a critical lag at a scale r >= exp(M^t) for every t < 1/2, with no dependence on K. (For t < 1/2 both checks of that theorem are complete. With its full strength, which has the hostile audit only, every t < 1 is allowed.)"),
('P2b',"In a critical chain of [4B] they must occur at scales r with log log r >= c(K) log M; they cannot stop during the first stages of the chain.",
"In a critical chain of [4B] they must occur at scales r with log log r >= t log M, for every t < 1/2 (see the improvement above)."),
('P3',"Everything else is allowed. E may have clusters of any kind,","(E and Sigma may be changed on null sets.) Everything else is allowed. E may have clusters of any kind,"),
('P4',"$f_m=f\\mathbf 1_{Q_m}$ and $f_m^\\sharp=f\\mathbf 1_{\\widehat Q_m}$. By (3.1):","$f_m=f\\mathbf 1_{Q_m}$ and $f_m^\\sharp=f\\mathbf 1_{\\widehat Q_m}$ (not to be confused with $f^\\sharp=\\overline{\\hat f}$). By (3.1):"),
('P5',"*Proof of Theorem K.* We may assume $\\|f\\|\\le1$.","*Proof of Theorem K.* (The hypotheses of the quoted theorem are checked one by one in `audit_hostile_3.md`, 1.5.) We may assume $\\|f\\|\\le1$."),
]
src='constructor_3.md'; m='d1f1f3e2239573e518b71c457d764ccc'
b=open(os.path.join(S,src),'rb').read(); assert md(b)==m; t=b.decode('utf-8')
for i,o,n in A:
    c=t.count(o); assert c==1,(i,c,o[:90]); t=t.replace(o,n)
head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
t=head+'\n*(Version 2, 30 December 2026: `'+src+'`, md5 '+m+', with the corrections P1-P5 of the hostile audit (`audit_hostile_3.md`). The audited version is kept unchanged. State of the checks: `AUDIT.md`.)*\n'+t[len(head):]
open(os.path.join(O,'constructor_3_v2.md'),'w',encoding='utf-8').write(t); print(len(A),'replacements, md5',md(t.encode('utf-8')))
