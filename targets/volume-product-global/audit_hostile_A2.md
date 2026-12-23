Curated by Paata Ivanisvili

# Hostile audit of `volume-product-global`, second file: the eighth Busemann–Petty problem in high dimensions (N113)

Audited file: `constructor_A2.md`, **md5 7ceb5cd33c77326a36a8f3374988b6b3** (= [A2]), and the parts of `constructor_A.md`, md5 cfd4a173b74eff0e8b6d00b7e181d94a (= [A]), on which it rests: Lemmas 1–5, 3.1, 3.2, Theorem 2, Section 6. I read [A] completely and independently of its own audit. Audit from 11:40 PT, Tuesday 22 December 2026. First version 11:55 PT; verdicts and text of Sections 1–8 fixed at 11:58 PT (md5 d3e6a0b386a3495b8c5aa0ec381088ea), before I saw anything of another check; Section 9 added at 11:59 PT.
Read: both files, `MAIN_READY.txt`, `MAIN_READY_A2.txt`, the sheets N113 and N112 (statements and results). Sources opened: Alfonseca–Nazarov–Ryabogin–Yaskin, arXiv:2101.08384; Klartag, arXiv:2303.14938v2, Section 1; Carbery–Wright, Math. Res. Lett. 8 (2001), Theorems 7 and 8 (publisher's file). The names of the files in the target folder were listed; no `blind_*` file, no `code_blind_*` folder and no other audit was opened (for the errata section of [A] see Section 9). I had no earlier part in N112 or N113.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| [A] Lemma 1 (position), Lemmas 2, 3 (kernels, high degrees), 3.2 | **VALID** |
| [A] Lemma 4 (degree 4; S ≤ C(log n)²/n² for every K), Lemma 5 (energy inequality), Theorem 2 | **VALID** |
| [A] Section 6, Steps 1–5 (so also Theorem 1, the fifth problem) | **VALID** |
| [A2] Lemma 6 (chain of deficits), Lemma 7 (K is close to B in volume) | **VALID** |
| [A2] Section 5: (5.1), (5.2), (5.3); Lemma 8 (upper bound for h) | **VALID** |
| **[A2] Theorem 3** (eighth Busemann–Petty problem for n ≥ n₀) | **VALID** |
| Novelty of Theorem 3 | new as far as I can tell |
| Status of N113 | stays PARTIAL: 4 ≤ n < n₀ is open, and n₀ is not computed |

No mathematical fix is required. Remarks on wording: Section 5.
The hypothesis of Theorem 3 is the weak form of equation (2) in which the source poses the problem ("the surface area measure of K is absolutely continuous … and its Radon–Nikodym density is equal to the right-hand side"), so the theorem answers the question of the sheet for these n.

## 2. [A2], line by line

**Linear invariance.** For det T = 1 extend f_K and A_K as homogeneous functions of degree −(n+1) and −1. Then f_{TK}(u) = f_K(Tᵗu) (test the measure with 1-homogeneous functions; the integrand is homogeneous of degree −n) and A_{TK}(u) = A_K(Tᵗu). So f_K = cA_K^{n+1} is invariant, also in the weak sense. This is essential: it allows the position in which r_2 = 0. With a part of degree 2 the last step would fail, because E_2λ_2² ≈ 2/n and not n^{−3}.

**Lemma 6.** All four formulas are identities: V₁(K,M) = κ_nc₁EGⁿ, |K| = V₁(K,M)e^{ḡ}E_μe^w, |M°| = κ_nEGⁿ, |K°| = |M°|e^{−nḡ}E_μe^{−nw}. Minkowski's inequality gives V₁ⁿ ≥ |K|^{n−1}|M|, hence |K| ≥ e^{nḡ}(E_μe^w)ⁿ|M|; the powers of e^{ḡ} cancel in the product with |K°|. Direction: |K||K°| ≥ (E_μe^w)ⁿE_μe^{−nw}|M||M°|, that is D_K + (two terms) ≤ D_M. Correct. The normalization E_μw = 0 can be reached by a dilation of K, which adds a constant to w and changes neither G nor μ nor D_K. Each term is ≥ 0, so each is ≤ nb.

**Lemma 7.** (i) uses the Blaschke–Santaló inequality for M and E log h_M = −ḡ. (ii) E|e^{−nw}−1|e^t = Ee^t·E_μ|e^{−nw}−1|. (iii) (K°∩B)° = conv(K∪B) for origin-symmetric bodies; |K△B| = 2|K∪B|−|K|−|B|; the three volumes are estimated in the right directions, and |K| from below by D_K ≤ nb. There is no dimensional constant. The inequality x-by-x: c·m(x) ≤ e^x−1−x on ℝ and e^x−1−x ≤ m(x) for x ≤ 1 are right.

**(5.1).** S ≤ C(n^{−3}δ^{2−2/q}+n^{1−k₀/2}); inserted in (Q2), nS and n³S² are both ≤ C(n^{−2}δ^{2−2/q}+n^{2−k₀/4}), because δ ≤ 1. For q = 20, k₀ = 180: δ ≤ Cn^{−20} or δ ≤ Cn^{−21.5}; S ≤ Cn^{−39.1}; nb ≤ Cn²S. Correct, with room.

**(5.2) with only h ≥ cn^{−1/2}.** The dilation factor s of K satisfies s² ≥ c/n, because K has at most the fraction 2^{−n}/(1−δ) of its volume in ½B; and h(u)² ≥ E⟨X,u⟩² ≥ cs². The interval [0,δ^{1/2}] lies in [0,h(u)], and F(τ) ≥ F(0)(1−τ/h(u))^{n−1} ≥ F(0)(1−Cn^{3/2}τ). The error is n^{3/2}·n^{−9.5} = n^{−8}. The lower bound needs only that F decreases. Correct.

**(5.3).** c₁ = |K|/(κ_nEGⁿe^{ḡ}E_μe^w); every factor is 1+O(n^{−7}) by (5.2), (3.2) and |K||K°| = e^{−D_K}κ_n². Correct.

**Lemma 8.** (i) *The direction f ≤ det H is the one that is needed* (tr H ≥ (n−1)(det H)^{1/(n−1)} ≥ (n−1)f^{1/(n−1)}), and it is proved: a boundary point with an outer normal v, ⟨v,u⟩ > 0, is the upper end of its chord parallel to u, so the projection is injective on τ_s; the area formula gives |Pτ_s| ≥ cos s·S_K(ω_s); and Pτ_s ⊂ const+H(u)(sB_{u^⊥})+o(s)B_{u^⊥} by the differentiability of the subdifferential at almost every point (Alexandrov). In fact there is equality almost everywhere. The singular part of the matrix measure D²h is non-negative, so it can only increase (Δ+n−1)h. (ii) Q is Lipschitz, so the origin has no mass. (iii) Q(u) ≤ mean of ½(Q(y+u)+Q(y−u)) over B_R; ½(|y+u|+|y−u|) ≥ |y| is used with the right sign; the second difference of h is rewritten exactly as ∫_{(B_R+u)∖B_R}[h(y)−h(y−u)]dy ≤ h(u)·κ_{n−1}R^{n−1}. With EQ ≤ 4ε the choice R = (√n/ε)^{1/2} balances the two errors: h ≤ 1+C(ε√n)^{1/2}, exponent −3.25. Correct. This is the step that excludes spikes of K, which closeness in volume does not exclude.

**Section 7.** I checked that every error is O(η), η = n²S, without additive terms, so that η may be arbitrarily small.
(1) E_μm(nw) ≤ C(E_μe^{−nw}−1) ≤ Cnb ≤ Cη; Et² ≤ (n/2)E|∇g|² ≤ CnS = Cη/n (log G may have a part of degree 2, and the eigenvalue 2n takes this into account).
(2) The linear term: E nψ = E[nw(1−dμ/dσ)], by E_μw = 0 and Et = 0; it is a product of two small quantities, ≤ Cη+C(η·η/n)^{1/2}.
(3) |K°|/κ_n ≤ (1+Et²)(1+2nb), and |K|/κ_n ≥ (1−nb)κ_n/|K°|. (4) needs nψ ≤ 1, that is Lemma 8.
(5) *Dents:* ρ is not bounded from below, but 0 ≤ hⁿ−ρⁿ ≤ e and its mean is ≤ Cη; so its second moment is ≤ Cη. Correct.
(6) S ≤ Cn^{−3}E(r−1)² ≤ Cn^{−3}n²S. Here r_2 = 0 and (Q1) are used. The contraction factor is C/n. For comparison, the linearization at the ball gives the factor 1/(n+3) in degree 4, so nothing contradicts a factor of this size.
S = 0 gives G = const, S_K = const·σ, and K is a ball (Minkowski).

## 3. [A], line by line (independent reading)

**(2.1), (2.2).** The formula for ∫|z|^{−k}f holds with subspaces of codimension k; the bound for the density at 0 is the bound for isotropic constants in the fixed dimension k. e_m ≥ (τ²/2)^m/m! needs max s_i² ≤ τ²/(2m), m = k+1. Correct.

**Lemma 1.** Λ(T) ≤ C(1+log τ)/τ+C2^{−n/2} tends to a value below n^{−1/2} for τ → ∞, so the maximum on SL(n) exists; the Euler–Lagrange equation is E⟨NX,X⟩|X|^{−3} = 0 for all symmetric N with trace 0. The improvement in two rounds (s_e² ≤ Cτ²log n/n, then Λ ≤ C/τ, τ ≤ C√n, s_e² ≤ C) is right; the lower bound uses E|X|^{−6} ≤ Cn^{−3}. **(2.6)**: right, with E(|X|²−τ²)⁴ ≤ CP²n².

**Lemma 2.** (a)–(d) right; (d) uses 1/√12 ≤ f(0)s ≤ 1/√2 for even log-concave densities.

**3.1 and Lemma 3.** I recomputed −Δz^{−a}, both kernels, and the Taylor coefficients (exact arithmetic for n ≤ 120, m < 60; the values 2n−9 and 4n²−54n+153 for m = 1). The argument is sound: the multipliers γ_{m,k} of t^{2m} are ≥ 0 and vanish for k > 2m; so for k ≥ k₀ only m ≥ k₀/2 contribute, and one may then add the lower degrees k, because q_m ≥ 0 for m ≥ 1. The negative coefficient of 𝒦₁ is the one with m = 0, which does not occur. The remaining double integral is bounded for each fixed w′ by Borell's lemma and negative moments of P_{w′^⊥}X. So the exponentially large oscillation of r does no harm.
**3.2.** The ratio a_{k+2}/a_k and its monotonicity in n are right; also checked exactly for n < 200, k < 80. n³E_4λ_4² → 36.

**Lemma 4.** ‖T‖² = n(n+2)(n+4)(n+6)/24 for trace-free T. (i) By (P), Σ is within C(P/n)^{1/2} of a multiple of Id in operator norm, so its trace against a trace-free matrix is ≤ CP^{1/2}‖T_{kl}‖. (ii) F_i exists since EX_i = 0; ΣE|∇F_i|² ≤ P·E|X|². (iii) The components of T(X,X,X,·) are odd, so they have mean 0. The powers of n in the end result: n^{1/2−5/2+1/2+2} = n^{1/2}. Correct.

**Lemma 5.** (a) x ∈ M, y ∈ M° at a common point of differentiability, ⟨x,y⟩ ≤ 1. (b) Δφ ≤ Cn as a measure, tested with d ≥ 0; E|∇φ|² ≤ Cn²E|∇ψ|². (c) E⟨∇ψ,∇φ⟩ = E|∇ψ|²+E[dΔψ]; Δψ ∈ L² by Lemma 3 with k₀ = 4; the constant of hypercontractivity depends on the degree only. The constants depend on K only through c ≤ G ≤ C. Correct. **Theorem 2** follows with nb ≤ CP⁴/n.

**Section 6.** *Step 2* uses the position (moments of X, (2.5)) and closeness only through E|r−1|, E|r_*−1| ≤ Cδ, as [A2, (Q4)] says; both are invariant under dilations. (CW) is used as in the source: Theorem 8 there is for all log-concave probability measures, with an absolute constant. *Step 3, Step 4, Step 5:* exponents recomputed, correct.

**Black boxes.** Klartag: ψ_n ≤ C(log n)^{1/2} (his Theorem 1.2) and C_P ≤ 4ψ² (his (1.4)), so P ≤ C log n for isotropic, and hence for X. For Theorem 3 it is enough that nb → 0, that is P = o(n^{1/4}); so the earlier bound P ≤ n^{o(1)} of Chen (2021) is sufficient, too. Busemann, Blaschke–Santaló, Borell, Minkowski, Alexandrov: used in standard form.

## 4. Special cases tried
K = ball (all quantities 0); ellipsoids (equality in Lemma 6; among them only balls are in the position (P)); K = B with long thin spikes or with dents of total volume n^{−19}κ_n (allowed by (5.1); spikes excluded by Lemma 8, dents controlled in (5)); K whose D²h has a singular part; G constant from the start (S = 0); degree 2 in log G; S so small that additive errors would matter; n = 2 (the proof fails, as it must for the fifth problem: |λ_k| = 1). Linearized equation at the ball: degree 2 gives −(n+1) = −(n+1), the ellipsoids; degree 4: −(3n+9) against 3. The statements at their edges: everything is claimed for n ≥ n₀ (or n ≥ n₁, n(k₀), n(k,q) in the lemmas), and each use of a smallness condition (nb ≤ 1, δ ≤ c, δ₁ < 1, |t| ≤ 1, nψ ≤ 1) is covered by this.

## 5. Remarks on the text (no effect on the proof)
1. [A2] Section 8, first item: the case n = 3 is no longer "in checks"; it is on the sheet N113.
2. [A2] Section 6(iii): "R ≥ 1" is not needed. Section 6(i): the relation f = det H almost everywhere is known; one reference would do.
3. [A2] Section 11, sheet text: "than any power of 1/n" → "than any fixed power of 1/n, if n is large".
4. [A] STATUS (2): add "n ≥ n₁".
5. Literature: Y. Lin, Z. Tang, arXiv:2611.23812 (fixed points of the bi-dual intersection operators, which contain I²) and E. Milman, S. Shabelman, A. Yehudayoff, Invent. Math. 2025 (I²K = cK), are global results for related equations that involve the radial function only. They do not imply Theorem 3. The second is on the sheet.
6. The sheet text refers to "problem N112, item (xii)"; this item has to be on the sheet N112 first.
7. *A lead (mine; not needed, not proved).* For p ≥ 1 the equation h_K^{1−p}f_K = cA_K^{n+p} is invariant under linear maps. It is the eighth problem for p = 1, and after taking p-th roots it becomes the fifth for p → ∞. Lemma 6 extends to it by Lutwak's L_p Minkowski inequality, with (n/p)log E_μe^{pw} as the second term. What is missing for 1 < p < ∞ is an upper bound for h (Lemma 8).

## 6. Numerics (own programs, evidence only; `code_audit_A2/`)
- `exact_checks.py`: Section 3 of [A] in exact arithmetic (see above); multipliers of both kernels to 30 digits.
- `revolution.py`: *Lemma 6* for 49 pairs (K,M) of bodies of revolution, n = 3,…,300, K computed explicitly from S_K = cG^{n+1}σ with G = 1/h_M: the sum of the three terms is ≤ D_M in all cases, with equality (10^{−13}) exactly for ellipsoids M; all terms ≥ 0. *Lemma 7(iii)*: the inequality for |K△B| holds in the 34 cases with δ₁ < 1 (in the other 15 it says nothing). *Lemma 8* for 60 densities f ≥ 1−ε, n = 3,…,100: the inequality before the choice of R holds for all u and 8 values of R; the true max h−1 is much smaller than (ε√n)^{1/2}.
- `energy.py`: bodies of revolution in the position (P), n = 5,…,200: n³S between 0.4 and 12, b/S between 0.28 and 1.07, |M||M°| ≥ κ_n²e^{−nb}. Lemma 5(a) holds pointwise; for one family a value −1.6·10^{−4} appears next to the axis, and it tends to 0 like the square root of the grid step, so it is an interpolation error. Cube and cross-polytope: n²S = 2.3 and 11.4 for n = 160 (predicted limits 2.16 and 13.5); so S ≤ C(log n)²/n² is sharp up to the logarithm, as [A] says.
- `linearization.py`: for h = 1+eP_k (zonal harmonic of degree k, e = 10^{−5}; n = 5, 10, 20, 60) f_K and A_K^{n+1} were computed directly from the geometry. The coefficients agree with n−1−k(k+n−2) and (n+1)(n−1)λ_k to four digits; the quotient is 1 for k = 2 and −1/(n+3) for k = 4. This confirms the signs and multipliers that enter the last step.
These tests cannot exclude a wrong constant or a wrong power of n in a step; for this I rely on the reading.

## 7. Literature (between 11:41 and 11:55 PT)
Local collection of 157,670 preprints, mostly September–December 2026; 17 arXiv queries (Busemann–Petty, intersection bodies, stability of the Blaschke–Santaló inequality, characterizations of ellipsoids, authors of the source, Ivaki, Reuter, Zawalski); papers citing the source (OpenCitations, 5); Crossref title searches from June 2024 on; two web searches. Nearest results: the local theorem (Alfonseca–Nazarov–Ryabogin–Yaskin 2021); the sixth problem in ℝ³ (Fei, December 2026, unrefereed); Petty's polar projection problem (Zhang, arXiv:2611.17926); fixed points of I² (above). No global result on the fifth or the eighth problem for n ≥ 3, and nothing like Theorem 2 of [A].
**Novelty verdict:** Theorem 3 is new as far as I can tell.

## 8. Wording for the sheet
The proposed text ([A2], Section 11) is acceptable with remark 3. It does not overclaim: "n ≥ n₀, not computed" is said. In the head line: "for n = 3 and for all n ≥ n₀, with an absolute constant n₀ that is not computed, every solution is an ellipsoid". Under "Still open": "4 ≤ n < n₀, for bodies without the symmetries in (i)".

## 9. Addendum: the file [A] changed during this audit
At 11:57:58 PT `constructor_A.md` was replaced on disk; its md5 is now 7858a6983bf5d9406e7dffcaf743bb38. I compared it with the version I had read (cfd4a173b74eff0e8b6d00b7e181d94a, from the history of the repository): the old text is unchanged, and a section "Errata after the audit" was appended. After my verdicts were fixed I read this section, and nothing else of the other checks. No item concerns a step that is used for Theorem 3 in a way that would change it:
- E1 (Theorem 2 with (log n)² instead of (log n)⁴): I checked the argument; it is right (E[d|L|] ≤ (Cb)^{1−1/q}(E|L|^q)^{1/q}, b^{−1/q} ≤ n^{1/4}, and the high degrees give n^{1−k₀/4} = n^{−B−1/2}). It improves (Q3) to nb ≤ C(log n)²/n. Theorem 3 needs only nb → 0.
- E2 concerns the proposed sheet text of [A], which I had not audited; the correction is right.
- E3, E4: credits and a precise reference; E4 agrees with Section 3 above.
- E5 (a shorter proof of Lemma 4(ii)): right, T(X) = ⟨X,T(X,X,X,·)⟩ and the Cauchy–Schwarz inequality. I had checked the longer proof and had not noticed the short one.
The verdicts are unchanged. For the record: [A2] cites the old md5 of [A] in its header; the recorder should note both values.
