Curated by Paata Ivanisvili

# N054, paper cauchy-combs, version 1.2 (draft): audit of Section 13 and of the changes 1 to 5, auditor 1
**Verdict: ACCEPT WITH FIXES.** Fatal: none. Major: none. Minor: 2 (one false sentence outside of the proofs, one missing credit). Cosmetic: 2. Every statement of Section 13 is true as printed, and every proof is complete.
main.tex read: md5 46efba0d90af7c0c3aa62494b6073145 (folder EX/merge/cauchy-combs-1.2). Started 07:43 AM PT, finished 08:11 AM PT, December 30, 2026. The report of the other auditor was not read. (Editorial correction at 08:30 AM, at the merge: one place in [AB] in Part D; nothing else.)

## A. Verdict per statement
| statement | verdict |
|---|---|
| Definition 13.1 and the facts stated after it | VALID |
| Theorem 13.2 (a), (b), (c), (d) | VALID |
| Corollary 13.3 | VALID; also directly by Step 4 of 10.3 |
| (13.3), rules, localization; Lemma 13.4 (a), (b); Lemma 13.5 | VALID |
| Proposition 13.6 | VALID (m1 is in the sentence before it) |
| Proposition 13.7, and the second proof of Theorem 1.5(a) for bounded J | VALID |
| 13.7, what is not known, (1)-(5) | right as statements of what the paper does not decide; (1) can be answered in part, see o1 |
| 13.8, credits | VALID WITH FIX (m2) |
| 13.8, omitted area at most pi s/2 | VALID |
| changes 1 to 5 (abstract, 1.8, 1.9, 1.10) | right; wording c2 |

**The nine points to attack.** 1-3 (13.3, Steps 3, 4, 5), 4 (Lemma 13.5), 5 (13.4, (d)), 6 (Proposition 13.6, Step 1), 7 (Proposition 13.7, Steps 2, 3, 4, 6; Lemma 4.1 and the proof of Lemma 4.2(a) use only (C1), (C3)): derived again, complete; details in Part E. 8: both ways are right. For an embedding Z' of the comb of nu the measure of Z' is a solution off its atoms by Theorem 1.5(b), so Step 4 of 10.3 gives Z'=aZ+b, also without compact support; the first sentence of the new paragraph in 1.8 says this. 9: the abstract and 1.8 say what Theorem 13.2 says, up to c2.

**Use of version 1.1.** All quoted numbers and hypotheses are right: Proposition 1.8(a), Theorem 1.4(b), 1.5(b), 1.6(a), (b), (c); Lemma 3.1, 3.2(b), 3.4, Propositions 3.5 to 3.8; Lemma 4.1, 4.2(a); Section 8 (existence for combs with (T0)); Step 4 in 10.3; Proposition 12.1; Examples (7), (8); [Glue, Theorems 1.2, 1.3, 1.5]. (T) is assumed exactly where Theorem 1.6(a) is used, in (d).

**Nothing else changed.** `reverse_check.py`: version 1.1 is recovered byte for byte. My own comparison line by line finds the same: lines 47, 298-300, 315, 318, Section 13 (lines 1428-1685) and three new references. All labels of version 1.1 keep their numbers.

## B. Issues with the replacing text
The program `fixes_U.py` (Part F) makes all replacements; every old text occurs exactly once. On a copy: no undefined reference, no overfull box, no number changed, 48 pages.

**Minor**

m1. Section 13.5, line 1593. "there is no level with only one class" is false. Example: tau(v)=-v, H=k for 1-2^{-k}<|v|/(pi m)<1-2^{-k-1}, J(v,w)=max(H(v),H(w)) (a solution on a line). J is not bounded, but every level u has at most one class, {H<u}. What is meant: S is not a class of any level. Moreover Step 4 in 10.3 is a second sufficient condition, as 13.7(3) says.
   old: `If $J$ is not bounded, there is no level with only one class, and we have only a sufficient condition for uniqueness.`
   new: `If $J$ is not bounded, $\Sm$ is not a class of any level, and besides Step~4 in Section~\ref{ss:gamma} we have only the following sufficient condition for uniqueness.`

m2. Section 13.8, credits, line 1682. The method of 13.3, Steps 1 and 2 (minimum problem for the real part with a free boundary, conjugate function, slit map), is Hilbert's (1909; I read pp. 314-321: the theorem on p. 319 is stated for arbitrary surfaces over the plane, with infinitely many slits, and for the details he refers to Courant), and Courant (1911) carried it out for every planar ("schlichtartig") surface (I read his introduction). Both are not mentioned, and the last sentence, "no construction of the embedding of a folded circle directly from Dirichlet's principle", is wrong for folded circles that are Riemann surfaces: there the theorem of Hilbert and Courant is such a construction. It is right for combs that are only measurable.
   old: `$P$ and $Q$ are the horizontal and the vertical slit map of Koebe, Gr\"otzsch and de Possel, $s$ is the span`
   new: `The way from a minimum problem for the real part over the conjugate function to a conformal map onto a slit domain, as in Section~\ref{ss:Ua}, is due to Hilbert \cite{Hil}, and Courant \cite{Cou} carried it out for all surfaces of this kind. $P$ and $Q$ are the horizontal and the vertical slit map, see also Koebe, Gr\"otzsch and de Possel, $s$ is the span`

   old: `Short searches found no version of Theorem~\ref{thm:U} for measurable combs, and no construction of the embedding of a folded circle directly from Dirichlet's principle.`
   new: `Short searches found no version of Theorem~\ref{thm:U}, and no construction of an embedding by Dirichlet's principle, for combs that are only measurable.`
   Two new entries of the bibliography:

   old: `\bibitem[EY]{EY}`
   new: `\bibitem[Cou]{Cou} R.~Courant, \emph{\"Uber die Anwendung des Dirichletschen Prinzipes auf die Probleme der konformen Abbildung}, Math. Ann. \textbf{71} (1911), 145--183. / \bibitem[EY]{EY}`

   old: `\bibitem[H\"o]{Ho}`
   new: `\bibitem[Hil]{Hil} D.~Hilbert, \emph{Zur Theorie der konformen Abbildung}, Nachr. Ges. Wiss. G\"ottingen, Math.-Phys. Kl. (1909), 314--323. / \bibitem[H\"o]{Ho}`

**Cosmetic**

c1. Section 13, first paragraph, line 1429: (T0) is missing; without it the classes are not defined.
   old: `In this section we show that every folded comb whose function $J$ is bounded from above has embeddings`
   new: `In this section we show that every folded comb with (T0) whose function $J$ is bounded from above has embeddings`

c2. Section 1.8, new paragraph, line 300: "unique" means unique up to maps az+b; and there are two sufficient conditions for supports that are not compact.
   old: `The embedding is unique if and only if $P=Q$, and if $P\ne Q$,`
   new: `The embedding is unique up to such maps if and only if $P=Q$, and if $P\ne Q$,`

   old: `If the support is not compact, we have only a sufficient condition (Proposition~\ref{prop:Ue}).`
   new: `If the support is not compact, we have only sufficient conditions, the one above and Proposition~\ref{prop:Ue}.`

## C. Optional additions (not needed for the paper to be correct)

**o1. Item (1) of 13.7 can be answered: capacity 0 is not sufficient for s=0.** *Claim.* Let m=1, x_n=e^{-sqrt n}, K={0} u {x_n: n>=10} in S=R/2 pi Z, H=J=0, and let tau reflect every component of S minus K at its centre. K is countable, so it has capacity 0, but s>0. (For finite K s=0.)

*Proof.* Let X be the surface glued from {u>0} and the components of S minus K, with the point q=0. As in Section 12.3 it is simply connected, and it is not compact. If X is conformally a disc, it has conformal maps onto the complements of a disc and of a segment that fix infinity. They are embeddings ((E1)-(E3), (E5) are clear, (E4) holds at every v outside of K), and no map az+b relates them; so (i) in Theorem 13.2(c) is false and s>0. We show that X is not conformally the plane.

Notation: I_n=(x_{n+1},x_n), g_n=|I_n|, so log(4/g_n)<n for n>=10; I_* is the component from x_10 to 2 pi=0; d(v)=dist(v,K); h(t)=log log t. So h(t^2)=h(t)+log 2, and int_10^infinity t h'(t)^2 dt = int dt/(t log^2 t) < infinity; omega_n=h(n+1)-h(n)<=1/(n log n). Near K let on the level u=0
psi(v)=h(max(n,log 1/d(v))) on I_n; psi=h(log 1/d(v)) on I_* near x_10; psi=h(log^2(1/|v|)) on I_* near 0.
Then psi(tau(v))=psi(v) on every I_n, and psi(tau(v))-psi(v)=log 2 or -log 2 on I_* near its ends.

*psi extends to a neighbourhood of K in {u>=0}, continuous off K and with a finite Dirichlet integral.* Write z=v+iu, and let chi be smooth, chi=1 on [0,1/4], chi=0 on [1/2,infinity). The extension is a sum of these functions.
(1) psi_0(z)=h(log^2(1/|z|)). With T=log(1/|z|) its integral is pi int (d/dT h(T^2))^2 dT = pi int dT/(T log T)^2.
(2) On I_n the function h(n)-psi_0(v) goes from 0 at x_n to -omega_n at x_{n+1}; so kappa_n(v)=h(n)-psi_0(v)+omega_n chi((v-x_{n+1})/g_n) is Lipschitz with the constant C omega_n/g_n and vanishes at both ends. Take kappa_n(v)chi(u/g_n); its integral is at most C omega_n^2.
(3) In the half-disc of radius g_n/2 at x_{n+1}, n>=10, with polar coordinates (r,theta), theta=0 on the side of I_n: (1-theta/pi)R(r)+(theta/pi)M(r), where R(r)=h(max(n,log 1/r))-h(n)-omega_n chi(r/g_n) and M(r)=h(max(n+1,log 1/r))-h(n+1). Both vanish for r>=g_n/2. The radial part of the integral is at most C(int_n^infinity h'^2 dt+omega_n^2). For r<g_n/4 we have R-M=h(max(n,log 1/r))-h(max(n+1,log 1/r)), which is at most omega_n in modulus and 0 for log 1/r>n+1; so the angular part is at most C n omega_n^2.
(4) At x_10 the function h(max(10,log 1/r))-h(10) and a Lipschitz function on the side of I_*.
The supports in (2) and (3) overlap boundedly, and the sum over n of int_n^infinity h'^2 dt+n omega_n^2 is finite. On I_n the sum of (1)-(4) is psi.

*Conclusion.* So F=exp(2 pi i psi/log 2) is a continuous function with |F|=1 and a finite Dirichlet integral on a neighbourhood V of the end of X. The image of I_* is an arc that runs to the end; psi jumps by log 2 across it and is continuous in the rest of V. So F has the degree 1 or -1 on every Jordan curve in V that separates the end from X minus V. If X were conformally the plane, with the end at infinity, all large circles |z|=rho would be such curves, int_{|z|=rho}|grad F|ds>=2 pi, and int|grad F|^2 dA >= int^infinity 2 pi d rho/rho = infinity, a contradiction.

Tests: `type_test.py` (a network for the surface, and a reduced model). For x_n on one side of 0 the resistance to the end stays bounded; with the points -x_n added, or for x_n=e^{-n}, it grows without bound. So the position of the points decides, not a size of K. Possible text for (1): "If its capacity is $0$, both cases occur: $s=0$ if it is finite, and $s>0$ for the countable set $\{0\}\cup\{e^{-\sqrt n}:n\ge10\}$", with this proof as a remark in 13.8.

**o2. Item (2) of 13.7 can be sharper.** By (13.2) for all t, a_1(P)-a_1(Q)=s is real, and a_1(Z) lies in the closed disc with the diameter [a_1(Q),a_1(P)] for every normalized embedding Z. Proof: a_1(P^t)=c+(s'/2)e^{2it} with c=(a_1(P)+a_1(Q))/2, s'=a_1(P)-a_1(Q). (13.2) with Z=Q gives Re((1+e^{-2it})s')/2=|1+e^{2it}|^2 s/4 for all t, so Im s'=0. Then Re(e^{-2it}(a_1(Z)-c))<=s/2 for all t.

**o3. Item (5) of 13.7: an idea only, not checked.** If nu_n tends to a solution nu_0 on finitely many arcs in the topology of [Glue], one should get s(nu_n)->0; then typical solutions in a disc have s=0 by Baire's theorem. Let G_n be P_n-Q_n as a bounded function of z. Then dbar(G_n F_n)=pi G_n nu_n, and as in Step 2 of 10.3 G_n has no jump at almost every point of the image of the arcs under the motion. So plus or minus G_n F_n, with the sign of the side, should have a dbar of small variation near inner points of the arcs, and a limit of G_n is entire, bounded and 0 at infinity.

## D. Formal points and sources
* Three runs of pdflatex: 47 pages, no undefined reference, no overfull box; pdfauthor, author line and acknowledgment as before; no other names of companies or products, no e-mail address.
* STATUS.md: 151 labels, 29 references: right (31 references after m2).
* Opened: [AB] (Theorem 6: E is of class N_D if and only if every univalent function in its complement is linear; the proof uses p, q and the functions with a finite Dirichlet integral, so the credit for (i), (ii), (iv) is right; the beginning of its Section 3 says that a theorem in [Sch] is "essentially equivalent" with the equality that is the bound for the omitted area), [ILRS] (abstract; authors, title and number are right), Hilbert 1909, Courant 1911 (introduction), [Glue] (Theorems 1.2, 1.3, 1.5). Data of [Sch] and [VG] compared with Crossref: right. Not opened: [Sch], [VG], the papers of Koebe, Groetzsch and de Possel.

## E. What was derived again
### E1. Sections 13.1 to 13.3
| statement | what I derived again | result |
|---|---|---|
| Definition 13.1 and the remarks after it | limits in (W4) by Cauchy-Schwarz on a bounded interval; an embedding is bounded on {u<c} by Proposition 3.7(b) for the class S, then D_c(Z)=2 iint |Z_u|^2 <= 2 pi R^2 by (E3); q in the half-cylinder; simple pole | correct |
| Corollary 13.3 | second case of (d) contradicts Theorem 1.6(b); Step 4 of 10.3 applies directly to two embeddings of one comb, because the measure of an embedding is a solution off its atoms by Theorem 1.5(b) | correct |
| (13.3), rules, localization | Lemma 3.4 and Proposition 3.6; chain rule on the circle C with closed gaps; a class of a lower level is inside C or disjoint from C | correct |
| Lemma 13.4 | (a) with the end point e(v) of the closed interval I_v; (b) k(Z).grad f(Z)|Z_u|^2 = a f(Z)_u + b f(Z)_v; div k=0, ik=grad Phi; p_u=Re(i(a+ib))=-b, p_v=a | correct |
| Lemma 13.5 | trace at the level c_1; supremum over max(H,-L)<u<L up to the end H(v), so (W4) passes to the limit; Wirtinger with m^2; upper limit at most 6 iint_{u>n_0} w_u^2 | correct |
| 13.3, Step 1 | mean of Delta x^0 over S is 0 for every u; sign of the partial integration; removable singularity by finite Dirichlet integral; uniqueness by density of W_0 | correct |
| Step 2 | f(Z_0) vanishes for large u by (E5); a=x_u, b=x_v | correct |
| **Step 3** (point 1) | x first, then x eta(p) with p cut off: grad x.grad(x eta(p)) = eta(p)|grad x|^2, because grad x.grad p=0; the function vanishes at the level c, since eta(p)=0 there | correct |
| **Step 4** (point 2) | integral of phi_x d lambda = 0; area outside of a disc; horizontal translation | correct |
| **Step 5** (point 3) | L(u)^2 <= |S| int |g_u|^2; the sets Omega_{C(u_n)} decrease; oscillation at most L(u_n) for x and for p; (E5) | correct |
| Step 6 | e^{-it}R = P cos t - iQ sin t | correct |

### E2. Sections 13.4 to 13.6
| statement | what I derived again | result |
|---|---|---|
| (b), (13.7), (13.2) | area theorem at the level c; cut-off with eps->0; the mean of Re(alpha e^{-i theta})Re(beta e^{i theta}) gives pi Re(e^{-2it}delta); sign; test with the exterior of the disc: a_1=1, a_1=-1, omitted area pi = pi s/2 | correct |
| (c) | (i)<->(ii) with t=0 and t=pi/2; (ii)->(v): test functions w phi(P), f_1^2+f_2^2 = |grad w|^2/|P_u|^2, truncation and Poincare; (v)->(iii): g_v-ig_u = -2i f_zbar(Z) conj Z_u; (iii)->(iv) Liouville; (iv)->(ii) | correct |
| **(d)** (point 5) | equivalence of pairs by Theorem 1.6(a); k=0 by the distributions of H and J; a=e^{ir/m}, b=0; closed subgroups of S; one atom; tau(v)=v+pi m against (C3) | correct |
| **Proposition 13.6** (point 6) | U(e(v))<c, so the line below the level u stays in D; J=J_U by Proposition 3.8; W_b: gradient of Z' phi(Z) in L^2 because Z' is bounded on Omega_C by Proposition 3.7(b); the parts of the proof of Lemma 13.4(a) that are used need no bound for Z on {u<c}; injective by (E3) | correct; the sentence before the proposition is false, issue m1 |
| Proposition 13.7, Step 1 | (i) by (C4), (ii) by (C5), (iii) l takes l(v_1), l(v_2) only at the points of density, (iv) by Lemma 4.1 | correct |
| Step 2 (point 7) | (t2): a class C' of a level above u_0 contains C or l is constant on it; H(v)>u_0 where eta(H(v)) is not 0; (t3): the integral of k' over G minus A is its own negative | correct |
| Step 3 | f constant and f^2 integrable at -infinity; classes of rational levels decrease to {J(v,.)<=u}, and {J=u} is a null set for almost every u | correct |
| Step 4 | f_h' = int_C x_v k_h'(l); one-sided means at Lebesgue points in the coordinate l; other classes lie on one side by (ii) | correct |
| Step 5 | sign of (13.9) against p_u=-x_v, p_v=x_u; first term well defined by the flux 0; u>=c_0 by x_uu+x_vv=0 | correct |
| Step 6 | order of the null sets: v_0 first, then almost every u_2, h=1/n; d_L(v_0+r,v_0)=r-o(r) and the same at v_1; k_h'=0 where H<=-L; p*(v)=p(u_2,v)+Y(v) | correct |
| no embedding used in Lemma 3.1, Lemma 4.1 and the proof of Lemma 4.2(a) | read again: (3.1), (T0), (C1), (C3) only | correct |

## F. Programs
### fixes_U.py
```python
# Curated by Paata Ivanisvili
# Corrections of paper audit U 1 for cauchy-combs, version 1.2 draft (md5 of main.tex 46efba0d90af7c0c3aa62494b6073145).
# Usage: python3 fixes_U.py old_main.tex new_main.tex ; every old text must occur exactly once.
import sys
FIX = [
("m1", r"If $J$ is not bounded, there is no level with only one class, and we have only a sufficient condition for uniqueness.",
 r"If $J$ is not bounded, $\Sm$ is not a class of any level, and besides Step~4 in Section~\ref{ss:gamma} we have only the following sufficient condition for uniqueness."),
("m2a", r"$P$ and $Q$ are the horizontal and the vertical slit map of Koebe, Gr\"otzsch and de Possel, $s$ is the span",
 r"The way from a minimum problem for the real part over the conjugate function to a conformal map onto a slit domain, as in Section~\ref{ss:Ua}, is due to Hilbert \cite{Hil}, and Courant \cite{Cou} carried it out for all surfaces of this kind. $P$ and $Q$ are the horizontal and the vertical slit map, see also Koebe, Gr\"otzsch and de Possel, $s$ is the span"),
("m2b", r"Short searches found no version of Theorem~\ref{thm:U} for measurable combs, and no construction of the embedding of a folded circle directly from Dirichlet's principle.",
 r"Short searches found no version of Theorem~\ref{thm:U}, and no construction of an embedding by Dirichlet's principle, for combs that are only measurable."),
("m2c", r"\bibitem[EY]{EY}",
 r"\bibitem[Cou]{Cou} R.~Courant, \emph{\"Uber die Anwendung des Dirichletschen Prinzipes auf die Probleme der konformen Abbildung}, Math. Ann. \textbf{71} (1911), 145--183."+"\n"+r"\bibitem[EY]{EY}"),
("m2d", r"\bibitem[H\"o]{Ho}",
 r"\bibitem[Hil]{Hil} D.~Hilbert, \emph{Zur Theorie der konformen Abbildung}, Nachr. Ges. Wiss. G\"ottingen, Math.-Phys. Kl. (1909), 314--323."+"\n"+r"\bibitem[H\"o]{Ho}"),
("c1", r"In this section we show that every folded comb whose function $J$ is bounded from above has embeddings",
 r"In this section we show that every folded comb with (T0) whose function $J$ is bounded from above has embeddings"),
("c2a", r"The embedding is unique if and only if $P=Q$, and if $P\ne Q$,",
 r"The embedding is unique up to such maps if and only if $P=Q$, and if $P\ne Q$,"),
("c2b", r"If the support is not compact, we have only a sufficient condition (Proposition~\ref{prop:Ue}).",
 r"If the support is not compact, we have only sufficient conditions, the one above and Proposition~\ref{prop:Ue}."),
]
if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for name, old, new in FIX:
        assert s.count(old) == 1, (name, s.count(old)); print(name, "line", s[:s.index(old)].count("\n") + 1)
        s = s.replace(old, new)
    open(sys.argv[2], "w").write(s)
```
### type_test.py (for o1)
```python
# Curated by Paata Ivanisvili
# Conformal type of the half-plane {u>0} with every gap of K={0} u {x_n} folded at its centre (near the end that belongs to K).
# Local network: boxes (n,j) = half-annulus e^{-j-1}<|z-x_n|<e^{-j} around x_n (j >= t_n = log 1/g_n), and the half-annuli around 0 for |z| > gap size.
# Resistance between the coarse scale and the scale e^{-T}: bounded as T grows if the surface is hyperbolic, unbounded if it is parabolic.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def resistance(xs, T, two_sided=False):
    # nodes: L_j, R_j (left and right quarter of the half-annulus j around 0); (n,j,side) quarter-annuli around x_n
    idx, E = {}, []
    def nd(k): return idx.setdefault(k, len(idx))
    q = np.pi / 2                                                     # quarter annulus: angle q, log-width 1
    def add(a, b, c): E.append((nd(a), nd(b), c))
    N = len(xs); g = xs[:-1] - xs[1:]; t = np.floor(np.log(1 / g)).astype(int); lev = np.floor(np.log(1 / xs)).astype(int)
    for j in range(0, T):
        add(('L', j), ('R', j), 1 / q)
        if j + 1 < T: add(('L', j), ('L', j + 1), q); add(('R', j), ('R', j + 1), q)
    sides = (1, -1) if two_sided else (1,)
    for sg in sides:
        S = 'R' if sg == 1 else 'L'
        for n in range(N - 1):                                        # gap n between x_{n+1} and x_n; discs around x_n start at the scale t_n
            tn = t[n]
            if tn >= T: break
            add((S, min(lev[n], T - 1)), (sg, n, tn, 'l'), 1.); add((S, min(lev[n], T - 1)), (sg, n, tn, 'r'), 1.)
            for j in range(tn, T):
                add((sg, n, j, 'l'), (sg, n, j, 'r'), 1 / q)
                if j + 1 < T:
                    for s in 'lr': add((sg, n, j, s), (sg, n, j + 1, s), q)
                if n > 0 and j >= t[n - 1]: add((sg, n, j, 'r'), (sg, n - 1, j, 'l'), 1 / q * 2)   # gap n-1 is folded: right of x_n = left of x_{n-1}
    first = 1
    for j in range(int(t[0]), T):                                     # the long gap: right of x_0 is glued to the other side of 0 (or to -x_0)
        add((1, 0, j, 'r'), ('L', j) if not two_sided else (-1, 0, j, 'r'), 1 / q * 2)
    n = len(idx); a = np.array([(i, k) for i, k, _ in E]); c = np.array([w for *_, w in E])
    A = sp.coo_matrix((c, (a[:, 0], a[:, 1])), shape=(n, n)); A = (A + A.T).tocsr(); L = sp.diags(np.asarray(A.sum(1)).ravel()) - A
    top = {idx[('L', 0)], idx[('R', 0)]}; bot = {i for k, i in idx.items() if (k[1] if k[0] in ('L', 'R') else k[2]) == T - 1}
    free = np.array([i for i in range(n) if i not in top and i not in bot]); b = np.zeros(n); b[list(top)] = 1
    x = b.copy(); x[free] = sl.spsolve(L[free][:, free].tocsc(), -(L[free] @ b)); return 1 / (x @ (L @ x))
for name, f, two in (("one side, exp(-sqrt n)", lambda n: np.exp(-np.sqrt(n)), False), ("two sides, exp(-sqrt n)", lambda n: np.exp(-np.sqrt(n)), True), ("one side, exp(-n)", lambda n: np.exp(-1. * n), False)):
    out = []
    for T in (10, 20, 40):
        nmax = {"one side, exp(-sqrt n)": T * T, "two sides, exp(-sqrt n)": T * T, "one side, exp(-n)": min(T, 700)}[name]
        out.append(resistance(f(np.arange(2, nmax + 3)), T, two))
    print(name, " resistance for T=10,20,40:", np.round(out, 3))

# Reduced model for one side, exp(-n^kappa), 0<kappa<1: the flat quarter-plane (n,t) in the coordinates sigma = log(tau), tau = log|(n,t)|, and theta, 0<theta<pi/2.
# The outer electrode is the closed curve tau=tmax together with kappa*tmax<tau<tmax on the side theta=pi/2. Metric |d tau|/tau: resistance <= (pi/4)/log(1/kappa)^2 (1.635 for kappa=1/2).
# The side theta=0 at tau is identified with the side theta=pi/2 at kappa*tau (kappa=1/2: n=T^2 with t=T); in sigma this is a shift by p nodes, and the nodes are merged.
def model(kappa, tmax, p=12, m=24, t0=2.0):
    shift = p if kappa < 1 else 0; h = np.log(1 / kappa) / p if kappa < 1 else np.log(2) / p
    nt = int(round(np.log(tmax / t0) / h)); k = np.pi / 2 / m; tau = t0 * np.exp(h * np.arange(nt + 1)); par = np.arange((nt + 1) * (m + 1)); id = lambda i, j: i * (m + 1) + j
    for i in range(nt + 1): par[id(i, 0)] = id(i - shift, m) if i >= shift else id(0, 0)     # below the first level: inner electrode
    E = []
    for i in range(nt + 1):
        for j in range(m + 1):
            w = 1. if 0 < j < m else .5
            if i < nt: E.append((par[id(i, j)], par[id(i + 1, j)], w * k / (h * np.sqrt(tau[i] * tau[i + 1]))))
            if j < m: E.append((par[id(i, j)], par[id(i, j + 1)], h * tau[i] / k * (1. if 0 < i < nt else .5)))
    n = len(par); a = np.array([e[:2] for e in E]); c = np.array([e[2] for e in E]); A = sp.coo_matrix((c, (a[:, 0], a[:, 1])), shape=(n, n)); A = (A + A.T).tocsr(); A.setdiag(0)
    L = sp.diags(np.asarray(A.sum(1)).ravel()) - A; top = {par[id(0, j)] for j in range(m + 1)}; bot = {par[id(nt, j)] for j in range(m + 1)} | {par[id(i, m)] for i in range(nt - shift, nt + 1)}
    free = np.array([q for q in np.unique(par) if q not in top and q not in bot]); b = np.zeros(n); b[list(top)] = 1; x = b.copy(); x[free] = sl.spsolve(L[free][:, free].tocsc(), -(L[free] @ b)); return 1 / (x @ (L @ x))
for kappa in (.5, .8, 1.):
    print("model, kappa=%.1f: resistance between tau=2 and tau=8,32,128,512,2048:" % kappa, np.round([model(kappa, T) for T in (8, 32, 128, 512, 2048)], 4))
```
Output:
```
one side, exp(-sqrt n)  resistance for T=10,20,40: [0.732 0.824 0.894]
two sides, exp(-sqrt n)  resistance for T=10,20,40: [0.558 0.662 0.778]
one side, exp(-n)  resistance for T=10,20,40: [1.344 1.657 1.952]
model, kappa=0.5: resistance between tau=2 and tau=8,32,128,512,2048: [0.6486 0.9865 1.0687 1.0887 1.0936]
model, kappa=0.8: resistance between tau=2 and tau=8,32,128,512,2048: [2.4255 4.7443 5.5004 5.687  5.7341]
model, kappa=1.0: resistance between tau=2 and tau=8,32,128,512,2048: [   3.8192   19.0959   80.2029  324.631  1302.343 ]
```
