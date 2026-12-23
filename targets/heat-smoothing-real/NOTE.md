STATUS (2026-12-10 04:42 PT): second pass VERIFIED (hostile B + blind B): power trick — prob:L1 (hence prob:sym) at p ∈ {6, 10, 14, …}; (W), (C1), (C2) on tails d ≥ θn for every θ > 1 − 2/p at these p; transfer q → mq (m odd), so p ∈ (1, 3] decides. N213 PARTIAL (stronger). Literature: unrefereed Nov 2026 note claims failure for 1 < p < 2. See AUDIT.md.

STATUS (2026-12-09 11:51 PT): VERIFIED (hostile + blind) → N213 PARTIAL (modest): weak form ⟺ semigroup form (known in substance); for d ≥ θn the weak, constant-one and semigroup forms and a dimension-dependent Bernstein inequality are equivalent (Clarkson splitting + reflection); top tails; narrow spectrum in any Banach space; certified p = 6 bounds (c′ ≤ 0.3673; HMO rate fails). See AUDIT.md.

# Target heat-smoothing-real — heat smoothing conjecture (Mendel–Naor), real-valued case (N213 = P125-Q2)

Status (catalogue): STILL OPEN (`catalog/openness/G_prob_comb.md`, block P125-Q2; re-checked December 2026, see
`constructor_A.md` §7). Attack launched 2026-12-09. Claim tags: [proved] (pointer to written proof), [conditional on X],
[numerical] (evidence only), [failed], [open]. Novelty labels: KNOWN (citation) / NEW AS FAR AS WE CAN TELL (searches in
`constructor_A.md` §7). Nothing below is audited yet (no `AUDIT.md`); "[proved]" means "complete written proof, awaiting audit".

## 1. Source (verbatim)
P. Ivanisvili, F. Nazarov, *On Weissler's conjecture on the Hamming cube I*, IMRN 2022, no. 9, 6991–7020, arXiv:1907.11359
(TeX: `data/src/P125/Weissler_V2.tex`), Section 1.3, after Corollary 1.1, p. 3 of arXiv v3:

> In [MN14] Mendel and Naor showed that if $f$ takes values in a K-convex Banach space $X$ [...] then inequality (1.4) holds with
> some $\alpha_p(X)\in(0,1)$. They asked if $\alpha_p(X)$ in the inequalities (1.4) and (1.5) can be replaced by $1$. The question is
> open even for $X=\mathbb R$ and is known as the "heat smoothing conjecture".

Original question: M. Mendel, A. Naor, *Nonlinear spectral calculus and super-expanders*, Publ. IHÉS 119 (2014), arXiv:1207.4705,
Remark 5.5 (after Meyer's lemma): (1) the case $p\in(1,2)$; (2) $\|\Delta f\|_p\gtrsim_p d\|f\|_p$; (3) $e^{-c_pdt}$ with constant 1.

## 2. Notation and precise statement
- $\Omega_n=\{-1,1\}^n$ with uniform probability, $\|f\|_p=(\mathbb E|f|^p)^{1/p}$, $w_S=\prod_{j\in S}x_j$, $f=\sum_S a_Sw_S$.
- $D_jf(x)=\frac12(f(x)-f(\sigma_jx))$ ($\sigma_j$ flips coordinate $j$), $\Delta=\sum_{j=1}^nD_j$, $\Delta w_S=|S|w_S$,
  $e^{-t\Delta}=T_\rho$ with $\rho=e^{-t}$ (noise operator: $T_\rho f(x)=\mathbb E f(x\eta)$, $\eta_j$ i.i.d., $\mathbb E\eta_j=\rho$).
- Tail space $\mathcal T_d^n=\{f:\ a_S=0 \text{ for } |S|<d\}$ ("tail function of level $d$"); low-degree space
  $\mathcal P_k^n=\{g:\ a_S=0 \text{ for } |S|>k\}$.
- $\alpha_p=1+\frac2\pi\arctan\frac{|p-2|}{2\sqrt{p-1}}\in[1,2)$, $\beta_p=1/(2-\alpha_p)$; $t_p:=\frac12|\log(p-1)|$;
  $K_p:=e^{t_p}=\max\{\sqrt{p-1},1/\sqrt{p-1}\}$; $\Phi_p(d,t)=\sup_{n\ge d}\sup_{0\ne f\in\mathcal T^n_d}\|e^{-t\Delta}f\|_p/\|f\|_p$.

**Conjecture (C2) (heat smoothing, real case).** For each $p\in(1,\infty)$ there are $c,C>0$ depending only on $p$ such that for all
$n\ge d\ge1$, $f\in\mathcal T^n_d$ real, $t\ge0$: $\ \|e^{-t\Delta}f\|_p\le C e^{-cdt}\|f\|_p$.

Variants (all for real $f\in\mathcal T^n_d$, constants depending only on $p$):
- (C1) the same with $C=1$. Equivalent (Gronwall, since $e^{-t\Delta}\mathcal T_d\subset\mathcal T_d$) to the tail $L^p$-Poincaré
  inequality $\mathbb E[(\Delta f)\,|f|^{p-2}f]\ge c\,d\,\|f\|_p^p$ (`constructor_A.md` Lemma 0.1).
- (C2) is equivalent to the half-life condition $\Phi_p(d,\kappa/d)\le\frac12$ for all $d$ (`constructor_A.md` Lemma 0.2).
- (W) weak form: $\|\Delta f\|_p\ge c'd\|f\|_p$. (C1)$\Rightarrow$(C2)$\Rightarrow$(W) (via $f=\int_0^\infty e^{-s\Delta}\Delta f\,ds$).
- **(W)$\Rightarrow$(C2)** as well (`constructor_A.md` Theorem 0.3: $\Delta$ is sectorial on $L^p$ with dimension-free constants, so a
  lower bound $\|\Delta f\|\ge a\|f\|$ on an invariant subspace bounds the resolvent on $|z|<a$, and a Cauchy contour gives
  $\|e^{-t\Delta}f\|_p\le C_pe^{-\kappa_pat}\|f\|_p$). So **(W) and (C2) are one conjecture**; only (C1) is a priori stronger, and by
  Cor. 3.10 it is equivalent to them on $\{d\ge\theta n\}$.
  *Correction (2026-12-21, 22:35 PT):* "only (C1) is a priori stronger" is wrong. (C2) implies (C1) with the same $c$, at all levels: apply (C2) to $f(x^1)\cdots f(x^m)\in\mathcal T^{nm}_{md}$,
  take $m$-th roots and let $m\to\infty$. So for each fixed $p$ the forms (W), (C1), (C2) are equivalent (`catalog/recheck/second_check_N213.md`, Section 8; sheet N213). Status since the same day: false for $1<p<2$, open for $p>2$.
- Ambiguity: the source states (1.4) with a constant $c_1$ (i.e. (C2)); Mendel–Naor's question (3) is (C1). We attack (C2)
  $\Leftrightarrow$ (W) and record (C1) results separately. Complex $f$: (C2) for real $f$ gives (C2) for complex $f$ with $2C$.

## 3. Known results (verified in the sources; exact forms in `constructor_A.md` §1)
- $p=2$: (C1) with $c=1$ (orthogonality).
- Large time (hypercontractivity + orthogonality, folklore; the mechanism of Meyer's lemma in Mendel–Naor):
  $\|e^{-t\Delta}f\|_p\le e^{-d(t-t_p)}\|f\|_p$ for $t\ge t_p$ (`constructor_A.md` Prop. 2.1, proof written out).
- Meyer (as presented in Mendel–Naor 2014), $p\ge2$: $\|e^{-t\Delta}f\|_p\le e^{-c_pd\min\{t,t^2\}}\|f\|_p$, $\|\Delta f\|_p\ge c_p\sqrt d\|f\|_p$.
- Eskenazis–Ivanisvili, PTRF 178 (2020) (arXiv:1902.02406), for $p\notin(3/2,2)\cup(2,3)$, extended to all $p>1$ by
  Ivanisvili–Nazarov (IMRN 2022, Cor. 1.1): with constant **1**, $\|e^{-t\Delta}f\|_p\le e^{-d\tau_p(t)}\|f\|_p$,
  $\tanh(\tau_p/2)=\tanh(t/2)^{\beta_p}$, so $\tau_p(t)\asymp t^{1/(2-\alpha_p)}$ for small $t$; hence $\|\Delta f\|_p\ge c_pd^{2-\alpha_p}\|f\|_p$.
  (Combined with Meyer, the best (W) exponent for large $p$ is $\max\{2-\alpha_p,\frac12\}$, the switch being at $p=4+2\sqrt2$.)
- Ivanisvili–Nazarov Cor. 1.3: Bernstein–Markov $\|\Delta g\|_p\le10k^{\alpha_p}\|g\|_p$ for $g\in\mathcal P^n_k$, all $p>1$.
- Eskenazis–Ivanisvili (any Banach space $X$, $p\in[1,\infty]$, $g\in\mathcal P^n_k$): $\|e^{t\Delta}g\|\le T_k(e^t)\|g\|$, $\|\Delta g\|\le k^2\|g\|$.
- Eskenazis–Ivanisvili, narrow spectrum (K-convex $X$): spectrum in $[d,d+m]$ gives $\|\Delta f\|\ge c\frac dm\|f\|$ (weak form only).
- Heilman–Mossel–Oleszkiewicz, TAMS 2017 (the user's "Heilman–Mossel–Neeman" — the relevant paper is this one; no
  Heilman–Mossel–Neeman paper on this question was found): $d=1$ with $C=1$, rate $\frac{2(p-1)}{p^2-2p+2}$; and
  $\{-1,0,1\}$-valued $f\in\mathcal T_k$ with rate $2k\min\{\frac{p-1}p,\frac1p\}$.
- Domelevo–Durcik–Fragkiadaki–Klein–Oliveira e Silva–Slavíková–Wróbel, Studia Math. 280 (2025), Prop. 1.8 (mixed norms):
  $\|e^{-t\Delta}f\|_p\le e^{-c(p,\varepsilon)td}\|f\|_2^{1-\theta}\|f\|_{p_\varepsilon}^{\theta}$; for $p\ge2$, $\le e^{-ctd}\|f\|_{p+\varepsilon}$. The linear
  Bernstein–Markov conjecture $\|\Delta g\|_p\le C_pk\|g\|_p$ is open for general real $g$. (For $1<p<2$ an unrefereed note of 18 Nov 2026 by Heilman–Ivanisvili claims
  that it, and the conjecture, fail on the cube with examples at $d/n\to0$; proofs not checked — see AUDIT.md, hostile audit B.)
- Mendel–Naor 2014 (K-convex targets, $Ce^{-Ak\min\{t,t^B\}}$); Volberg, JMAA 2024 (K-convex, $d^{\alpha}$ with Pisier's angle);
  H. Zhang, PAMS 2023 (free-group / holomorphic analogues; "the scalar case still remains open").
- Eskenazis–Ivanisvili, Israel J. Math. 253 (2023): weak form in the 1D Gaussian space (= the CLT limit of symmetric cube
  functions with $d$ fixed), all $p\in(1,\infty)$.
- **Endpoint $p=1$ fails**: Ivanisvili–Vershynin–Xie, "Jackson's inequality on the hypercube" (arXiv:2410.19949, 2024),
  Cor. "heat11": for every $c_1<\frac12$ there are $f\in\mathcal T^n_{c_1n}$ with $\|\Delta f\|_1\le C(c_1)\|f\|_1$. (Mendel–Naor
  had $L^1$ counterexamples at level $c\log\log n$.) The same paper calls $p\in(1,\infty)$ "a major open problem".
- DDFKOSW Remarks 1–2 (attributed to Eskenazis–Ivanisvili): Bernstein–Markov on $\mathcal P_k$ $\Leftrightarrow$ reverse heat bound
  $\|e^{t\Delta}g\|_p\le e^{Ckt}\|g\|_p$ with constant 1 (this is the step used in Theorem 3.3 below).
- AIM problem list "Analysis on the hypercube with applications to quantum computing", Problems 2.1–2.4: (C1), (W) and their
  Gaussian analogues, listed as open.

## 4. Case split
Notation: "covered" = proved (in the literature or in `constructor_A.md`) with constants depending only on $p$.

- **By $t$.** $t\le1/d$: (C2) trivial (contraction). $t\ge(1+\delta)t_p$: covered, rate $\frac{\delta}{1+\delta}$ (Prop. 2.1).
  $t\ge\tau_0$: covered by EI/IN with rate $c(\tau_0)\asymp\tau_0^{\beta_p-1}$ (Prop. 2.3). **Open window: $1/d\ll t\ll1$.** By Lemma 0.2,
  covering $t\ge K\log d/d$ would already give (W) up to $\log d$. By Theorem 0.3 the split by $t$ is only a reformulation:
  (C2) for all $t$ is equivalent to the time-free statement (W).
- **By $p$.** $p=2$ trivial. $p\to2$: $t_p\sim|p-2|/2\to0$, $\alpha_p\to1$, so the open window shrinks to $1/d\ll t\lesssim|p-2|$ and
  Theorem 3.3 covers $d\ge n-(n/20)^{1/\alpha_p}$ (almost a positive proportion). $p>2$ vs $p<2$: no duality for tail spaces (the
  projection onto $\mathcal T_d$ is unbounded on $L^p$, $p\ne2$, with norm exponential in $d$); Meyer's $\sqrt d$ bound exists only for
  $p\ge2$; numerically the extremisers differ (edge-concentrated for $p>2$, bulk-spread for $p<2$) and $W_p\ne W_{p'}$ for $d\ge2$
  (for the computed conjugate pair $(1.5,3)$; at $d=1$ the two values agree to 4 digits). Near $p=1$: constants must degenerate in the regime $d\asymp n$ (endpoint failure above).
- **By $d$ relative to $n$.** $d\le d_0$: (C2) covered with $c=\frac12$, $C=K_p^{d_0/2}$ (Cor. 2.2). $n-d=O(1)$: (C2) with the **sharp
  rate $c=1$**, $C=K_p^{n-d}$ (Thm 3.2). $n-d\le(n/20)^{1/\alpha_p}$: (C1) with $c=\frac12$ (Thm 3.3). $n-d\le\sqrt{n/2}$: (C1) with
  $c=\frac12$ for every Banach space and $p\in[1,\infty]$ (Thm 3.4), and $\sqrt n$ is the limit of that method (Remark 3.4′).
  $d\ge(1-\varepsilon)n$: open, reduces to the dimension-dependent Bernstein lemma (L1) below. **Middle range
  $d_0\le d\le(1-\varepsilon)n$: open.** **Proportional regime $d\ge\theta n$** (any fixed $\theta>0$): the forms are equivalent there —
  (W) with constant $c'$ implies (C1) with constant $c'^{r}\theta^{r-1}/r$, $r=\max(p,p')$ — and equivalent to the dimension-dependent
  Bernstein inequality $\|\Delta g\|_p\le(1-c)n\|g\|_p$ on $\mathcal P^n_{(1-\theta)n}$ (Lemma 3.8, Thm 3.9, Cor 3.10: reflection plus
  Clarkson's inequality for $g$ and its flip average). For $d=o(n)$, (W) $\Rightarrow$ (C1) remains open. Numerically the worst range for symmetric functions is $d\approx(0.15$–$0.5)n$; for fixed
  $d$ the constants do not depend on $n$, while at fixed $d/n$ they decrease slowly in $n$ (e.g. $p=6$, $d=0.32n$: $W_6/d=.469,.426,
  .398,.379,.367$ for $n=100,\dots,1600$, decrements shrinking geometrically (ratio $\approx0.65$), extrapolated limit $\approx0.345$;
  $p=1.25$, $d=0.16n$: $.653,.591,.544,.509,.485$, limit $\approx0.42$; the $n=1600$ values matched predictions from $n\le800$).
- **Special classes.** Juntas on $m$ coordinates: as above with $n\to m$ (Cor. 3.6). Narrow spectrum $[d,d+m]$: (C2) with $c=\frac12$,
  $C=T_m(3)$, any Banach space (Thm 3.5). Symmetric functions: all of the above; open in the same middle range.

## 5. Forbidden / false routes
1. **$L^p\to L^2$ hypercontractive smoothing below $t_p$** [proved impossible]: no improvement of hypercontractivity on tail spaces
   ($f=w_{[d]}\otimes h$), so this route covers exactly $t\ge t_p$ (`constructor_A.md` §2).
2. **Interpolation/duality through the tail projection**: $\|P_{\ge d}\|_{L^p\to L^p}$ grows exponentially in $d$ for $p\ne2$.
3. **Arguments valid at $p=1$ or in every Banach space** (e.g. representing multipliers by real measures on $[-1,1]$ and using the
   contractions $T_x$, as in Thms 3.4–3.5) **cannot give (W) for $d\le c_1n$, $c_1<\frac12$**, since (W) fails there for $p=1$
   (Ivanisvili–Vershynin–Xie). Any proof in the middle range must use $p>1$ (e.g. complex hypercontractivity).
4. **Complex hypercontractivity alone for $d\le(1-\varepsilon)n$** [heuristic, not proved]: writing $(n-\Delta)^{-1}$ on $\mathcal P_k$ via
   measures on the Eskenazis–Ivanisvili lens $\Omega_p$ costs $\sup\{|P(e^s)|:\deg P\le k,\|P\|_{\Omega_p}\le1\}\approx e^{kg(e^s)}$ with
   $g(e^s)\asymp s^{1/\alpha_p}$, which is not $\le e^{(1-c)ns}$ uniformly when $k\asymp n$.
5. **Gaussian (CLT) limit** covers $d$ fixed, $n\to\infty$ only; the numerically worst regime is $d\asymp n$.
6. **Numerics** [failed, fixed]: Krawtchouk-coefficient coordinates and a float64 QR of the weighted constraint matrix give wrong
   answers for $n\ge100$–$200$, $p$ far from 2 (spurious "near-counterexamples"); also, measuring the tail leak with the
   $L^2(w)$ projection is meaningless (that projection is exponentially unbounded on $L^p$); see `constructor_A.md` §5.2.
7. **Bernstein route valid in every Banach space beyond $n-d\asymp\sqrt n$** [proved impossible, Remark 3.4′]: in $L^\infty$ the
   Bernstein constant of $\mathcal P^n_k$ is $\ge n-\frac14-o(1)$ once $k\ge\frac\pi2\sqrt n(1+o(1))$ ($g=T_k(\frac1n\sum y_i)$), so
   $\|\Delta f\|\ge n\|g\|-\|\Delta g\|$ gives nothing there. Top tails $d\ge(1-\varepsilon)n$ need $1<p<\infty$ (lemma L1).
8. **"(C1) with the degree-one constant for all levels"** [numerical, high-precision certificate]: HMO's rate $\frac{2(p-1)}{p^2-2p+2}$ ($=0.3846$ at $p=6$) fails at
   $n=800$, $d=128$ (certified symmetric tail function with Poincaré quotient $0.3614\,d$). The (C1) constant must be allowed to
   decrease with the level.
9. **Stroock–Varopoulos / HMO's degree-one method at higher levels** [failed, numerical]: it reduces (C1) to the claim that
   $h=|f|^{p/2}\mathrm{sgn}f$ keeps a fixed fraction of its $L^2$ mass at levels $\ge d$; over symmetric tail functions the minimal
   fraction is $0.70,0.13,3\cdot10^{-3},10^{-6}$ for $d=2,8,16,32$ ($p=6$; similar for $p=1.5,3$; independent of $n$), while the true
   Poincaré quotient stays $\approx0.4d$ (`constructor_A.md` §5.6).

## 6. Claims ledger (all in `constructor_A.md`; none audited yet)
| id | claim | tag | novelty |
|---|---|---|---|
| HS1 | Lemma 0.1: (C1) $\Leftrightarrow$ tail $L^p$-Poincaré | [proved] | KNOWN (standard) |
| HS2 | Lemma 0.2: (C2) $\Leftrightarrow$ $\Phi_p(d,\kappa/d)\le\frac12$; $t\ge K\log d/d$ would give (W) up to $\log d$ | [proved] | elementary; not found stated |
| HS3 | Prop. 2.1: $e^{-d(t-t_p)}$ for $t\ge t_p$, all $p>1$ | [proved] | KNOWN (folklore) |
| HS4 | Prop. 2.3: EI/IN give linear rate on $t\ge\tau_0$; $\beta_p\le K_p$ | [proved] | consequence of KNOWN results |
| HS5 | $L^p\to L^2$ route cannot go below $t_p$ | [proved] | KNOWN in substance |
| HS6 | Lemma 3.1 + Thm 3.2: (C2) with rate $c=1$, $C=K_p^{n-d}$ | [proved] | NEW AS FAR AS WE CAN TELL (elementary) |
| HS7 | Thm 3.3: (C1) with $c=\frac12$ for $n-d\le(n/20)^{1/\alpha_p}$ | [proved] (uses IN Cor. 1.3) | NEW AS FAR AS WE CAN TELL |
| HS8 | Thm 3.4: any Banach space, $p\in[1,\infty]$: rate $n-(n-d)^2$, $C=2^{n-d}$ | [proved] (uses EI) | NEW AS FAR AS WE CAN TELL |
| HS9 | Thm 3.5: narrow spectrum, $T_m(3)e^{-dt/2}$, any Banach space | [proved] | NEW AS FAR AS WE CAN TELL |
| HS10 | Cor. 3.6 (juntas) | [proved] | NEW AS FAR AS WE CAN TELL (immediate) |
| HS11 | Cor. 3.7: (C1) for $d\ge(1-\frac1{2C_p})n$ | [conditional on $B_p(k)\le C_pk$] | NEW AS FAR AS WE CAN TELL |
| HS12 | general $f$, $n\le12$: best constants (worst $W_6/d=0.714$ at $d=4$), no counterexample to (W); symmetric optimum within 0–6% of general at $n=12$ | [numerical] | — |
| HS13 | symmetric $f$, $n\le1600$: worst regime $d\asymp n$; at fixed $d/n$ slow decrease in $n$, extrapolated limits $\approx0.345$ ($p=6$), $\approx0.42$ ($p=1.25$); symmetric Bernstein constants $\approx2.2k$ at $k=0.32n$ | [numerical] | not found in literature |
| HS14 | Krawtchouk / float64-QR numerics | [failed] (fixed) | — |
| HS15 | Remark 3.4′: $L^\infty$ Bernstein constant $\asymp\min\{k^2,n\}$; Banach-space Bernstein route stops at $n-d\asymp\sqrt n$ | [proved] | NEW AS FAR AS WE CAN TELL (elementary) |
| HS16 | best (W) constant $\le0.3673$ ($p=6$), $\le0.4847$ ($p=1.25$): explicit symmetric tail functions, $n=1600$ | [numerical] (high-precision certificate: moments $<10^{-300}$, ratio at 536 digits; an interval-arithmetic recheck would make it [proved]) | NEW AS FAR AS WE CAN TELL (small) |
| HS17 | (C1) with HMO's degree-one rate fails at $d=128$, $n=800$, $p=6$ (quotient $0.3614<0.3846$) | [numerical] (same certificate) | NEW AS FAR AS WE CAN TELL (small) |
| HS18 | Lemma 3.8: $\|\Delta g\|_p^r+\|(n-\Delta)g\|_p^r\le n^r\|g\|_p^r$; Thm 3.9: (W) on $\mathcal T^n_d$ with constant $a$ $\Rightarrow$ (C1) with rate $n-(n^r-a^r)^{1/r}$; Cor 3.10: on $\{d\ge\theta n\}$, (W) $\Leftrightarrow$ (C1) $\Leftrightarrow$ (C2) $\Leftrightarrow$ dimension-dependent Bernstein | [proved] | NEW AS FAR AS WE CAN TELL (elementary) |
| HS19 | Thm 0.3: (W) with constant $c'$ $\Rightarrow$ (C2) with $c=\kappa_pc'$, $C=C_p$ (sectoriality + contour); hence (W) $\Leftrightarrow$ (C2), also on invariant subclasses and for $K$-convex $X$ | [proved] | NEW AS FAR AS WE CAN TELL (soft; low-degree analogue in DDFKOSW) |
| L1 | $\|\Delta g\|_p\le(1-c)n\|g\|_p$ on $\mathcal P^n_{\varepsilon n}$; equivalent to (W), and to (C1), for $d\ge(1-\varepsilon)n$ (Cor 3.10) | [open] | smallest missing lemma |
| L2 | L1 for symmetric $g$ (discrete Freud inequality) | [open] | — |
| L3 | $\Phi_p(d,\kappa/d)\le\frac12$ (core window) | [open] | equivalent to (C2), hence to (W) (Thm 0.3) |
