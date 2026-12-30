Curated by Paata Ivanisvili

# Second hostile audit of paper/reflectionless-products, version 18: Theorem CF and Section 25 (measures with a continuous field; problem N060)

Written 29 December 2026, 17:05 Pacific time. Audited: commit df0008d9b, `main.tex` md5 72c813efac3df81a655f9b9836b45ca6 (160 pages, compiles without errors). Read: Theorem CF and the two paragraphs around it (Section 1.10), the last sentence of the abstract, the new sentences of Sections 1.12 to 1.14 and 24.1, all of Section 25, the new references.

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 2, cosmetic 3, one optional addition. All three parts of Theorem CF, Proposition 25.3 and all lemmas of Section 25 are correct; the four quoted facts of Bogdan, Kulczycki and Kwaśnicki are quoted correctly and hold in the generality in which they are used (every open set, dimension 1 with 1 < α < 2 included).

## 1. Table "place – what was checked – result"

| Place | What was checked | Result |
|---|---|---|
| Section 25, first display | α = d+1−s = 2−β, s−1 = d−α > 0 for d ≥ 2, K = −(s−1)^{-1}∇\|x\|^{α−d}, β/2 = 1−α/2 | correct |
| Definition of "continuous field", example L^p, p > d/(d−s) | K ∈ L^{p'}_loc iff sp' < d iff p > d/(d−s); restricted growth is part of the context | correct |
| Lemma 25.2(i) | the bound h(y) ≤ C(1+\|y\|)^{-s-1} in the ranges \|x\| ≤ \|y\|/2, \|y\|/2 < \|x\| ≤ 2\|y\|, \|x\| > 2\|y\|; α > 1 is used twice, s < d once | correct |
| Lemma 25.2(ii) | sign and constant A = A_0/(s−1) > 0 recomputed; Fubini by (i) and \|g\| ≤ C(1+\|x\|)^{-d-α}; the term with the indicator drops because ∫g = 0 | correct |
| Lemma 25.2(iii)–(v) | (iv): translation invariance ⇒ c·m_d; (v): majorant C_B(1+\|y\|)^{-s-1} | correct |
| Prop. 25.3 (‡) | written out again, see 3(i): majorants C\|x−y\|^{1−s} and C_f\|x\|^{-s-1}, the two halves of H, the constant vector, the sign | correct |
| (P1)–(P3) | compared with arXiv:math/0607561v2: (3), (18), (19), (20), (22) say what is quoted; weak convergence for D_k ↑ D is on p. 6 there (bounded D) | correct |
| Lemma 25.4 | Step 1: cut-off, (P3), tails; Step 2: exhaustion by U_k with X_{τ(U_k)} → X_{τ(Ω_r)} (quasi-left continuity); no regularity of the boundary needed | correct |
| Lemma 25.5 | BKK Lemma 3 and (44): every open set (also disconnected), all d ≥ 1, 0 < α < 2, constant depends on d, α only; x_1, x_2 ∈ B_{r/2}; the measure u(y)dy on the complement of B_r; q, m, w | correct; credit, issue 2 |
| Lemma 25.6 | (a) invariance and product structure; (b) sign of f'; (c) bounded gaps, right half-lines and S = ℝ excluded; (d) reduction of (−Δ)^{α/2} to the line; (e) degree −α/2 ∈ (−1,−1/2), so δ_0, δ_0' are excluded | correct |
| Proof of (ii) | u_r increases with r (P2); monotone limits; finiteness at one point ⇒ finiteness on Ω, also if Ω_r is disconnected; F_j + u and u are multiples of one M | correct |
| Proof of (i) | bounded F ⇒ (G); the half-space field is unbounded | correct |
| Proof of (iii), Step 1 | F(rx) = r^a(F(x)+k_r), k_r = 0 because 0 ∈ S; a > 0 by continuity at 0, a < 1 by restricted growth | correct |
| (2a) | formula with ½c·y^αI; \|y∂_yI\| ≤ C(y^{2−α}+y²); finite energy near Ω×{0}; boundary terms of the integration by parts | correct |
| (2b) | supp (V−ε)_+ ∩ (S×{0}) = ∅; Caccioppoli constant 4; Λ_a = a(a+d−α) recomputed: G + a²W = a(m+1)W with m = d−α+2a−1 | correct |
| Lemma 25.11 | λ_n = n(n+d−α) recomputed; ω∂_yh = O(\|y\|^{2−α}); decomposition P_n = H_n ⊕ ρ²P_{n−2}; density; Bessel | correct |
| (2c), Step 3 | w_q, Λ_a ≥ λ_1 ⇒ a ≥ 1; e = (e_1−e_2)/\|e_1−e_2\| | correct |
| Remark 25.13 | (a) see issue 3; (b)–(d) | correct |
| Credits | CRS Theorem 4.1 (convex, u ≥ 0, growth R^{1+s+α} with 1+s+α < 2), CSS Section 5 ("Blowup profiles", first eigenfunction), JN2 Proposition 3.3 opened: quoted correctly; BV §2.4 = Section 3.4 of the arXiv version, as the bibliography says | correct |
| Abstract, Theorem CF, Sections 1.12–1.14, 24.1 | comparison with what is proved | no overclaim; issue 1 |
| Numerical tests | (CFeig) for the half-space solution, d = 2, 3, α = 1.2, 1.5, 1.8: ratio = Λ_a; field of t_+^{β/2}: constant for t > 0 and c'\|t\|^{α/2}, c' > 0, for t < 0 (`riesz_code_audit2/n060_check_eig.py`) | agree |

## 2. Issues with fixes (complete replacement text)

**1 (minor) First paragraph of Section 25: "it does not use the results of Sections 2–23" is not correct.** The proof of Lemma 25.6(a) uses Remark 2.9(c), and Remark 25.13(a) needs Theorem I. Replace the second sentence of the section by
```latex
It concerns all measures in $\R^d$, not only product measures. From Sections~\ref{sec:reduction}--\ref{sec:growth} the proofs use only the elementary Remark~\ref{rem:reduction}(c).
```

**2 (minor, credit) Lemma 25.5 is in essence contained in the source.** For Greenian Ω every nonnegative α-harmonic function with zero outer charge is ∫M_Ω(·,y)dμ(y) over the Martin boundary [BKK, Theorem 3]. For u ∈ 𝒩_Ω the mean value property on all Ω_r excludes the finite boundary points (for a finite point y the kernel M_Ω(·,y) loses mass on Ω_r, r > |y|), so u is a multiple of M_Ω(·,∞). The paper credits only the boundary Harnack principle. Add before Lemma 25.5:
```latex
The next lemma also follows from the Martin representation of \cite[Theorem~3]{BKK}: if $\Omega$ is Greenian, the functions of $\mathcal N_\Omega$ are the multiples of the Martin kernel with pole at infinity. We give the short direct proof from the boundary Harnack principle.
```

**3 (cosmetic) Remark 25.13(a).** Lemma 25.6 gives the form of F only after one knows that the field is constant on the half-space and that F·e_d ≥ 0; the reference for this is missing. Replace the third sentence of (a) by
```latex
For $c\,(x_d)_+^{\beta/2}\dd x$ the field is continuous, because the density is locally bounded, and it is constant on $\{x_d\ge0\}$ by Theorem~\ref{thm:I}. By (b) of the proof of Lemma~\ref{lem:CFdirection}, $F\cdot e_d$ decreases on $\{x_d<0\}$ and tends to $0$ at $x_d=0$. So $F\cdot e_d\ge0$, and Lemma~\ref{lem:CFdirection} gives $F=c'(x_d)_-^{\alpha/2}e_d$. This function has the mean value property of Lemma~\ref{lem:CFmean}; so $\mathbb E_{x_0}|F(X_{\tau(r)})|=|F(x_0)|$ for all $r>|x_0|$, and \eqref{eq:CFG} holds.
```

**4 (cosmetic) (P2), second sentence: no reference.** Replace by
```latex
If $D_k\uparrow D$, then $\omega_{D_k}^x\to\omega_D^x$ weakly \cite[Section~2, after (19)]{BKK}; recall that $D$ is bounded.
```

**5 (cosmetic) Statement (P1), second part of the first sentence.** In the source the smaller set is called U and the larger one D. Replace "and there $\omega_D^x\le\omega_{B_r}^x$ \cite[(19)]{BKK}" by
```latex
and there $\omega_D^x\le\omega_{B_r}^x$ by \cite[(19)]{BKK}, applied with $D$ in place of $U$ and $B_r$ in place of $D$
```

**6 (optional addition, not needed for correctness) "Diffuse" is automatic.** A locally finite measure with restricted growth and a continuous field is diffuse. So the hypotheses of Theorem CF say exactly that μ ≠ 0 is a reflectionless measure with a continuous field, and the word "diffuse" can be dropped in Proposition 25.3 and in Section 1.10. Text:
```latex
\begin{remark}
A locally finite measure $\mu$ with restricted growth at infinity and with a continuous field is diffuse. Let $R\ge1$, $\mu'=\mu|_{B_{2R}}$ and $U(x)=\int|x-y|^{1-s}\dd\mu'(y)$. On $B_R$ the field of $\mu-\mu'$ is continuous. So the distributional gradient of $U$ is continuous on $B_R$, and $U$ agrees almost everywhere on $B_R$ with a $C^1$ function $\widetilde U$. As $U$ is lower semicontinuous, $U(x)$ is at most the lower limit of the means of $U$ over small balls around $x$, that is, $U\le\widetilde U$ on $B_R$. Hence $\iint_{B_{R/2}\times B_{R/2}}|x-y|^{1-s}\dd\mu\dd\mu\le\int_{B_{R/2}}\widetilde U\dd\mu<\infty$.
\end{remark}
```

## 3. Own derivation of the decisive steps

**(i) Proposition 25.3.** With K_ε = K∗φ_ε (φ_ε radial) the pairing is I_ε = ∬K_ε(x−y)½[f(y)ψ(x)−ψ(y)f(x)] + ∫(1−ψ)R_ε(fμ)dμ. Exchange x and y in the second half: K_ε is odd, so the first part is ∬K_ε(x−y)f(y)ψ(x), and I_ε = ∫(∫K_ε(x−y)f(y)dμ(y))dμ(x). Subtract 0 = 1_{|x|>1}K_ε(x)∫f dμ in the inner integral; then |K_ε(x−y) − 1_{|x|>1}K_ε(x)| ≤ C_{ε,f}(1+|x|)^{-s-1} for y ∈ supp f, so Fubini applies, and by oddness I_ε = −∫f(y)[(F_μ∗φ_ε)(y) + b_ε]dμ(y), b_ε = ∫_{|x|>1}(K−K_ε)(−x)dμ(x), |K−K_ε| ≤ Cε|x|^{-s-1} there. The constant b_ε drops, and F_μ∗φ_ε → F_μ uniformly on supp f, because F_μ has a continuous version. On the left side I_ε → ⟨R(fμ),1⟩ with the majorant C|x−y|^{1−s} (μ diffuse). ∎ No density bound is used.

**(ii) F = Mλ.** All F_j vanish on S and are α-harmonic off S. By (G) the least α-harmonic majorant u^{(j)} of |F_j| with zero values on S is finite; F_j + u^{(j)} and u^{(j)} belong to the cone 𝒩_Ω. This cone is a half-line: the oscillation constant of the boundary Harnack principle does not depend on the scale, so it can be used on Ω∩B_r for r → ∞, and "sup q ≤ C inf q" applied once more to q − inf q gives q = const. So F_j = λ_jM. The next step uses that F is the field of μ itself (Lemma 25.2(v)).

**(iii) One variable.** ∂_jμ = 0 for the components with F_j = 0, curl F = 0, so F = f(t)e_d with f' = −βc_{d,s}∫|t−τ|^{-1-β}dν(τ) < 0 off S. A continuous f ≥ 0 that vanishes on S and decreases strictly on each component of the complement can be positive only on a left half-line. Homogeneity: (t_-)^{α/2} is the α-harmonic function, (−Δ)^{α/2} of it has degree −α/2 > −1; so ν' has no part at 0 and ν = c t_+^{1−α/2}dt.

**(iv) Homogeneous measures.** The bound a < 1 comes from restricted growth, a > 0 from continuity at the vertex. For homogeneous α-harmonic V = ρ^aw the energy identity on the sphere has the eigenvalue a(a+d−α) for w^+ and for w^- separately. If both are not 0, the span of w^+, w^- contains a function of mean 0, so a(a+d−α) ≥ λ_1. The even polynomial eigenfunctions are complete, λ_1 = 1·(1+d−α) (coordinates x_j), so a ≥ 1. Contradiction. This is the min–max form of the statement "a sign-changing homogeneous solution has degree at least 1", and restricted growth forbids degree 1.

**(v) Attempts at a counterexample.**
1. *Slab with an external field.* ν = (1−t²)_+^{β/2}dt has the linear field ct on [−1,1] (checked numerically). The sum f of this field and of the external field −ct vanishes on the slab and solves the same PDE off the slab. It is no counterexample: f changes its sign and grows linearly, so it violates (G) (a nonnegative solution off a slab grows like |t|^{α−1}), and it is not the field of ν alone. It shows that the PDE with zero values on S has more solutions than the theorem lists, so a condition like (G) cannot simply be dropped in the argument.
2. *Compact support, bounded field.* For compact S the bounded function P_x(X never hits S) belongs to 𝒩_Ω. So boundedness alone does not give F = 0; Lemma 25.6 is needed in the proof of (i), and it is used there.
3. *Cones in the plane.* If S is the complement of a sector, the positive solution has a degree in (0,α), a sign-changing one has degree at least 1 by Step 2. No contradiction to (iii).
4. *Polar S.* Then 𝒩_Ω consists of the functions c·1_Ω, and F = λ1_Ω is continuous only for λ = 0. So the general argument is consistent in this degenerate case.
5. *Dimension 1 in Lemmas 25.4 and 25.5.* BKK assume d = 1, 2, … and 0 < α < 2; for 1 < α < 2 bounded sets are Greenian. Correct.

## 4. Does the text claim more than it proves?

No. It says that (G) is a hypothesis, that nothing is known about continuous fields that violate it, that nothing is claimed for discontinuous fields, and that the full description stays open. The sentence "As far as we can tell, Theorem CF and Proposition 25.3 are new" agrees with a short search: a September 2026 preprint on rigidity of reflectionless Riesz measures (arXiv:2609.32179) concerns integer s and Lipschitz graphs, not this case.
