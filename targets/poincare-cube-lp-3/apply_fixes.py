# Curated by Paata Ivanisvili
# Makes constructor_A_v2.md from the audited text constructor_A.md: issues 1-8 of audit_hostile_A.md, and the supplements 3.1-3.4 of that report as a new Section 7.
# The additions of the second reader (Fixes 1-6 of second_reading_supplements.md) are the last part of Section 7.
# Usage: python3 apply_fixes.py <folder with constructor_A.md, audit_hostile_A.md, second_reading_supplements.md> <output folder>.  The audited text stays unchanged; every old text must occur exactly once.
import sys,hashlib,os
S,O=sys.argv[1:3]; md=lambda b:hashlib.md5(b).hexdigest()
b=open(os.path.join(S,'constructor_A.md'),'rb').read(); t=b.decode('utf-8'); a=open(os.path.join(S,'audit_hostile_A.md'),encoding='utf-8').read(); k=0
def rep(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:90]); t=t.replace(o,n); k+=1
rep("Status line: PARTIAL (started 29 December 2026, 23:27 PT).","Status line: PARTIAL. State of the checks: `AUDIT.md`.")
# issue 1 (claim 6 and Remark 6, factor x_j)
rep("6. [proved; elementary] Remark 6. Cube and Gauss have the same kernel formula Tg(x) = int_0^1 E[(xi - s x) g(xi)] ds/(1-s^2), with biased signs xi of mean s x on the cube and",
    "6. [proved; elementary; corrected] Remark 6. Cube and Gauss have the same kernel formula up to signs: (Tg)_j(x) = x_j int_0^1 E[(xi_j - s x_j) g(xi)] ds/(1-s^2) with biased signs xi of mean s x on the cube, and the same without the factor x_j for")
rep("at a point x the signs have mean s x_j. In Gauss space","at a point x the signs have mean s x_j, and with d_j f(x) = (f(x) - f(S_j x))/2 the formula is (Tg)_j(x) = x_j int_0^1 E[(xi_j - s x_j) g(xi)] ds/(1-s^2); so x_j d_j, the derivative in the variable x_j, has exactly the Gaussian kernel form, and |Tg(x)| does not depend on the factor. (The first version of claim 6 had no factor x_j; for n = 1, g(x) = x this is false at x = -1.) *Proof.* For g = x^S, j in S: E xi^S = s^{|S|} x^S and E[(xi_j - s x_j) xi^S] = (s^{|S|-1} - s^{|S|+1}) x_j x^S, and int_0^1 s^{|S|-1} ds = 1/|S|; for j not in S the expectation is 0. In Gauss space")
# issue 2 (sup and integral)
rep("sup over |g| <= 1 of a.Tg(x) equals int_0^1 E|a.(xi - s x)| ds/(1-s^2) <=","sup over |g| <= 1 of a.Tg(x) is at most (for a multiplied by the signs x_j) int_0^1 E|a.(xi - s x)| ds/(1-s^2) <=")
# issue 3 (one threshold)
rep("p* is the root of lam(p) = 1 (`code/pstar.py`); q* = p*/(p*-1) = 9.6522237.","p* is the root of lam(p) = 1 in (1,2) (`code/pstar.py`); q* = p*/(p*-1) = 9.6522237. (That there is exactly one root in (1,2) is Lemma A in Section 7; Lam(2) = 1, too.)")
rep("its eigenvalue lam(p) equals its ratio; lam(p) = 1 exactly at p* = 1.1155772249 (q* = 9.6522237).","its eigenvalue lam(p) equals its ratio; lam(p) = 1 in (1,2) only at p* = 1.1155772249 (q* = 9.6522237; uniqueness: Lemma A, Section 7).")
# issue 4 (P and Z are not empty)
rep("(iii) By (i) and (ii), lam <= G^odd_p < lam' for lam in P and lam' in Z; so P lies below Z,","(iii) Z is not empty, because G^odd_p < infinity (phi(x) = x) and (i) holds. P is not empty: otherwise (ii) would give G^odd_p = 0, but G^odd_p >= T_p > 0 by Theorem 1 (or by (B1) in Section 7). By (i) and (ii), lam <= G^odd_p < lam' for lam in P and lam' in Z; so P lies below Z, Lam(p) itself belongs to P,")
# issue 5 (conjecture near p = 1)
rep("If the conjecture c_p = min(1, G_p) is true, then c_p - sqrt(2/pi) ~ sqrt(2/pi)(p-1) log(1/(p-1)),","If the conjecture c_p = min(1, Lam(p)) is true, then c_p - sqrt(2/pi) ~ sqrt(2/pi)(p-1) log(1/(p-1)),")
# issue 6 (all odd functions)
rep("**Proposition 3' (odd monotone functions in Gauss space) [proved].** For 1 < p <= 1.1 and every odd nondecreasing locally absolutely continuous phi on R with 0 < int|phi|^p dgamma < infinity,",
    "**Proposition 3' (odd functions in Gauss space) [proved].** (Oddness is enough: replace phi by the odd function Phi with Phi(x) = int_0^x |phi'| for x >= 0; it is nondecreasing, |phi| <= Phi for x >= 0, and |Phi'| = |phi'|. Section 7, Proposition B, has a stronger bound with a shorter proof; the blind reader has the constant exp((p-1)[log(1/(p-1)) - 2.26]) for all locally absolutely continuous phi with phi(0) = 0.) For 1 < p <= 1.1 and every odd nondecreasing locally absolutely continuous phi on R with 0 < int|phi|^p dgamma < infinity,")
# issue 7 (cosmetic, Theorem 1 and Theorem 5)
rep("So\n  | E|grad f_n|^p - E|phi'(S_n)|^p |","(phi' gets any value of modulus <= L on E.) So\n  | E|grad f_n|^p - E|phi'(S_n)|^p |")
rep("In particular c_p <= T_p <= min(1, Lam(p)) for every p (Theorem 1, applied to Lipschitz odd approximants, and the dictator),","In particular c_p <= T_p <= min(1, Lam(p)) for every p (Theorem 1, applied to the truncated solutions in (ii), which are C^1 and Lipschitz, and the dictator),")
# issue 8 and consequence of Lemma A
rep("Hence c_p <= T_p < 1 for 1 <= p <= 1.115575 (before: 1.1122), 2.3e-6 below the numerical threshold p* = 1.1155772.","Hence c_p <= T_p < 1 for 1 <= p <= 1.115575 (before: 1.1122; the gain is only a better constant), 2.3e-6 below the numerical threshold p* = 1.1155772. By Lemma A (Section 7) T_p < 1 for every p < p*, and one exponent would be enough in these theorems.")
i=a.index("### 3.1 Lemma A"); j=a.index("### 3.5 Remarks 5 and 6"); sup=a[i:j].rstrip('\n')
n0=a.index("Notation: rho = 2 times"); n1=a.index("### 3.1 Lemma A"); note=a[n0:n1].strip()
r=open(os.path.join(S,'second_reading_supplements.md'),encoding='utf-8').read()
def part(x,y):
    i=r.index(x); return r[i:r.index(y,i)].strip()
fix='\n\n'.join([part('**Fix 1 (text','\n\n'),part('**Fix 2 (text','\n\n'),part('**(a), (b).** Right','\n\n'),part('**(c). Fix 4','\n\n'),part('**(d). Fix 5','\n\n## 4.'),part('**Fix 6 (text','\n(The integral of')])
t=t.rstrip('\n')+"\n\n## 7. Supplements of the hostile auditor (text of `audit_hostile_A.md`, Sections 3.1 to 3.4, unchanged; the numbers are those of the report)\nState of the checks: `AUDIT.md`. 4.2 and 4.3 below are sections of the report (certificates for 1.115575 and 1.11558); \"issue\", \"step (ii)\" and \"Proposition 3'\" refer to the text above.\n\n"+note+"\n\n"+sup+"\n\n### Additions of the second reader to 3.1, 3.3 and 3.4 (Fixes 1 to 6, text of `second_reading_supplements.md`, unchanged)\n\n"+fix+"\n"
head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
t=head+'\n*(Version 2, 30 December 2026: `constructor_A.md`, md5 '+md(b)+', with the corrections of the hostile audit `audit_hostile_A.md` and with its supplements. The audited version is kept unchanged.)*\n'+t[len(head):]
open(os.path.join(O,'constructor_A_v2.md'),'w',encoding='utf-8').write(t); print(md(b),k,'corrections ->',md(t.encode('utf-8')),len(t))
