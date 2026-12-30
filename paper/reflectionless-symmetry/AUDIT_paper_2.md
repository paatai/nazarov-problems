Curated by Paata Ivanisvili

# Paper audit 2: `paper/reflectionless-symmetry` (N060)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. Five necessary changes, all minor: two wrong credits in Section 1.5, one missing hypothesis in a definition, two imprecise sentences. All theorems, propositions, corollaries and lemmas are correct; every proof was derived again. **Theorem 1.10 is correct and should stay**: derived line by line, and tested numerically in d = 3 (evidence, not part of the proof).

`main.tex` md5 4b4a66f6d194510c1899e9e903b394da (24 pages), commit 896aada30; unchanged at 98c3d12d7. Start: Wednesday 30 December 2026, 2:49 AM PT. End: Wednesday 30 December 2026, 3:20 AM PT. The report of the first auditor was not opened.

## 1. Object

Branch `cursor/nazarov-48h-hunt-3ca5`, commit 896aada30. `main.tex` md5 4b4a66f6d194510c1899e9e903b394da (1029 lines), `main.pdf` md5 309d5b6b994c53010b78ec59405fc7e5 (24 pages). The report of the first auditor was not opened.

## 2. All statements

| Statement | Result |
|---|---|
| Theorem 1.1 (a), (b) | VALID |
| Corollary 1.2; Proposition 1.3 and the sentence after it | VALID |
| Theorem 1.4 and the sentences after it | VALID |
| Proposition 1.5 | VALID |
| Theorem 1.7 | VALID |
| Theorem 1.8 (a), (b), (c) | VALID |
| Sentence after Theorem 1.8 on ordered masses | VALID WITH FIX (change 5) |
| Corollary 1.9 (a), (b) and the two sentences after it | VALID |
| Theorem 1.10 | VALID (Section 3.6) |
| Lemmas 3.1–3.3, 4.1, 4.2, 5.1, 6.1–6.3, 7.1, 7.2, 8.1, 8.2 | VALID |
| Lemmas 9.1–9.6 | VALID; the definition before Lemma 9.4 needs change 2 |
| Lemmas 10.1–10.5 | VALID |
| Remarks 11.1, 11.3 | correct |
| Remark 11.2 | VALID WITH FIX (change 4) |
| Credits in Section 1.5 | two are wrong (changes 1, 3), the others correct |

## 3. Proofs, section by section (own derivations)

### 3.1 Sections 2–4

| Place | What I derived | Result |
|---|---|---|
| Section 2 | antisymmetrization, \|K(x−y)−K(x)\| ≤ Cϱ\|x\|^{−s−1}, (2.2) | correct |
| Lemma 3.1 | f_j = ((s−1)/2)_j(β/2)_j/((d/2)_j j!) ≈ j^{β−2}; P = −r∂_rU/(s−1); D ≈ M^{1−s}z²(1−z)^{−1−β}; singularity (1−z)^{1−β} of f, parameters difference d−s | correct |
| Lemma 3.2 | covariance under O(d), Σ_iΛ(g_i)_i = −W(H), the averaged field is H(\|x\|)x/\|x\| | correct |
| (3.6)–(3.8) | bracket, same element of S, E and Π | correct |
| Lemma 3.3(a) | jump case; right and left ramps; e_n ≤ C a_n(1+Σ2^{iβ}a_{i−1}); Σ2^{iβ}a_ib_i ≤ CΠ(κ); choice of the subsequence, dominated convergence | correct |
| Lemma 3.3(b) | F(m) = χ([m,m_1]), χ carried by the cuts, bound 2E(m_1) | correct |
| Lemma 4.1 | choice of r_1, (4.1); subtraction of two cuts gives (4.2); mean over v; rΓ' = (s+1)r^{s+1}a | correct |
| Lemma 4.2 | regular cuts, all four estimates | correct |

### 3.2 Sections 5–7

| Place | What I derived | Result |
|---|---|---|
| Lemma 5.1 | J(Q_0) < ∞, Helly, Fatou; splitting an interval of constancy lowers J by c ε^{1−β}; first variation, λ = 1 | correct |
| Existence, bounds | scaling λ_n = Q_n(m_0)^{s+1}; A_n(κ) ≤ ε_L; geometric decay of B_n(κ_i) | correct |
| Existence, limit | (5.2), pairs with small labels, tail; no atoms merge by Π_n ≤ E_n | correct |
| Lemma 6.1 | cuts between κ_l/2 and κ_l; long elements by Lemma 4.2(d) | correct |
| Lemma 6.2(a) | pair identity (6.1), D(b,ae^{−t}) = e^{(s−1)t}D(a,be^t), no crossing of 1; bound (6.3) in all three cases; X(κ) ≤ C_*(E_1(κ)+∫_0^κQ_1²) | correct; one sharp cut-off suffices |
| Lemma 6.2(b) | exchange of the roles, e^{−(s−1)η}B_1 = B_2, κQ_1² ≤ CB_1/A_1 | correct |
| Barriers, Lemma 6.3 | monotonicity of Q̃; ε_i = dg/d log r; O(ε\|τ\|^{1−β}); signs for r_j > 2R in both cases; T^- | correct |
| Uniqueness | order k, ε; Step 2 with m_1 = ∞ | correct |
| Corollary 1.2, Proposition 1.3 | ν((x−2δ,x)) = o(δ^β); (6.6) for two cuts; Φ strictly decreasing | correct |
| Lemma 7.1, Lemma 7.2, Theorem 1.4 | integration over z needs s−1 > d−ℓ; axis; the orbits of the closed group coincide with those of both groups | correct |

### 3.3 Section 8 (Proposition 1.5, Theorem 1.7)

| Place | What I derived | Result |
|---|---|---|
| Proposition 1.5 | far pairs O(\|ε\|\|y\|^{−s−1}) by ∫X dμ = 0; Δ'_X(0) = (s−1)Σ_i⟨R(X_iμ),1⟩_i | correct |
| Lemma 8.1 | positive definite kernel, η^− ≤ μ; separation of (0,0,−1) from a convex cone; λ > 0; means and lower semicontinuity | correct |
| Section 8.3, continuity, extension | continuity principle; a = s−d; weak form (8.1) | correct |
| Growth | \|Ṽ\| is a subsolution; ∫_{B_{2R}}\|y\|^a\|X−z\|^{1−s} ≤ CR²; all terms o(R²) by dominated convergence | correct |
| (1)–(4), convexity | signs on supp μ and supp μ^h; w^- is a subsolution; C\|h\|²R^{−2}m(2R) → 0 | correct |
| Bounded density, C¹ | −(−Δ)^σ on second differences, σ ∈ (½,1) | correct |
| Lemma 8.2 | k < 0 on e^⊥ and at 0, k(z) ≤ −c_0(1+\|z\|)^{−s−1} near e^⊥; scaling R^{−s−1} | correct |
| Theorem 1.7 | f_i ≥ 0; Lemmas 25.2(ii),(iv), 25.4–25.6 of [RP] opened: hypotheses satisfied; g(−t) = c't^{1−β/2}, V−ℓ = c''t^{2−β/2} | correct |

### 3.4 Section 9 (Lemmas 9.1–9.6)

| Place | What I derived | Result |
|---|---|---|
| Lemma 9.1 | 2c' = π^{n/2}/Γ((s+1)/2), exponent (β−1)/2, K_h by i∇_ξ, sign of q; AM–GM constant 2·32^{−1/2} = 0.354 ≥ 1/3; radii \|t\|/4, r/4 for Cauchy's estimates; also c_1 = c_2/(1+β) | correct |
| Lemma 9.2 | degree p: \|𝔪\| = \|z\|^{−s−p}, odd main part, bound C(p+1)∏\|M_i\| m^β uniformly in δ (uses s < d); A¹-bound (p+2)²2^{p/2}; linear parts; factor k^β | correct |
| Lemma 9.3 | multipliers ∂_t^{l+1}q/l!; ratio 1/8; M = 0 only for K_v; linear parts, derivative in k | correct |
| Definition of a layered measure | E_jj is said to exist "by Lemma 9.2", but this lemma needs k‖h_j‖_1 < ¼, which the definition does not require | minor, change 2 |
| Lemma 9.4 | K^δ is a gradient; tail by s > n; error O(\|x−x'\|^{1−s}) uniformly in δ, integrable since s < d | correct |
| Lemma 9.5 | Λ(f) = −∫f 𝖲 dμ, both terms; difference 𝖲(Y)−𝖲(Y') converges absolutely at infinity; (2.2) | correct |
| Lemma 9.6 | \|v·∇c\| = \|v_l\| > \|v·∇ζ\|; 𝖠e_l tangent; the mean gives v_d = 0 | correct |

### 3.5 Section 10 (Theorem 1.8, Corollary 1.9)

| Place | What I derived | Result |
|---|---|---|
| Lemma 10.1 | ℰ(a) = π^{−1}∫\|â\|²Ψ; Ψ ≥ c\|τ\|^β on [−π,π]; ∫\|τ\|^{−β} < ∞ | correct |
| Lemma 10.2 | symmetrized form, factor w_iw_j\|φ'(p_i−p_j)\|; Lax–Milgram | correct |
| Lemma 10.3(a) | decomposition F^{(0)}+F^{(1)}+F^{(2)}; F^{(0)} is summable over j only because Σω_i = −w_*, with the weight 1+\|i\| of 𝒜; terms of degree l ≥ 2 in ℓ¹ | correct |
| Lemma 10.3(b) | triangular derivative at 0, constants independent of w_* | correct |
| Lemma 10.4 | own fields and other fields in ℓ¹(J;A¹); N_j bounded in A¹; means of T_j vanish by oddness; T_j = 0; uniform limit of the sums over J_I | correct |
| Linearization | n_j(r) = w_jc_1r^{1+β} − S_j; V-row; factor k from Δ^{−1}div | correct |
| Lemma 10.5 | w_*^{−1} ≤ Cr_0²; ‖𝖱𝖣^{−1}‖ ≤ Cr²e^{−0.15r}; ‖𝖫'^{−1}‖ ≤ Cr³; G−n_*, G'−n_*' = O(e^{−0.2r}); √2·0.95 = 1.3435 > 1.3; (10.1) gives the isomorphism ℓ¹(A^{2+β})×ℓ¹(A^{1+β}) → ℓ¹(A¹)×ℓ¹(A²) for \|M\| > 1; 𝗅(𝖫'_kx_0) = G'(k_*) | correct |
| Theorem 1.8(a),(b) | Φ, derivative in (k,z), choice of α_0, Ω | correct |
| Theorem 1.8(c) | shift by π in all variables; −𝗌z ∈ 𝒳_0; isometries map layers to layers, light layer to light layer; a reversal would give ω_0 = ω'_1, but \|ω_0\| > ¾w_* and \|ω'_1\| < ¼w_*; Fourier coefficients of smallest frequency | correct |
| Corollary 1.9(a) | ω(q) ∈ Ω; uniform boundedness for the difference quotients; γ_mL_m(r) bounded in m for fixed r; Baire | correct |
| Corollary 1.9(b) | \|y_i\| → ∞ would give a limit outside 𝒲; x_i modulo periods; first countable quotient; closed image | correct |

### 3.6 Theorem 1.10 (equal layers in every dimension): correct, keep it

Derived line by line.

1. *Symmetries.* With x' = x+(π/k)𝐞 and h(θ+π𝐞) = −h(θ) the point (x, j+(−1)^jh(kx)) goes under (x,y) ↦ (x',−y) to the layer −j, under (x,y) ↦ (x',y+1) to the layer j+1. The first map fixes the layer 0; so N_0 is antiperiodic and T_0 periodic under π𝐞, and 𝖦 maps into A^1_- × A^2_+. The mean of N_0 vanishes by antiperiodicity, so no height parameter is needed.
2. *Linear part.* From Lemmas 9.2, 9.3 with t = −i, g = h, h_i = (−1)^ih: E(r) = c_1r^{1+β}+Σ_{i≠0}[φ'(i)−(−1)^i∂_t²q(r,i)]. The mixed terms Σ_{i≠0}∂_tq(r,−i)σ_M and Σ_{i≠0}(−1)^i∂_tq(r,−i)h_M vanish by oddness.
3. *Reduction to n = 1.* q, φ and c_1r^{1+β} = lim_{t→0}(φ'(t)−∂_t²q(r,t)) (dominated by C(1−cos ξ·z)|z|^{−s−1}; I also get c_1 = c_2/(1+β) directly) depend on n, s only through β and the common factor c'. With φ_ξ'' = −∂_t²q the function is E(·,π) of [UL, (4.3)] with the exponent 1+β there.
4. *Proposition 4.2(ii) of [UL], own derivation.* The Fourier transform of −∂_t²q(r,·) is −Cτ²(r²+τ²)^{−(1−β/2)}; hence E'(r) = C(2−β)rΣ_mτ_m²(r²+τ_m²)^{−(2−β/2)} > 0 with τ_m = (2m+1)π; E(0+) = 2Σ_{i odd}φ'(i) < 0; E(r) = c_1r^{1+β}+O(1).
5. *Bifurcation.* In A_- the sum ΣM_i is odd, so |M| ≥ 1, with |M| = 1 only for multiples of c. E(k_*|M|) > 0 and ≈ |M|^{1+β} for |M| > 1; the second multiplier is ≈ r^{β−1}. So the kernel is ℝ(c,0), the range has codimension 1, transversality is E'(k_*) ≠ 0.
6. *Conclusion.* T_0 is a gradient (Lemma 9.4), has mean 0 and divergence 0; the other layers by the second symmetry; the change of the order of summation costs O(I^{−β}). Lemmas 9.5, 9.6 apply.

*Numerical test in d = 3* (`n060_check_equal_layers_d3.py`, next to this report; heat representation of K, Newton's method for h, σ, k with modes up to degree D). Linear part: N_0/(εc), ε = 10^{−3}, agrees with E(k) up to a relative error of 2·10^{−5} for two values of k. For s = 2.5, α = 0.05: k_* = 1.858247, k(α) = 1.874828; the maximum of the full field (T_0,N_0) on 21 points is 3.0e−3, 3.0e−5, 4.3e−7, 6.8e−9 for D = 3, 5, 7, 9, while it is 1.3e−1 for (k_*,αc,0). The solution has σ = O(α²) and higher modes of h of size O(α³). For s = 2.25 (k_* = 2.163564) and s = 2.75 (k_* = 1.407392), α = 0.03, D = 7 the field is below 1e−8. So the theorem is confirmed where it is new.

## 4. References and credits

Originals opened today: the arXiv versions of [BCLR], [BKK], [CFSW], [CRS], [CSS], [CS], [CDM], [Ce], [HWe], [JNRT], [MNT]; of [HW] the page with the theorem on the Hilbert cube; the companion papers [OM], [RP], [UL]. Volume, year and pages of the journal papers were compared with Crossref: all correct. Not opened: [CR], [FKS], [La], [LC], [Se] (for [LC], [Se] the data agree with the list of references in [Ce]). All 20 entries are cited.

| Entry | Used for | Result |
|---|---|---|
| [JNRT] §3.5, §5 | definition; three examples; quotation "remains an interesting open problem" | verbatim correct, both places correct (arXiv:1602.02821v2) |
| [OM] Theorem 1.3, Corollary 1.4 | class (P) | correct |
| [RP] Theorem I, Theorem CF, Section 25 | half-space measures, Section 8, Remark 11.2 | correct; Remark 11.2 should say that the growth condition concerns the field minus its value on the support (change 4) |
| [RP] for concentric spheres (Section 1.5) | "exactly one ratio of the radii for each ratio of the masses" | **reversed**: [RP, Theorem N(ii)] proves exactly one ratio of the masses for each ratio of the radii; the monotonicity of κ_* needed for the converse is only numerical there (change 1) |
| [UL] Theorem 1.1, Proposition 4.2(ii), Section 6, crossing hyperplanes | Theorem 1.10, Corollary 1.9(a), Remark 11.1 | correct |
| [BCLR] | "For finitely many shells … equilibria on concentric spheres" | **wrong**: the paper treats one spherical shell (Definition 1, Lemma 2, Theorems 3–9). Finitely many shells: Balagué Guardia, Barbaro, Carrillo, Volkin, SIAM J. Appl. Dyn. Syst. 19 (2020), 2628–2657, Section 5 (opened) (change 3) |
| [CDM] | local minimizers with compact support | correct (Section 3.3 there, the case of a repulsion more singular than Newtonian, assumes compact support) |
| [CRS] | convex global solutions, growth less than quadratic | correct (Theorem 4.1, growth R^{1+s+α}, 1+s+α < 2) |
| [BKK] | uniform boundary Harnack principle | correct (Theorem 1) |
| [CFSW], [MNT] | bifurcation from bands; infinitely many parallel slabs, several directions | correct; [MNT] uses the same class of functions (even in each variable, invariant under permutations) |
| [LC], [Se], [Ce] | hypersurfaces with constant principal curvatures | correct; [Ce] names Somigliana (1919) as the first for d = 3 |
| [HW] Chapters IV, VII | Hilbert cube; topological and Hausdorff dimension | correct: Chapter IV, §6, A) is "The Hilbert-cube is not the countable sum of finite-dimensional spaces"; Chapter VII is "Dimension and measure" |
| [CS], [CSS] | fundamental solution \|X\|^{1−s} of the weighted operator; convexity by the extension | correct: [CS, Section 2.2]; [CSS] has the bound of the second derivatives from below (Lemma 4.1) and convex limits (Section 6), the paper uses the same idea at infinity |
| [HWe] | defect modes | correct |

## 5. Numbers and code

The paper has no code and only the constants inside the proofs; recomputed: 2·32^{−1/2} = 0.354 ≥ 1/3 (Lemma 9.1), ratio 1/8 (Lemma 9.3), 0.45/3 = 0.15, √2·0.95 = 1.3435 > 1.3 (Lemma 10.5), c_1 = c_2/(1+β), and the exponents in all scaling estimates. My value k_* = 1.858247 for s−d = −½ in d = 3 agrees with ξ_0 = 1.8582 in [UL, Remark 8.1] (d = 2), as the reduction to n = 1 predicts. The formula for E' in Section 3.6, item 4, agrees with difference quotients of E to 8 digits for β = 0.25, 0.5, 0.75. Program: `n060_check_equal_layers_d3.py`, md5 153eb37396bf1c95ba7b39675b16dc23, one minute.

## 6. Language and form

First page and `pdfauthor`: "Curated by Paata Ivanisvili". The required sentence on the generation of the proofs is there. No e-mail address, no other names of companies or products. Own build (three runs): 24 pages, text identical with the published PDF, no undefined reference, no overfull box; three harmless hyperref warnings (optional item O1). The numbers of the statements agree with `STATUS.md`. No spelling mistake found. MSC codes and key words fit.

## 7. Necessary changes (tested together: every old text occurs once; 24 pages, no undefined reference, no overfull box; the three old hyperref warnings disappear with O1)

**1. Section 1.5, minor (credit reversed).** [RP, Theorem N(ii)] proves: for each ratio λ of the radii there is exactly one exponent κ_*(λ), that is, exactly one ratio of the masses. The converse is not proved there; [RP] says that the monotonicity of κ_* is only numerical.

Old (line 184):

```latex
For one special family of concentric spheres, with masses that form a geometric sequence in both directions, it was known that there is exactly one ratio of the radii for each ratio of the masses \cite{RP}.
```

New:

```latex
For concentric spheres whose radii and masses form geometric sequences in both directions it was known that for each ratio of the radii there is exactly one ratio of the masses \cite[Theorem~N]{RP}.
```

**2. Section 9, definition of a layered measure, minor (missing hypothesis).** The existence of E_jj is taken from Lemma 9.2, which needs k‖h_j‖_1 < ¼. In the applications this holds, because the h_j are small and k is bounded.

Old (line 798):

```latex
with a common $k$ such that $w_j$, $\|h_j\|_{2+\beta}$, $\|\sigma_j\|_{1+\beta}$ are bounded, the graphs have mutual distances $\ge c>0$, and $\sup_{j\in\Z}|p_j-j|<\infty$.
```

New:

```latex
with a common $k$ such that $w_j$, $\|h_j\|_{2+\beta}$, $\|\sigma_j\|_{1+\beta}$ are bounded, $k\|h_j\|_1<\frac14$, the graphs have mutual distances $\ge c>0$, and $\sup_{j\in\Z}|p_j-j|<\infty$.
```

**3. Section 1.5 and references, minor (wrong credit).** [BCLR] treats one spherical shell only. Finitely many concentric shells are in the later paper of Balagué Guardia, Barbaro, Carrillo and Volkin.

Old (line 184):

```latex
For finitely many shells and forces that are repulsive at short and attractive at long distances, equilibria on concentric spheres were studied by Balagu\'e, Carrillo, Laurent and Raoul \cite{BCLR}.
```

New:

```latex
For forces that are repulsive at short and attractive at long distances, a single spherical shell as an equilibrium was studied by Balagu\'e, Carrillo, Laurent and Raoul \cite{BCLR}, and finitely many concentric shells by Balagu\'e Guardia, Barbaro, Carrillo and Volkin \cite{BBCV}.
```

Old (line 1008):

```latex
\bibitem{BKK} K.~Bogdan
```

New:

```latex
\bibitem{BBCV} D.~Balagu\'e Guardia, A.~Barbaro, J.~A.~Carrillo and R.~Volkin, \emph{Analysis of spherical shell solutions for the radially symmetric aggregation equation}, SIAM J. Appl. Dyn. Syst. \textbf{19} (2020), 2628--2657.
\bibitem{BKK} K.~Bogdan
```

**4. Remark 11.2, minor (precision).** In [RP, Theorem CF] the condition concerns F = field minus its value on the support. The field itself is defined only up to a constant, so "no component changes its sign" has no meaning for it.

Old (line 996):

```latex
By \cite[Theorem~CF]{RP} the two families in Theorem~\ref{thm:min} are also the only nonzero reflectionless measures whose field is continuous and satisfies a certain growth condition, for instance if it is bounded or if no component changes its sign.
```

New:

```latex
By \cite[Theorem~CF]{RP} the two families in Theorem~\ref{thm:min} are also the only nonzero reflectionless measures with a continuous field for which the field minus its value on the support satisfies a certain growth condition; it is enough that this difference is bounded, or that none of its components changes its sign \cite[Remark~25.13(c)]{RP}.
```

**5. Section 1.4, after Theorem 1.8, minor (false as it stands).** The masses 1, 1, 1, … occur for a one-sided family of parallel hyperplanes and for concentric spheres, in every class (C_ℓ). So the ordered masses determine the measure only within one class.

Old (line 165):

```latex
So the ordered masses determine a reflectionless measure among the measures with a symmetry group of codimension one, but not in general.
```

New:

```latex
So the ordered masses determine a reflectionless measure within each class of Theorem~\ref{thm:groups}, up to a dilation and, in the case (P), a translation, but not in general.
```

## 8. Optional improvements

- **O1.** Line 421, removes three hyperref warnings: `\subsection{The variation of \texorpdfstring{$\eta$}{eta}}`.
- **O2.** Theorem 1.10 without the companion paper: after "According to that proposition, … as $r\to\infty$." add: `Directly: by Poisson's formula $E'(r)=Cr\sum_{m\in\Z}\tau_m^2(r^2+\tau_m^2)^{-2+\beta/2}$ with $\tau_m=(2m+1)\pi$ and $C>0$, and $E(0+)=2\sum_{i\text{ odd}}\phi'(i)$.` (checked, Section 3.6, item 4).
- **O3.** Line 175: begin the last sentence with "By the next theorem, the equally spaced hyperplanes …", so that the reason is visible.
- **O4.** Theorem 1.8(a): "depend smoothly on (ω,α)" is what the proof gives, and what the sheet says.
- **O5.** The letter 𝖫 is used for the operator of Lemma 10.2 and for the matrix operator 𝖫(r) in Section 10.3, and G for a group, for G(r) and (as 𝖦) for the map; a new letter for 𝖫(r) and G(r) would help.
- **O6.** Section 1.5: the class 𝒮 of functions (even in each variable, invariant under permutations) is the one of [MNT].
- **O7.** Lemma 7.2: for d = 3 the survey [Ce] names Somigliana (1919) before Levi-Civita.
- **O8.** `STATUS.md`: item 11 can be changed to "Theorem 1.10: derived again by paper auditor 2 and tested numerically for d = 3".
- **O9.** Sections 1.1 and 1.4: say once that "without symmetry" means "without a one-parameter group of symmetries"; the measures of Theorems 1.8 and 1.10 are periodic in x and so have discrete symmetries (title and theorems are fine).

## 9. The sheet N060 (`problem.tex`, compared at commit 98c3d12d7) and the catalog

Items (38), (39), (40), the status text and "Still open (a)" were compared with the paper sentence by sentence. They say what the paper proves: classes and uniqueness (Theorems 1.1, 1.4), isolated spheres and gaps (Proposition 1.3), minimizers (Theorem 1.7), the family μ_{ω,α} and its consequences (Theorem 1.8, Corollary 1.9). "All data depend smoothly" is stronger than the theorem, but the proof gives it. Changes:

**S1 (item (38), wrong credit, as in change 3).** Old (line 200):

```latex
Equilibria of finitely many shells for attractive-repulsive forces were studied by Balagu\'e, Carrillo, Laurent and Raoul \cite{BCLR13}.
```

New:

```latex
For attractive-repulsive forces one shell as an equilibrium was studied by Balagu\'e, Carrillo, Laurent and Raoul \cite{BCLR13}, finitely many concentric shells by Balagu\'e Guardia, Barbaro, Carrillo and Volkin \cite{BBCV20}.
```

**S1, references.** Old (line 251):

```latex
\bibitem{BKK08} K.~Bogdan
```

New:

```latex
\bibitem{BBCV20} D.~Balagu\'e Guardia, A.~Barbaro, J.~A.~Carrillo, R.~Volkin, \emph{Analysis of spherical shell solutions for the radially symmetric aggregation equation}, SIAM J.\ Appl.\ Dyn.\ Syst.\ \textbf{19} (2020), no.~4, 2628--2657.
\bibitem{BKK08} K.~Bogdan
```

**S2 (item (38); the family (11) has spheres for all j ∈ ℤ, so it is not a case of w_0, w_1, …).** Old (line 198):

```latex
and then the radii are unique up to a common factor; (11) is the case of a geometric sequence.
```

New:

```latex
and then the radii are unique up to a common factor. In (11) the masses form a geometric sequence in both directions, and the spheres accumulate at the centre.
```

**S3 (after the merge).** Old (line 236):

```latex
(38)--(40): the paper with the proofs has not been audited yet.
```

New:

```latex
(38)--(40): in addition two independent audits of the paper.
```

**S4 (after the merge; version and pages to be checked).** Old (line 239):

```latex
(\texttt{paper/\allowbreak reflectionless-symmetry/\allowbreak main.pdf}, draft, not yet audited as a paper)
```

New:

```latex
(\texttt{paper/\allowbreak reflectionless-symmetry/\allowbreak main.pdf}, version~1.1, 24~pp.; paper final, passed two independent paper audits)
```

**S5 (optional).** Theorem 1.10 is not on the sheet for d ≥ 3; (37)(a) has only products with m_{d−2} there. It could be added after consequence (c) in item (40): `(d) \emph{Equal layers.} For every $d\ge2$ and $s\in(d-1,d)$ there are also reflectionless measures without a one-parameter symmetry group on the layers $y=j+(-1)^jh(kx')$, $j\in\Z$, with the same density $1+\sigma(kx')$ on each layer, and with $h$ and $\sigma$ arbitrarily small (Theorem~1.10 of the paper; for $d=2$ see (37)(a)).`

**Catalog.** `problems.yaml`, line 2243 (and `INTEGRATION.md`, line 25) has the same wrong description of the paper of Balagué, Carrillo, Laurent and Raoul: "equilibria on finitely many concentric spheres". Correct: "one spherical shell as an equilibrium for repulsive-attractive forces (related)". The remaining sentences about this paper in `problems.yaml`, `PROGRESS.md` and `LOG.md` are correct.
