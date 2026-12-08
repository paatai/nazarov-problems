# Paper audit 2: continuous-factorization (N215)

- Paper: `paper/continuous-factorization/main.tex` / `main.pdf`, "The factorization formula for continuum Brownian polymers in
  the sub-ballistic range", 11 pp. (commit 57eda8f).
- md5 checked at the start: `main.tex` 2c03e970d891d62d7341e9194fe47bae (matches), `main.pdf` 8129ee876d58cbf1fd9d84e5ec7d17d2
  (matches).
- Independent of paper audit 1 (not read).
- Status: COMPLETE
- **Verdict: PASS WITH FIXES** (5 required fixes, all wording or citation fixes; no mathematical error found).

Every proof in the paper was re-derived by hand (Section C). All main results are correct as stated: Theorems 1.1 and 1.2,
Proposition 1.3, and all lemmas, constants and thresholds. The five required fixes (Section G) are:
1. qualify [CNN22, Remark B.2], so that claiming the full sub-ballistic statement as new is coherent;
2. describe [Sh26] completely: it covers the whole weak-disorder region in L^p with disjoint windows, and it shows that the L¹
   form with infinite factors fails;
3. add that result of [Sh26] to Problem 7.3;
4. correct the count "three places" in §1.3: independence of the noise in disjoint time windows is a fourth use;
5. retitle Remark 5.3, which does not show that the exponent is not sharp.

Scratch files: `code_audit2/independent_checks.py` and `code_audit2/independent_checks_out.txt`.
Builds and downloads were done in /tmp only.

---

## A. Build, metadata, author line, acknowledgment

- `main.tex` was copied alone into an empty /tmp directory and compiled with four pdflatex passes (all exit 0).
  - Final `main.log`: no warnings, no undefined references or citations, no over- or underfull boxes. The only line matching
    "warning" is the banner of the package `infwarerr`.
- Rebuilt PDF against the committed `main.pdf`, after masking /CreationDate, /ModDate and /ID: **byte-identical** (431396 bytes
  each). The `pdftotext` outputs are identical too.
- `pdfinfo`:
  - Title: "The factorization formula for continuum Brownian polymers in the sub-ballistic range".
  - Author: "Curated by Paata Ivanisvili".
  - Creator and Producer are empty. 11 pages.
- Author line, line 32: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. `pdfauthor` (line 5) is the same. There is no
  affiliation, address or e-mail.
- The acknowledgment (line 417) is exactly "This work was done with Grok Bot and Cursor agents." It is the only mention of
  software agents.

**A: PASS.**

## B. Literature, quotation, credit

**Quotation.** Remarks 1–2 in §1.1 (lines 52–56) match `data/src/P131/Factorization_discrete_v2.tex` word for word.
- The remarks are at source lines **376–377** and **381–382**. STATUS.md says 375–376 and 380–381, an off-by-one in
  STATUS.md only.
- In the arXiv v1 PDF they are on p. 3, as the paper says.
- Display (1.1) restates the source's Theorem 2.3 faithfully (source lines 647–660; label `thm:factorization` = 2.3, checked by
  compiling a /tmp copy). The hypothesis α_dλ < 1, the strict inequality ‖x−y‖ < (t−s)^σ and the limit statement all match.
- The attributions [Si95, Thm 2] and [Ki97, Thm 6.1] are those of the source.

**[CNN22]** arXiv:2005.12689. Only v1 exists; I compiled its TeX in /tmp and read the `.aux`.
- Theorem B.1 = `th:errorTermLLT` ✓; Remark B.2 ✓. The paper's description of both is accurate.
  - Thm B.1 is an L² bound, in the whole L² region, for 𝒵 minus the product of horizon-ℓ point-to-line functions.
  - Rem. B.2 *states* that the error vanishes up to |y−x| = o(t−s).
- Shear invariance. The paper cites [CNN22, (4.16)]. In arXiv v1 the display that uses shear invariance is **(4.17)**;
  (4.16) there is the definition of Γ.
  - arXiv:2402.06874 (acknowledgment, line 1048 of its TeX) cites the journal version as "[(4.16)]" for this bound, crediting
    C. Cosco. So (4.16) is very likely the journal numbering.
  - The bibliography lists the journal first, so this is not an error. Optional suggestion O2 adds the arXiv number.
- **Flagged item 3, re-derived.** In the paper's notation, with T = t−s and D = |y−x|, the displayed bound of Thm B.1 is
  C ℓ^{−(d−2)/2} + C(1 + D²/T) e^{cℓD²/T²}(ℓ/T)^{1/2}, because CNN's points are √T x and √T y.
  - At D = 0 the two terms balance at ℓ = T^{1/(d−1)}. This gives an L² error T^{−(d−2)/(4(d−1))}. Replacing the horizon-ℓ
    factors by the limits costs ℓ^{−(d−2)/4} = T^{−(d−2)/(4(d−1))} in L¹. So the exponent is (d−2)/(4(d−1)), which is 1/8 for
    d = 3 ✓.
  - At D = T^σ, the second term is about ℓ^{1/2}T^{2σ−3/2} when σ > 1/2. It is small only for σ < 3/4, which gives a
    polynomial rate for every σ < 3/4 ✓.
  - **The same computation shows more.** For every ℓ, the right side is at least c·min{1, D²T^{−3/2}}: for ℓ ≥ 1 the second
    term is at least C·D²T^{−3/2}, and for ℓ ≤ 1 the first term is at least C. So the bound tends to zero only if
    D = o(T^{3/4}).
  - Hence CNN's Remark B.2 (range o(t−s)) is not implied by their displayed bound. The paper reports the remark ("they state")
    but does not say this. Without it, the claim in "What is new" that Theorem 1.2(b) is new reads as contradicting the
    preceding sentence. → **Required fix RF1.**

**[CC18]** arXiv:1805.10899, v1 and v2, both compiled in /tmp. (4.1.5) is the shear identity
Z_t(ω,β;tξ) = Z_t(τ_ξ∘ω,β;0) for the Poisson environment, in both versions ✓.
- [Sh26] points out a sign misprint in it; this does not affect the use as a credit.

**[CCM20]** arXiv:1902.04104v2, compiled. Lemma 2.3 = `lem:cvL2sharp`: the L¹ local limit theorem, uniform in |x| ≤ A at the
diffusive scale, for β ∈ (0, β_{L²}), with no rate ✓.

**[Va06]** arXiv:math/0503596, compiled. Theorem 2.9 = `th:sin2`: the Brownian polymer in a Poisson environment, d ≥ 3, under
λ₂(β) < λ(d), which is exactly the open L² region by the proposition just before it. It holds for |y−x| ≤ A√t, with no rate ✓.

**[Ki97]** The publisher's page is paywalled, so Theorem 6.1 and the description "Gaussian, white in time, fast-decaying spatial
covariance" (§1.3) could not be verified. They rest on the comparison in [HKLN] (source line 663). See optional suggestion O7.

**[Si95, Thm 2]** This is as cited in [HKLN]. It is consistent with Sinai's L² condition α_dλ < 1 ⟺ (1+λ)π_d < 1.

**[HKN26a]** The abstract (arXiv API) matches: continuous-time random walk on Z^d, a potential given by two-sided Wiener
processes (white in time), high temperature, factorization "up to any sub-ballistic scale" ✓.

**[HKN26b]** arXiv TeX, `SHE_arxiv_version.tex`. Lines 257–259 call white-in-time behaviour a technical condition ✓. Line 494
says the extension to b ≠ 0 "would be a simple consequence of shear-invariance" in continuous space ✓.

**[Ju25], [JL26]** The abstracts match the descriptions. Ju25 treats L^p-bounded weak disorder with p > 1+2/d, beyond L². JL26
treats the full weak-disorder phase.

**[GRZ18], [Mu22]** The abstracts support "effective diffusivity in general differs from the identity" for potentials
correlated in time. GRZ18 obtains an effective diffusivity; Mu22 obtains homogenized coefficients when the noise is mollified
in time and space ✓.

**[Sh26]** This is the open-access repository record no. 24847035. I fetched it through the repository API: title, author,
4 December 2026, preprint ✓. I read the 20-page PDF in /tmp.
- Accurate in the paper: Sh26 uses the shear and a Cameron–Martin estimate ("The shear moves general endpoints to 0, and a
  Cameron–Martin estimate removes the drift for x = o(t)"). It obtains the tilted factorization for all endpoints (Thm 1.3(i))
  and the untilted one for |x| ≤ ε_t t (Thm 1.3(ii)), with no rates ✓.
- **Omitted by the paper:**
  - (i) These results hold **in the whole weak-disorder region** of the Poisson model. They are in L^p for some p > 1, with
    endpoint factors on **disjoint time windows** (Thm 1.3); with infinite factors they hold in L^{p/2} and in probability
    (Cor. 1.4).
  - (ii) **Thm 1.5:** for d ≥ 3, "the L¹ form with two infinite, overlapping endpoint factors fails at some points of the weak
    disorder region". These points are outside the L² region. This is exactly the form of Theorem 1.2 (δ is defined with
    Z^∞_{x,s}Z^{y,t}_{−∞}).
- So the description in §1.5 is incomplete in a way that matters for the openness statements. Problem 7.3 ("Does Theorem 1.2
  hold in the whole weak-disorder region of our model?") is posed without the cited preprint's counterexample in the Poisson
  analogue. → **Required fixes RF2, RF3.**
- These do not affect the novelty claims, which concern model (W), the L² region, and rates.

**Bibliography (17 entries; DOIs checked on Crossref).**
- CCM20: JSP 179(3) 713–728 ✓.
- CNN22: SPA 151, 127–173 ✓.
- GRZ18: CMP 363(2) 351–388 ✓.
- HKLN23: JSP 190(10), art. 165 ✓.
- Ju25: JEMS, online 2025, doi 10.4171/jems/1650 ✓.
- Ki97: PTRF 108(1) 29–65, doi 10.1007/s004400050100 ✓.
- MSZ16: ECP 21, pp. 1–12 ✓.
- Mu22: AAP 32(3) 2028–2062 ✓.
- Nu06: 2nd ed., Probability and its Applications ✓.
- Si95: Fund. Math. 147(2) 173–180 ✓.
- Va06: AIHP 42(5) 521–534 ✓.
- arXiv API: CC18, HKN26a, HKN26b and JL26 have the stated titles, authors and dates ✓.
- PT26: its title matches `paper/polymer-tails/main.tex` ✓.

**Own literature search.** arXiv API searches combined "local limit theorem", "factorization", "point-to-point", "shear
invariance" with polymer and stochastic heat equation terms. I also scanned the citing paper arXiv:2402.06874.
- I found no earlier result with rates for 3/4 ≤ σ < 1 in a continuum model.
- I found no proof of the full sub-ballistic range in model (W). CNN state it in Rem. B.2, but their bound gives only
  o(T^{3/4}).
- Sh26 proves the Poisson analogue without rates.
- So "new as far as we can tell" is justified for:
  - the rates for 3/4 ≤ σ < 1;
  - the sub-ballistic statement with the bound (1.3), once RF1 is applied;
  - the exponent (d−2)/(d+2);
  - Proposition 1.3 in model (W).
- The overall novelty is INCREMENTAL, and the paper credits CNN, CC18, CCM20 and Sh26 appropriately.

**B: PASS WITH FIXES (RF1–RF3).**

## C. Independent re-derivation of the core

Each item below was redone by hand before or alongside reading the paper's proof.

- **Model (§1.2).** R = φ∗φ̌ is even, with 0 ≤ R ≤ R(0) = ‖φ‖₂² (Cauchy–Schwarz), support in B̄(0,ρ), and ‖R‖₁ = (∫φ)².
  The identity (2.3), ∫Φ(z;w)Φ(z';w)dw = ∏R(z_j−z'_j), holds ✓.
- **Lemma 2.2.**
  - g(z) = ∫₀^∞ p_{2r}(z)dr = Γ(d/2−1)|z|^{2−d}/(4π^{d/2}), by the substitution u = |z|²/(4r).
  - g is radially decreasing, so sup_x ∫g(x−z)R(z)dz ≤ R(0)∫_{B(0,ρ)} g = R(0)ρ²/(2(d−2)), using |S^{d−1}| = 2π^{d/2}/Γ(d/2)
    and Γ(d/2) = (d/2−1)Γ(d/2−1).
  - The Markov property at r₁ gives a_k ≤ K a_{k−1}. Hence β²_{L²} ≥ 1/K ≥ 2(d−2)/(R(0)ρ²) ✓.
  - (ii) uses e^{γI} ≥ γ^kI^k/k!. (iii) is a direct series bound ✓.
  - Nit: at β = 0, (ii) gives ϱ = 0 ∉ (0,1). This is harmless (δ ≡ 0); see optional suggestion O1.
- **Lemma 2.3.**
  - For |x| > ρ, R vanishes before the hitting time of B̄(0,ρ), so S_N = sup_{|y|≤ρ}Φ_N(y).
  - For |y| ≤ ρ and |z| ≤ 3ρ: p_{2η}(z−y) = p_{2η}(z)e^{(2z·y−|y|²)/(4η)} ≤ e^{3ρ²/(2η)}p_{2η}(z).
  - For |z| > 3ρ: P_y(|X_η| > 3ρ) ≤ P₀(|X_η| > 2ρ).
  - Since S_N < ∞, the inequality can be absorbed. Then use monotone convergence ✓.
- **Lemma 3.1.**
  - (i) Tonelli and (2.3) give E₀∫_G∏R(X_{r_j} + r_j(a−b)). For the backward kernels the drift enters with the opposite sign
    in backward time ✓.
  - (ii) The identity p_r(e)p_r(e') = p_{r/2}((e+e')/2)p_{2r}(e−e') holds: the exponents and the constants (2πr)^{−d} both
    check. The Jacobian of (z,z') ↦ (u,v) is 1. Chapman–Kolmogorov gives p_{t/2}(y), and p_{t/2}(y)/p_t(y)² = (4πt)^{d/2},
    independent of y.
  - The bound (tR(0))^n/n! follows ✓.
  - Mixed second moments are at most 𝔪 by Cauchy–Schwarz on the kernels ✓.
- **Lemma 3.2 and Corollary 3.3.**
  - If r_k ≥ T, some gap is ≥ T/k.
  - ∫_s^∞(4πu)^{−d/2}du = 2(4π)^{−d/2}s^{1−d/2}/(d−2), which gives c₁. There are k terms, with (T/k)^{1−d/2}·k = k^{d/2}T^{1−d/2}.
  - Under (A), β^{2k}a_{l−1}a_{k−l} ≤ β²M²ϱ^{k−1} ✓.
  - In Corollary 3.3 the drift cancels in ‖g^{(a)}1_G‖² (case a = b), and the sum gives C_A ✓.
- **Section 2.1, disjoint windows (BEYOND).**
  - In the product formula, every contraction integrates over a common variable whose time must lie in (a,b) ∩ (a',b') = ∅.
    So I_k(g)I_m(h) = I_{k+m}(g⊗h) ✓.
  - F and G are measurable with respect to the Gaussian spaces of the orthogonal subspaces L²((a,b)×R^d) and
    L²((a',b')×R^d), hence independent ✓.
  - Convergence of the product series in L²: the terms I_{k+m}(g_k⊗h_m) are mutually orthogonal. For different n the chaoses
    differ. For the same n and different k, the symmetrizations have disjoint supports, because the number of times in (a,b)
    differs. The squared norms sum to ⟨F²⟩⟨G²⟩ < ∞, so every exhaustion converges in L² to FG ✓.
  - The paper leaves this last point implicit (optional suggestion O6). The isometry (2.2) holds because the n! permuted
    copies of a time-ordered kernel have disjoint supports ✓.
- **Lemma 3.4, shear.**
  - (3.1): for e^{⊗n} both sides equal He_n(W(e∘S_u)); then use polarization and isometry ✓.
  - (a) Writing z_j = z̃_j + r_jv, the cross terms telescope to 0 and t|v|² = |y|²/t. So π^{0,0;y,t}_r(z) = π^{0,0;0,t}_r(z̃)
    and f^y = f^0∘S_{−v}^{×n} ✓.
  - (b), (c) The substitution z_j = z̃_j − r_jv turns p into p^{(v)}, with z̃_{n+1} = tv = y in (c) ✓.
  - The joint-law statement holds because one noise W^{−v} is used for all members of the family ✓.
- **Proposition 4.1, with every constant re-derived.**
  - The sets E_k are disjoint, and G_n = {some r_j ∈ [τ, t−τ]}. On E_k we have f_n = ∫Λ_kD_kΦ and F_n = ∫Λ_kΦ ✓.
  - Middle window: the longest gap satisfies Δr_i ≥ t/(n+1), so (4πt)^{d/2}p_{2Δr_i} ≤ (n+1)^{d/2}. The case split gives
    r_{i−1} ≥ τ or t−r_i ≥ τ. The chains split, and the backward chain is read in time t−r (p is even). The time map is
    injective and measure-preserving. There are 2(n+1) terms, each ≤ β²c₁M³n^{d/2}ϱ^{n−1}τ^{1−d/2}, which gives C_G as stated ✓.
  - Long gap:
    - The symmetrization (D−1)(D'−1) ≤ ½(D−1)² + ½(D'−1)² is valid because R is even and the weight is non-negative.
    - Δ ∈ (t−2τ, t] ⊂ [t/2, t], and |D−1| ≤ ((t/Δ)^{d/2}−1) + |ζ|²/(2Δ), checked in both cases.
    - (1−h)^{−d/2}−1 ≤ (d/2)h(1−h)^{−d/2−1} ≤ d2^{d/2}h, so c₂ = d2^{d/2+1} ✓.
    - (D−1)² ≤ 2c₂²(τ/t)² + 16(|z_k|⁴ + |z_{k+1}|⁴)/t², using (a+b)⁴ ≤ 8(a⁴+b⁴).
    - |z_k|⁴ ≤ 8|u_k|⁴ + ρ⁴/2 on {R(v_k) > 0}, and E|N(0,(r_k/2)I_d)|⁴ = d(d+2)r_k²/4.
    - Hence Σ₂ ≤ 𝔪²t^{−2}[2c₂²τ² + 64d(d+2)τ² + 16ρ⁴] ≤ C_E(τ/t)² for τ ≥ 1 ✓.
  - Limits: the L¹ cost is 2(𝔪C_A)^{1/2}τ^{(2−d)/4}.
  - With τ = t^{4/(d+2)}, the exponents are τ^{1−d/2} = (τ/t)² = t^{−2(d−2)/(d+2)} and τ^{(2−d)/4} = t^{−(d−2)/(d+2)}.
  - τ ≤ t/4 ⟺ t ≥ 4^{(d+2)/(d−2)} = t₀, and t₀ ≥ 4. C_F is as stated ✓.
- **Theorem 1.1** follows from translation, the shear with v = (y−x)/(t−s), and Proposition 4.1 ✓.
- **Corollary 4.2** holds: the factors are independent, use the finite-T, S shear, and the bound is (C_G+C_E)(t−s)^{−2(d−2)/(d+2)} ✓.
- **Equation (5.1)** holds: c_{−a} = c_a by evenness of R and the symmetry X ↦ −X ✓.
- **Proposition 5.1 (BEYOND, exponent (d−2)/d).**
  - Decomposition: m − c_a ≤ C_AL^{1−d/2} + |Δ_L|. Here E₀[e^{β²I_∞} − e^{β²I(0,L)}] = ‖Z^∞ − Z^L‖² by chaos orthogonality,
    and the drifted tail difference is ≥ 0 ✓.
  - Cameron–Martin for X = √2 B̂ with c = a/√2: D_L = exp(a·X_L/2 − |a|²L/4) and σ² = |a|²L/2 ✓.
  - Symmetry step: under X ↦ −X, I(0,L) is invariant because R is even, and Y ↦ −Y. So E₀[e^{β²I}Y] = 0, and this
    expectation is finite by Hölder ✓.
  - Constants: p₀ = (1+ϱ^{−1})/2 ∈ (1, 1/ϱ), p₀ϱ = (1+ϱ)/2, and Lemma 2.2(iii) gives M₀ = 2M/(1−ϱ) ✓.
  - Pointwise, |e^{Y−σ²/2} − 1 − Y| ≤ ½e^{|Y|}(σ² + Y²), by Taylor's theorem with Lagrange remainder ✓.
  - E e^{2q₀|Y|} ≤ 2e^{2q₀²σ²}, so ‖e^{|Y|}‖_{2q₀} ≤ 2^{1/(2q₀)}e^{q₀} for σ ≤ 1 ✓.
  - ‖σ² + Y²‖_{2q₀} ≤ σ²(1 + ‖N₁²‖_{2q₀}), and Cauchy–Schwarz in L^{q₀} gives c₀ as stated ✓.
  - With L = |a|^{−4/d} ≥ 1: |a|²L = L^{1−d/2} = |a|^{2(d−2)/d} ≤ 1. So K₅ and C_D = (2K₅)^{1/2} are as stated ✓.
- **Remark 5.2.** Without the symmetry step, ‖1 − D_L‖ = O(σ). Balancing at L = |a|^{−2/(d−1)} gives the exponent
  (d−2)/(2(d−1)), which is 1/4 for d = 3 ✓.
- **Remark 5.3 (BEYOND).**
  - e_k^a = ⟨g_k^{(a)}, g_k⟩ ≤ ‖g_k^{(a)}‖‖g_k‖ = e_k ✓. Hence m − c_a ≥ β²(e₁ − e₁^a) ✓.
  - The drift Green's function in d = 3 comes from completing the square, p_{2u}(z−ua) = p_{2u}(z)e^{a·z/2 − |a|²u/4}, and
    the Yukawa integral ∫(4πu)^{−3/2}e^{−r²/(4u) − μ²u}du = e^{−μr}/(4πr) with μ = |a|/2. This gives
    e^{(a·z−|a||z|)/2}/(4π|z|) ✓. A numerical check at 6 random points agrees to 1e−8.
  - Since R is even, cosh appears. 1 − cosh(a·z/2)e^{−|a||z|/2} = |a||z|/2 + O(|a|²|z|²). So e₁ − e₁^a = ‖R‖₁|a|/(8π) + O(|a|²)
    ✓, checked numerically.
  - The lower bound β(‖R‖₁|a|/(4π))^{1/2}(1+O(|a|)) follows from (5.1) ✓. This needs β > 0 (optional suggestion O4).
  - **The title "The exponent is not sharp in d = 3" is not justified.** The remark shows only that the true L² exponent is
    ≤ 1/2, while 1/3 is proved. It does not show that 1/3 can be improved. Problem 7.4 states it correctly. → **RF5.**
- **Theorem 1.2.**
  - δ = δ̃ + (Z^{(v)}B^{(v)} − ZB). The L¹ norm of the bracket is at most 2m^{1/2}C_D|v|^{(d−2)/d} ≤ C'|v|^{(d−2)/d}.
  - (a) |v| ≤ (t−s)^{σ−1}, so the bound is (C_F + C')(t−s)^{−θ(σ)} with θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/d}. For d = 3 this
    is min{1/5, (1−σ)/3} ✓.
  - (b) For ε ≤ 1, the bound tends to 0 ✓.
- **Proposition 1.3.**
  - The tilted error is at most C_F T^{−(d−2)/(d+2)}.
  - Truncation at ℓ = T/3 costs 4(𝔪C_A)^{1/2}ℓ^{(2−d)/4}, applied twice. The truncated pairs are independent and have
    v-independent laws.
  - (d−2)/4 ≥ (d−2)/(d+2), so C₃ = C_F + 8·3^{(d−2)/4}(𝔪C_A)^{1/2}, independent of v ✓.
  - Positivity:
    - ⟨(F₁G₁ − F₂G₂)²⟩ = 2(m − c_v)(m + c_v).
    - m − c_v ≥ (β²/2)‖g₁^{(v)} − g₁‖², with g₁^{(v)}(r,w) = γ_r(rv − w) and g₁(r,w) = γ_r(−w), since p_r is even.
    - Plancherel gives (2π)^{−d}∫|φ̂|²e^{−r|k|²}|e^{ik·rv} − 1|² > 0, since φ̂(0) = ∫φ > 0, φ̂ is continuous, and v ≠ 0.
    - So **c_∞(v) > 0 needs β > 0, and the paper assumes it** ✓.
    - c_∞(v) ≤ C'|v|^{(d−2)/d} ✓.
- **Remark 2.1** (exponential tilting identity) holds; it is not used.

**C: PASS.** All statements are correct. The only issue is the misleading title of Remark 5.3 (RF5).

## D. Numerical spot checks

- `code/first_order.py` was rerun in /tmp (about 2.5 s). Its output is **identical** to `code/first_order_out.txt`. The code
  body is identical to `targets/continuous-factorization/code_hostile/first_order.py`; only the docstring differs.
- The quoted numbers match the output and are labelled as evidence only (Problem 7.4: "this is evidence only, and no proof
  depends on it").
  - ⟨δ̃²⟩ ≈ 0.035β²t^{−1/2}: t^{1/2}Q_tilt = 0.0350–0.0351 ✓.
  - ⟨δ²⟩ ≈ β²(‖R‖₁t^{σ−1}/(2π) + 0.035t^{−1/2}): since 4D₁(a) ≈ a‖R‖₁/(2π) ✓.
  - Remark 5.3's ‖R‖₁/(8π) agrees with check (4) of the script ✓.
- Own checks, in `code_audit2/independent_checks.py` with output in `independent_checks_out.txt`:
  - (a) An independent large-t scaling limit (k = κ/√t, r = st) of t^{1/2}Q_tilt gives **0.03478**. Refining the script's time
    grid from nr = 500 to nr = 2000 moves its t = 10⁵ value from 0.03513 to 0.03489. The ~1% excess is grid error, and
    "≈ 0.035" stands.
  - (b) The d = 3 drift Green's function agrees to 1e−8.
  - (c) (e₁ − e₁^a)/a → ‖R‖₁/(8π) = 0.010908. The values are 0.010724, 0.010890 and 0.010906 at a = 10^{−1}, 10^{−2}, 10^{−3}.
  - (d) K = π/60 ≤ R(0)ρ²/2 = π/12 for φ = 1_{B(0,1/2)} (Lemma 2.2(i)).

**D: PASS.**

## E. Name scan

- I ran case-insensitive searches of `main.tex`, the `pdftotext` output of the PDF, `STATUS.md` and `code/` for company,
  lab and product names, agent and assistant names, and e-mail patterns.
- The only hit is the required acknowledgment line (line 417; it is also the only hit in the PDF text).
- The author line and `pdfauthor` are exact. There are no e-mails.
- `STATUS.md` mentions "software agents" only generically. `code/` is clean.

**E: PASS.**

## F. STATUS.md, item by item

- **Target and answer.** The quotation statement is accurate, except that the source line numbers are 376–377 and 381–382,
  not 375–376 and 380–381 (minor, STATUS.md only).
- **Scope and openness.** The description "partial (modest)" and the setting (W) are accurate. The abstract, §1.3 and §7 do
  state that time-correlated fields, non-Gaussian fields and weak disorder beyond L² remain open ✓. With RF2 and RF3, §7.3
  also records the Poisson-model obstruction of [Sh26].
- **Paper facts.** 11 pp., title, author line, empty Creator/Producer, clean build and the single acknowledgment are all ✓
  (Section A). [PT26] has the exact title ✓.
- **Numbering table.** It matches the compiled numbering (from my `.aux`): Thm 1.1, 1.2; Prop 1.3; Rem 2.1; Lem 2.2, 2.3, 3.1,
  3.2; Cor 3.3; Lem 3.4; Prop 4.1; Cor 4.2; Prop 5.1; Rem 5.2, 5.3; Problems 7.1–7.4 ✓.
- **Fix 1 (β > 0 in Prop. 1.3)** is applied in three places ✓.
  - The statement assumes 0 < β² < β²_{L²}.
  - The sentence after the statement explains the case β = 0.
  - The positivity step says "since β > 0, m > c_v".
- **Fix 2 (INCREMENTAL credit)** is applied in the abstract and §1.5 ✓. [CNN22, Thm B.1 / Rem. B.2], [CC18, (4.1.5)],
  [CNN22, (4.16)] (journal numbering), [CCM20, Lemma 2.3] and the neutral [Sh26] are all in place.
  - The novelty sentence needs RF1 to be coherent with Rem. B.2.
  - The [Sh26] description needs RF2.
- **Fix 3 (exponent (d−2)/d)** is applied in Prop. 5.1, θ(σ) and Remark 5.2 ✓.
- **Fix 4** (t − s ≥ t₀ kept) ✓.
- **Fix 5** (bibliographic: MSZ16 in ECP, Ju25 in JEMS, Ki97 DOI) ✓ by Crossref.
- **Results table.** The statements and statuses are accurate. The BEYOND items (Prop. 5.1 constants, Remark 5.3, §2.1
  disjoint windows) are all re-derived and correct (Section C).
- **Flagged items.**
  1. Correct.
  2. Correct (apart from the title, RF5).
  3. Re-derived ✓.
  4. Read: CNN, CC18, CCM20, Va06, HKN26a/b, Ju25, JL26, GRZ18, Mu22 and Sh26. Ki97 is paywalled. Sh26 needs RF2/RF3.
  5. **Not accurate as stated.** The proofs also use the exact independence of the noise in disjoint time windows: the product
     formula without contractions in Proposition 4.1, and the independence in Corollary 4.2 and Proposition 1.3. For
     correlations of finite range in time, this survives only for windows farther apart than the range, so "None of these
     survives" does not apply to it. → **RF4.**
     - Problem 7.1 is accurate. The sheared covariance of C(r−r', x−x') is C(Δr, Δx + Δr·u). The annealed kernel involves a
       self-interaction that is non-local in time. The suggested first step is sound.
  6. Correct.
  7. Correct, including c₂, C_E, C_G, C_F, t₀, C', C₃ and the bound on β²_{L²}.
  8. Values ✓, labelled as evidence ✓.
- **References.** 17 entries ✓. DOIs ✓. The [HKN26b] line references are ✓.
- **md5 values and page count** ✓.
- **Reproducibility.** The code claims are ✓.
- **Scope of proved statements.** Nothing is stated as proved beyond what the paper proves in full. The numerics are labelled
  as evidence.

## G. Required fixes and optional suggestions

### Required fixes

Line numbers are those of `main.tex` at md5 2c03e970… Each "old" string occurs exactly once.

**RF1 — §1.5 "Continuous setting", line 121 (CNN22 Remark B.2 is not implied by the bound of Thm B.1).**
Old:
```
in \cite[Remark~B.2]{CNN22} they state that the range extends to $|y-x|=o(t-s)$.
```
New:
```
in \cite[Remark~B.2]{CNN22} they state that the range extends to $|y-x|=o(t-s)$, but the right side of the bound of \cite[Theorem~B.1]{CNN22} is, for every horizon, at least a positive constant times $\min\{1,|y-x|^2(t-s)^{-3/2}\}$, so it tends to zero only if $|y-x|=o((t-s)^{3/4})$.
```
Justification (Section B): in the paper's notation the bound is Cℓ^{−(d−2)/2} + C(1+|y−x|²/(t−s))e^{cℓ|y−x|²/(t−s)²}(ℓ/(t−s))^{1/2}.
For ℓ ≥ 1 its second term is at least C|y−x|²(t−s)^{−3/2}; for ℓ ≤ 1 its first term is at least C.

**RF2 — §1.5 "Continuous setting", line 121 (incomplete description of [Sh26]).**
Old:
```
In an unrefereed preprint, Shmalo \cite{Sh26} uses shear invariance and a Cameron--Martin estimate, as we do, for the Brownian polymer in a Poisson environment, and obtains the tilted factorization for all endpoints and the untilted one for $|y-x|=o(t-s)$, without rates.
```
New:
```
In an unrefereed preprint, Shmalo \cite{Sh26} uses shear invariance and a Cameron--Martin estimate, as we do, for the Brownian polymer in a Poisson environment, and obtains, in the whole weak-disorder region and in $L^p$ for some $p>1$, with factors on disjoint time windows, the tilted factorization for all endpoints and the untilted one for $|y-x|=o(t-s)$, without rates; for $d\ge3$ he also shows that the $L^1$ form with two infinite, overlapping factors fails at some points of the weak-disorder region outside the $L^2$ region.
```
Source: [Sh26], abstract, Theorem 1.3, Corollary 1.4 and Theorem 1.5, and the paragraph after Theorem 1.5.

**RF3 — §7, Problem 7.3, line 409 (the formulation should take [Sh26, Theorem 1.5] into account).**
Old:
```
What is missing is a zero-displacement factorization with a rate and a continuity estimate in the drift, in $L^1$ or $L^p$ with $1<p<2$, in the spirit of the discrete results \cite{Ju25,JL26}.
```
New:
```
What is missing is a zero-displacement factorization with a rate and a continuity estimate in the drift, in $L^1$ or $L^p$ with $1<p<2$, in the spirit of the discrete results \cite{Ju25,JL26}. For the Poisson environment, \cite[Theorem~1.5]{Sh26} shows that for $d\ge3$ the $L^1$ form with two infinite, overlapping factors fails at some points of the weak-disorder region, while the form with factors on disjoint time windows holds there in $L^p$ for some $p>1$; beyond the $L^2$ region the question should therefore also be asked with factors on disjoint time windows.
```

**RF4 — §1.3 "Scope", line 79 (the list of uses of exact δ-correlation in time is incomplete; flagged item 5).**
Two replacements in line 79.
- (a) Old:
```
our proofs use the exact $\delta$-correlation in time in three places: the annealed point-to-point function equals $p_{t-s}(y-x)$; second moments are exact functionals of two independent Brownian motions; and the law of the noise is invariant under shears $(r,w)\mapsto(r,w+ru)$. None of these survives correlations in time:
```
- (a) New:
```
our proofs use the exact $\delta$-correlation in time in four places: the annealed point-to-point function equals $p_{t-s}(y-x)$; second moments are exact functionals of two independent Brownian motions; the law of the noise is invariant under shears $(r,w)\mapsto(r,w+ru)$; and the noise in disjoint time windows is independent (Section~\ref{sec:wiener}). The first three do not survive correlations in time (the fourth survives only for windows farther apart than the range of the correlations):
```
- The rest of the sentence ("then the annealed path measure is a Brownian motion with a self-interaction, …, and shear
  invariance fails.") is unchanged.
- STATUS.md flagged item 5 should then say "four places".

**RF5 — §5, Remark 5.3 title, line 363 (the remark proves an upper bound on the exponent, not non-sharpness).**
Old:
```
\begin{remark}[The exponent is not sharp in $d=3$]\label{rem:lower}
```
New:
```
\begin{remark}[An upper bound for the drift exponent in $d=3$]\label{rem:lower}
```

### Optional suggestions (not required)

- **O1.** Lemma 2.2(ii), line 177: at β = 0 the choice ϱ = β²/γ = 0 is not in (0,1).
  - Write "If $0<\beta^2<\bL^2$", and add to the proofs of Theorems 1.1 and 1.2 that for β = 0 all partition functions equal
    one and δ ≡ 0.
  - Alternatively, allow ϱ ∈ [0,1) in (A).
- **O2.** Lines 121 and 260: write "\cite[(4.16)]{CNN22} ((4.17) in the arXiv version)". arXiv v1 numbers the shear-based
  display (4.17).
- **O3.** Abstract, line 38: "the full sub-ballistic statement" → "a proof of the full sub-ballistic statement". This is
  consistent with RF1.
- **O4.** Line 368: "for $d=3$:" → "for $d=3$ and $\beta>0$:".
- **O5.** Problem 7.4: optionally add that the large-t limit of the tilted coefficient is about 0.0348. The script's default
  grid gives 0.0351 at t = 10⁵.
- **O6.** §2.1, disjoint windows: add the one-line reason for L² convergence of the product series. The terms
  I_{k+m}(g_k⊗h_m) are mutually orthogonal, and their squared norms sum to ⟨F²⟩⟨G²⟩.
- **O7.** [Ki97] could not be checked (paywalled). If the writer cannot confirm Kifer's setting, soften "(Gaussian, white in
  time, fast-decaying spatial covariance)" in §1.3 to "the continuous setting of Kifer [Ki97], to which [HKLN] compare their
  formula".
- **O8.** STATUS.md:
  - correct the remark line numbers to 376–377 and 381–382;
  - update flagged item 5 after RF4;
  - update the [Sh26] description after RF2.

## Verdict

**PASS WITH FIXES.** There are 5 required fixes (RF1–RF5). All are wording or citation corrections; none affects a proof. All
theorems, propositions, lemmas and explicit constants were independently re-derived and are correct. This includes the BEYOND
items (Proposition 5.1 with exponent (d−2)/d and its constants, Remark 5.3, and the disjoint-window paragraph).

## Re-review of revision 1

- Revision: commit 891b809, 12 pp.
  - `main.tex` md5 8c3d1489d0c29255d154da5416a74263 (matches).
  - `main.pdf` md5 07fde04473a6e4750103690818990db1 (matches).
- Read for this re-review: `REVISIONS.md`, `STATUS.md`, and the diff and word diff of `main.tex` against 57eda8f. Paper audit 1
  was still not read. Its fixes are known here only through `REVISIONS.md` and `STATUS.md`.
- **Verdict: PASS.** No required fix remains.

### 1. Only the listed passages changed
- `git diff 57eda8f -- main.tex` and its word diff change exactly 12 source lines: 38, 79, 121, 123, 138, 176, 177, 363, 368,
  409, 428 and 458.
- Every change belongs to one of items 1–14 of `REVISIONS.md` and has the text stated there. No display, macro, label or other
  line changed.

### 2. My required fixes
- **RF1** (line 121, the qualification of [CNN22, Rem. B.2]) and **RF2** (line 121, the description of [Sh26]): applied
  verbatim.
- **RF5** (the title of Remark 5.3, "An upper bound for the drift exponent in $d=3$"): applied verbatim.
- **RF4** (§1.3, "four places"): applied, with the second item reworded to "second moments are exponential functionals, local
  in time, of the difference of two independent Brownian motions". **The reworded item is correct.**
  - In this model every second moment used in the proofs has the form E₀exp(β²∫R(X_r + r(a−b))dr), with bridge and drift
    variants (line 206 and Lemma 3.1). Here X is the difference of the two paths, and the exponent is a single time integral
    of a function of (r, X_r).
  - With correlations in time the exponent becomes ∬C(r−r′, B_r−B′_{r′})dr dr′. This is neither local in time nor a functional
    of the difference alone. So "the first three do not survive correlations in time" is right.
  - The parenthetical on the fourth use is also right: independence holds only for windows farther apart than the range of
    the correlations.
  - The four uses are a complete list for the proofs.
- **RF3** (Problem 7.3): replaced by audit 1's text (`REVISIONS.md` item 8); my sentence was not added. **The new text,
  including its derivation, is correct, and it covers RF3.**
  - The identity. In weak disorder the point-to-line martingales are non-negative and uniformly integrable, so
    E[Z^∞_{0,0} | F_{(−∞,t]}] = Z^t_{0,0} and E[Z^{0,t}_{−∞} | F_{[0,∞)}] = Z^{0,t}_0. Here Z^{0,t}_{−∞} is
    F_{(−∞,t]}-measurable and Z^t_{0,0} is F_{[0,∞)}-measurable.
  - Conditioning first on F_{(−∞,t]} and then on F_{[0,∞)} gives ⟨Z^∞_{0,0}Z^{0,t}_{−∞}⟩ = ⟨Z^t_{0,0}Z^{0,t}_0⟩. All variables
    are non-negative, so no prior integrability is needed.
  - The consequence. Since ⟨𝒵^{0,t}_{0,0}⟩ = 1, we have ⟨|δ^{0,t}_{0,0}|⟩ ≥ |1 − ⟨Z^t_{0,0}Z^{0,t}_0⟩|. So the L¹ statement of
    Theorem 1.2 requires ⟨Z^t_{0,0}Z^{0,t}_0⟩ → 1.
  - The citations are accurate. [Sh26, Thm 1.5(b)] gives E[W_t·W_t∘θ^{t,0}] ≥ e^{ct} at some weak-disorder points of the
    Poisson model in d ≥ 3, and [Sh26] notes that these points lie outside the L² region. [Sh26, Thm 1.3] is the L^p form on
    disjoint windows in the whole weak-disorder region. "Unrefereed preprint" is the right qualification.
  - RF3 asked for this obstruction and for the conclusion that, beyond L², the question should be posed for factors on disjoint
    windows. The new text states both, and in addition derives why it is an obstruction.

### 3. The other fixes and the optional suggestions
- **Items 1 and 4** (abstract and "What is new", audit 1 R1; they cover my O3): correct. [CNN22, Rem. B.2] does assert the full
  sub-ballistic range, and the paper now claims a proof of it, not the statement itself.
- **Item 7** (Lemma 2.2, audit 1 R5; it covers my O1): correct.
  - At β = 0, (A) reads a₀ = 1 ≤ M and 0 ≤ Mϱ^k for k ≥ 1. So M = 1 and any ϱ ∈ (0,1) work.
  - The added hypotheses 0 < β²K and 0 < β² make the stated values ϱ = β²K and ϱ = β²/γ lie in (0,1).
  - Nothing changes for β ≠ 0. The constants 𝔪, c₁ and C_A are unchanged, and C_A = 0 at β = 0.
- **Item 9** ("For these fields and in this region"): an accurate restriction to the L² region.
- **Item 10** (my O7): the parenthetical on Kifer's setting is gone. The remaining phrase, the continuous setting of [Ki97] to
  which [HKLN] compare their formula, is supported by [HKLN] (source line 664) and [HKN26b] (lines 239–240).
- **Item 11** (§2.1; audit 1 O1, used instead of my O6): the argument is correct.
  - By independence, ‖(F−F_K)G‖₂ = ‖F−F_K‖₂‖G‖₂ and ‖F_K(G−G_K)‖₂ = ‖F_K‖₂‖G−G_K‖₂.
  - Each F_KG_K is a finite sum of terms I_{k+m}(g_k⊗h_m). Continuity of the chaos projections then identifies the n-th chaos
    of FG.
- **Item 12** (Remark 5.3, "for $d=3$ and $\beta>0$"; my O4): correct.
- **Item 13** (the note in the [CNN22] bibitem; it covers my O2): consistent with the evidence available.
  - arXiv v1 numbers the shear-based display (4.17).
  - arXiv:2402.06874, which cites the published version, refers to the same items as "Theorem B.1", "Remark B.2" and "(4.16)".
  - The published version itself could not be opened (paywalled). The note therefore rests on this secondary evidence, which
    is enough for a bibliographic note. This is not a required fix.
- **Item 14** ([Nu06], "Springer-Verlag, Berlin,"): matches Crossref (publisher Springer-Verlag, Berlin/Heidelberg; ISBN
  3540283285).
- No applied suggestion changes a theorem, proposition, proof or constant.
  - The only statements that changed are Lemma 2.2 (the case β = 0 and the positivity hypotheses), Remark 5.3 (title and
    β > 0) and Problem 7.3 (an open problem, not a result).
  - The declined suggestions (my O5, and the alternative forms of my O1, O2 and O6) were optional. Declining them leaves no
    gap.

### 4. Numbering, build, `code/`, STATUS.md, names
- **Numbering.** I rebuilt the audited draft (57eda8f) and the revision (891b809). Both have the same 48 `\newlabel` entries
  (43 cross-reference labels and 5 amsart TOC entries), with identical numbers.
  - Only page fields changed: Corollary 3.3 moved from p. 6 to p. 7, Corollary 4.2 from p. 8 to p. 9, and Problem 7.2 from
    p. 10 to p. 11. The stored title of Remark 5.3 also changed (RF5).
  - The 17 `\bibcite` entries are identical.
- **Build.** I copied `main.tex` to /tmp and ran four pdflatex passes. Each pass exited with status 0.
  - There are no errors, no undefined references or citations, and no overfull or underfull boxes. The only warning-like line
    is the `infwarerr` banner.
  - The PDF has 12 pages. The title and author metadata are correct, and the creator and producer fields are empty.
  - After masking /CreationDate, /ModDate and /ID, the PDF is byte-identical to the committed `main.pdf` (433975 bytes).
- **`code/`.** `git diff 57eda8f 891b809 -- code/` is empty, and the working tree matches 891b809.
  - My first-audit scratch script imports `code/first_order.py` (check (e)), and that run left a git-ignored
    `code/__pycache__/`, which was never committed.
  - I removed that directory in this re-review and set the script to write no bytecode. Its output is unchanged.
- **STATUS.md.**
  - The revision-1 md5 values (lines 110–111 and 280–282) match the files, and STATUS.md gives the length as 12 pp.
  - The md5 it records for this report (630cc6c…) matches the committed version. It changes with this appendix, as expected.
  - Its account of revision 1 agrees with `REVISIONS.md` and the diff.
  - My O8 is applied: the line numbers 376–377 and 381–382, flagged item 5, and the [Sh26] description.
- **Names.** I scanned the revised `main.tex`, the PDF text, `STATUS.md`, `REVISIONS.md` and `code/`.
  - The author line is exactly "Curated by Paata Ivanisvili", in `\author` and in `pdfauthor`.
  - The only mention of software agents is the unchanged acknowledgment line (line 417).

### Re-review verdict

**PASS.** All five required fixes are applied (RF1, RF2, RF4, RF5) or adequately replaced (RF3, by the new Problem 7.3). The
revision introduces no error, changes no theorem, proof, constant or number, and builds reproducibly. No required fix remains.
