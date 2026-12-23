Curated by Paata Ivanisvili

# Hostile audit of `constructor_A5.md` (Theorem 12: every pair (s,d) with min(s,d−s) ≤ 14 is positive)

- Audited file: `constructor_A5.md`, md5 `2a6d49a15ef953ca0acefcdf28a8ecfe`. It uses `constructor_A.md` (`0b85293272c59f8cec96ea6f1c93fda6`) and `constructor_A4.md` (`f705cbcf31f027bd0d56bc262a8cf8cd`).
- Time: Tuesday 22 December 2026, 08:36 to 08:54 PT. No `blind_*` file of the target was opened. Disclosure: I wrote the blind reconstruction of the duality in `targets/square-function-sio-direct` (part 4); Section 6 of the audited file uses a version of that theorem.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Proposition 2.1 (multipliers of I_jB₀, d > 2s) | **VALID** |
| Lemma 3.1 (from j = 1 to all real j ≥ 1) | **VALID** |
| Proposition 5.1 (the form of order 15; exact computation) | **VALID**, confirmed with my own program and other criteria |
| Proposition 4.1 (orders s ∈ [13,14], every d > s) | **VALID** |
| Theorem 12 (s ≤ 14 or d−s ≤ 14, s > 1 real, d any integer > s) | **VALID** |
| Corollary (the problems) | **VALID**; for N056 it adds nothing (Section 5) |
| Section 7, item 3, last sentence ("14 ≤ s₀ ≤ 31") | wrong as stated for real orders; fix F1. Not used. |
| Section 11 (sheet text) | **VALID WITH FIXES** (wording, F3 and F4) |

No fatal and no major error. All fixes concern remarks and wording.

## 2. The proof, line by line

**The step that looks suspicious: is the integration over one more variable legitimate?** Yes.
- *Convergence.* On the points (x,0), (y,t), (z,t′) of ℝ^{d+1} the bound (A2) of order 15 has A = 16 and E = 14, both larger than J = 1. So Lemma 3.2 of [A] applies, and I_1|B₀| ≤ CM^{−15}μ^{−13}, which is (A2) for the order 14.
- *Homogeneity.* dt dt′ has degree 1 in (P,Q,R), so the degree changes from −15 to −14.
- *Vertex sum.* (t,t′) → (−t,t′−t) preserves dt dt′ and permutes the three points. So the vertex sum of I_1B₀ is I_1 of 28p₁₅, a positive multiple of p₁₄: the odd term 2tt′ integrates to 0, and ∫(P+t²)^{−8}dt = cP^{−15/2}.
- *Class of kernels.* I_1B₀ is not algebraic (its order is even). This does no harm: "positive" is defined by (A1), (A2), (A3) for continuous kernels, and the proof of Theorem 2 in [A], Section 7, uses only these properties.
- *Why positivity can improve.* The form of I_1B₀ on ℝ^d is the form of B₀ on ℝ^{d+1} for functions f(y) that do not depend on the last coordinate. Such an f has components only in the degrees l, l+2, l+4, …. Hence, with explicit c_{l,k}(τ),
 b̂_l^{(d)}[I_1B₀](τ) = Σ_k |c_{l,k}(τ)|² b̂_{l+2k}^{(d+1)}[B₀](τ). (2.a)
 This is my own derivation; the proof in the file does not use it. I checked it numerically (`aud6_dimension.py`), also for d = 600, where the multipliers of B₀ with l = 3 and l = 4 in dimension 601 are negative and the sum is positive.

**Proposition 2.1.** I derived (2.2) again. With C′ = C+2tt′, P′Q′ = (1+r²)(1+r′²) and ½log(P′/Q′) = t+½log((1+r²)/(1+r′²)) the coefficient of C^n gives the weight binom(n+2i,2i)4^iΓ(i+½)²|Γ((s+n)/2+iη)|²/|Γ((s₀+n)/2+i+iη)|², which is (2.5); for j > 1 the duplication formula gives π^j. Since (s₀+n)/2+i = x_n+i+H, the quotient with |Γ(x_n+i−K+iη)|² is 1/D(x_n+i,e).
- Step 1: |C|+2ϱϱ′|ξ| ≤ 2(1+ϱϱ′) ≤ 2(P′Q′)^{1/2} is Cauchy–Schwarz. The majorant (2.4) follows from Lemma 2.2 of [A] with √θ; it is integrable because s₀ > j.
- Step 3: R_θ ≥ R/2 in both cases C ≥ 0 and C < 0; so the domination is uniform in θ.
- Step 4: Γ(x_N+u)Γ(x_N+v)/Γ(x_N+H)² = O(N^{K−H}), because u+v ≤ H+K. The inner sum needs j < 2(H−K) = 10, the outer sum d > 2s. Both are stated.

**Lemma 3.1.** Correct: (1−z)^{−j/2} = (1−z)^{−(j−1)/2}(1−z)^{−1/2}, all coefficients ≥ 0 for j ≥ 1, x_{n+2k} = x_n+k.

**Proposition 4.1.** *Signs:* for n ≥ 13 all x_n+i are ≥ 6, for n ≤ 12 the omitted terms have x_n+i > 12; both cases are covered by (ii) and (iii). *Near τ = 0:* the numerators in (i) are positive also at e = 0; for l = 1 the common denominator contains the factor e exactly once, so b̂_1(0) > 0. *|τ| ≥ 1:* with η²+7 ≤ k < η²+8 all factors are bounded below by powers of |τ|; the bound for Π for x ≥ 160 comes from (iii). *d ≤ 2s:* Lemma 3.1 of [A] (restriction). Nothing depends on an estimate that is uniform in l, and none is needed.

**Section 6 (codimension).** N ≥ 2κ+1, σ = N−κ, J = N−2κ ≥ 1, a = 15+2n−σ ≥ 1, J+a = (15−κ)+2n: correct. The semigroup property I_aI_b = I_{a+b} for real a,b ≥ 1 follows from the Laplace transforms π^jσ^{−j/2} of the measures m_j; the measure for j = 1 lies on the boundary of the cone, and Lemma 4(i) of [A4] covers it. I_{j+2n}|□^nB₀| < ∞ because 14+2n > j+2n. Theorem 8(a) of [A4] is applied to B∗, which is not a sum of monomials; its proof needs only (A2) (I read it again: Lemma 4(iii) and Lemma 5 are correct). The last step is Theorem 3(ii) of [A] with j′ = N−d ≥ 1 and 1 < s < d.

## 3. The computation

`code_audit_A5/aud1_exact.py` reads only the 79 numbers β(u,v). Everything else is my own (exact rational arithmetic, below 1 second).
- (K1): the vertex sum of VL is 28p₁₅, as an identity of Laurent polynomials.
- (K2): the W_k in the file are not used. I solve the linear system for W_0,…,W_3 (symmetric, degree 7+k, W_k(1,0,1) = 0) and check the identity.
- Π from products of the numbers x+j+iη: 75 terms, degree 13 in x and 8 in e.
- (i), (ii): positivity on [0,∞) by *Bernstein subdivision*, not by Sturm sequences. All 13 numerators P_n and all 309 polynomials Π(x_n,·), n = 13,…,321, are positive, also at e = 0 and at infinity.
- (iii): another proof that Π(x,e) > 0 for all real x ≥ 160, e ≥ 0. The resultant of Π and ∂_eΠ with respect to e (the discriminant times the leading coefficient; a polynomial of degree 106 in x), the constant term and the leading coefficient have no zero for x ≥ 160, because after x = 160+X all their coefficients have one sign. So no root in e can enter (0,∞), and at x = 160 there is none.
- The certificate (iii) as stated is also correct (`aud2_certificate.py`: 6975 coefficients ≥ 0, constant term > 0; the exponent 35 would be enough). It is needed for the lower bound in Proposition 4.1.

The form B₀ is far from positive: Π(x_n,e) < 0 for some e for every n = 3,…,12.

**Test without any formula for multipliers** (`aud3_quadrature.py`): b̂_l^{(d)}[I_1B₀](τ) by quadrature of the kernel itself, for 16 triples (d,l,τ) with d = 40, 64, 120, 240. It agrees with (2.1), (2.2), constants included (relative difference 10⁻¹⁰ to 3·10⁻⁵, larger for small multipliers). For d = 600, τ = 0.2, l = 3 and l = 4 the multipliers of B₀ are negative and those of I_1B₀ are positive, in both computations (`aud4_negative.py`).
The constructor's three programs were run on a copy; all their checks pass.

## 4. Which pairs follow

Exactly the pairs of Theorem 12, and nothing else: the set {s ≤ 14 or d−s ≤ 14} is mapped to itself by restriction, by Theorem 3(ii) and by duality, so it does not enlarge the other ranges. My closure program (`aud5_ranges.py`) gives, with Table 2 of [A], Table 4 of [A3] and their duals:

| | Before | Now |
|---|---|---|
| all real s | d ≤ 51 | d ≤ 51 (at d = 52 for example s = 19.5 is open) |
| all integers n | d ≤ 53; first open (20,54),…,(34,54) | the same |
| n = 14, and n = d−14 | d ≤ 115; on the sheets d ≤ 57 | every d |
| 13 < s < 14 | on the sheets d−s ≤ 41 | every d |
| 13 < d−s < 14 | on the sheets s ≤ 42 | every d |

Open: s > 14, d−s > 14 and d ≥ 52 (d ≥ 54 for integers), minus the known rectangles. The statements of the file about these limits are correct.

## 5. What is new for the problems

`targets/homogeneous-kernels-all-pairs` (audit and blind reconstruction: VALID) answers N056 for every non-integer s. It uses all homogeneous kernels, so it says nothing about the Riesz transform alone.

| Problem | New by Theorem 12 |
|---|---|
| N041, N045 (Riesz transform alone, s not an integer) | 13 < s < 14 and 13 < d−s < 14, in every dimension |
| N050 (0 < H^n(E) < ∞) | n = 14 and n = d−14, in every dimension |
| N037 (both criteria) | the same integers |
| N058 (direct proofs) | s ∈ (13,14] and d−s ∈ (13,14], integers included. The file does not name N058 (F2) |
| N046 (AD-regular measures) | nothing on the problem: it is solved for all pairs in the literature. The proof here is independent. The sheet contains no number that has to be changed |
| N056 | nothing for the question. Only the additional remark "the s-Riesz transform alone suffices" gets the larger range |

All these problems keep their status (partial; N056 by the other target).

## 6. Required fixes

| No. | Place | Fix |
|---|---|---|
| F1 | Section 7, item 3, last sentence | "14 ≤ s₀ ≤ 31" → "14 ≤ s₀ ≤ 32". [A2, Theorems 5, 6] excludes s = 31 (d ≥ 91) and s ≥ 32 (d−s ≥ 60), but no s with 31 < s < 32. For integer orders: the largest one lies between 14 and 30. |
| F2 | Title, Corollary, Section 8 | add N058 (range as for N041, integers included); say that for N056 the question is settled for all non-integer s by `homogeneous-kernels-all-pairs` |
| F3 | Section 11, second paragraph | "its multipliers are weighted sums … of the multipliers of B" → "its multipliers in dimension d are combinations, with non-negative coefficients, of the multipliers of B in dimension d+1 with the degrees l, l+2, l+4, …" (formula (2.a)); the multipliers depend on the dimension |
| F4 | Section 11, macros | keep the form of the sheets, with "(and for some further pairs)"; change also the numbers outside the macros (Section 7) |
| F5 | Header | `verify_order14.py` imports `code_A/verify_alldim.py`; say so |

## 7. Accepted wording and list of changes for the record (after the order of the coordinator)

*Macros.*
- N041, N045: `\provedrange` = "if $d\le51$, and for $d\ge52$ if $s\le14$ or $d-s\le14$ (and for some further pairs)"; `\openrange` = "$d\ge52$, $s>14$ and $d-s>14$ (some of these pairs are also settled)".
- N050: "if $d\le53$, and for $d\ge54$ if $n\le14$ or $d-n\le14$ (and for some further pairs)"; "$d\ge54$, $n\ge15$ and $d-n\ge15$ (some of these pairs are also settled; the first open ones are $d=54$, $20\le n\le34$)". N037: the same with $(m,n)$ in place of $(n,d)$.
- N058: "for every $s\in(0,d)$ if $d\le51$, and in every dimension for $s\le14$ and for $s\ge d-14$ (and for some further pairs)"; `\openrange` as for N041.

*Outside the macros.* "in every dimension for $s\le13$ and for $s\ge d-13$" in the headers of N041, N045 (N050 with $n$); N058, the sentence on the positive pairs in the proof section ("$s\le13$ or $d-s\le13$", "come from the case $s=13$"). In N041 the description of the kernels: the sentences with $s=13$ stay true; add the paragraph below. N046: no change. N056 is recorded by the other auditor; if its remark on the Riesz transform keeps a range, it should be the one of N041.

*Other files with the old range.* `problems.yaml` (`our_status`, `short_title` of N037, N041, N045, N050, N056, N058), from which the lists in `README.md` and `REPORT.md` are made. Papers: `square-function-riesz-all-odd-kernels` (draft 1) has min(s,d−s) ≤ 13 in its theorem on the range; this stays correct, and the order 14 could be added as a remark. `riesz-square-function` (final) mentions in the abstract and in Section 1 that the pairs with d ≤ 50 or s ≤ 13 follow from another form, and that the remaining pairs satisfy d ≥ 51, s > 13, d−s > 3; its theorems do not depend on this, but the description of what is left was outdated already before Theorem 12 (duality). A dated note would be useful. Both points are for the coordinator to decide.

*Paragraph for N041 (and a reference to it in the other sheets):*

```latex
\smallskip\noindent\emph{Order $14$.} We did not find a kernel of order $15$ that is positive in all dimensions. For order $14$ it is not needed. Let $B=VL$ be a kernel of order $15$ of the type above. Then
\[\iint_{\R\times\R}B\bigl(|x-y|^2+t^2,\,|x-z|^2+t'^2,\,|y-z|^2+(t-t')^2\bigr)\,dt\,dt'\]
is a kernel of order $14$ with the right sum over the vertices. Its multipliers in dimension $d$ are combinations, with non-negative coefficients, of the multipliers of $B$ in dimension $d+1$ with the degrees $l,l+2,l+4,\dots$; so they can be positive although some multipliers of $B$ are negative. There is an explicit $B$ for which they are positive for all $l$ and all $d$; this is a finite computation in exact arithmetic. Integration over $j\in(1,2)$ variables gives the orders between $13$ and $14$. With the duality $s\leftrightarrow d-s$ all pairs with $\min(s,d-s)\le14$ follow.
```

## 8. Novelty

*Inside the project:* new for 13 < min(s,d−s) ≤ 14 (partly known before from [A3], [A4] for d ≤ 115). *Literature:* new as far as I can tell. Searched: two sets of queries (web; arXiv: Riesz transform with Wolff energy, with rectifiability in codimension > 1, three-point forms). The question for non-integer s ∈ (1,d−1) is called open in the sources that I saw; for integers only the AD-regular case is solved in higher codimension (the preprint quoted on the sheet N046). The use of additional variables for positive definite functions is classical (Matheron); [A] has this credit.

## 9. Files (`code_audit_A5/`)

`aud1_exact.py` (Proposition 5.1), `aud2_certificate.py` (certificate (iii)), `aud3_quadrature.py` (kernel against (2.1), (2.2)), `aud4_negative.py` (260-digit check of the quadrature; negative multipliers of B₀), `aud5_ranges.py` (pairs), `aud6_dimension.py` (formula (2.a)); outputs in the files `.txt`. Only the first two belong to a proof.
