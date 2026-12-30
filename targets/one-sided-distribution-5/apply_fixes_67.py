# Curated by Paata Ivanisvili
# The corrections F1-F6 of the hostile audit of the sixth and the seventh text as old/new pairs.
# Usage: python3 apply_fixes_67.py <folder with constructor_6.md and constructor_7.md> <output folder>
# The audited texts stay unchanged; the corrected ones are constructor_6_v2.md, constructor_7_v2.md.  Every old text must occur exactly once.
import sys,hashlib,os
S,O=sys.argv[1:3]; md=lambda b:hashlib.md5(b).hexdigest()
A6=[
('head',"**Status: Theorems S, T and Corollary U PROVED (Sections 2-9); not audited.**","**Status: Theorems S, T and Corollary U PROVED (Sections 2-9). State of the checks: `AUDIT.md`, Section 10.**"),
('F1',r"If $y\notin C_\nu$, then $|x-y|\ge\frac12>\frac{m^3}{|x|}$, since $|x|\ge2D_0\ge M^3$. The same for $\Sigma'$.",r"If $y\notin C_\nu$, then $|y+\nu|\ge\frac12$ and $|x+\nu|\le\frac{S_1}D\le\frac14$, so $|x-y|\ge\frac14>\frac{m^3}{|x|}$, because $m=\frac M3$ and $|x|\ge2D_0\ge10400\,\sigma r_0\ge10^4M^3$. For $\Sigma'$ the same holds with $0.58\,S_1$ in place of $S_1$."),
('F5',"## 2. Conventions and parameters","*The condition on X.* In 1. of LB and in Corollary U it says that the norms of f and f^ on (-infinity,-X) are at most e^{-M} <= (log_2 X)^{-200}. So as proved below the theorems do not cover functions with heavier tails along the sequence. The condition can be dropped: `audit_hostile_67.md`, Section 7.3 (hostile auditor; read by the integrator).\n\n## 2. Conventions and parameters"),
('F6a',r"*Proof of Theorem S.* Let $c(\sigma)=\frac12c_*(2\sigma)$; $c_*$ is nonincreasing.",r"*Proof of Theorem S.* Let $c(\sigma)=\frac12c_*(2\sigma)$; $c_*$ is nonincreasing. Let $M_0(\sigma)$ be so large that Proposition 8 can be used with $(\sigma,M)$ and with $(2\sigma,0.58M)$, and Theorem J with $\frac M3$."),
('F6c',"can be replaced by (alpha(Z+beta), alpha^{-1}(Z+gamma)).","can be replaced by (alpha(Z+beta), alpha^{-1}(Z+gamma)). (A translation or a modulation moves the half-lines by a bounded amount; the interval between 0 and the new end point has to be added to E or to Sigma.)"),
('F6d',"*The window.*","*Letters with two meanings.* n is the number of factors in the cut-off below, and an index in a_n; q is an integer in Proposition 4 and a function in the proof of Lemma 6.\n\n*The window.*"),
]
A7=[
('head',"**Status: Theorems V and W PROVED (Sections 2-9); not audited.**","**Status: Theorems V and W PROVED (Sections 2-9). State of the checks: `AUDIT.md`, Section 10.**"),
('F3',"4. 2. and 3. hold for Sigma.","4. 2. and 3. hold for Sigma.\n\n(Measurability: Q-Q may be replaced by the smaller set {u : |Q cap (Q+u)| > 0}. It is open, because u -> |Q cap (Q+u)| is continuous, and it is symmetric. Only this set is used: in (3.2) alpha_t(u) = 0 if |Q cap (Q-u)| = 0 for all clusters Q of the window. So E and Sigma may be changed on null sets.)"),
('F6b',"There is a smooth function a (a = 1","There is a function a of the class C^{N-1}, N = ceil(20M), (a = 1"),
('F4',"> - (1+|E|)(1+|Sigma|) <= M^{1/4}.","> - (1+|E cap (-16 r_0,0)|)(1+|Sigma cap (-16 r_0,0)|) <= M^{1/4}."),
('F4b',"*Meaning.* In a critical dense chain","*Two remarks on the hypotheses.* (1) The audited version had |E| and |Sigma| in the third condition. The proof uses only the sets E_0, Sigma_0 in (-2R,0) = (-16 r_0,0). This matters: if the mass is K/i in all blocks i <= e^{M/400}, then |E| is about KM/400. (2) The condition on X says that the norms of f and f^ on (-infinity,-X) are at most e^{-M} <= (log_2 X)^{-400}. It can be dropped in both theorems: `audit_hostile_67.md`, Section 7.2 (hostile auditor; read by the integrator).\n\n*Meaning.* In a critical dense chain"),
('F2',r"Let $M$ be large and in the sequence, $R=8r_0$, $M'=\frac M{40}$.",r"We may assume $\lambda\le1$. Indeed, let $\lambda>1$. For large $M$ and $|x|\ge r_0$ we have $\frac{\sigma M}{|x|}<1<\lambda$, so by the first hypothesis no point $y$ of the set satisfies $\frac{\sigma M}{|x|}<|x-y|<\lambda$. Hence the first hypothesis and all clusters $Q(x)$ remain the same if $\lambda$ is replaced by 1."+"\n"+r"Let $M$ be large and in the sequence, $R=8r_0$, $M'=\frac M{40}$."),
('F6d',"*Bumps.* Let $q_0$","*Letters with two meanings.* $\\nu$ is a function in the proof of Lemma 4; $T_i$ are intervals and $T_t$ is a Taylor polynomial; $n$ is the number of factors in $\\varkappa_M$ and, from Section 6 on, the index of a block.\n\n*Bumps.* Let $q_0$"),
]
H={6:"F1, F5, F6 (a), (c), (d)",7:"F2, F3, F4, F5, F6 (b), (d)"}
for k,A in ((6,A6),(7,A7)):
    src='constructor_%d.md'%k; b=open(os.path.join(S,src),'rb').read(); m=md(b); t=b.decode('utf-8')
    for i,o,n in A:
        c=t.count(o); assert c==1,(k,i,c,o[:90]); t=t.replace(o,n)
    head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
    t=head+'\n*(Version 2, 30 December 2026: `'+src+'`, md5 '+m+', with the corrections '+H[k]+' of the hostile audit (`audit_hostile_67.md`). The audited version is kept unchanged.)*\n'+t[len(head):]
    out='constructor_%d_v2.md'%k; open(os.path.join(O,out),'w',encoding='utf-8').write(t); print(out,m,len(A),'replacements, md5',md(t.encode('utf-8')))
