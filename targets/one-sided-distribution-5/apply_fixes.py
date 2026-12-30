# Curated by Paata Ivanisvili
# The corrections of the two hostile audits (I1-I6, K1-K7) as old/new pairs.  Usage: python3 apply_fixes.py <folder with constructor.md, constructor_2.md> <output folder>
# The audited texts stay unchanged; the corrected ones are written as constructor_v2.md and constructor_2_v2.md.  Every old text must occur exactly once.
import sys,hashlib,os
S,O=sys.argv[1:3]
md=lambda b:hashlib.md5(b).hexdigest()
A=[
('I1',"By dilation the two gaps may be lambda_1 for E and lambda_2 for Sigma.",
"The gaps may be lambda_1 (for E) and lambda_2 (for Sigma): Theorem A holds with lambda = min(lambda_1,lambda_2,1). By dilation there is also a version with lambda = (lambda_1 lambda_2)^{1/2} <= 1, if the lengths satisfy |J_n| |x| <= delta M lambda_1/lambda_2 and |J'_n| |xi| <= delta M lambda_2/lambda_1, for x < -(lambda_1/lambda_2)^{1/2} R/64 and xi < -(lambda_2/lambda_1)^{1/2} R/64."),
('I2+I3',"Pieces that are closer to each other than delta M/|x| may be put into one interval. So the only chains\nthat are left have pieces longer than delta M/|x|, or clusters with distances between delta M/|x| and M^{-C}, at most of the scales.",
"Clusters whose convex hull is shorter than delta M/|x| may be replaced by their hull. So in every chain\nthat is left there is, at some scale beyond M^kappa, a piece longer than delta M/|x|, or a cluster with a longer hull whose gaps are smaller than M^{-C}."),
('I3',"(ii) *Clusters*: pieces with mutual distances between delta M/|x| and Q/|x|, at most of the scales.\n  A counterexample to a lower bound M^theta must have (i) or (ii) (or gaps that tend to 0) at almost all scales.",
"(ii) *Clusters*: pieces with mutual distances between delta M/|x| and Q/|x|.\n  A counterexample to a lower bound M^theta must have (i) or (ii) (or gaps that tend to 0) at some scale beyond M^kappa; more is not proved. (The same proof works for R_j <= exp(M_j^t), 0 < t < 1, if the right side of (1.3) is M^{1-t}/log^5 M.)"),
('I4',"E = union of (t - q/|t|, t + q/|t|), t in T, and Sigma the same with S, q = M^{1/2}/log^4 M.",
"E = the part in R_- of the union of (t - q/|t|, t + q/|t|), t in T, and Sigma the same with S, q = M^{1/2}/log^4 M (lambda = 1/2, R = 2 C_1 M^2, kappa = 3; then |E cap (-2R,0)| <= C q log M, and (1.3) holds)."),
('I5',"This shows that the condition on the length is sharp up to the constant delta.",
"This shows that the condition on the length is sharp up to the constant delta. (Stronger, found by the auditor: one fixed function f_b, `audit_hostile_1.md`, Section 2, violates the condition only by a constant factor for all large M; so some bound delta <= 1/pi is necessary.)"),
('I6',"| Theorem B | [proved] from Theorem A and Theorem 1 of `one-sided-distribution-3` (audited: valid; it uses N134) |",
"| Theorem B | [proved] from Theorem A and Theorem 1 of `one-sided-distribution-3` (hostile audit: valid; a blind proof covers J(1+log J)^3 <= log^2(2+M), which is enough here; see `AUDIT.md` in both folders; it uses N134) |"),
]
B=[
('K1a',"# N130: critical chains without clusters do not exist (pieces of any length)","# N130: critical chains without clusters do not exist (no condition of the type delta M/|x| on the length of a piece)"),
('K1b',"There is no condition on the length of a single piece: pieces of length <= delta M/r are free, and longer ones are only counted in 3.",
"There is no condition of the type delta M/|x| on the length of a single piece: pieces of length <= delta M/r are free, and longer ones are only counted in 3.; by 3. each far piece has length <= 4 delta M/D_0 = c(eps) lambda M^{-eps}."),
('K2',"Nothing is assumed about E and Sigma in (-R_*/4,0), and nothing about the arithmetic of the pieces.",
"Nothing is assumed about E and Sigma in (-R_*/4,0), and nothing about the arithmetic of the pieces.\nIn Theorems H and I it is enough that E cap (-inf,-R/4) is *covered* by the J_n (and Sigma by the J'_n): Lemma 2 and Step 2 use only that f is small outside of the union, and Step 5 uses E itself. So there a cluster whose hull is shorter than delta M/r is harmless. In F, D, E, G the pieces are the sets themselves, and the measure of the hulls counts."),
('K6a',"> **Theorem D.** There is an absolute constant C_D such that the following holds.","> **Theorem D.** There is an absolute constant C_D (it does not depend on eps) such that the following holds."),
('K6b',"There are an absolute constant c_E > 0 and M_f such that for all M >= M_f and all E, Sigma, lambda, R_*, X as in Theorem D",
"There are an absolute constant c_E > 0 (it does not depend on eps) and M_f, which depends on f and eps, such that for all M >= M_f and all E, Sigma, lambda, R_*, X with FH(M,lambda,R_*), E, Sigma in (-X,0), log_2 X <= e^{M/10}, a = |E| < infinity, b = |Sigma| < infinity (a_1, b_1 as in Theorem D)"),
('K3',"*Meaning.* The bound (1+A(M))(1+B(M)) >= c log^2 M of [4B] can be sharp only if there are critical chains: at the level e^{-M}",
"*Meaning.* The simplest scenario in which the bound (1+A(M))(1+B(M)) >= c log^2 M of [4B] would be sharp is a critical chain [heuristic; a mass of the order log M can also sit on few dyadic intervals]: at the level e^{-M}"),
('K7',"**Smooth functions.** A function $g\\in C_c^\\infty(\\mathbb R)$","*Notation.* In Sections 2-6 and 9 $b=\\frac{D_0}{64}$ and $a_p$, $a=a_{3R/2}$ are functions; in Sections 1, 7, 8 $a=|E|$, $b=|\\Sigma|$. $K$ is the number of scales in Section 5 and the constant of Corollary G in Sections 1 and 8.\n\n**Smooth functions.** A function $g\\in C_c^\\infty(\\mathbb R)$"),
('K4',"So the factor $\\exp(C(ab)^{1/2})$ of [4B] is not sharp for sets without clusters: in this class only","So the factor $\\exp(C(ab)^{1/2})$ of [4B] is not sharp for sets that satisfy $FH$: in this class only"),
('K5',"* **Not decided [open].** Sets with *clusters*: for most scales $r$, a covering of $E\\cap[-2r,-r]$ by intervals with gaps $\\ge\\lambda$ has long intervals ($>\\delta M/r$) of total length $\\ge c\\lambda M^{-\\varepsilon}$, for every $\\lambda\\in(M^{1+2\\varepsilon}/r,1)$, or the same for $\\Sigma$. (A cluster with a short hull is harmless: use its hull as a piece.)",
"* **Not decided [open].** All sets that violate $FH$: for every admissible $\\lambda$ (it is the same for all scales) there is at least one $r\\ge\\frac{R_*}4$ at which 2. or 3. fails, for $E$ or for $\\Sigma$. Either there are *clusters*, that is, small pieces with gaps $<\\lambda$ whose hulls are long, or there are *heavy intervals* $[-2r,-r]$, in which pieces longer than $\\delta M/r$ have the total length $>\\delta M/D_0$. (A cluster with a short hull is harmless: use its hull as a piece.)"),
('K4b',"Also for sets without clusters a bound better than Theorem E needs an additional idea,","Also for sets that satisfy $FH$ a bound better than Theorem E needs an additional idea,"),
]
for src,L,dst,m,rep in (('constructor.md',A,'constructor_v2.md','49da902e8e3bb47773749b08714eca10','audit_hostile_1.md, I1-I6'),('constructor_2.md',B,'constructor_2_v2.md','1e15eafb71a66c4c16447499c7d6494c','audit_hostile_2.md, K1-K7')):
    b=open(os.path.join(S,src),'rb').read(); assert md(b)==m,src; t=b.decode('utf-8')
    for i,o,n in L:
        c=t.count(o); assert c==1,(src,i,c,o[:90]); t=t.replace(o,n)
    head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
    t=head+'\n*(Version 2, 30 December 2026: `'+src+'`, md5 '+m+', with the corrections of the hostile audit ('+rep+'). The audited version is kept unchanged. State of the checks: `AUDIT.md`.)*\n'+t[len(head):]
    open(os.path.join(O,dst),'w',encoding='utf-8').write(t); print(dst,len(L),'replacements, md5',md(t.encode('utf-8')))
