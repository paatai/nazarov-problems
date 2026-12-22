Curated by Paata Ivanisvili

# N046 (David–Semmes problem in codimension $>1$): second independent reading (B) of the claimed solution

**Verdict: SOLVED (unrefereed preprint, answer yes).** I read the complete proof of Theorem 1.3 line by line and re-derived every estimate. I found no gap and no false statement; the fixes in Section 6 are cosmetic. The proof is human-readable. It uses one deep external theorem, the criterion of David and Semmes that the bilateral weak geometric lemma implies uniform rectifiability (monograph of 1993), and the classical dyadic cells. It does not rest on a formalization or on a computation; I did not use the formalization that accompanies the manuscript.

*Independence.* Monday, December 21, 2026: I started at 22:18 PT. The verdict, the table and Sections 1–8 were saved at 23:03 PT. I opened reading A at 23:04 PT. After that I corrected equation numbers and two inexact phrases, added three sources, rewrote the text with formulas, and added Sections 9 and 10.

## 1. Citation

*Riesz transforms and uniform rectifiability in higher codimension*, manuscript without named human authors, dated September 24, 2026, released October 6, 2026, DOI 10.83295/x64v-efgw, 56 pages (PDF: sha256 8445a9b1…5688). Unrefereed. Automated assistance is disclosed on the landing page and in the release notes. The TeX source is public; compiled here, it gives the same 56-page text. There is one version: the public file has not changed since the release (checked December 21, 2026), and the release notes list no withdrawal or revision of it. (Three other manuscripts of the same release were withdrawn on October 7, 2026, and some others were repaired.)

## 2. Match with the question of the sheet

Theorem 1.3, verbatim: "Let $d\ge4$ and $2\le n\le d-2$ be integers. Let $\mu$ be an $n$-Ahlfors–David regular Radon measure on $\mathbb R^d$ satisfying (1.2). Then $\mu$ is uniformly $n$-rectifiable in the sense of Definition 1.2. Its constants $\theta$ and $M$ can be chosen in terms of $d,n,C_{\rm AD}$ and $C_{\rm R}$ alone."

Here (1.2) is $\|R_{\mu,\varepsilon}f\|_{L^2(\mu;\mathbb R^d)}\le C_{\rm R}\|f\|_{L^2(\mu)}$ for all real $f\in L^2(\mu)$ and all $\varepsilon>0$, with the hard truncation $\lvert x-y\rvert>\varepsilon$ and the kernel $K(z)=z/\lvert z\rvert^{n+1}$.

| Item | Sheet | Manuscript | Result |
|---|---|---|---|
| AD regularity | $0<r<\operatorname{diam}$ | $0<r\le\operatorname{diam}$ | same: the open ball of radius $D$ is the union of the balls of radius $r<D$ |
| Operator bound | all hard truncations, uniformly | same | same |
| Uniform rectifiability | $M$-Lipschitz images of $B^n(0,r)$ with mass $\ge\theta r^n$ | same | same |
| Range | $d\ge4$, $2\le n\le d-2$ | same (the argument works for $1\le n<d$) | complete |
| Constants | "there are" | depend only on $d,n,C_{\rm AD},C_{\rm R}$ | stronger |

The question of the sheet is answered completely (yes). Not treated: measures without lower regularity (sets of finite $\mathcal H^n$ measure, qualitative rectifiability). The bound $\mu(B(x,r))\ge cr^n$ is used in an essential way.

## 3. The proof in five steps

1. The $L^2$ bound gives two packing estimates. Cells on which $R_\mu1$ oscillates against mean-zero Lipschitz tests form a Carleson family (Prop. 2.2). Outside a second Carleson family every cell has a bilaterally flat descendant ("seed") at bounded depth (Prop. 2.3).
2. Key step (Theorem 6.4): if the $L^2$ flatness error $e$ is $\le\delta2^{\ell/4}$ at the scales $2^\ell r$, $0\le\ell\le K$, and the oscillation at scale $r$ is $\le\delta^3r^n$, then $e\le\delta$ and $b<\varepsilon$ at scale $r/2$.
3. Reason: see Section 4. The heights over the plane, divided by $\delta$, are compact in $L^2$, and their limit is affine.
4. Counting (Lemma 7.1): below a seed, a non-flat cell can occur only after an oscillating cell. So non-flat cells are Carleson for every $\varepsilon$ (Prop. 7.2).
5. The David–Semmes criterion gives big pieces of Lipschitz images.

The plan "seeds, stability of flatness, counting, criterion" is that of Tolsa's paper on uniform measures (J. London Math. Soc. 2015, Lemmas 4.2–4.4 and proof of Theorem 1.1). The new part is the stability step.

## 4. The central computation, re-derived

Let $e$ be a unit normal vector of the fitting plane, $u(x)=\langle e,x-a\rangle$, $q(x,y)=\lvert x-y\rvert^{-n-1}$. Then exactly
$$\langle e,K(x-y)\rangle=(u(x)-u(y))\,q(x,y).$$
Let $\chi$ be a cutoff on $B(0,H)$, $U=u-b$ with $\int\chi^2U\,d\mu=0$, $\varphi=\chi^2U$, $D=B(0,R)$, $R\ge4H$. Since $(U(x)-U(y))(\varphi(x)-\varphi(y))=\lvert\chi U(x)-\chi U(y)\rvert^2-U(x)U(y)(\chi(x)-\chi(y))^2$,
$$\iint_{D^2}\lvert\chi U(x)-\chi U(y)\rvert^2q\,d\mu\,d\mu=2\langle e,\mathcal R_\mu(\varphi)\rangle-2\,\mathrm{Ext}+\iint_{D^2}U(x)U(y)(\chi(x)-\chi(y))^2q\,d\mu\,d\mu ,$$
$$\mathrm{Ext}=\int\varphi(x)\int_{D^c}\bigl[U(x)q(x,y)-U(y)\{q(x,y)-q(0,y)\}\bigr]d\mu(y)\,d\mu(x).$$

* First term: $\varphi$ has mean zero and Lipschitz constant $O(1)$, so it is $O(\delta^3)$.
* Last term: at most $CGR\operatorname{Lip}(\chi)^2\int_DU^2\le C\delta^2$ (known second moment only; no circularity).
* Exterior: $\int\lvert\varphi U\rvert\le C\delta^2$, $\int\lvert\varphi\rvert\le C\delta$. On shells $\lvert y\rvert\sim t\le2^K$ one has $\int\lvert U\rvert\le C\delta t^{n+1+\gamma}$; beyond $2^K$ only $\lvert U\rvert\le\lvert y\rvert+C$. So $\int_{D^c}\lvert U\rvert\,\lvert y\rvert^{-n-2}\le C\delta\sum_tt^{\gamma-1}+C2^{-K}$ and $\lvert\mathrm{Ext}\rvert\le C(\delta^2+\delta2^{-K})$.

With $2^{-K}\le\delta$ the energy of $w=u/\delta$ is bounded on every ball. Over a cube of side $h$ of the limit plane it controls the variance of $w$ with a factor $Ch$, which gives strong $L^2$ convergence on the moving measures. The oscillation bound becomes $\delta^{-1}\cdot\delta^3\to0$, so the limit $v$ satisfies $\int v(-\Delta)^{1/2}g=0$ for mean-zero $g$ and grows like $\lvert x\rvert^{1+\gamma}$, $\gamma<1$. Hence $v$ is affine, and tilting the plane by $\delta v$ makes the error $o(\delta)$.

Here $d-n$ enters only as the number of normal vectors $e$. The positivity needs no order of the heights, so no maximum principle is needed. Mattila's survey (arXiv:2112.00540, after Prop. 11.3) calls the maximum principle "the main reason (or maybe the only reason)" why the codimension-one proof does not extend.

## 5. Table of the proof

V = VALID; VF = VALID WITH FIXES (cosmetic, Section 6). Numbers and pages are those of the PDF.

| Item | Verdict | What I checked |
|---|---|---|
| Def. 1.1, (1.1), (1.2), Def. 1.2 (p. 2–3) | V | Equivalent to the sheet (Section 2). For empty support or one point all statements are empty |
| Lemma 1.4, growth (p. 5) | V | Volume count $(9/8)^d/(1/8)^d=9^d$ for a maximal $D/4$-separated set; total mass $\le9^dC_{\rm AD}(D/2)^n$; cases $2r\le D$ and $2r>D$; $\int_{\lvert a-y\rvert>\varepsilon}\lvert K\rvert^2\le2^nG\varepsilon^{-n}\sum2^{-jn}$ |
| (1.5), Lemma 1.5, pairing $\mathcal R_\sigma$ (p. 5–6) | V | $\lvert\nabla K\rvert=n\lvert z\rvert^{-n-1}$; near part $\le2^nGh$, tail $O(1/T)$. For mean-zero tests the value is $\lim_B\frac12\iint_{B^2}K(x-y)(\varphi(x)-\varphi(y))$, so it does not depend on ball and base point. Schur test for smooth versus hard cutoffs |
| Lemma 1.6, weak limits (p. 6–7) | V | Growth constants pass without loss (open balls below, closed balls above); both support statements; for all but countably many $\varepsilon$ the set $\lvert x-y\rvert=\varepsilon$ is null for the product measure, then $\varepsilon_k\downarrow\varepsilon$; corrected tests $\varphi-c_j\eta$; errors $O(h)$ and $O(1/T)$ uniform in $j$ |
| Def. 1.7, numbers $e$ and $b$ (p. 8) | V | Scaling; $b<1$ forces the plane to meet the ball |
| Prop. 1.8, dyadic cells; Carleson condition; $W_J$ (p. 8–9) | V | Compared with David–Semmes 1993, I.3, as quoted in Azzam–Mourgoglou–Villa, Section 4, and Tolsa 2015, Section 2.4. The change of the top level for bounded support is correct |
| Lemma 2.1, Bessel inequality (p. 10–11) | V | $\lvert\langle f_Q,f_P\rangle\rvert\le2GJ^{n+2}\frac{r_P}{r_Q}\frac{w_P}{w_Q}$ for $r_P\le r_Q$; mass count on finer, number count on coarser levels; weighted Schur test; factor $4$ from the levels; duality |
| Prop. 2.2, oscillation packing (p. 11–12) | VF | Localization error $\le C(n)G^2J^{n+2}(r_Q/L)r_Q^n$; one function $R_{\mu,\varepsilon}1_S$ for all cells; $\varepsilon\to0$ in a finite sum; constant $\sim v^{-2}$. Fix 1 |
| Lemma 2.4, flat ball or large annulus (p. 13–16) | V | Tangent at a nearest point lies in a half-space; the bounded annular transform at $0$ and the sign of $\langle e,x\rangle$ give $\int\langle e,x\rangle_+\lvert x\rvert^{-n-1}<\infty$; the second tangent lies in $e^\perp$. Induction on the dimension of the containing subspace ends with a plane ($b=0$) or a dimension $<n$ (impossible). Factor $64$ in (2.9), scaling (2.11), compactness for $\rho$ correct. Needs $n<d$, not $d=n+1$. The qualitative form is Prop. 11.3 in Mattila's survey, in all codimensions |
| Lemma 2.5, annuli and means (p. 16–17) | V | $1_S=f+g+h$: three terms by the $L^2$ bound, three by the kernel derivative. $E_0$ does not depend on $R/r$, which is essential |
| Prop. 2.3, seeds (p. 13, 17–19) | V | Order of choice: $M,E_0,T=E_0+2$, then $\rho$, then depth $I$ and $H_I$. Flat branch: $b<16\epsilon_F(A_F+C_0)/A_F=\eta/2$. Annular branch: gap $>1$; $\lVert h_Q\rVert^2=1-\mu(A_Q)/\mu(B_Q)$; orthogonality modulo $I$ levels. Same argument as Nazarov–Tolsa–Volberg, Sections 10, 14, 15; there the first reduction already reaches dimension $n$ |
| Lemma 3.1, two fitting planes (p. 19–20) | V | Good set of mass $\ge\frac c2R^n$; tubes $\le G2^n3^k\tau R^n$; $n+1$ independent points; $K_{j+1}=K_j(1+2/\tau)+1/\tau$; $A=2(1+8K)$ |
| Lemma 3.2, one plane for all scales (p. 21) | V | $D=2+2^{n+3}b^2$, $\kappa=\varepsilon_0/L$, geometric sums with ratios $2b$ and $b=2^\gamma>1$, $M=4+2GB^2$ |
| Lemma 3.3, reflectionless measure on a plane (p. 21–25) | V | Annular bound from $\eta_{r/4}-\eta_{R/4}$; full support, because a tangent in a hyperplane is impossible; density in $[c/\omega_n,G/\omega_n]$; $v+F=b$; test $g/f$; (3.13) $\int fR_ug=0$; (3.14) $\sum R_{u_i}\partial_{u_i}\psi=\mathcal L\psi$ with the right sign; then Lemma 5.2. Remark 2 |
| Prop. 3.4, flat limit (p. 25–27) | V | Lower growth turns the $L^2$ error into uniform closeness; then: support in a plane, $\mathcal R_\nu=0$, constant density, bilateral convergence |
| Lemma 4.1, energy of the height (p. 28–30) | V | Section 4 |
| Lemma 4.2, compactness (p. 30–33) | V | Cell mass $\ge\frac q2h^n$; points of the support in one cell are within $(\sqrt n+2)h$; variance $\le C_nq^{-1}h\cdot$ energy; no factor for the number of cells; Cauchy property of step functions; signed and squared moments; same limit on overlaps |
| (5.1)–(5.6), normalized pairing (p. 34–35) | V | Absolute convergence; no dependence on the localization for mean-zero tests, without subtracting divergent integrals; $\mathcal B(u/\delta,\varphi)=\delta^{-1}e\cdot\mathcal R(\varphi)$. The value $w(0)$ may be unbounded; it does not enter |
| Prop. 5.1, limit equation (p. 35–38) | V | Cap error $Ch^{1/2}\cdot$ energy$^{1/2}$; tail $C(T^{-1}+T^{\gamma-1}+\delta_j^{-1}2^{-K_j})$; first $j\to\infty$ with $h,T$ fixed, then $h\to0$, $T\to\infty$; boundaries by collars; $c_j\to0$ with bounded factor; right side $O(\delta_j^2)$. In the exterior the test variable is integrated first |
| Lemma 5.2, affine rigidity (p. 38–41) | V | $\lvert\mathcal Lg\rvert\le C(1+\lvert x\rvert)^{-n-2}$ for mean-zero $g$; symbol $c_n\lvert\xi\rvert$, $c_n>0$; $\hat v$ supported at $0$, so $v$ is a polynomial; the weight excludes degree $\ge2$ |
| Lemmas 6.1, 6.2 (p. 42–44) | V | Polarization with a true Lipschitz representative; $\operatorname{dist}(x,S'_j)\le\delta_j\lVert w_j(x)-v(P_jx)\rVert$; the normal frames need not converge |
| Prop. 6.3 (p. 44–45) | V | All hypotheses hold on one subsequence; $e(0,r)/\delta_j\to0$, $b(0,r)\to0$ for every fixed $r$ |
| Theorem 6.4, propagation (p. 46–47) | V | The negation gives a sequence with the same $c,G,D_0$; $\delta2^{\gamma K}=2^{3\gamma-(1-2\gamma)J}\to0$, $\delta^{-1}2^{-K}=2^{-J-3}\to0$; $\mathcal R_\sigma(\psi)=r^{-n}\mathcal R_\mu(\varphi)$. $J$ is chosen before measure, center and radius |
| Lemma 7.1, counting (p. 47–48) | V | Groups of at most $N+1$ cells along a point; disjoint generation intervals give different oscillating cells |
| Prop. 7.2, packing of non-flat cells (p. 48–50) | V | Order: $\varepsilon,H\to\delta,K_*,A_*\to A_f,\alpha,J_o,v=\delta^3/2\to$ Carleson constants, $N$. Start: $e(a,2^ir_0)\le\sqrt G\alpha/(2^iH)\le\delta$. Induction: $2^ir_j=r_{j-i}$ or $2^{i-j}r_0$. Tests at scale $r_j$ are admissible for $W_{J_o}(T_j)$. Bounded support: finitely many omitted levels |
| (7.5), balls instead of cells; (7.6) (p. 50–51) | V | $b$ is lower semicontinuous; $b(x,t)\le2H\,b(z_Q,Hs_j)$; $\mu\approx\mathcal H^n$ on the support |
| Theorem 7.3 and Appendix A (p. 51, 54–55) | V (cited theorem, hypotheses match) | David–Semmes 1993, Part I, Theorem 2.4; proof for general dimension and codimension on p. 97–119. I had no access to the monograph and compared the statement in: the authors' paper of 1996 (Ann. Inst. H. Poincaré Anal. Non Linéaire 13, p. 389–391), Tolsa 2015, Theorem 2.5, Azzam et al., JEMS 2017, Theorem 2.8 (codimension one), and Bate–Hyde–Schul, Theorems 1.0.4 and B (new proof, metric spaces). Appendix A (closed balls, factor $36$, positive mass, Lipschitz extension) is correct |
| Proof of Theorem 1.3 (p. 51–52) | V | Criterion at radius $r/2$, $g(u)=f(u/2)$; dependence of constants |
| Cor. 8.1, variation and principal values (p. 52–54) | V, given Mas–Tolsa | Not needed for N046. Mas–Tolsa, Theorems 1.3 and 2.3, Definition 2.1 match; the added plane for bounded support is correct |

Other citations opened, all correct: Farag 2000, Theorem 4; Tolsa 2008, Theorems 1.1 and 1.3; Tolsa, ICM 2026, Question 4.4; Jaye–Nazarov, arXiv:1309.6661, Section 5 and Appendix B; Nazarov–Tolsa–Volberg, Section 1. They serve for history and comparison only.

## 6. Fixes and remarks (only no. 1 is a correction)

1. Proof of Prop. 2.2: "each of the fewer than $N$ remaining levels" should be "at most $N$" (depths $0,\dots,N-1$). Only a constant changes.
2. In Lemma 3.3 the operator hypothesis is superfluous: once the density is bounded above and below, the capped transforms are bounded by the classical theory on $\mathbb R^n$. So Theorem 6.4 does not need $D_0$; the $L^2$ bound is used only in Section 2.
3. The letter $c_1$ denotes a constant and, in the proof of Lemma 2.4, a point. The condition $\alpha<\varepsilon H/4$ in Prop. 7.2 and the estimate (1.7) are not used.
4. Credit: the blow-up with heights divided by the flatness error is close to the cylinder blow-up of Jaye–Nazarov–Tolsa (Adv. Math. 2018, Section 11), which is not cited. There the limit heights are harmonic; here they solve an equation of order one, and compactness comes from the energy.
5. $\delta$ comes from a compactness argument, so $\theta$ and $M$ are not explicit.

## 7. Attempts to refute

* **Several sheets, branch points.** For minimal surfaces in codimension $\ge2$ flatness does not propagate, because of multi-valued graphs. Here two sheets at distance $h$ cost energy $\int h^2(h^2+\lvert y\rvert^2)^{-(n+1)/2}dy=c\,h$ per unit area, while the oscillation bound allows only $C\delta^2$. Computed for $n=2$, $d=4$ with two sheets, three sheets over the vertices of a triangle, and the branched surface $w^2=\delta^2z$ ($\delta=0.2,\ 0.1,\ 0.06$): energy$/\delta$ between 18 and 29, oscillation at least 0.24, against the threshold $\delta^3\le0.008$. A smooth graph has energy $\sim\delta^2$, as it should.
* **Families of planes.** For parallel planes with weights $a_i$ and heights $h_i$, and $F_i$ the normal part of the transform on the $i$-th plane, $\sum a_i\langle h_i,F_i\rangle=c\sum_{i<j}a_ia_j\lvert h_i-h_j\rvert>0$. So no such family (in particular no lattice of planes) is reflectionless, in any codimension. For crossing planes the oscillation at scale $r$ and distance $D$ from the crossing is $O(r/D)$; the bad cells sit near the crossing.
* **Cantor-type sets.** Product of two four-corner sets ($n=2$, $d=4$): the annular transforms grow like the square root of the number of levels. Self-similar $4\times4$ grids with small heights $\delta$ (flatness about $\delta$ at all scales, not uniformly rectifiable): the normal part grows like $c\sqrt{\delta\cdot\text{levels}}$, $5\le c\le16$, up to 1600 levels; for $\delta=0$ the sums stay bounded. This agrees with Lemma 2.4 for every tolerance.
* **Algebra.** The identities of Section 4, (5.6) and the independence in Lemma 1.5 hold to $10^{-13}$ for random measures with $(n,d)=(1,3),(2,4),(2,5),(3,5)$.
* **Slow loss of flatness** over many scales is excluded: Theorem 6.4 returns the same $\delta$ at each step.
* **Limits.** No pointwise principal value is used. Kernels are capped before weak limits; the diagonal is controlled by growth (Lemma 1.6) or by the energy (Prop. 5.1).
* **Too much proved?** The argument also gives $n=1$ and $n=d-1$ (known). For non-integer dimension the flat alternative in Lemma 2.4 disappears, in agreement with Vihtilä's theorem. For the kernel $\bar z/z^2$, where a purely unrectifiable measure with bounded operator exists (Jaye–Nazarov, arXiv:1307.3678), both sign arguments fail.

I found no example against the theorem and no conflict with a known theorem.

## 8. Provenance and reception (searched on December 21, 2026, PT)

* No objection, withdrawal, erratum or later version found: history and release notes of the public repository, arXiv, MathOverflow, Crossref, web search, and a community site that collects corrections to this release (no entry for this manuscript). An online mathematical encyclopedia lists the implication as proved. One citation index could not be queried (daily quota used up).
* J. Hoffman, B. Jaye, arXiv:2510.26934v4 (October 10, 2026): a recent preprint "claims a positive resolution"; a version of the cylindrical blow-up of Jaye, Nazarov and Tolsa "also appears" there.
* J. Hoffman, arXiv:2610.32534v2: a solution "has recently been claimed", with the remark on the missing citation.
* J. Hoffman, M. Hyde, M. Mourgoglou, arXiv:2610.42142v2: "claims a solution to the remaining cases $2\le n\le d-2$".
* M. Cao, arXiv:2612.21895 (December 14, 2026): "the remaining Euclidean range $2\le s\le d-2$ was treated in" the manuscript; he extends the method (energy of the heights, compactness on varying supports, rigidity of the limit equation) to Heisenberg groups with his own proofs.
* None of these papers says that the proof was verified.

## 9. Proposed text for the sheet (at most 10 lines)

`\textbf{Literature status:} SOLVED (preprint; yes).`

`\item \emph{Solution (preprint).} Theorem~1.3 of \cite{UR26} (dated 24 September 2026, released 6 October 2026, one version, unrefereed; no human author is named; automated assistance disclosed by the authors): if $2\le n\le d-2$, $\mu$ is $n$-AD-regular and $R^n_\mu$ is bounded on $L^2(\mu)$, then $\mu$ is uniformly $n$-rectifiable, with constants depending only on $d,n,C_{AD},C_R$. Outside Carleson families every cell has a flat descendant \cite{NToV14} and $R_\mu1$ oscillates little. Then flatness passes to all smaller scales: the normalized heights over the plane have bounded fractional energy, and their limit solves $(-\Delta)^{1/2}v=\mathrm{const}$, hence is affine (compare \cite[\S11]{JNT18}). Counting and the bilateral weak geometric lemma \cite{DS93} finish the proof. Proof checked independently twice by this project, line by line, without a gap; the formalization was not used. No objection is known (21 December 2026).`

New entry: `\bibitem{DS93} G.~David, S.~Semmes, \emph{Analysis of and on uniformly rectifiable sets}, Math. Surveys Monogr. \textbf{38}, Amer. Math. Soc., Providence, RI, 1993.` The entry `UR26` stays. The item "Claimed solution (why UNCLEAR)" should go; "Reception" can stay in short form. If a serious objection becomes known, the status goes back to UNCLEAR.

## 10. Comparison with reading A (opened at 23:04 PT, after my verdict was saved)

* **Same verdict, same facts.** SOLVED (preprint), complete proof, no gap; the same file (md5 d6fffee5…479a). The tables agree in all common rows. With this second reading the condition of the policy (clarification of December 21, 2026) is met.
* **The four places A asks the second reader to check first:** the exterior term in Lemma 4.1, the order of limits in Prop. 5.1, the choice of constants in Prop. 7.2, the endpoint theorem. I had re-derived the first three before I opened A, with the same result. For the fourth, both of us had to use secondary statements of the criterion; I add the exact place in the monograph and a refereed quotation (JEMS 2017).
* **A's sharpness example** (a disc of radius $\varrho$ cut out of the plane and lifted to height $\varrho$) was not in my list. I recomputed it: for $n=2$ the pairing is $6.42\,e^{3/2}$ and the energy of the normalized height $9.65/\varrho$, as A says. So a threshold $\delta^p$ with $p<\frac{2(n+1)}{n+2}$ would not suffice, while $\delta^3$ does.
* **Small differences.** I list one wrong count (Prop. 2.2) and a superfluous hypothesis (Lemma 3.3); A lists a closed ball where (1.5) has an open one. None matters. Some display numbers in A differ from the PDF: A's (1.8), (5.1)–(5.8), (7.7), (7.8) are (1.7), (5.1)–(5.6), (7.5), (7.6).
* **Different tests.** Here: branched surfaces, triangles of sheets, self-similar grids. In A: lifted disc, cones, Huovinen's kernel, parabolic space. No example against the theorem in either reading.
* **Not checked in either reading:** the proof of the David–Semmes criterion and the construction of the dyadic cells (classical). A's Section 10 mentions a different route in this project; I did not look at it, and my verdict does not depend on it.

Finished: Monday, December 21, 2026, 23:09 PT. Sources and scripts only in /tmp/n046b/.
