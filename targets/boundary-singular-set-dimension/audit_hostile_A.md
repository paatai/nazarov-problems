Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N099, size of the set of boundary points near which $h$ changes sign)

- **Audited version:** `constructor_A.md`, md5 7085f4dcdb309645f13de6cb0683e041 (frozen 01:50 PT, 22 December 2026). The earlier version (md5 c592131e31d5027da896c7bc6b464889) was read first, in full. Between the two versions the proofs did not change, except that Lemma 1.1 (b) now uses the modulus of continuity of $\nabla f$ on $\{|y'|\le\frac34\}$ only (enough: all points used have $|y'|<0.61$), and the iteration in Lemma 2.1 starts at $j=1$ (correct).
- **Audit:** started 01:26 PT, first version 02:01 PT, final version 02:03 PT (the text of the constructor was final by then). No `blind_*` file was opened.
- **Method:** every inequality was recomputed by hand; the parameter chain of §4 was also checked by a script; the quoted theorem was proved again; the source question and the literature were checked in the texts.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Theorem 1 ($C^1$: $\overline{\dim}_M\mathcal S(h)\le d-2$) | **VALID** | new as far as I can tell; under an a priori uniform bound for the index it follows from recent results (fix 1) |
| Theorem 2 (Lipschitz constant $\tau$: $d-2+\varepsilon(d,\tau)$) | **VALID** | new as far as I can tell |
| Corollary 3 (infinite index) | **VALID**; true for $\limsup$ (fix 3) | new as far as I can tell |
| Proposition 4 (convex position), uniform in $N$ | **VALID** | new for rough boundaries; in an exact half-space it follows from the simplex lemma of [TWZ] |
| Lemma 3.1 (Carleman inequality) | **VALID** | standard |
| Lemmas 1.1–1.4, 2.1, 2.2, 6.1, 6.2, 6.4 | **VALID** | known in substance / elementary |

No gap was found. All required fixes concern the text around the proofs; fix 1 (credit) is the important one.

## 2. Required fixes (none in the proofs)

1. **Credit: the case of bounded index is known in substance.** Missing in the text:
   - Kenig–Zhao, "A note on the critical set of harmonic functions near the boundary", Trans. Amer. Math. Soc. 378 (2025), 3721–3754, §4 [KZ3]: for every $C^1$ domain, $h$ extends across the boundary (change of variables and odd reflection) to a solution of $\operatorname{div}(A\nabla\tilde h)=0$ in a full ball, and the modulus of continuity of $A$ is controlled by that of $\nabla f$.
   - Jiang–Wang, arXiv:2609.17224 (September 2026), Theorems 3.5 and 4.8 [JW]: for *continuous* $A$ and solutions with the doubling condition with one constant $\Lambda$ on all balls, the doubling index is almost monotone and $\operatorname{Vol}(B_r(S^k_{\eta,r})\cap B_1)\le Cr^{n-k-\delta}$, $C=C(\Lambda,\delta,\eta,\dots)$, for the quantitative strata, $0\le k\le n-2$.
   Together, with a one-sign lemma like Lemma 2.1 (if $\tilde h$ is close to a linear function at $p$ at one scale, then $p\notin\mathcal S(h)$, so $\mathcal S(h)\subset S^{n-2}_{\eta,r}$ for all small $r$), they give $\overline{\dim}_M\mathcal S(h)\le d-2$ in $C^1$ domains **if the doubling index of $h$ is uniformly bounded near the boundary**. In general it is not known to be bounded (this is N099 itself; the companion target claims a counterexample). These results cannot give Theorem 1 without such a bound: for continuous, even for Hölder continuous, coefficients unique continuation fails, so the doubling condition has to be assumed there. The new point of Theorem 1 is therefore exactly the uniformity in $N$ of Proposition 4. The sentence in §7.5 ("the part of $\mathcal S(h)$ where the index stays bounded can be treated by blow-up arguments that are standard") should quote these two papers.
2. **Header, "Not claimed".** "…$\{\partial_\nu h=0\}$, … for which the bound $d-2$ fails even for positive $h$" has no source. [KZ2] gives $C^1$ domains in the plane with an *infinite* set, of dimension $0=d-2$ (they say so themselves); [G, §9] concerns Lipschitz domains. So the cited papers give only the failure of finiteness of the $(d-2)$-measure. The sentence is nevertheless true; a proof is in Section 6 (mine). Either quote that proof, or write "for which the finiteness of the $(d-2)$-measure fails even for positive $h$ [KZ2]".
3. **Corollary 3.** Define $\mathcal B(h)$ by $\limsup_{r\to0}N_h(p,r)=\infty$, i.e. $\sup_{0<r\le r_0}N_h(p,r)=\infty$. This is the set that matters for N099 (unbounded index); it contains the set where $N_h\to\infty$, and the proof gives it without change, because it shows that $N_h(p,\cdot)$ is bounded near $0$ for $p\notin\mathcal S(h)$.
4. **[Mc]** (§7.5) should be quoted exactly: for convex domains the critical set at the boundary has *Hausdorff* dimension $\le d-2$, and *Minkowski* dimension $\le d-2$ outside the geometric singular set of $\partial\Omega$ (Theorem 1.2 there). Published: Rev. Mat. Iberoam. 39 (2023), no. 1, 1–28, DOI 10.4171/RMI/1389.
5. **[G]:** add no. 4, Paper No. 113, DOI 10.1007/s00526-022-02426-x.
6. The remark that $\mathcal B(h)$ can be nonempty for $d\ge3$ rests on `targets/lipschitz-cone-nodal-count/`. On the sheet it must carry the status of that target.
7. Cosmetic: proof of Lemma 1.1, "hence in $\{|y'|<1\}$" should read "$\{|y'|\le\frac34\}$".

## 3. The source question, word by word

[G], arXiv:2201.12307v3, p. 5, "Further questions": "Is it true that $\dim_{\overline{\mathcal M}}\mathcal S'_\Sigma(u)\cap K$ is at most $d-2$ for any compact $K\subset\Sigma$ ($\epsilon_1\equiv1$)? What about the (slightly) easier case where $\Omega$ is a $C^1$ domain?" The set is $\mathcal S'_\Sigma(u)=\{x\in\Sigma: u^{-1}(\{0\})\cap B(x,r)\cap\Omega\ne\emptyset\ \forall r>0\}$, the same as $\mathcal S(h)$. In [G] $u$ solves $\operatorname{div}(A\nabla u)=0$ with Lipschitz $A$ in a Lipschitz domain with small constant.

So Theorem 1 answers the *second* sentence, for $A=I$. The final header says exactly this. The first sentence (fixed small Lipschitz constant) and variable coefficients stay open; Theorem 2 approaches the first one. The question is repeated unchanged in the author's thesis (2025, hdl.handle.net/10803/694861).

## 4. The points to attack

**4.1. Almost monotonicity near a rough boundary; the quoted theorem.** The quotation of Theorem KN agrees word for word with [LMNN, Lemma 3] ($\partial\Omega\cap B_1$ of class $C^3$; $\Omega\cap B(x,R)$ star-shaped with respect to $x\in\Omega$; $B(x,R)\subset B_1$). I proved it again. Let $x=0$, $\mathsf h(r)=\int_{\partial B_r\cap D'}u^2$, $\mathsf D(r)=\int_{B_r\cap D'}|\nabla u|^2=\int_{\partial B_r\cap D'}uu_\nu$. The divergence theorem for $u^2x$ and for $|\nabla u|^2x-2(x\cdot\nabla u)\nabla u$, with $u=0$ on $\partial D'$, gives
$$\mathsf h'=\tfrac{d-1}r\mathsf h+2\mathsf D,\qquad\mathsf D'=\tfrac{d-2}r\mathsf D+2\int_{\partial B_r\cap D'}u_\nu^2+\tfrac1r\int_{\partial D'\cap B_r}(x\cdot n)u_n^2,$$
and $x\cdot n\ge0$ by star-shapedness. By the Cauchy–Schwarz inequality $r\mathsf D/\mathsf h$ is nondecreasing, so $\log\mathsf h(e^t)$ is convex. $H(0,e^t)=\int_0^\infty\mathsf h(e^{t-s})e^{t-s}ds$ is an integral of translates of a log-convex function, hence log-convex. This is Theorem KN.
The approximation in Lemma 1.2 is correct: $g<g_\varsigma\le g+3\tau\varsigma$, so $D_\varsigma\subset D$; the boundary data are continuous at the edge, because $|u|\le\epsilon_\varsigma$ there; $|u-u_\varsigma|\le\epsilon_\varsigma$ by the maximum principle; $\gamma=4\tau R_1-g_\varsigma(0)>2\tau R_1$; the balls are nested as claimed. Lemma 1.3: with $v=32\tau\le\frac14$ the ratio of the logarithms is $\le1+7v$. Lemma 1.4: the convexity pinches all slopes between those of the two extreme scales; the shift $a=16R\tau$ must be small compared with $1$, which is why $\tau_0\ll1/R$. No monotonicity of $N_u(w,\cdot)$ itself is used.

**4.2. Position of $x_*$.** Correct. (4.4) and (4.5) give $|x_*-w|\ge\rho e^{-2\sigma}$ for *all* $w\in E$, and $|x_*|\le\rho+a$; so $2x_*'\cdot w'\le4+\frac4{3d+8}+o(1)\le5$, and (4.2) gives $|x_*'|\le\frac5{2c}$. Since $\rho\ge500/c$, $x_*$ is at height $\ge0.9\rho$. This uses points of $E$ in all directions around $q$, which is exactly the negation of the conclusion.

**4.3. The Carleman inequality.** The conjugation, the commutator and the quadratic form are right (also checked symbolically, $d=2,3$). The sign of (3.1) is right: for $u\approx\operatorname{Re}e^{n(\phi+i\psi)}$ one has $\phi''(\nabla\phi,\nabla\phi)+\phi''(\nabla\psi,\nabla\psi)=0$, so an amplitude touched from above by $\phi$ with (3.1) is impossible. The absorption works: $\frac14+\frac14$ of $\|Sg\|^2$, $\frac12$ of $\|Ag\|^2$, and all other errors are $O(n^2)\|g\|^2$ against $8\beta m_0^2n^3\|g\|^2$. $b=2\beta+\phi''(\nu,\nu)$ needs two derivatives, hence $\phi\in C^4$. The constants do not depend on $U$. It is used only in $\mathcal R$, at distance $\ge0.7\rho$ from the boundary. The cut-off terms live in $\mathcal R\setminus\mathcal R_0$, where $\Psi-\phi\le-4/\rho^2$: in the horizontal part because of $E$ ($-5/\rho^2$ against $\kappa|x'|^2/\rho^2\le1/\rho^2$), in the vertical part because of the term $\kappa'(x_d-X)^2$.

**4.4. Uniformity in $N$.** All of $\rho,\sigma,t,R,\eta,a,\tau_0$ are chosen from $c$ and $d$ before $N$ appears. $N$ enters only through $n\ge n_1$ and through additive terms $O_{c,d}(1)$, which are absorbed in $\sigma n$ for $n\ge N_0(c,d)$. The final inequality is $n^3\le C_\rho e^{-7n/\rho^2}$. For $\lambda_0\le N\le N_0$ the compactness argument of §5 is correct: the limit is homogeneous about each point of $E_*$, of degree $m\ge2$ because $\lambda_0>(d+2)\log2$; and the common choice of parameters is explained. So Proposition 4 holds with constants independent of $N\in[\lambda_0,\infty)$.

**4.5. Small index.** Lemma 2.1 (probabilistic argument) and Lemma 2.2 (compactness) are correct. The threshold $\lambda_0=(d+3)\log2$ lies strictly between the values $(d+2)\log2$, $(d+4)\log2$ of homogeneous functions of degree $1$, $2$. So $N_h(p,r)>\lambda_0$ at all small scales for $p\in\mathcal S(h)$. This is what makes the number of bad scales finite in proportion.

**4.6. From Proposition 4 to the dimension.** Lemma 6.4: along a residue class modulo $m$ each bad scale costs a factor $(1+\eta')^{-1}$, all other changes cost $\exp(C_1\sum t)$, and each dyadic scale is passed at most once; so the number of bad scales is $O(1)+O(\sum_{i\le lK}t(2^{-i}r_*))$, which is $o(K)$ for $C^1$ boundaries, uniformly in $p$. Lemma 6.2: two good points at distance $<\rho_k$ have the same index up to $1\pm\eta$; this is needed, because Proposition 4 requires one common $N$ for the whole set. Lemma 6.1: $\partial K\subset\pi(\Sigma)$ with $\pi$ $1$-Lipschitz gives $C_dc_0^{-(d-2)}$ balls, also for $d=2$ (two points) and for $K$ with empty interior. The factor $2^K$ (number of good/bad patterns) and $C_d^K$ do not depend on $c=2^{-l}$ and disappear as $l\to\infty$; $R,\eta,m$ depend on $l$, but $l$ is fixed when $K\to\infty$. The final dimension is $d-2$, not $d-1$: the set is $\subset\partial\Omega$, its projection lies in $\mathbb R^{d-1}$, and boundaries of convex sets there have dimension $d-2$.

**4.7. Corollary 3.** Correct. For $C^1$ boundaries and small $r$, $\Omega\cap B(p,r)$ is contained in one component of $\Omega\cap B(p,2r)$ (star-shapedness, Lemma 1.2 (i)). For Lipschitz graphs with a large constant the factor $2$ would have to be replaced; this is not needed here.

## 5. Tests

| Example | Result |
|---|---|
| $h=y_1y_d$, half-space | $\mathcal S(h)=\{y_1=y_d=0\}$, dimension $d-2$: sharp |
| $h=\operatorname{Im}(y_1+iy_d)^n$ | same set; index $(2n+d)\log2$ at all its points; they are collinear for $d=3$, in agreement with Proposition 4 for all $n$ |
| products, $h$ independent of some variables | consistent |
| homogeneous $h$ in smooth cones close to half-spaces, $d=3$ | $\mathcal S(h)$ is the vertex and finitely many rays (the sign changes on the edge of the two-dimensional cross-section are finitely many): dimension $1=d-2$ |
| $d=2$ | $\mathcal S(h)$ is locally finite ([G, Theorem 1.1]); Theorem 1 gives $0$ |
| $d=3$, unbounded index at one point (companion target) | by Lemma 1.3 the index at distance $r$ from the point is at most $r^{-o(1)}$ in a $C^1$ domain, so nodal curves accumulating at the point do not raise the dimension above $1$: consistent |
| $C^1$ domains of [KZ2] | **not relevant:** there $h>0$, so $\mathcal S(h)=\emptyset$; the infinite set is $\{\partial_\nu h=0\}$ (the first version of the text used this example wrongly; corrected in the final one) |

*Numerics* (`code_audit_A/`, sanity checks only, not used in any argument):
- `check_parameters.py`: all inequalities of §4 for $d\in\{2,3,4,7,12\}$, $c\in\{1,\frac12,\frac18,\frac1{50}\}$, with random sampling of (3.1), (4.9) and of $|\nabla\Psi|\le4/\rho$: no violation.
- `check_carleman.py`: for $d=2$ the smallest value of $\|(S+A)g\|^2/(n^3\|g\|^2)$ on clamped grid functions is $32,\,21,\,16,\,14$ for $n=50,100,200,400$ with the sign of the text, and $23,\,8.2,\,2.0$ for $n=50,100,200$ with the opposite sign.
- `check_prop4_flat.py`: half-space, all odd harmonic polynomials of degree $\le n$. An upper bound for $\min_{w\in E}N_u(w,1)/((2n+d)\log2)$: for $E=\{0,\pm1\}$, $d=2$, it is $0.74$–$0.76$ for $4\le n\le32$; for $0$ and a regular triangle, $d=3$, it is $0.80$–$0.83$ for $4\le n\le16$; for collinear points in $d=3$ it is $1$. No sign of a deterioration as $n$ grows.

## 6. The usual singular set in $C^1$ domains (justification of fix 2; this argument is the auditor's and has not been checked by anyone else)

> **Remark.** For every $d\ge2$ there are a $C^1$ domain $\Omega\subset\mathbb R^d$ (above a $C^1$ graph with small Lipschitz constant) and a positive harmonic $h\in C^1(\overline\Omega)$, $h=0$ on $\partial\Omega$, for which $\{p\in\partial\Omega:\nabla h(p)=0\}$ has Hausdorff dimension $d-1$, while $\mathcal S(h)=\emptyset$.

*Proof.* Let $d=2$ and let $E\subset[0,1]$ be compact, $|E|=0$, $\dim_HE=1$. By the Fatou–Rudin–Carleson theorem there is $F$, continuous on $\overline{\mathbb H}\cup\{\infty\}$ and holomorphic in the upper half-plane $\mathbb H$, with $F=1$ on $E$ and $|F|<1$ elsewhere. Let $q=C-\log(1-F)$ with $C$ large. As $\operatorname{Re}(1-F)>0$ off $E$, $q$ is continuous on $(\overline{\mathbb H}\cup\{\infty\})\setminus E$, $|\operatorname{Im}q|<\frac\pi2$, $\operatorname{Re}q\ge C-\log2$, and $\operatorname{Re}q\to+\infty$ at $E$. So $\arg q$ is small and extends continuously by $0$ to $E$, and $1/q$ extends continuously by $0$. Let $\Phi(z)=\int_i^zq$. The imaginary part of $\log(1-F)$ is bounded, so $q\in H^s_{loc}$ for all $s<\infty$ and $|q(x+iy)|\le C'\log\frac1y$ for small $y$; hence $\Phi$ is continuous on $\overline{\mathbb H}$ and absolutely continuous on $\mathbb R$ with $\Phi'=q$ a.e. Since $\operatorname{Re}q>1$, $\Phi$ is injective on $\overline{\mathbb H}$ (integrate along segments). $\Phi(\mathbb R)$ is the graph of a function whose derivative is a.e. $\tan\arg q$, which is continuous, so the function is $C^1$; and $\Phi(\mathbb H)=:\Omega$ is the domain above it (it is open, disjoint from the graph, its boundary lies in the graph because $\Phi(z)\to\infty$ as $z\to\infty$, and $\Phi(iy)/(iy)\to q(\infty)$). Let $h=\operatorname{Im}\Phi^{-1}$. Then $|\nabla h|\circ\Phi=1/|q|$, so $h\in C^1(\overline\Omega)$ and $\nabla h=0$ exactly on $\Phi(E)$. As $|\Phi(x)-\Phi(x')|\ge|x-x'|$ on $\mathbb R$, $\dim_H\Phi(E)\ge\dim_HE=1$. For $d\ge3$ take $\Omega\times\mathbb R^{d-2}$. $\square$

So Theorem 1 is false for the usual singular set $\{\partial_\nu h=0\}$, and the sheet must define $\mathcal S(h)$ explicitly and avoid the words "singular set" without this explanation. I did not search the literature for this remark beyond [KZ2], [G], [Vita, arXiv:2405.04388] and the 2026 survey quoted below; do not call it new.

## 7. Literature

*Checked in the text:* Gallegos [G]; his thesis (the chapter with the question); Kenig–Zhao [KZ1], [KZ2], [KZ3] (introductions, [KZ3, §4]) and their survey "Interior and boundary unique continuation" (La Matematica, April 2026); Jiang–Wang [JW] (introduction, §§3.2, 4.1, 4.2, 7.2); Logunov–Malinnikova–Nadirashvili–Nazarov; Cai; McCurdy; Teng–Wang–Zhu [TWZ] (21 December 2026); abstracts and introductions of Foster–Gallegos, Vita (arXiv:2405.04388), Wang–Zhu (arXiv:2609.21988), Qin–Zhan (arXiv:2608.01683). *Searched:* all works that cite [G] (12), [KZ2] (10), Tolsa (32) in a citation index; about 30 arXiv queries (boundary singular set, sign change, doubling index, small Lipschitz constant, $C^1$ domains, Lin's conjecture); web search.

- For $\mathcal S(h)$ the best bounds in print are $d-1-\epsilon_1$: [G] (small Lipschitz constant), [Cai] (quasiconvex Lipschitz domains). For $C^{1,\mathrm{Dini}}$ domains $\mathcal S(h)=\{\nabla h=0\}$ on the boundary and $\mathcal H^{d-2}<\infty$ ([KZ1], [G, Prop. 1.9]).
- For $C^1$ domains and $h$ with uniformly bounded index the bound $d-2$ follows from [KZ3, §4] and [JW, Theorem 4.8]; see fix 1. It is not stated there.
- No paper with the bound $d-2$ for $C^1$ domains without a condition on the index was found. The 2026 survey does not mention the question.
- Interior analogue of Proposition 4: Lemma 2 of [TWZ] (nearly equal frequencies at the vertices of a nondegenerate $(n-1)$-simplex are impossible; Carleman inequality and compactness). It gives more in the interior (the points lie near an $(n-2)$-plane). The boundary version is not covered, since a $C^1$ boundary cannot be flattened with Lipschitz coefficients. The credit in §7.4 of the text is appropriate.

**Novelty verdict:** Theorems 1, 2, Corollary 3: new as far as I can tell; the new content is that no bound for the doubling index is assumed. Proposition 4: new for rough boundaries; the idea is close to [TWZ] and must be credited as in the text.

## 8. What the result does not give

Fixed small Lipschitz constant (only $d-2+\varepsilon(d,\tau)$); finiteness of $\mathcal H^{d-2}(\mathcal S(h))$ or rectifiability for $C^1$ domains, $d\ge3$ (open as far as I know; [KZ2] says nothing about it); variable coefficients; the sharp dimension of the set where the index is unbounded.

## 9. Accepted wording for the sheet

```latex
\item[(k)] \emph{How large is the set where $h$ changes sign, or where the index is unbounded?} Let $\Omega\cap B$ be the
region above the graph of a $C^1$ function, let $h$ be as in the Precise restatement, and let $\mathcal S(h)$ be the set of
$p\in\partial\Omega\cap\frac14B$ such that $h$ has a zero in $\Omega\cap B(p,r)$ for every $r>0$ (the points near which $h$
changes sign; the set $\mathcal S'_\Sigma$ of Gallegos \cite{Gal23}). Then
\[
\overline{\dim}_{M}\,\mathcal S(h)\le d-2 ,
\]
where $\overline{\dim}_M$ is the upper Minkowski dimension. This is sharp ($h=y_1y_d$ in a half-space). It answers, for the
Laplace operator and $C^1$ domains, the first of the ``Further questions'' in \cite{Gal23}; the bound known before was
$d-1-\epsilon_1$ with a small $\epsilon_1(d)>0$. If the graph is only Lipschitz with constant $\tau$, then
$\overline{\dim}_M\,\mathcal S(h)\le d-2+\varepsilon(d,\tau)$ with $\varepsilon(d,\tau)\to0$ as $\tau\to0$. Consequently, in a
$C^1$ domain the set of $p\in\partial\Omega\cap\frac14B$ with $\limsup_{r\to0}N_h(p,r)=\infty$ has upper Minkowski dimension at
most $d-2$. Not claimed: the bound $d-2$ for a fixed small Lipschitz constant; finiteness of the $(d-2)$-dimensional measure of
$\mathcal S(h)$; variable coefficients; anything about the set $\{\partial_\nu h=0\}$, which in $C^1$ domains can have infinite
$(d-2)$-dimensional measure even for $h>0$ \cite{KZ22}, when $\mathcal S(h)=\varnothing$.

% proof in brief
\emph{Proof in brief.} If the doubling indices of $h$ at the points of a set $E\subset\partial\Omega$ of diameter $r$ are almost
equal to the same number $N$ at the scales $r$ and $Rr$, $R\gg1$, then $|h|$ is almost bounded by the $n$-th power of the distance
to each point of $E$, $n=N/(2\log2)$. A Carleman inequality in the interior, far from the rough boundary, shows that no point of
$E$ lies deep inside the convex hull of $E$, with constants independent of $N$; for bounded $N$ this follows by compactness. So
$E$ lies near the boundary of a convex set in $\R^{d-1}$. By the almost monotonicity of the index (Lemma~4 of \cite{LMNN21})
and since it is bounded below at the points of $\mathcal S(h)$, this applies at all but a small proportion of the scales.

% credit
\emph{Credit.} The set $\mathcal S(h)$, the question and the bound $d-1-\epsilon_1$ are from \cite{Gal23} (extended to quasiconvex
domains in \cite{Cai24}). If the doubling index of $h$ is uniformly bounded near the boundary, the bound $d-2$ for $C^1$ domains
also follows, with a short additional argument, from known results: $h$ extends across the boundary as a solution of an equation with continuous coefficients
\cite[Section~4]{KZ25}, to which the volume estimates of \cite[Theorem~4.8]{JW26} apply; the new point is that no bound for the
index is needed. The interior analogue of the main step is the simplex lemma of \cite{TWZ26}, see also \cite{FG25}. The
statements in this item are new as far as we can tell.

\bibitem{Gal23} J.~M. Gallegos, \emph{Size of the zero set of solutions of elliptic PDEs near the boundary of Lipschitz domains
with small Lipschitz constant}, Calc.\ Var.\ Partial Differential Equations \textbf{62} (2023), no.~4, Paper No.~113;
DOI 10.1007/s00526-022-02426-x; arXiv:2201.12307.
\bibitem{Cai24} Y.~Cai, \emph{Unique continuation at the boundary for divergence form elliptic equations on quasiconvex domains},
preprint (2024), arXiv:2405.05044.
\bibitem{FG25} B.~Foster and J.~M. Gallegos, \emph{Propagation of smallness near codimension two for gradients of harmonic
functions}, preprint (2025), arXiv:2508.21214.
\bibitem{KZ25} C.~Kenig and Z.~Zhao, \emph{A note on the critical set of harmonic functions near the boundary}, Trans.\ Amer.\
Math.\ Soc.\ \textbf{378} (2025), 3721--3754; DOI 10.1090/tran/9418; arXiv:2402.08881.
\bibitem{JW26} W.~Jiang and J.~Wang, \emph{Geometric sets of elliptic equations with Dini coefficients}, preprint (2026),
arXiv:2609.17224.
\bibitem{TWZ26} L.~Teng, Z.~Wang and J.~Zhu, \emph{Propagation of smallness for gradients from sets of dimension greater than
$n-2$}, preprint, 21 December 2026, arXiv:2612.35272.
```

The status word on the sheet ("verified") only after the blind reconstruction is also positive.

## References used here

[G] J. M. Gallegos, Calc. Var. PDE 62 (2023), no. 4, 113; arXiv:2201.12307v3. [LMNN] A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, GAFA 31 (2021), 1219–1244; arXiv:2104.09012. [KZ1] C. Kenig, Z. Zhao, ARMA 245 (2022), 1–88. [KZ2] C. Kenig, Z. Zhao, Adv. Nonlinear Stud. 23 (2023), 20220058; arXiv:2212.01541. [KZ3] C. Kenig, Z. Zhao, Trans. AMS 378 (2025), 3721–3754; arXiv:2402.08881. [JW] W. Jiang, J. Wang, arXiv:2609.17224. [Mc] S. McCurdy, Rev. Mat. Iberoam. 39 (2023), 1–28; arXiv:1907.02640. [Cai] Y. Cai, arXiv:2405.05044. [TWZ] L. Teng, Z. Wang, J. Zhu, arXiv:2612.35272.
