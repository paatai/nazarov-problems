Curated by Paata Ivanisvili

# N047, paper riesz-max-principle-integers: paper audit, auditor 1

**Verdict: ACCEPT WITH FIXES** (one major issue with a complete repair, two minor, three cosmetic).
The three theorems are true as printed. Theorem 3 is proved completely. In the proof of Theorem 2 (and so of Theorem 1) one lemma, Lemma 4.4, is false as printed for a_1 > 1/2; Section 2, Issue 1, gives the correct lemma with proof, and nothing else changes.

main.tex: commit babe29bbb, md5 bc86d446ddfdbda28a85e6e5168a4b11, 22 pages. Finished 06:58 AM PT, December 30, 2026 (started 06:01 AM PT). The report of auditor 2 was not opened.

## 1. Table of statements

"VALID" means: I derived the statement and every printed step of its proof again, with the printed hypotheses and constants (two readings of the whole paper). "VALID WITH FIX": true, the fix is in Section 2. Numbers are those of the PDF.

| Place | Statement | Verdict | What was recomputed |
|---|---|---|---|
| Theorem 1 | maximum principle, pairs (1.2), n ≤ s < n+η | VALID WITH FIX (Issue 1) | follows from Theorem 2; Section 7 |
| Theorem 2 | density bound | VALID WITH FIX (Issue 1) | statement unchanged, only the proof of Proposition 4.5 changes |
| Theorem 3 | μ = 0, all real 1 < s ≤ d−2 | VALID | complete in Section 2, independent of Issue 1 |
| 1.1 | pairing (1.3), definition | VALID | both integrals converge for s ≥ 1; independence of g |
| 1.2, 1.3 | known results, outline | VALID WITH FIX (Issues 2, 3) | d ≤ 11; s = 2, 3 for all d; first open integer s = 6, d = 12 |
| 2.1, (2.1) | V_0 constant μ-a.e., good points | VALID | (1.3) rewritten with K_s odd and ∫f dμ = 0; κ = 1 in (1.4) |
| 2.2 (i) | at most m small eigenvalues | VALID WITH FIX (Issue 4) | false if E_R(x) = 0; used only for E_R > 0 |
| 2.2 (ii), (iii) | tr_L DK_s ≥ 0; Taylor | VALID | |
| Lemma 2.1 | ∫\|x−y\|^{−s−1} diverges μ-a.e. | VALID | dimension of ker A_0, cone condition, outer measure in the covering |
| 2.3, (2.3)–(2.5), (a)–(d) | t-good points | VALID | all constants; t ≥ log(5N)+1; Lipschitz bound in the Hilbert–Schmidt norm |
| 2.4, (2.6), (2.7) | de Bruijn, lower bound of the mean of D | VALID (credit: Issue 6) | signs and factor of h′; test in R² |
| Lemma 2.2 | upper bound of D | VALID | conditional copies; error C_{k,N}η+Ck³/N |
| Theorem 3, s not an integer | | VALID | m = [s+1] < s+1 |
| Lemma 2.3 | blow-ups are uniform on m-planes | VALID | contains fix 1 of the hostile audit |
| 2.6, Lemma 2.4, (2.10) | slow variation | VALID | contains fix 2; (2.10) with q = T^{2/3} |
| 2.7, (2.11), (2.12) | integer s: contradiction | VALID | contains fix 3; far field in C^{1,1} on L_j; Newtonian field \|S^{m−1}\|u/m |
| Remark 2.5 | s ≤ d−2 is not used | VALID | s > 1 is not used either |
| Lemma 3.1 | 0 < Θ_k < π for the pairs in (1.2) | VALID | monotonicity in a, s, s*; (3,∞), (4,11), (5,7); all weights and decimals |
| Lemma 3.2 | uniform version | VALID | k = 1 with a < 0; k+T → ∞; c_0(a,s) |
| Lemma 3.3 | diagonal form of 𝒬_a | VALID | 𝒞_k tested by quadrature for k = 0..3; poles β = 0, 1; term a²∫r^{−2a}\|P\|² |
| Lemma 3.4, (3.3) | lower bound | VALID | behaviour of 𝔱_k at 0 and ∞ |
| (4.1), Lemma 4.1, (4.2) | truncated fields | VALID | S(r) ≤ C+Cr⁴S(r); Schur exponents 1−l_0, 1−a_1 |
| Lemma 4.2, (4.3), (4.4) | ∫χ∬T_w | VALID | both cases c ≤ α/2, c > α/2 of I_2 |
| (4.5), (4.6) | long-range part | VALID | −½r(w−h)′ = (a²+a′/2)ω, a′ ≤ 0 |
| Lemma 4.3 | kernel bounds (4.7), (4.8) | VALID | cancellation of (w−h)(\|u\|)K(u)·K(v) |
| **Lemma 4.4** | windows | **FALSE as printed if a_1 > 1/2; VALID WITH FIX (Issue 1)** | step (2) misses the pairs with \|v−u\| much smaller than the window |
| Proposition 4.5 | bound for (∂_t+a)𝒩 | VALID WITH FIX (Issue 1) | statement unchanged |
| 5.1, proof of Theorem 2 from Proposition 5.1 | | VALID WITH FIX (Issue 5) | choice of s_j, diagonal sequence, limit of ⟨f_j⟩ |
| 5.2, (5.2), Lemma 5.2 | typical points | VALID | order of the choices; (c) for h < t and h ≥ t; (d) with 2l^i ≤ b^i |
| (N1)–(N3), (5.3), Lemma 5.3 | blow-ups are flat | VALID | scaling, composition of homotheties, m = n+a_∞ |
| Proposition 5.1 | energy bound | VALID WITH FIX (Issue 1) | from Proposition 4.5, Lemma 5.3, Proposition 5.4 |
| 6.1, (6.1) | fields near a plane | VALID | |
| 6.2, (6.2) | identity near a plane | VALID | uniform integrability; values 0 for the plane |
| Lemma 6.1 | cut-off at the top | VALID | here the weight r^{2b} is an exact power, so Issue 1 does not occur |
| Lemma 6.2, (6.3) | total defect | VALID | weight \|v\|^{−n} for a = −b; M_1 = −(f′+bf); O(b) |
| Lemma 6.3, (6.4)–(6.8) | the defect controls the flatness | VALID | (i)–(iii), u(0) ≥ ¼, T′ → ∞, exponents n+7/2, 7/4, tails −(n+4)+(n+2)+3/2 = −½ |
| (6.9), (6.10) | sums over the scales | VALID | ℰ, ℳ at non-integer t |
| Lemma 6.4, (6.11), (6.12) | derivative of 𝒥 | VALID | 𝒥′ = 2∫χ_2U³(n−tr C_z), third cumulant, 2+⅔ = 8/3; tested numerically |
| 6.7, Proposition 5.4 | planes are not limits | VALID | (I−Π)-variance ≤ dist²; 𝒥(Λ_i) → positive limit, 𝒥(t) → 0 |
| Section 7, (7.1) | density ⇒ maximum principle | VALID | i_0, the four parts of V(x)−V(y), constant 2^{d+1} |
| Remarks 8.1–8.3 | | VALID | digamma form of Θ_0 < π; (4,12), (5,8), (6,6) fail; all other pairs by monotonicity |

## 2. Issues

One major, two minor, three cosmetic. All corrections were applied together to a copy of `main.tex` (`fixes.py` in the code folder; every old text occurs exactly once): it compiles with 22 pages, no undefined references, no box wider than 3.4 pt, and no number of a statement or formula changes.

### Issue 1 (major). Section 4.5, Lemma 4.4, proof, step (2) "Freezing a" (lines 582 to 632)

**What is wrong.** In step (2) the kernel T^s for the weight w is compared with the one for the pure power w_i(r) = w(r_i)(r/r_i)^{−2a_i}. The text says that the difference satisfies (4.7) with the additional factor C(δL²+1_{l_1<e^{−L}l_2}). This is not true. Let |v|, |u| be in the window and l_1 = |v−u|. The first term of T_{w_i} contains the factor w_i(|v−u|) = w(r_i)(r_i/|v−u|)^{2a_i}, and G contributes a term of the same size. For a_i > 0 and |v−u| far below the window this is not bounded by ŵ(l_1)+ŵ(l_2), because a decreases to −l at smaller scales, so that ŵ stops growing, while the power w_i goes on growing. ("Only the values of h between l_1 and l_3 enter" is right, but l_1 need not lie in the extended window.) These pairs lead to ∬θ(y,r_1)θ(y,r_2)ω(t_2)e^{(2a_i−1)(t_1−t_2)}dt_1dt_2 over t_1−t_2 > L, and for a_i > ½ this is not bounded by the energy E.

**The lemma itself is false for ½ < a_1 < 1.** Let s = n, let L′ be an n-plane, and let μ be the sum of bumps of radius ρ and mass εη(y)(Kρ)^n at the points y of a lattice in L′ with the mesh Kρ, where η is a fixed smooth function with compact support and K is a large constant. For ρ → 0 we have θ ≤ C_Kε, |V| ≤ C_Kε on supp μ (by the symmetry of the lattice) and E ≤ C_Kε³W. So the right side of the lemma stays bounded for fixed L, δ, T_*, l. On the left side all terms are ≥ 0. In a window with a_i = a_1 (for example i = 2 if T_* ≥ 3L) the pairs v, u in the same bump contribute at least cε²K^nρ^{1−2a_1} to 𝒬_i(λ_i): for close pairs −T^s is |v|^{−s−1}w_i(|v−u|)|v−u|^{1−s} times ½(1−(s+1)(v̂·e)²)+(1−a_1)/(s−1+2a_1), e = (v−u)/|v−u|, and the mean over e is positive since s+1 < d. The interactions of different bumps are at most CK^{1−n−2a_1} times this, and all other terms are bounded. So 𝒬_i(λ_i) → ∞ for ρ → 0. Numerical test (`window_lemma_test.py`, d = 4, n = s = 2): the form is 2084, 3495, 5852 for a = 0.9 and 764, 1035, 1391 for a = 0.75 if ρ is halved twice; for a = 0.3 it is bounded.

**What depends on it.** Proposition 4.5, (5.2), Proposition 5.1, Theorem 2 and Theorem 1. Values a_1 close to 1 are needed there, since Theorem 3 uses all κ = 2a_1 < 2. Theorem 3 (Section 2) is independent of it, and so is Section 6, where the weight r^{2b} is an exact power for r ≤ ½.

**The source has the same gap** (`blind_reconstruction_2.md`, C5, step (2)). The hostile audit of the source examined Part A only, and the line "C5: correct ... only values in the (extended) window matter" in `reading_integrator.md` overlooks the factor w_i(|v−u|). The first proof of Theorem 1 (`constructor_A.md`, constant κ and a mollification with the error Ω_ε) does not use this step.

**Repair (complete text).** Before the positivity is used, the measure λ_i is averaged over random dilations and rotations of size κ = e^{−L}. The averaged kernel is bounded near the diagonal by its size at the distance κ|v|, and this distance is still in the range where w and w_i are comparable. Proposition 4.5 and everything after it stay as they are. I checked: (a) (ϑ,X) ↦ e^{κϑ}e^{κX}v is a submersion with derivative κ(ϑv+Xv) in first order, so gv has a density ≤ C(κ|v|)^{−d}, also conditionally on g′; (b) the mean of |z|^{1−s−2a_i} over a ball of radius ~κ|v| is finite because d+1−s−2a_i > 0; (c) κ|v| ≥ e^{−(i+2)L} on the window; (d) κŵ(κr) ≤ κ^{1−a_1}(ŵ(κr)ŵ(r))^{1/2} and κŵ(r) ≤ κ^{1−l_0}(ŵ(κr)ŵ(r))^{1/2} by (4.1); (e) |v||∇_vT^s_i|+|u||∇_uT^s_i| from the two Taylor remainders in the proof of (4.7), where the term with w_i−h_i, symmetrized, is −½a_iw_i(max(|v|,|u|))K(v)·K(u) and so is Lipschitz; (f) the formula for P_{λ^κ} and the estimate of the annulus A_r; (g) Proposition 4.5: the function ζ(t−log 1/|v|)|v|^{−s}Y(v̂) changes by O(κ)|v|^{−s} if v is replaced by gv.

*Since I wrote this repair myself, a second reader should check the new Section 4.5 before the paper is called final.*

**Exact text.** Seven replacements in Section 4.5.

Fix 1a. Old:

```latex
This is the form $\mathcal Q_w$ for the pure power $w_i$ in place of $w$. By Lemma~\ref{lem:form}, $\mathcal Q_i(\lambda_i)\ge0$.
```

New:

```latex
This is the form $\mathcal Q_w$ for the pure power $w_i$ in place of $w$.

If $|v-u|$ is much smaller than $r_i$, then $w_i(|v-u|)$ can be much larger than $w(|v-u|)$. Therefore we smooth $\lambda_i$ before we use the positivity. Let $\kappa=e^{-L}$, let $(\vartheta,X)$ be a random element of the unit ball of $\R\times\mathfrak{so}(d)$ with a smooth density, and let $gv=e^{\kappa\vartheta}e^{\kappa X}v$; so $g$ is a random dilation and rotation. For a signed measure $\lambda$ let $\lambda^\kappa$ be the mean of the images of $\lambda$ under $g$. For $v\ne0$ we have $|gv-v|\le C\kappa|v|$, and $gv$ has a density that is at most $C(\kappa|v|)^{-d}$. Since $K(gv)=e^{-s\kappa\vartheta}e^{\kappa X}K(v)$,
\[
P_{\lambda^\kappa}(r)=\EE\bigl[e^{-s\kappa\vartheta}e^{\kappa X}P_\lambda(e^{-\kappa\vartheta}r)\bigr].
\]
So $\lambda_i^\kappa$ has a bounded density and compact support in $\R^d\setminus\{0\}$, $P_{\lambda_i^\kappa}(r)=0$ for large $r$, and $\mathcal Q_i(\lambda_i^\kappa)\ge0$ by Lemma~\ref{lem:form}.
```

Fix 1b. Old:

```latex
If $\delta L^2\le1$, then
\[
\sum_{i\ge2}\int\chi(x)\mathcal Q_i(\lambda_i^x)\,d\mu(x)\le
```

New:

```latex
There is $L_0$ such that for $L\ge L_0$ and $\delta L^2\le1$
\[
\sum_{i\ge2}\int\chi(x)\mathcal Q_i\bigl((\lambda_i^x)^\kappa\bigr)\,d\mu(x)\le
```

Fix 1c. Old:

```latex
(2) \emph{Freezing $a$.} For $e^{-(i+2)L}\le r\le e^{-(i-1)L}$ we have $|\log\frac w{w_i}|\le C\delta L^2$, and $r|(w-w_i)'|$, $|h-(1-a_i)w_i|$ and $r|(h-(1-a_i)w_i)'|$ are at most $C\delta L^2w$. The function $G$ enters only through differences, that is, through the values of $h$ between $l_1$ and $l_3$. So the difference of the kernels $\Tsym$ for $w$ and for $w_i$ satisfies \eqref{eq:k1} on the window with the additional factor $C(\delta L^2+\one_{\{l_1<e^{-L}l_2\}})$. For $l_1<e^{-L}l_2$ we have $1\le L^{-2}(1+\log\frac{l_2}{l_1})^2$. By \eqref{eq:k2} the total error is at most $C(\delta L^2+L^{-2})(E+1)$.
```

New:

```latex
(2) \emph{Freezing $a$.} Let $\Tsym_i$ be the kernel $\Tsym$ for the weight $w_i$, and let $\widetilde T_i(v,u)$ be the mean of $\Tsym_i(gv,g'u)$, where $g'$ is an independent copy of $g$. Then the first term of $\mathcal Q_i(\lambda_i^\kappa)$ is $-\iint\widetilde T_i\,d\lambda_i\,d\lambda_i$. Let $v,u$ be in the window, that is, $\psi_i(t_v)\psi_i(t_u)\ne0$. For $e^{-(i+2)L}\le r\le3e^{-(i-1)L}$ we have $|\log\frac w{w_i}|\le C\delta L^2$, and $r|(w-w_i)'|$, $|h-(1-a_i)w_i|$ and $r|(h-(1-a_i)w_i)'|$ are at most $C\delta L^2w$. The function $G$ enters only through differences, that is, through the values of $h$ between $l_1$ and $l_3$. The weight $w_i$ satisfies \eqref{eq:w}, so \eqref{eq:k1} holds for $\Tsym_i$ with $w_i$ in place of $\wh$; and the proof of \eqref{eq:k1} shows that $|v||\nabla_v\Tsym_i|+|u||\nabla_u\Tsym_i|$ is at most $\frac{Cl_3}{|v-u|}$ times this bound.

If $|v-u|\ge\kappa^{1/2}|v|$, then $l_1\ge e^{-(i+2)L}$. So $|\Tsym-\widetilde T_i|$ is at most $C(\delta L^2+\kappa^{1/2})$ times the right side of \eqref{eq:k1}.

Let $|v-u|<\kappa^{1/2}|v|$ and $l=\max\{|v-u|,\kappa|v|\}$. The point $gv-g'u$ has a density that is at most $C(\kappa|v|)^{-d}$, and its distance from $v-u$ is at most $C\kappa|v|$. Since $2a_1<d-s$, the mean of $|gv-g'u|^{1-s}\bigl(w_i(|gv-g'u|)+w_i(|v|)\bigr)$ is at most $Cl^{1-s}(w_i(l)+w_i(|v|))$. As $l\ge e^{-(i+2)L}$, we get
\[
|\widetilde T_i(v,u)|\le C\,l^{1-s}|v|^{-s-1}\bigl(\wh(l)+\wh(|v|)\bigr).
\]
Here $1\le\frac C{L^2}(1+\log\frac{l_2}{l_1})^2$. So \eqref{eq:k2} with the factor $\frac C{L^2}$ bounds the contribution of these pairs to the integrals of $|\Tsym|$, and of $|\widetilde T_i|$ if $|v-u|\ge\kappa|v|$. For $|\widetilde T_i|$ and $|v-u|<\kappa|v|$ we take $y=x+v$ as the base point and integrate in $u$ first. By \eqref{eq:w} these pairs contribute at most
\[
C\int_{B(0,3)}\int_0^1\kappa\,\theta(y,2\kappa r)\,\theta(y,2r)\bigl(\wh(\kappa r)+\wh(r)\bigr)\frac{dr}r\,d\mu(y)\le C\kappa^{1-\max\{a_1,l_0\}}(E+1).
\]
So the total error is at most $C(\delta L^2+L^{-2})(E+1)$.
```

Fix 1d. Old:

```latex
the integral of $|u-v|^{1-s}\wh(|u-v|)$ over the part $\{|u-v|<\frac12|v|\}$ of a sphere $\{|u|=q\}$ is at most $C|v|^{d-s}\wh(|v|)$, by \eqref{eq:w}. With \eqref{eq:k1} and Schur's test the terms of $\iint\Tsym d\lambda_id\lambda_i$ that contain $\nu_i$
```

New:

```latex
the integral of $|u-v|^{1-s}w_i(|u-v|)$ over the part $\{|u-v|<\frac12|v|\}$ of a sphere $\{|u|=q\}$ is at most $C|v|^{d-s}w_i(|v|)$, and $g'$ maps such spheres to such spheres. With \eqref{eq:k1} for $\Tsym_i$ and Schur's test the terms of $\iint\widetilde T_i\,d\lambda_id\lambda_i$ that contain $\nu_i$
```

Fix 1e. Old:

```latex
(4) \emph{The terms with $|P|^2$.} We have $|a^2w-a_i^2w_i|\le C\delta L^2w$ on the window, $P_{\lambda_i}=\psi_iP$ and $\sum_i\psi_i^2=1$.
```

New:

```latex
(4) \emph{The terms with $|P|^2$.} We have $|a^2w-a_i^2w_i|\le C\delta L^2w$ on the window, $P_{\lambda_i}=\psi_iP$ and $\sum_i\psi_i^2=1$. Let $A_r=\{e^{-\kappa}r\le|v|\le e^\kappa r\}$. By the formula for $P_{\lambda^\kappa}$ we have $|P_{\lambda_i^\kappa}(r)-\psi_i(\log\frac1r)P(x,r)|\le C\kappa|P(x,r)|+Cr^{-s}\mu_x(A_r)$. Here $(r^{-s}\mu_x(A_r))^2\le C\theta(x,3r)\,r^{-s}\mu_x(A_r)$, and $\int\one_{A_r}(v)\frac{dr}r=2\kappa$ for every $v\ne0$. So the replacement of $P_{\lambda_i^\kappa}$ by $\psi_iP$ costs at most $C\kappa^{1/2}\int\wh(r)\bigl(|P(x,r)|^2+\theta(x,8r)^2\bigr)\frac{dr}r$ over the window, extended by a constant factor. Use \eqref{eq:P}.
```

Fix 1f. Old:

```latex
\mathcal Q_i(\lambda_i)\ge c\,w(r_i)r_i^{2a_i}\int\bigl|(\zeta^i*M_{k\iota}[\lambda_i])'(t)\bigr|^2dt,
\]
```

New:

```latex
\mathcal Q_i(\lambda_i^\kappa)\ge c\,w(r_i)r_i^{2a_i}\int\bigl|(\zeta^i*M_{k\iota}[\lambda_i^\kappa])'(t)\bigr|^2dt,
\]
```

Fix 1g. Old:

```latex
\zeta^i*M_{k\iota}[\lambda_i](t)=e^{a_it}\int\zeta\bigl(t-\log\tfrac1{|v|}\bigr)|v|^{-s}Y_{k\iota}(\hat v)\,d\lambda_i(v).
\]
We replace $\lambda_i$ by $\psi_i(t)\mu_x$. The terms
```

New:

```latex
\zeta^i*M_{k\iota}[\lambda_i^\kappa](t)=e^{a_it}\int\zeta\bigl(t-\log\tfrac1{|v|}\bigr)|v|^{-s}Y_{k\iota}(\hat v)\,d\lambda_i^\kappa(v).
\]
We replace $\lambda_i^\kappa$ by $\lambda_i$; as $|gv-v|\le C\kappa|v|$, this costs $O(\kappa)$ times expressions of the kind mentioned below. Then we replace $\lambda_i$ by $\psi_i(t)\mu_x$. The terms
```

### Issue 2 (minor). Section 1.2, line 99

[ENV14] proves the inequality for d−1 < s < d for C^∞ densities only (Section 17 there; so also [EN18, Section 1]). For continuous densities, which are meant here, it is Proposition 3.7 of [MP] with m = d.

Fix 2. Old:

```latex
and for $d-1<s<d$ \cite{ENV14}; for
```

New:

```latex
and for $d-1<s<d$ (\cite{ENV14} for smooth densities, \cite[Proposition~3.7]{MP} for continuous ones); for
```

### Issue 3 (minor). Section 1.2, line 101

"Theorem 3 was known for the integers ..." is incomplete: for 1 < s < 4/3+η_d and for n < s < n+η a stronger statement (without (1.4)) is known and is cited two sentences earlier for the maximum principle.

Fix 3. Old:

```latex
with \eqref{eq:good}, $n=s$ \cite[Proposition~8.1]{Z}.
```

New:

```latex
with \eqref{eq:good}, $n=s$ \cite[Proposition~8.1]{Z}. For $1<s<\frac43+\eta_d$ and for $n<s<n+\eta$ with $n$ as in Theorem~\ref{thm:mp} the measure is zero without the assumption \eqref{eq:sq} \cite[Theorem~1]{CI}, \cite[Theorem~1]{Z}.
```

### Issue 4 (cosmetic). Section 2.2 (i), line 141

If μ(ℝ^d∖B(x,R)) = 0, then E_R(x) = 0, A_R(x) = 0, and all d > m eigenvalues satisfy |λ| ≤ η_0E_R(x). The statement is used only where E_R(x) > 0.

Fix 4. Old:

```latex
\item[(i)] \emph{At most $m$ eigenvalues
```

New:

```latex
\item[(i)] \emph{If $E_R(x)>0$, then at most $m$ eigenvalues
```

### Issue 5 (cosmetic). Section 5.1, proof of Theorem 2, line 646

The function f_j = f−c_jf_0 is paired with the g that belongs to f. For ⟨f_j⟩ one needs g = 1 also near supp f_0. As ⟨f⟩ does not depend on g, choose g for both.

Fix 5. Old:

```latex
Let $f,g$ be as in \eqref{eq:pair}. Let $f_j=f-c_jf_0$ with a fixed Lipschitz function $f_0\ge0$ of compact support, $\int f_0\,d\mu>0$, and $c_j\to0$
```

New:

```latex
Let $f$ be as in \eqref{eq:pair}, and let $f_0\ge0$ be a fixed Lipschitz function of compact support with $\int f_0\,d\mu>0$. We choose $g$ with $g=1$ near $\supp f\cup\supp f_0$. Let $f_j=f-c_jf_0$ with $c_j\to0$
```

### Issue 6 (cosmetic). Section 2.4, line 207

The quoted theorem is stated for one real variable with a density. For r > 0 the law of X_r has a smooth density with Gaussian tails, and the proof in ℝ^d is the same.

Fix 6. Old:

```latex
de~Bruijn's identity \cite[Theorem~17.7.2]{CoverThomas} gives
```

New:

```latex
de~Bruijn's identity (\cite[Theorem~17.7.2]{CoverThomas} for $d=1$; the proof for $\R^d$ is the same) gives
```

## 3. The points of special care

**3.1 Theorem 3 (Theorem T) for all real 1 < s ≤ d−2: true as printed, the proof is complete.** Own derivation of every step (Section 2 of the paper), the decisive points:
(a) V = 0 at two good points and Taylor's formula put z−x almost into the kernel of A_R(x); the number of small eigenvalues is at most m = [s+1], since (s+1)/(1−η_0) < m+1. This needs that the far tensor (size F) dominates the near field (size ηF); it holds at most scales, because log F(x,t) = o(t) by (1.4) for all κ < 2 and F → ∞ by Lemma 2.1.
(b) Entropy: h′ = D−d; the density bound gives liminf mean D ≥ s+1, and (2.8) gives D ≤ m+ζ+Cb^{1/2}. For s not an integer m < s+1: contradiction. (h(0) is finite, sup p_T ≤ Cr^{s+1−1/k−d}.)
(c) s an integer: the blow-ups are c_mH^m on m-planes with m = s+1; the oscillation of log ψ is small on average, by the same entropy balance used in the other direction ((2.10)); this gives |D²f_j| ≤ C. On L the far field has divergence ≥ 0 by (ii), the near field is |S^{m−1}|u/m; the sum is not 0.
The condition on (n,d) is not used, nor is s ≤ d−2 or s > 1. Tests: `entropy_check.py` ((2.6), the identity in Lemma 2.2 for arbitrary Q, (i), (ii), the Newtonian field).

**3.2 The density bound (Theorem 2): true with the repair of Issue 1.** Reduction to the energy bound of Proposition 5.1: the order "s_j, then T, then ε(j,T)" is right; the limit measure satisfies (1.4) by lower semicontinuity with a_1 = 1−1/i; it is reflectionless (Issue 5 is a formality); Theorem 3 with s = n gives 0. In 5.2 the order δ_i, l^i, a^i, ω_i, W_i, then ε_i with ε_i²W_i ≤ 1, then μ_i is essential and correct; 2l^i ≤ s_{j_i}−n is what makes (N3) with the weight 2b^iq^{2b^i} true.

**3.3 The maximum principle for all pairs in (1.2) (these are the cases (H) and (M2) of the source) and n ≤ s < n+η: true with the same repair.** Section 7 is correct for every s with 0 < s < d for which the density bound holds. The constant depends on s; that no constant works in a neighbourhood of n is right ([MP, Theorem B]). s ≥ n is used in Section 6 only (w ≤ 1 for w = r^{2b}v_1, b = s−n ≥ 0; the terms with 2br^{2b}).

**3.4 The three fixes of the hostile audit of Part A are all built in, correctly.**

| Fix in `audit_hostile_T.md`, Section 3 | Place in the paper | Check |
|---|---|---|
| 1. dim L = m (fourth moments, mean of G_j, removal of the set G_j ≤ m−½) | Lemma 2.3: requirement E[\|Z\|⁴+\|m_t\|⁴\|X = x_j] ≤ C/δ, and the last paragraph of the proof | complete |
| 2. S is a set of real times | 2.6: t ∈ S∩[i−1,i] for i in a set of density one; 2.7: integers τ_j and times t_j ∈ S∩[τ_j−1,τ_j] | complete; the sums are centred at τ_j, the blow-ups at t_j |
| 3. range of the sums | 2.7, after (2.11): for t ≥ t_j+2T_j−1 (≥ 3t_j−1) ψ(x,e^{−t}) ≤ Ce^{t/8} | complete: t/8+Cη_jt_j ≤ ¼(t−t_j)+C for large j |
| 4., 5. (cosmetic) t ≥ log(5N)+1; Y ⊂ supp μ | 2.3; 2.4 | done |

The three other changes named in STATUS.md (error k³/N in Lemma 2.2; 2a_1 < d−s in step (3) of Lemma 4.4; the tails in Step 4 of Lemma 6.3) are correct. They do not concern Issue 1.

**3.5 The pairs (n,d): the claim is right and exact for this method.** For a = 0 the function Θ_k is increasing in n and in d−n separately, so the extremal pairs are (3,p), (4,11), (5,7) inside and (4,12), (5,8), (6,6) outside. `sign_condition.py`: for 4 ≤ d ≤ 30, 2 ≤ n ≤ d−2, k ≤ 12, six values of a in [0,0.99] and 230 values of T, 0 < Θ_k < π holds exactly for the pairs in (1.2). lim (π−Θ_0)/T is 0.0183 for (4,11), 0.0231 for (5,7), and −0.0123, −0.0500, −0.0162 for (4,12), (5,8), (6,6). So for d ≤ 11 all integers 2 ≤ n ≤ d−2 are covered; for d = 12 all except n = 6; for 13 ≤ d ≤ 15 all except 5 ≤ n ≤ d−5; for d ≥ 16 only n ≤ 3 and n ≥ d−3. "Positive for all 0 ≤ a < 1 exactly if (1.2) holds" (1.3) is proved by Lemma 3.1 and Remark 8.1.

## 4. Quoted results and credits

| Quotation | Source | Result |
|---|---|---|
| [EN18, Conjecture 1.1], [EN18, Theorem 2.3], "argument of Eiderman and Nazarov" | arXiv:1701.04500 | opened: correct; the constant depends only on d and s |
| [ENV14] for d−1 < s < d | arXiv:1109.2260, Section 17 | opened: proved for C^∞ densities (EN18, p. 2, says the same); Issue 2 |
| [JN19, Section 2.3], [JN19, Question 1.2(a)] | arXiv:1507.08329 | opened: correct (diffuse measures, same sign and factor ½) |
| [CI, Theorem 2], [Z, Theorem 2, Proposition 8.1], [Y, Theorem 2], [MP, Theorems B, F] | papers of this repository at babe29bbb | opened: numbers and statements correct; Issue 3 |
| [JNT18], [ENV25] | arXiv:1612.04754, 1612.08052 | opened (title, abstract); only named in the paper |
| [CoverThomas, Theorem 17.7.2] | text of the 2nd edition found on the web | the number is right; the theorem is stated for one variable with a density: Issue 6 |
| [Stein, Ch. III, Theorem 5] | not opened | the formula was derived again and tested by quadrature (`multiplier_and_drift.py`) |

The bibliographic data of the five articles and of the two books agree with Crossref. All 11 entries are cited. The credits are fair: scheme to Eiderman and Nazarov, reflectionless measures to Jaye and Nazarov. The novelty claim (Theorem 1 for s = n, Theorem 2, Theorem 3 for all real s) agrees with the companion papers; I made no new search of the literature.

## 5. The sheets

**N047** (md5 9a6f5281…): the third Theorem, Statement T, the outlines and the list of open cases agree with Theorems 1 and 3 of the paper and with 3.5 above (s = 6 for d = 12; 5 ≤ s ≤ d−5 for 13 ≤ d ≤ 15; 4 ≤ s ≤ d−4 for d ≥ 16). "Two independent proofs" for s = n: right; the second one needs the repair of Issue 1, the first one does not. "The outline describes the second one, which is self-contained": right after the repair. No fix now; at the merge "draft, paper audit pending" becomes "paper final, passed two independent paper audits".
**N052** (md5 8c243bb0…): restriction (4) is the negation of Theorem 3, correct. The sheet does not name the paper (optional item 3).
Both sheets compile without undefined references.
**Records of the target:** AUDIT.md and reading_integrator.md say that Parts B to E have no gap. This has to be corrected for C5, step (2) (Issue 1).

## 6. Formal points

Own build (three runs): no errors, no warnings, no undefined references, largest overfull box 3.4 pt, 22 pages; the text of the committed PDF is identical with my build. First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is there, once; no other name of a technology company or product; no e-mail addresses. STATUS.md: md5, pages and numbers are right; the sentence on the differences from the source has to be completed by the repair.

## 7. Optional items

1. Remark 2.5: "The assumptions $s\le d-2$ and $s>1$ were not used."
2. Section 1.3, last paragraph: "there is another proof of Theorem 1" – add "(not given here)", since the reader finds no reference.
3. Sheet N052, list of papers: add this paper ("It contains a complete proof of restriction (4), Theorem 3 there").
4. Section 4.5 and Sections 5.3, 6 use the letter ν_i for two different things (a correction term; the blow-ups). One of them could be renamed.

Own programs with outputs: `EX/n047_AUDIT_paper_int_1_code/` (`sign_condition.py`, `entropy_check.py`, `multiplier_and_drift.py`, `window_lemma_test.py`, `fixes.py`). No proof uses them.
