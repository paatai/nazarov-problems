# Curated by Paata Ivanisvili
# The corrections F1-F7 of the hostile audit of the texts 8 to 11 as old/new pairs.
# Usage: python3 apply_fixes_811.py <folder with constructor_8.md ... constructor_11.md> <output folder>
# The audited texts stay unchanged; the corrected ones are constructor_k_v2.md.  Every old text must occur exactly once.
import sys,hashlib,os
S,O=sys.argv[1:3]; md=lambda b:hashlib.md5(b).hexdigest()
X="*The condition on X.* It says that the norms of f and f^ on (-infinity,-X) are at most e^{-M}, where X is at most doubly exponential in M; heavier tails are not covered by the proofs below. The condition can be dropped: `audit_hostile_811.md`, Section %s (hostile auditor; read by the integrator)."
A={
8:[('head',"**Status: Theorems X and Y PROVED (Sections 2-6); not audited.**","**Status: Theorems X and Y PROVED (Sections 2-6). State of the checks: `AUDIT.md`, Section 11.**"),
('F7a',"There are R <= C r_0 and a smooth function a (a = 1","There are R <= C r_0 and a function a of the class C^{N-1}, N = ceil(20M), (a = 1"),
('F7d',"5. 2., 3., 4. hold for Sigma.","5. 2., 3., 4. hold for Sigma.\n\n(Difference sets Q-Q are used up to null sets, as in `constructor_7_v2.md`, SC.)"),
('F3',"> - (1+|E|)(1+|Sigma|) <= M^{1/4}.","> - (1+|E cap (-C r_0,0)|)(1+|Sigma cap (-C r_0,0)|) <= M^{1/4}, C = 2C(sigma) with the constant of Theorem X."),
('F3b',"*Meaning.* A critical dense chain is","*Remarks on the hypotheses.* (1) The audited version had |E| and |Sigma| in the third condition of Theorem Y. The proof uses only E_0, Sigma_0 in (-2R,0). This matters: if the blocks have the mass M^{1/20}/i for all i <= e^{M/400}, then |E| is of the order M^{21/20}. (2) "+X%"8.2"+"\n\n*Meaning.* A critical dense chain is"),
('F7a2',r"C_9=2^{a+1}\text{ with an integer }a,",r"C_9=2^{a+1}\text{ with the least integer }a\text{ such that}"),
('F2',"Let $M$ be large and in the sequence, $n=M^{1/20}$.",r"We may assume $\lambda\le1$: if $\lambda>1$, then for $|x|\ge r_0$ and large $M$ no point $y$ of the set satisfies $\frac{\sigma M}{|x|}<|x-y|<\lambda$, so the hypotheses and the clusters do not change if $\lambda$ is replaced by 1."+"\n"+r"Let $M$ be large and in the sequence, $n=M^{1/20}$ (a real number $\ge1$ is enough in SB)."),
],
9:[('head',"**Status: Theorem Z and Corollary Z1 PROVED (Sections 2-5); not audited.**","**Status: Theorem Z and Corollary Z1 PROVED (Sections 2-5). State of the checks: `AUDIT.md`, Section 11.**"),
('F6',"*The idea.* In [C6]",X%"8.3 (see also `addendum_9.md`, Section 2)"+"\n\n*The idea.* In [C6]"),
('F1',r"in different cells $\ge\frac12>\frac{m^3}{|x|}$;",r"and if $y$ does not lie in the cell $C_\nu$ of $x$, then $|y+\nu|\ge\frac12$ and $|x+\nu|\le\frac{S_1}D\le\frac14$, so $|x-y|\ge\frac14>\frac{m^3}{|x|}$, because $|x|\ge2D_0\ge10^4M^3$;"),
],
10:[('head',"**Status: Theorem Q and Corollary Q1 PROVED (Sections 2-4); not audited.**","**Status: Theorem Q and Corollary Q1 PROVED (Sections 2-4). State of the checks: `AUDIT.md`, Section 11. This Theorem Q is not the Theorem Q of the fifth text and of the sheet; in `AUDIT.md` it is called Q10.**"),
('F5',"so Theorem Q would be the second half of a proof for general sets, if such a structure theorem were available with the necessary precision [heuristic].","but there the windows have a size of the order M^{1/2}, which is not covered here [heuristic]. The windows W_1, W_2 are fixed while M -> infinity. For r >= 1 this excludes every far content, even without condition 2.: Theorem T1 in `audit_hostile_811.md`, Section 3.3 (hostile auditor; read by the integrator)."),
('F6',"*The new point.* Let g in Gamma",X%"8.3 and Theorem T1 in Section 3.3"+"\n\n*The new point.* Let g in Gamma"),
('F4',r"(If $D_0$ lies within $1$ of a point of $\Lambda_1$, shift the boundary point by at most 1 into a gap.)",r"The boundary point: let $x_1$ be the largest point of $\Lambda_1$ in $(-\infty,-D_0]$, and $P=x_1+\frac{\lambda_0}2$. No cell contains $P$, and the cells on the left of $P$ are those of the points $x_g\le-D_0$. In the definition of $f'$ the point $-D_0+\frac12$ is replaced by $P$. ($\Lambda_1$ is relatively dense, so $P$ lies in $[-2D_0,-D_0+1]$ for large $D_0$.)"),
],
11:[('head',"**Status: Theorem Y1 and Corollary Y2 PROVED (Sections 2-4); not audited.**","**Status: Theorem Y1 and Corollary Y2 PROVED (Sections 2-4). State of the checks: `AUDIT.md`, Section 11.**"),
('F5',"*Meaning.* For sets near a lattice or near a cut-and-project set (quasicrystal) the bound wanted in N130 holds up to logarithms, whatever the clusters and the distribution of the mass are.","*Meaning.* For sets near a lattice ([C9]) or near a cut-and-project set with fixed compact windows the bound wanted in N130 holds up to logarithms, whatever the clusters and the distribution of the mass are. For r >= 1 even condition 2. can be dropped (Theorem T1 in `audit_hostile_811.md`, Section 3.3; hostile auditor, read by the integrator): a function of the internal variable and its Fourier transform cannot both live on fixed compact sets when M -> infinity. Combs over a quasicrystal with a Gaussian window are near sets of this kind only for windows of the radius about (M/pi)^{1/2}; they are not covered.\n"+X%"8.3 and Theorem T1 in Section 3.3"),
('F7b',r"*Let $p\ge1$, $N_0,\dots,N_r\ge p^2$ large,",r"*Let $p\ge1$, $N_0,\dots,N_r\ge\max(p^2,6p)$,"),
('F7c',"Constants. $\\delta',S_1,k,n,\\Lambda',C_3,c_*(\\sigma),\\varrho_2$ as in [C10], Section 2.","(In both applications of this section in Section 4 the sets $\\mathcal H_D,\\mathcal Q_D$ and the numbers $\\eta_1,c_*$ are taken with $2\\sigma$ in place of $\\sigma$.)\nConstants. $\\delta',S_1,k,n,\\Lambda',C_3,c_*(\\sigma),\\varrho_2$ as in [C10], Section 2."),
('F4',r"the boundary point $-D_0+\frac12$) described in [C10], Section 4.",r"the boundary point $P$ in place of $-D_0+\frac12$) described in `constructor_10_v2.md`, Section 4."),
]}
H={8:'F2, F3, F6, F7 (a), (d)',9:'F1, F6',10:'F4, F5, F6',11:'F4, F5, F6, F7 (b), (c)'}
for k in A:
    src='constructor_%d.md'%k; b=open(os.path.join(S,src),'rb').read(); m=md(b); t=b.decode('utf-8')
    for i,o,n in A[k]:
        c=t.count(o); assert c==1,(k,i,c,o[:90]); t=t.replace(o,n)
    head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
    t=head+'\n*(Version 2, 30 December 2026: `'+src+'`, md5 '+m+', with the corrections '+H[k]+' of the hostile audit (`audit_hostile_811.md`). The audited version is kept unchanged.)*\n'+t[len(head):]
    out='constructor_%d_v2.md'%k; open(os.path.join(O,out),'w',encoding='utf-8').write(t); print(out,m,len(A[k]),'replacements, md5',md(t.encode('utf-8')))
