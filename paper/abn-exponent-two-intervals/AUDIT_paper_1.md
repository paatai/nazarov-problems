Curated by Paata Ivanisvili

# Paper audit 1: `abn-exponent-two-intervals` (N131, partial result)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 3, cosmetic 8. All statements are true as printed, with their hypotheses and constants. The proofs are correct, given the quoted theorems of [SI] and [N93]; one sentence is false in a trivial case and two reasons are too short (corrections 1 to 3). The certificate proves what the text says.

- `main.tex` md5 36ded7e64548f58e32abcaa5cb68e94f (version 0.21, 16 pages). Start: Thursday 31 December 2026, 4:22 AM PT. End: 4:49 AM PT. **Status: FINAL.** Automated reader, not a referee.
- I read the whole paper line by line and derived every step myself. Two helpers read Sections 2 to 4 and Sections 5 to 7 with the program a second time, independently of me and of each other; they found no gap either. The corrections in Section 6 come from their readings; I checked each of them.
- Not read: `internal_reading_1.md`, `internal_reading_2.md` and the report of auditor 2.

## 1. Statements

| Statement | Verdict | Corrections |
|---|---|---|
| Section 2: (2.1)–(2.4), (M1)–(M3), Lemmas 2.3, 2.4 | VALID | 4 |
| Lemma 2.5 | VALID (one reason in the proof completed) | 2 |
| Lemma 3.1, Theorem 1.2 | VALID | – |
| Lemma 4.1 | VALID | 5 |
| Lemma 4.2 | VALID (one reason in the proof added) | 1 |
| Lemmas 4.3, 4.5, 4.6, Proposition 4.7, Theorems 4.8 and 1.3, Remarks 4.4, 4.9 | VALID | 6 |
| Lemma 5.1, Propositions 5.2 to 5.6 | VALID | 7, 8, 9 |
| Lemma 6.1 (computer-assisted for 1/10 ≤ q ≤ 1/2), Lemma 6.2 | VALID | 10 |
| Lemma 6.3 | statement VALID, proof VALID WITH FIX (one sentence) | 3 |
| Proposition 6.4 (computer-assisted) | VALID | 11 (description of the program) |
| Proposition 6.5 | VALID | – |
| Theorem 1.1 (Section 7) | VALID, with [SI, Theorems 1.3(c), 1.4, 1.5] | – |
| Abstract, Section 1 | every sentence follows from the theorems or from the quoted papers | – |

## 2. The nine places of STATUS.md

1. **Section 3:** correct. |Φ| ≤ CtM_t with C depending on h, ρ, θ; the factor e^{πtgρ} in N_t is exactly what is needed below the level −g|Im z|; the limits are taken in the right order (first t, then h, ρ, θ), and C_1 comes from Lemma 2.4 and does not depend on h.
2. **Lemmas 2.4, 2.5:** correct. φ ≠ 0 is used only in Proposition 5.3, where G = Σ_1 is an interval.
3. **Lemma 4.2:** correct, and no circle with Lemma 4.1(c), which should be said (correction 1): only the differentiable dependence of θ_E on the end points is used, and this is the first half of the proof of (c).
4. **Lemma 4.3:** correct; the norm of 𝒦 is less than 1 because A and B are compact and have a positive distance; the last step (gap closed) uses (M3).
5. **Lemma 4.5:** correct; the argument with s = max d_j/v_j needs only the signs of B and Bv > 0.
6. **Theorem 4.8:** correct; 4η is the length of the image of the half-circle of radius η, and the other slits only decrease the harmonic measure.
7. **Lemma 6.2:** correct; V ≤ log(8τ+4) on the gap and Λ ≥ log(8τ+4).
8. **Lemma 6.3 and the program:** the inequalities (6.4) imply (5.7) for all d < k/(1+k) with one D, and the program verifies (6.4) or the stronger forms named in the text. I followed every factor to its corner and found no hole in the ranges. One sentence in the proof of Lemma 6.3 has to be changed (correction 3).
9. **Proposition 6.5:** all constants are right (table in 3.5); U(ξ) > 1/2 is used only to place ξ near the centre of Σ_1.

## 3. Proofs

### 3.1 Section 2: correct

| Place | What I derived | Result |
|---|---|---|
| (2.1)–(2.3) | δ = 1−‖P_ΣP_E‖², 1/C = 1−‖P_ΣP_E‖ (smallest eigenvalue of a sum of two projections), so 1/C ≤ δ ≤ 2/C; A(E,Σ) = A(Σ,−E) by scaling, then complex conjugation | correct |
| (M1)–(M3) | (2.4): the difference is bounded, harmonic, 0 on ℝ∖G° | correct |
| Lemma 2.4 | log n subharmonic, n ≤ 1 on (x−h/2,x+h/2), harmonic measure C\|z−x\|/h, so log n ≤ Cht for \|z−x\| ≤ h²; mean value 4/(πh⁴)·2h²·e^{2Cht}; Cauchy: \|f'\| ≤ Ch^{−3}e^{Cht} | correct (h^{−4} is generous) |
| Lemma 2.5 | density of harmonic measure of ℂ∖J; d ≥ ρ, \|J\| ≥ ρ; the average over r of dist^{−1/2} is bounded; Jensen; affine maps for an interval G, uniform convergence of H_G[φ∘ς_r] | correct; φ ≠ 0 only for intervals, as stated (the reason for the uniform convergence is too short: correction 2) |

### 3.2 Section 3, Theorem 1.2: correct

| Place | What I derived | Result |
|---|---|---|
| λ = 4ρ/(3π), ∫Kφ = ∫φ | convolution with a probability measure | correct |
| Lemma 3.1(a) | v_± ≤ P[b_±]+s_±\|Im z\|, mean over the disc | correct |
| Cauchy integral | jump ψ; \|∫_I ds/(s−z)\| ≤ log 3+π in D; near x: 2C, away from x: 4M_t(Ct+C); so \|Φ\| ≤ CtM_t, C_2 depends on h, ρ, θ only | correct |
| two half-discs | exponents −(g+s_±)\|Im z\|+s_±\|Im z\| = −g\|Im z\|; Φ is below this level because N_t contains e^{πtgρ}; q(x_0) ≤ ½Ky−gλ+log 2/(πt), q(x_0) ≥ ½y−log 2/(πt) | correct; 4 log 2/π = 0.883 < 1 |
| (3.2), U | y = 0 outside G_{2ρ}∪Z; \|U\| ≤ \|G_{3ρ}\|+\|Z\|; H_G[u_U] = u_U−u_G | correct |
| limits | (1/(2πt))·2 log N_t → C_1h/π+gρ; first t → ∞, then h, ρ, θ → 0; C_1 is the constant of Lemma 2.4 and depends on E, Σ only | correct |

### 3.3 Section 4, Theorems 1.3 and 4.8: correct

| Place | What I derived | Result |
|---|---|---|
| Lemma 4.1(a)–(d) | (θ')² = Q/R_E, deg Q = 2N, double zero in every component; injectivity of the differential from Lemma 4.2, which uses only the differentiable dependence on the end points (first half of (c)): no circle; (d): two comparisons of harmonic measures at iy, y → ∞ | correct |
| Lemma 4.2 | q = θ̇/θ' real on ℝ, q → −ṗ at an end point (this needs ṗ_i = 0), residue −ḣ_i/κ_i at ξ_i, q → 0 at ∞ | correct (say why θ̇ exists: correction 1) |
| Lemma 4.3 | Laplacian of P[φ]: (2/π)∫φ(y)(s−y)^{−2}dy, of g_A: −2πδ, hence (4.4); kernels grow if the gap shrinks; w'−w ≥ 𝒦ⁿ(w'−w) → 0, because ω_A(x,B) < 1 on the compact set A | correct |
| Lemma 4.5 | zeros and poles of (Θ')²: 2N+4 poles, a zero of order 4 at ∞, so exactly one double zero in every M_j; B_ij < 0 by the change of sign with integral 0; Bv > 0 from p; s ≥ 0 gives r_i ≥ 0, a contradiction | correct |
| Lemma 4.6 | half of the left side is cos α/cos δ−r tan α cos δ; δ ≥ 0: the printed lower bound; δ < 0: F concave, F(0) = 0 (ϖ is the larger root), Λ(r_1) = (1−sin α)(1−s sin α)/(cos α cos δ') | correct |
| Proposition 4.7 | velocities 1/(κ(p−x)); X_M(x) ≤ X_{M_c}(x) since T preserves measure and s ≤ Ts < x; κ ≤ X_M A_1^{−1/2} | correct |
| Theorem 4.8 | omitted slits; ℱ continuous at the start of a slit: old lengths change by at most the length of the new component, and this is at most 4η (half-disc, z+η²/z); ℱ' ≥ dL/dη−2a(g/L) ≥ 0 | correct |
| Remark 4.9 | X = 1/a(D) for an interval of length 1 at the distance D | correct |

### 3.4 Section 5: correct

| Place | What I derived | Result |
|---|---|---|
| "exponent at most b", Y | the constants in (5.2) depend on E, Σ, ε only; A ≤ b from the second form of (2.1) | correct (used only in this way) |
| Lemma 5.1, Proposition 5.2 | Z = \|g\|²−2Re(g h̄)+2Σ_{i<j}Re(g_i ḡ_j); type of \|g_i\|² at most 2πt\|I_i\|; ∫_{ℝ∖Σ}\|g\|² = ℰ/t ≤ ℰ; Lemma 2.5 with φ = 0 | correct |
| Proposition 5.3 | ϱ monotone from tξ in both directions, because l is; ∫\|f̂\|²ϱ ≤ (1+q)ℰ_t; w has the integral ≤ 1/t; Theorem 2.2 after a modulation | correct |
| Proposition 5.4 | ℰ_t(F·1_E) ≤ 1; spectra of Z and W in intervals of length ≤ 2tσ_1; exponent πt(Y+5ε)+2πtσ_1(m+ε); \|W(x_0)\| ≥ πtℳ((σ_j+2k)√ϑ−σ_j) > 0 | correct |
| Proposition 5.5 | (A) ½(1+k)(1−d) ≤ ½; (B) exactly ½; (C) y = cot(φ/2), T ↦ \|Im\| ≥ 1/ρ, H_* ≤ ½ for y → ∞ | correct |
| Proposition 5.6 | γ is monotone on both sides, so I and R contain all components in their hulls; \|I\| ≤ 1+2D, \|hull R\| < \|E∖I\|+w = ℓ; gaps x_0–y_1, x_0–y_2 more than D, y_1–y_2 at least w/2 ≥ D; λ+λ' ≤ d/(2a(D)) | correct |

### 3.5 Sections 6 and 7: correct

| Place | What I derived | Result |
|---|---|---|
| Lemma 6.1 | y/(1+y²) = (1−s²)/(2(1+s²)); monotone in ρ, ρ² ≥ q; q ≤ 1/10: identity for the first range (checked by computer algebra), 1+s² ≤ 9s(1−s) between the roots 0.130 and 0.770, arctan √q ≥ 0.968√q (0.9685 at q = 0.1), 1.63√0.1 = 0.516 | correct |
| Lemma 6.2 | Green function of Ω by the square root map; √((R²−x²)(R²−s²)) ≤ R²−\|xs\|; V ≤ log(8R/k) = log(8τ+4) on T_0; (√(2τ+1)+√(2τ+2))² ≥ 8τ+4; symmetrization z ↦ z², decreasing in √(R²−s²); 2arcosh(R/x) | correct |
| Lemma 6.3 | d_0 = m/(1+k); for d ≥ d_0 the function 𝒵' is q+(1−q)d, both sides linear, end points d_0 and k/(1+k) with 𝒵' = Z_2 | the lemma is correct; one sentence of the proof is false if m = k and H' > ρ² (correction 3) |
| Proposition 6.4, formulas | all six quotients recomputed; the second and the third inequality of (6.4) for τ ≤ 1 follow from the printed forms, because Z_2 ≥ H' ≥ ℓn' | correct |
| Proposition 6.4, program | every factor is taken at the right corner (ρ, A(ρ), β, n_1, U(sR), U_*, Λ, 1/(2τ+1), τ/ρ, ρ²); H' is a constant on the box; the ranges of τ and D are those of the text; q_0 ≤ 1/100 only leads to bisection | correct |
| Proposition 6.5 | Step 2: 0.1022 ≥ 0.1; Step 3: 0.2002+0.03 ≤ 0.24, a(D) ≥ 1.973√D, e_0 ≤ 0.803k/√c, τc^{3/2} ≥ 27 (equality at τ = 1000); Step 4: 0.02237√q, at most 0.00026 to the left, y ≥ 0.9988, 0.5534√q, 0.26·0.55·0.7 = 0.1001; Step 5 | correct |
| Section 7 | k ≥ ½: Theorem 1.2 gives ½(1−q+q/(2k)); C(E,Σ) = C(Σ,−E) | correct |

## 4. Certificate and own tests (`paper_audit_two_intervals_1_code/`; evidence only, except for the certificate)

| Test | Result | Control |
|---|---|---|
| `cert_FI.py`, run again | CERTIFIED, the same numbers of boxes (10597, 104, 425) | – |
| (6.4) and (5.7) from the formulas of the text on 60 000 random points, (5.7) also with the exact H_* | smallest relative margin 0.047 at q = 0.244, k = 0.492 | n enlarged by 12 percent: violated |
| constants of Section 6.3 for 10³ ≤ τ ≤ 10⁹ | all margins positive (Step 2: 0.0022, Step 3: 0.010, Step 5: 0.043) | – |
| Theorems 1.3, 4.8, Lemmas 4.3, 4.5 on 4000 random unions with 2 to 5 components (own program for u_E) | no violation; smallest slack 6·10⁻⁸ in Theorem 4.8 | a replaced by 1: violated by 0.39 |
| Lemma 4.6, 200 000 random parameters | difference ≥ 6·10⁻⁷ | 1.02a in place of a: violated |
| Theorems 1.1, 1.2 directly: −log(1−λ_max)/(2πt) for 260 random pairs, t = 3, 5, 7 | always below the value for two intervals of the same lengths | – |
| Lemma 6.2 against the exact Martin function of two intervals, 10⁻¹ ≤ τ ≤ 10⁵ | n ≤ n_1 and the bound with arcosh hold (smallest slack 4·10⁻⁵) | factor 1.6: violated |
| *Second readers (their programs; rerun by me with the same result, except the adversarial search itself and the last row)* | | |
| the inequalities (6.4) and (6.3) with own interval arithmetic, once with FLINT, once without it (doubles with outward rounding) | true on all ranges with the printed D | n' enlarged by 10 percent: fails |
| mutated copies of `cert_FI.py` | about 5 percent room in n' | n_1·1.1, no n_2, β = 1, D = 0.1 for large τ: NOT CERTIFIED |
| Lemma 3.1(b) with explicit f_± that cancel on an interval, 700 bits | the inequality holds; min t(Ky−y) is 1.0000 to 1.0011 times 2tgλ, so the main term is the right one (N_t was replaced by 80 sup_S\|f\|·e^{πtgρ}; the bound for Φ itself was only derived) | – |
| Lemma 4.2 by finite differences; Lemma 4.5, all signs, 400 sets; Proposition 4.7, 3000 sets | error 3·10⁻⁶; all signs right; quotient to 2a(g/L) at least 1+9·10⁻⁷, in an adversarial search at least 1+4·10⁻⁹ (40 digits) | κ wrong by 1 percent: error 3·10⁻² |
| Propositions 5.2 to 5.4 and A ≤ 1/2 for 767 pairs in 330-bit arithmetic, t = 8, 16 | no contradiction: 5.2(a), 5.4 and A ≤ 1/2 with room, 5.2(b) and 5.3 up to 0.011 and 0.003 in the exponent, less than one factor t | – |

## 5. Quotations, introduction, form

- **[SI]** (`paper/abn-short-intervals`, final, md5 e050b783…): Lemma 2.1, Theorems 1.3(c), 1.4, 1.5(a), (b), Lemma 5.1(b) and its proof: hypotheses and constants agree. The hypothesis of Theorem 2.1 is κ_{M,N} ≤ π for all M, and ≥ is clear from two intervals.
- **[Iv]** (8 log 2, one interval, the passage of Nazarov with 130e^{66|E||Σ|} and π/2), **[TI]** (equal lengths; exact inequality; "open" for different lengths): as quoted. [N93] was compared through the quotation in [Iv].
- **[PS]** (sheet N131): the bound for the gaps, (ii) there, is better than Theorem 1.2 for all lengths and distances (checked in high precision for 40 000 pairs); the reduction to finite unions is stated there.
- **[DS1, Theorem 10]** (page 920 f., opened): n intervals of equal length, distances tending to infinity: as quoted. Bibliographic data of [AB], [BLM], [DS1], [EY], [Fuc], [Joh] agree with Crossref, [AS] with arXiv.
- The example in Section 1.3 is right: for q = 2/5 and k → 0 we have 𝒵(d) → 0.4527 and n → 0.4899.
- First page, `pdfauthor`, sentence on the generation of the proofs: as required. No names of companies or products elsewhere, no e-mail addresses; 13 references, all cited. Own build: 16 pages, no warnings, the same text as `main.pdf`. With all corrections of Section 6: 17 pages, no warnings, all 67 numbers unchanged.

## 6. Necessary changes

**1** (minor). Section 4.1, proof of Lemma 4.2, line 311. The proof uses that θ (and S) is differentiable in η, without a reason. This is shown in the first half of the proof of Lemma 4.1(c), but the second half of that proof quotes Lemma 4.2. There is no circle; the reader should be told so.

Old:

```latex
Let $\theta=\theta_{E(\eta)}$ and $q=\dot\theta/\theta'$ in $\C_+$, at $\eta=\eta_0$.
```

New:

```latex
Let $\theta=\theta_{E(\eta)}$ and $q=\dot\theta/\theta'$ in $\C_+$, at $\eta=\eta_0$. The derivative $\dot\theta$ exists, because the $\xi_i$ and the $p_i$ are real-analytic functions of the end points; this part of the proof of Lemma~\ref{l:comb}(c) does not use the present lemma.
```

**2** (minor). Section 2.4, end of the proof of Lemma 2.5, line 197. "Bounded and continuous" is not a sufficient reason for the uniform convergence: ς_r(y)−y is unbounded in y, so φ∘ς_r tends to φ only uniformly on bounded sets. One also needs that far points have a small harmonic measure, uniformly in x. This is true.

Old:

```latex
Since $\varphi$ is bounded and continuous, $H_G[\varphi\circ\varsigma_r]\to H_G\varphi$ uniformly on $[p,q]$ as $r\to0$, and $H_G\varphi$ is continuous on $[p,q]$.
```

New:

```latex
As $r\to0$, the functions $\varphi\circ\varsigma_r$ are uniformly bounded and tend to $\varphi$ uniformly on bounded sets, and $\omega_G(x,\{\abs y>s\})\to0$ as $s\to\infty$, uniformly in $x\in[p,q]$. So $H_G[\varphi\circ\varsigma_r]\to H_G\varphi$ uniformly on $[p,q]$; moreover $H_G\varphi$ is continuous on $[p,q]$.
```

**3** (minor). Section 6.2, proof of Lemma 6.3, line 632. If m = k and H' > ρ² (for example q = 2/5 and small k), then d_0 = k/(1+k), and at this point 𝒵'(d) = H' is larger than q+(1−q)d. So the printed sentence is false in this case. The proof is not affected, because then [0,d_0] is the whole range.

Old:

```latex
On $[d_0,\frac k{1+k}]$ the function $\mathcal Z'(d)=q+(1-q)d$ is linear, so it suffices to consider the end points.
```

New:

```latex
If $m=k$, then $d_0=\frac k{1+k}$ and we are done. Otherwise $\mathcal Z'(d)=q+(1-q)d$ is linear on $[d_0,\frac k{1+k}]$, so it suffices to consider the end points.
```

**4** (cosmetic). Section 2.2, after (M3), line 145. u_G is a function on ℂ and is unbounded there; the maximum over ℝ is meant.

Old:

```latex
We put $m(G)=\max u_G$.
```

New:

```latex
We put $m(G)=\max_{\R}u_G$.
```

**5** (cosmetic). Section 4.1, proof of Lemma 4.1(b), line 297. Why the even extension is harmonic across the intervals.

Old:

```latex
is positive and harmonic in $D_E$, vanishes on $\R\setminus E^\circ$, and differs from $\abs{\im z}$ by a bounded function.
```

New:

```latex
is positive and harmonic in $D_E$ (on each component of $E^\circ$ the real part of $\theta$ is constant, so the normal derivative of $\im\theta$ is $0$ there), vanishes on $\R\setminus E^\circ$, and differs from $\abs{\im z}$ by a bounded function.
```

**6** (cosmetic). Lemma 4.5, line 340. P must not touch M.

Old:

```latex
let $P$ be a compact interval on the right of $M$, and $E=M\cup P$.
```

New:

```latex
let $P$ be a compact interval on the right of $M$ with $P\cap M=\emptyset$, and $E=M\cup P$.
```

**7** (cosmetic). Proposition 5.2, line 466. The supremum over E∩I_i needs E∩I_i ≠ ∅; this is so in both applications.

Old:

```latex
Let $E$ be covered by disjoint intervals $I_0,\dots,I_K$ of lengths at most $\ell$, and let
```

New:

```latex
Let $E$ be covered by disjoint intervals $I_0,\dots,I_K$ of lengths at most $\ell$ that all meet $E$, and let
```

**8** (cosmetic). Proof of Proposition 5.5(C), line 544. The reason for the uniform convergence; it is used again in Proposition 6.5.

Old:

```latex
As $\varsigma\to0$ this tends to $u_{\Sigma_1}+Y\omega_{\Sigma_1}(\cdot,T)$, uniformly on $\Sigma_1$.
```

New:

```latex
As $\varsigma\to0$ this tends to $u_{\Sigma_1}+Y\omega_{\Sigma_1}(\cdot,T)$, uniformly on $\Sigma_1$, because at the points whose distance from $\Sigma_1$ is at least $k+q$ the density of $\omega_{\Sigma_1}(\xi,\cdot)$ is bounded uniformly in $\xi\in\Sigma_1$.
```

**9** (cosmetic). Proof of Proposition 5.5(C), line 544. The computation is for interior points.

Old:

```latex
So the exponent on $\Sigma_1$ is at most $\frac12$ if $Y\le H_*$.
```

New:

```latex
So the exponent on $\Sigma_1$ is at most $\frac12$ if $Y\le H_*$; at the end points of $\Sigma_1$ this follows by continuity.
```

**10** (cosmetic). Proof of Lemma 6.2, line 610. The domain is unbounded, so the behaviour of V at the boundary should be named.

Old:

```latex
By the maximum principle in $\Omega\setminus T_0$ we get
```

New:

```latex
The function $V$ is bounded and harmonic in $\Omega\setminus T_0$ and tends to $0$ at $\partial\Omega$ and at $\infty$. By the maximum principle in $\Omega\setminus T_0$ we get
```

**11** (cosmetic). Proof of Proposition 6.4, description of the program, line 658. In 1−q(1−s)+(k/2)(1+s) and 1−q+k with k = q/τ the program bounds the summands at different corners. The program is right, the description is not exact.

Old:

```latex
The other functions are built from factors that are monotone in each variable, and each factor is bounded by its value at a corner of the box.
```

New:

```latex
The other functions are built from factors and summands that are monotone in each variable, and each of these is bounded by its value at a corner of the box.
```

## 7. Optional changes

1. **After Theorem 1.1:** say that C_ε is not explicit, because the reduction to finite unions uses compactness.
2. **After Theorem 1.2:** print the better bound of the sheet, κ(E,Σ) ≤ [π(σ_1−σ_2)+2((g+σ_1)(g+σ_2))^{1/2} log cot(πg/(4(g+σ_2)))]|E|; it takes one line and tells the reader what "better" means.
3. **Lemma 4.1(a):** name the branch: "where R_E^{1/2} is asymptotic to z^N at ∞ in ℂ_+".
4. **Proposition 6.4:** give the smallest relative margin of the inequalities (6.4), about 0.047 (near q = 0.24, k = 0.49), so that one sees that they are not tight.

## 8. Not checked

The proofs of the theorems quoted from [SI], [Iv], [TI] and [N93] (final papers of the project, or published). Not opened: [EY], [Ran], [Fuc], [BLM], [AB]; [AS] only by its title. The sheet N131 was compared only where the paper quotes it.
