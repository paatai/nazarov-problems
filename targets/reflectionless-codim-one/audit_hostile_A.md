# Hostile audit A — target `reflectionless-codim-one` (problem N052)

Curated by Paata Ivanisvili.

**Audited version:** `constructor_A.md`, md5 cff52ce1e5deddde3b45a049cc0e7d33, 511 lines, and `code_A/` (4 scripts).
**Role:** hostile auditor (audit A). I did not read `blind_reconstruction_A.md`.
**Started:** Sun Dec 20 11:24 PM PST 2026 (`TZ=America/Los_Angeles date`).

File history:

- 11:24 PM: skeleton created; reading of the report and the code done.
- 11:35 PM: append 1 (sources checked: JN13, JN19, MMMMM22, MMMM26, CLL26, Tol25, Tol26; first pass over Theorem A and Theorem C).
- 11:52 PM: append 2 (§3 Theorem C line by line; §4 numerics: re-run of `code_A/`, four independent scripts in `code_hostile_A/`).
- 12:08 AM (Dec 21): append 3 (§5 literature and novelty, with every arXiv id, quote and section number re-checked against the
  sources; §6 verdicts; §7 fixes; Suggested sheet wording).

## Status

**Complete.** No mathematical error in Theorem A, Corollaries A.1–A.2, Lemmas A.4–A.5, or Theorem C.
- Theorem A and both corollaries: **VALID**.
- Theorem C: **VALID WITH FIXES** for 0 < s < d−1 (one-sentence repair for d = 2, F4); **VALID** for s = d−1.
- The report's background sentences on known results overstate them (F5).
- F1, F2, F3, F6 and F7 are wording, credit and numbering.

Verdict table in §6, fixes in §7. The file ends with the suggested sheet wording.

## 1. Sources checked against the report (append 1, 11:35 PM)

Downloaded to /tmp only: arXiv:1507.08329 (JN19), 1309.6661 (JN13), 2609.32179 (CLL26), 2512.14534 (Tol25),
2607.16457 (Tol26), 2604.19143 (Marín–Martell–D. Mitrea–M. Mitrea, April 2026, "Characterizations of Lyapunov domains in
terms of Riesz transforms and the Plemelj–Privalov theorem", below MMMM26). The monograph MMMMM22 was read in a long
partial text copy found by web search; that copy has no reference list.

| Item cited in the report | What the source says | Verdict |
|---|---|---|
| JN19 definition (§1.2 of the report) | JN19 §2.3: μ diffuse ((x,y) ↦ \|x−y\|^{1−s} ∈ L¹_loc(μ×μ)) with restricted growth ∫_{\|x\|≥1}\|x\|^{−s−α}dμ < ∞; ⟨T(fμ),φ⟩ = ∬K(x−y)½[f(y)φ(x) − φ(y)f(x)]; for ∫f dμ = 0 and bounded Lipschitz φ, ⟨T(fμ),φ⟩ := ⟨T(fμ),ψφ⟩ + ∫T(fμ)(1−ψ)φ dμ with ψ ∈ Lip_0, ψ ≡ 1 near supp f; reflectionless iff ⟨T(fμ),1⟩ = 0 for all f ∈ Lip_0 with ∫f dμ = 0. For the Riesz kernel α = 1. | matches the report |
| JN13 definition | JN13 Def. 3.3 (Λ-good: Λ-nice and ‖T_{μ,δ}‖ ≤ Λ, K_δ = Ω(x)/max(δ,\|x\|)^{s+1}) and Def. 4.2: ⟨T_μ(1),ψ⟩ = 0 for all mean-zero ψ ∈ Lip_0, where (4.1) ⟨T_μ(1),ψ⟩ = ⟨T_μ(φ),ψ⟩ + ⟨∫(1−φ(y))[K(·−y) − K(z−y)]dμ(y), ψ⟩, φ ∈ L²(μ), φ ≡ 1 on 2B, T_μ the weak limit of T_{μ,δ}. | the report's description ("defines the pairing as the limit of the regularized pairings") is loose: JN13 pairs T_μ(1) against ψ, i.e. the transpose. The equivalence is still true: for Λ-good μ and φ ∈ Lip_0, antisymmetry gives ⟨T_μ(1),ψ⟩_{JN13} = −⟨T(ψμ),1⟩_{JN19}. **Fix F1** below. |
| Tolsa's definition (Tol25 p. 4, Tol26 §4) | "μ with n-polynomial growth, R_μ bounded in L²(μ), Rμ constant μ-a.e." | this is exactly the pointwise form of Lemma A.4; supports the equivalence claimed in Lemma A.4(2) and (R5). |
| MMMMM22 Definition 2.6 | "An open, nonempty, proper subset Ω of ℝ^n is called a UR domain provided ∂Ω is a UR set and H^{n−1}(∂Ω∖∂_*Ω) = 0"; ∂_* is the measure-theoretic boundary (2.14), ∂* the reduced boundary (2.21). Same as MMMM26 Def. 4.6, which attributes it to HMT10, Def. 3.7. | matches |
| MMMMM22 Proposition 3.4 | Σ closed UR set, k ∈ C^N(ℝ^n∖{0}) odd and positively homogeneous of degree 1−n, p ∈ (1,∞), w ∈ A_p; (3.76) T_ε, (3.77) T_*, (3.78) T; **(3.79)** ‖T_*f‖_{L^p(w)} ≤ C sup_{\|α\|≤N}‖∂^αk‖_{L^∞(S^{n−1})}‖f‖_{L^p(w)}; (3.80) uniform bounds for T_ε; **(3.81)** for f ∈ L¹(Σ, σ/(1+\|x\|^{n−1})) the limit (3.78) exists σ-a.e. and T is bounded on L^p(w); **(3.83)** the real transpose of T is −T on L^{p′}(w′). | matches (S1)–(S3) exactly. (S3) also follows in two lines from (S1)–(S2) and oddness of k by dominated convergence. |
| MMMMM22 (2.47)–(2.48) | (2.47): ∂_*Ω = ∂Ω for any set with a two-sided corkscrew condition. (2.48): by [DJ90, Theorem 1, p. 840], an open set with a two-sided corkscrew condition and Ahlfors regular boundary is a UR domain. | matches Corollary A.2 |
| MMMMM22 Lemma 2.3 (from Geometric Harmonic Analysis I, §5.10) | for an Ahlfors regular domain, Ω_− = ℝ^n∖Ω̄ is an AR domain with the same topological and measure-theoretic boundary and normal −ν | the report proves this itself in (P1); correct |
| MMMMM22 Introduction and (5.24) | "a uniformly rectifiable domain is a half-space iff its geometric measure theoretic outward unit normal is a constant vector" (Geometric Harmonic Analysis I, §5.10, based on HMT07) | **this is the shape step of Step 5**, already in print; the report reproves it (mollification + Helly) without citing it. **Fix F2** (credit). |
| CLL26 | Theorems 1.1–1.3 as the report says (energy E_P^⊥, Ḣ^{1/2} graph energy, a − a_∞ ∈ L², 0 < c_0 ≤ a, lower mass bound (1.3), flat outside a compact set). They say Tolsa's survey "lists the case 2 ≤ n ≤ d−1 as open, including the AD-regular codimension-one case". Their Theorem 1.1 "uses the coordinate tests and normalized cutoff functions of [JN19, Section 10]". | matches |
| Tol26 Question 4.10, Tol25 p. 5 | as quoted in the report; Tol25 Corollary 1.4 (codimension one, dim_H μ ≤ n+ε_n ⇒ {θ^{n,*} > 0} rectifiable and dense) is the only codimension-one partial result there, and it does not overlap Theorem A. | matches |
| JN19 §10, Proposition 10.2 | finite energy ∬\|x−y\|^{1−s}dμdμ < ∞ + reflectionless ⇒ μ = 0, proved by testing with the coordinate functions x_j and summing over j. | **Theorem C is a radially truncated version of this test** (x_j ↦ x_jφ(\|x\|)) plus a sign lemma. The report does not mention JN19 §10. **Fix F3** (credit). |

## 2. Theorem A: line-by-line check (append 1, 11:35 PM)

I re-derived every displayed identity of §§1–3 of the report. Summary (details of the non-trivial checks follow).

- **(K1)–(K4), (G1)–(G3), (P1)–(P5): correct.** ‖DK(z)‖ = (d−1)\|z\|^{−d} (eigenvalues 1 and 1−d of \|z\|^{−d}(I − d ẑẑ^T)), so (K2) holds with
  (d−1)2^d ≤ d2^d. (P5) is the rearrangement inequality for the radially decreasing \|x−y\|^{1−d}.
- **Lemma A.4(1): correct.** For \|x\| < M and \|y\| ≥ 2M, \|x−y\| > M > ε and \|y\| > 1, so the μ_2 part is exactly W_2(x). The bound
  \|a_1(x,ε)\| ≤ μ(B(0,2M)) uses \|K(−y)\| ≤ 1 on \|y\| > 1. m_M ∈ L²(σ\|_{B(0,M)}) by (S1).
- **Lemma A.4(2): correct**, including the bookkeeping asked about in the audit guide. In the bracket f(y)ψ(x) − ψ(y)f(x), the
  integrand vanishes unless both x and y lie in supp f ∪ supp ψ, so the majorant C\|x−y\|^{2−d}1_{B(0,M)}(x)1_{B(0,M)}(y) is
  μ×μ-integrable by (G3) (for d = 2 it is a bounded function on a set of finite measure). On {\|x−y\| > ε} the two halves are
  absolutely integrable (bounded by ε^{1−d}‖f‖_{L¹(μ)}‖ψ‖_{L¹(μ)}) and equal after x ↔ y, giving I_1 = −lim∫f T_ε(ψμ)dμ. For
  1−ψ(x) ≠ 0 one has \|x\| ≥ 2ρ_0, hence \|y−x\| > ρ_0 > ε and \|x\| > 1 for y ∈ supp f; splitting dμ = ψdμ + (1−ψ)dμ in R̃_εμ(y)
  gives exactly T_ε(ψμ)(y) + G̃(y) − R̃_εμ(y) = c_ψ(y,ε). \|c_ψ(y,ε) − c_ψ\| ≤ μ(B̄(y,ε)) ≤ C_1ε^{d−1}. Dominated convergence
  with majorant C‖f‖_∞m_M is legitimate (μ ≪ σ, h ≤ C, ε < ρ_0 < M).
- **Lemma A.4(3) and the converse: correct.** So, for μ = hσ as in Theorem A, "reflectionless (JN19)" ⟺ "R̃μ = A σ-a.e. for some
  constant A" ⟺ (by §1 above) "reflectionless (JN13)" ⟺ Tolsa's "Rμ constant μ-a.e.". R̃μ is well defined σ-a.e.; changing the
  renormalization 1_{\|y\|>1} changes R̃μ by a constant vector, so the statement "R̃μ ≡ const" is renormalization-free.
- **Lemma A.5(a): correct.** Signs: with ν the outer normal of Ω_+, the blow-up of Ω_± at y ∈ ∂*Ω_+ is H_y^∓ = {±z·ν(y) < 0}, each a
  half-space through 0, so the excision term tends to +(ω_d/2)χ(y) for both Ω_+ and Ω_−, and it enters with a minus sign:
  ∫_{Ω_±}η_εK·∇χ = ±∫_Γχη_εK·ν dσ − ∫_{Ω_±}χK·∇η_ε. Flat check: Ω_+ = {x_d > 0}, ν = −e_d, P ≡ 0, and a direct excision by a
  half-ball gives Θ^+(y) = −(ω_d/2)χ(y). The identity η_ε(x) = ∫_1^2η′(t)1_{\|x−y\|>εt}dt is right (for \|x−y\|/ε ≤ 1, between 1
  and 2, and ≥ 2 separately); η′ may change sign, and only ‖η′‖_{L¹} sup_{t∈[1,2]}\|P_{εt}(y) − P(y)\| → 0 is used. The curl
  identity has no excision term because ∇η_ε ∥ (x−y) ∥ K(x−y), so K_k∂_jη_ε − K_j∂_kη_ε ≡ 0, and ∂_jK_k = ∂_kK_j off 0. The
  evaluation set (∂*Ω_+ ∩ {P, P_jk exist}) has full σ-measure by (F3), the hypothesis H^{d−1}(Γ∖∂_*Ω) = 0, and (S2) applied to
  the 2d functions χν_j.
- **Lemma A.5(b): correct.** P = −Σ_jT_j(χν_j) because K(x−y) = −K(y−x); (S3) with f = χν_j, g = h_1 gives
  ∫Ph_1 = Σ_j∫χν_jT_j(h_1) = ∫χν·T(h_1); the curl version gives ∫P_{jk}h_1 = ∫χ[ν_jT_k(h_1) − ν_kT_j(h_1)]. With
  T(h_1) = R̃μ + a_1 − W_2 (Lemma A.4(1)) and the smooth part F = W_2 − a_1 − A, the constants and W_2 cancel exactly. The two
  consistency checks (sum of the ± identities gives div W = ω_dμ and curl W = 0) hold.
- **Step 3: correct.** Subtracting the "−" identity from the "+" one: the excision terms −(ω_d/2)∫χdμ are equal and cancel, the
  boundary terms double to 2∫χν·(R̃μ−A)dσ, which vanishes because R̃μ = A σ-a.e. (this uses h > 0 σ-a.e.). ΔG_k = ∂_k div G +
  Σ_j∂_j(∂_jG_k − ∂_kG_j) = 0, Weyl's lemma.
  *Where two-sidedness enters:* only in (P1), i.e. Gauss–Green on Ω_+ and on Ω_− with the same measure σ and opposite normals,
  and the blow-up at σ-a.e. point. Points of Γ∖∂*Ω_+ (corners, cusps, points of density 0 or 1) form a σ-null set, so they never
  enter: every use of Lemma A.5(a) is inside a σ- or μ-integral. If H^{d−1}(Γ∖∂_*Ω) > 0 (a "crack" with Ω on both sides, density
  1), the blow-up of Ω_+ at crack points is all of ℝ^d, the excision constants become ω_d (for Ω_+) and 0 (for Ω_−), and the
  crack carries no Gauss–Green term: the gluing then produces a non-zero source on the crack. So the hypothesis is used and is
  the right one.
- **Step 4: correct.** \|G\| = \|W − A\| a.e.; I, II, III as stated; ⨍_{B_R}\|G\| ≤ C(1 + log R); the L¹ gradient estimate for harmonic
  functions [Evans §2.2, Thm 7] on B(x,R) ⊂ B(0,2R) gives \|∇G(x)\| ≤ C(1+log 2R)/R → 0. Liouville with logarithmic growth of
  averages is fine (any growth o(R) of the L¹ averages suffices).
- **Step 5: correct.** b·ν = −(ω_d/2)h and ν ∧ b = 0 σ-a.e. (equality of the L¹_loc(σ) densities of two vector measures);
  h > 0 forces b ≠ 0, ν = −b/\|b\|, h ≡ 2\|b\|/ω_d. The shape argument (Dχ_{Ω_+} = eσ ⇒ χ_{Ω_+} = g(x·e) a.e. with g monotone
  ⇒ \|Ω_+ Δ H\| = 0 ⇒ Γ = supp σ = ∂H ⇒ Ω_+ = H) is correct; it is the known lemma quoted in MMMMM22 (see Fix F2).
  *Disconnected Ω (slabs):* Steps 3–4 never use connectedness; a slab or the complement of a closed slab would give two values
  ±e of ν on the two planes, contradicting ν = −b/\|b\| σ-a.e. So slabs are excluded by the proof itself. Direct check (h ≡ c_1
  on {x_d = 0}, c_2 on {x_d = 1}): R̃μ(top) − R̃μ(bottom) = (ω_d/2)(c_1+c_2)e_d ≠ 0, so the slab measure is not reflectionless
  (numerical confirmation in §4 below).

No error found in Theorem A so far.

## Plan of the audit (all items done; results in §§1–7)

1. Lemma A.4 (pointwise form of reflectionlessness; renormalised Riesz transform; limit interchanges).
2. Lemma A.5(a), (b) (excision constant ω_d/2, smooth versus sharp truncation, transpose identity, signs).
3. Step 3 (gluing; where two-sidedness enters).
4. Step 4 (log growth; Liouville).
5. Step 5 (identification of Ω; slabs and disconnected Ω).
6. Cited results: MMMMM22 Definition 2.6 and Proposition 3.4; David–Jerison; JN13 versus JN19 definitions.
7. Theorem C (polar disintegration, shell lemma, domination, diagonal, endpoint s = d−1, atom at 0).
8. Numerics: re-run `code_A/`; independent checks in `code_hostile_A/`.
9. Literature and novelty.

## 3. Theorem C: line-by-line check (append 2, 11:52 PM)

- **§4.1, convergence of the pairing and of the tail: correct.** Since ∫f dμ = 0, T(fμ)(x) = ∫[K_s(x−y) − K_s(x)]f(y)dμ(y), so
  \|T(fμ)(x)\| ≤ C_f\|x\|^{−s−1} for \|x\| ≥ 2ρ_0, and ∫_{\|x\|≥R}\|x\|^{−s−1}dμ ≤ C/R by a dyadic sum.
- **§4.1, "Known parts": overstated.** JN19 Proposition 3.3 reads "If s ∈ (d−1,d), then the only *nice* reflectionless measure for
  the s-dimensional Riesz transform is the zero measure" (nice: μ(B(x,r)) ≤ Λr^s), and JN13 Proposition 1.3 is stated inside the
  Λ-good class of JN13 Def. 4.2. The report's "there no nonzero reflectionless measures exist at all" must say "no nonzero nice
  reflectionless measures". **Fix F5.** (The sibling target `reflectionless-products` claims rotation-invariant reflectionless
  measures for s ∈ (d−1,d) without s-growth; I did not audit that claim, but it is consistent with JN19 and shows the word "nice"
  matters.) The comparison "[PT15] (all measures)" is also too broad: PT15 assume an L²-bounded s-Riesz transform (see F5).
- **§4.2 polar disintegration: correct**, including d = 2 (SO(2) is transitive on circles and the invariant probability on a
  sphere is unique). μ({0}) = 0 follows from the growth bound.
- **Lemma C.1: correct.** (a) dist(y, S_r) ≤ \|x−y\| for x ∈ S_r; (b) as stated; (c) ‖DK_s(w)‖ = max(1,s)\|w\|^{−s−1} (eigenvalues
  \|w\|^{−s−1} and −s\|w\|^{−s−1}), and \|z−x\| ≥ r/2 on the segment [0,y]; (d) as stated.
- **Lemma C.2: correct, one cosmetic gap.** Step 1: div K_s = (d−1−s)\|z\|^{−s−1} off 0, sphere term O(δ^{d−1−s}). Step 2: "E_r(y) is
  fixed by the stabilizer of y, hence parallel to y" is true for d ≥ 3 (the stabilizer SO(d−1) fixes no nonzero vector of y^⊥),
  but for d = 2 the stabilizer of y in SO(2) is trivial. Since σ_r is O(d)-invariant, E_r(Qy) = QE_r(y) for Q ∈ O(d), and the
  reflection in the line ℝy gives E_r(y) ∥ y. **Fix F4** (one sentence). Step 3 (Vitali at t = r): correct. Step 4: both sides of
  the tested identity carry the factor ω_d from polar coordinates; the report drops it on both sides, harmless. Every
  g ∈ C_c^∞((0,∞)) equals θ′ for θ(t) = −∫_t^∞ g, which is constant near 0, so Φ − Ψ is a.e. constant; both are continuous and
  tend to 0 at 0. Step 5 and the diagonal identity ((x−y)·y = −½\|x−y\|² on S_r × S_r): correct. J < 0 for **all** r, ρ > 0.
- **Lemma C.2′: correct.** div E_r = ω_dσ_r (σ_r normalized), Φ = 1_{(r,∞)}, J(r,ρ) = −ρ^{2−d}1_{ρ>r} for r ≠ ρ;
  D_{d−1}(r) = r^{2−d} for d ≥ 3 and D_1 ≡ 1 for d = 2.
- **Proof of Theorem C: correct.**
  - f_i mean zero: the rotation by π in the (e_i, e_j)-plane, j ≠ i (needs d ≥ 2). Reflectionlessness is a vector condition, so
    each ⟨T^i(f_iμ),1⟩ vanishes.
  - Step 1: g_R(x,x) = 0 and g_R is Lipschitz in each variable, so \|g_R\| ≤ L_R\|x−y\|; g_R = 0 unless x, y ∈ B(0,2R) because
    supp φ ⊂ [a/2, 2b] ⊂ [0, 2R).
  - Step 2: ∬(x−y)·x\|x−y\|^{−s−1}dσ_r(x)dσ_ρ(y) = −J(ρ,r) (rename x ↔ y); separate integrability as stated; diagonal
    k_R = −φ(r)Ψ(r/R)\|x−y\|^{1−s}. If ν has atoms the diagonal has positive ν×ν-measure and is handled by the diagonal formula.
  - Step 3: the three ranges r < a/4 (ρ − r ≥ a/4), a/4 ≤ r < 4b, r ≥ 4b ≥ 2ρ cover (0,∞); ∫M dν < ∞ uses only μ(B(0,4b)) < ∞ and
    ∫_{\|x\|≥4b}\|x\|^{−s−1}dμ < ∞. The endpoint bound is as stated.
  - Step 4: symmetrization legitimate; S = ∬φ(ρ)J(r,ρ)dν(r)dν(ρ) < 0. Endpoint: I_∞(r,ρ) = −φ(max(r,ρ))max(r,ρ)^{2−d}, the
    diagonal value −φ(r)r^{2−d} matching; the integrand is < 0 on [a,b]², so S < 0.
- **Atom at the origin.** δ_0 is rotation-invariant, and for s ≤ 1 it is formally reflectionless (f(0) = 0 forces T(fδ_0) = 0) and
  "diffuse" in the JN19 sense. So some hypothesis excluding atoms at 0 is needed; the growth bound does it.
- **Remark (optional strengthening, checked).** The upper growth bound is used only through (i) μ({0}) = 0, (ii)
  \|x−y\|^{1−s} ∈ L¹_loc(μ×μ) (integrability of k_R), (iii) ∫_{\|x\|≥1}\|x\|^{−s−1}dμ < ∞ (tail term, now o(1) instead of O(1/R), and
  ∫M dν). (ii) and (iii) are the JN19 standing hypotheses. So Theorem C holds for every rotation-invariant μ in the JN19 class with
  μ({0}) = 0, for 0 < s ≤ d−1. Not needed for the sheet.
- **Credit.** The test functions are a radial truncation of the coordinate tests x_j of JN19 §10 (Proposition 10.2: finite
  energy + reflectionless ⇒ μ = 0). The new ingredient is the sign lemma C.2/C.2′, which handles infinite energy. **Fix F3.**

No mathematical error found in Theorem C. Fixes F3–F5 are wording and credit.

## 4. Numerics (append 2, 11:52 PM)

All runs single-threaded, `nice -n 10`, at most two cores (`taskset -c 0` / `-c 1`).

**Re-run of `code_A/`.** All four scripts were copied to /tmp and re-run; all four outputs are byte-identical to the stored
`.out` files (`flat_constant_check`, `shell_endpoint_check`, `shell_lemma_check`: 5 s, `weak_jump_check`: 3 s).

**Independent checks in `code_hostile_A/`** (no code shared with `code_A/`; each `.py` has its `.out`):

| Script | What it tests, and how | Result |
|---|---|---|
| `shell_potential_check.py` | Lemma C.2 by a different route: J = −ρu′(ρ)/(1−s) with u the shell **potential** (derivative by mpmath), against the field integral in the variable t = x·e/r (code_A uses the angle) and the flux formula; d = 2, …, 6 (code_A: 3, 4, 5); Monte Carlo; Lemma C.2′ against Newton | potential vs field: max rel. diff. 7.4e−7 (worst where \|J\| ≈ 1e−10), **J < 0 in 300/300 cases**; flux vs potential 8.2e−8 (subset with d−1−s ≥ ½; the flux route drops a window \|t−r\| < 1e−18 r, a precision limit only); Newton max abs. dev. 5.9e−13 (d = 2..6); Monte Carlo within ≈1.5 standard errors; control s = 2.5, d = 3: J(1.03, 1) = +1.2855 (MC +1.31 ± 0.03), sign change confirmed |
| `theoremC_pairing_mc.py` | Step 2 of Theorem C: S = Σ_i⟨T^i(f_iμ),1⟩ estimated by Monte Carlo **directly from the antisymmetrized double integral** for μ = four shells (radii 0.5, 1, 1.7, 3; masses 1, 2, 0.7, 1.5), against ∬φ(ρ)J(r,ρ)dνdν; d = 2, 3, 4; s = 0.5, 1.5, 2, 2.5, 3; two choices of φ (one vanishing on two shells) | agreement within ≈1.5 standard errors in all 10 cases (the cases with s ≥ (d+1)/2 are noisier: the same-shell integrand has infinite variance there); **S < 0 in all cases** |
| `slab_wedge_pairing_d2.py` | Lemma A.4(2) in d = 2 for two non-flat configurations, with ⟨T(fμ),1⟩ computed **from the JN19 definition** (antisymmetrized double integral with a smooth cutoff ψ = 1 on B(0,L), plus the tail ∫T(fμ)(1−ψ)dμ) for L = 10, 20, 40, against −∫f R̃μ dμ with R̃μ from separate principal-value quadrature | **wedge** (two rays at angle 0.4 above the horizontal, h = 1, f = bump at distance 1 minus bump at distance 3 on one ray): pairing (≈1e−13, 0.153563321), equal to −∫fR̃μdμ to 1.6e−13 for every L; R̃μ(tu_1) − R̃μ(u_1) = (log t)(u_1+u_2) to 1e−15. **Slab** (densities 1 and ½): pairing (≈1e−16, −0.418454313) = −πc_2(c_1+c_2)∫g e_2 to 2e−13. Both nonzero: neither measure is reflectionless, as Theorem A predicts |
| `lemma_A5_polygon_d2.py` | Lemma A.5(a) in d = 2 on a **non-convex** L-shaped polygon with a non-symmetric Gaussian-type χ: Θ^± by quadrature in polar coordinates about y (Gauss–Legendre in r on the pieces of each ray inside Ω_±), P(y) by quadrature along the edges | at 5 side points (two next to the reflex corner, where rays cross the boundary several times): Θ^± = ±P − πχ(y), max error 5.8e−15. At the convex corner (angle π/2) and the reflex corner (angle 3π/2), π is replaced by the interior angle α (for Ω_+) and 2π − α (for Ω_−), exactly as the blow-up predicts; corners are σ-null, so the lemma is unaffected |

The numerics agree with every claim they test. They are evidence only; the verdicts rest on the line-by-line checks.

## 5. Literature and novelty (append 3, 11:58 PM)

Papers downloaded to /tmp only. Additional sources read in this append: PT15 (arXiv:1502.01483), JN14 (arXiv:1307.1156),
NToV14 (arXiv:1212.5229), MMV16 (arXiv:1410.2444), Engelstein–Jeznach–Mayboroda (arXiv:2208.07342, "Non-local distance functions
and geometric regularity", below EJM22), Tolsa arXiv:2509.26547 (BAUPP/BWGL criteria).

**Searches.**
- arXiv search, all metadata fields, for "reflectionless" (40 newest; re-run at 12:05 AM) and abstract search for
  "reflectionless measure" (all years). Hits in harmonic analysis: only JN13, JN19, the general-theory paper of Jaye–Nazarov
  (arXiv:1409.8556), PT15, CLL26, and Melnikov–Poltoratski–Volberg, "Uniqueness theorems for Cauchy integrals"
  (arXiv:0704.0621). The other hits are in spectral theory or physics.
- Recent arXiv lists of Puliatti, Mourgoglou, Tolsa (2025–2026: Tolsa 2509.26547; Merlo–Mourgoglou–Puliatti 2505.23478 and
  2610.40135; Mourgoglou–Puliatti–Tolsa 2611.24519; Hoffman–Hyde–Mourgoglou 2610.42142) and the two-phase papers (AMTV
  1609.06133, Azzam–Mourgoglou–Tolsa 1710.10111, Prats–Tolsa 1904.00751, Tolsa–Toro 2209.14346, Tolsa 2401.14568). Titles and
  abstracts checked (all ids re-verified at 12:05 AM): none concerns reflectionless measures, or constant Riesz transforms on
  two-sided boundaries. The full text of 2509.26547 does not contain the word "reflectionless".
- Works citing JN19. A citation database indexes 6 of them; the N052 sheet's own check (2026-12-06) lists 15, none settling (a).
  The only one not by Jaye, Nazarov or Tolsa is EJM22 (regularized non-local distance functions). It says that "checking the
  initial condition of their theory even for the Riesz transform is still unattainable" (Introduction), so there is no overlap.
  A second citation database was over its daily quota during this audit; I did not retry it.

**Closest sources, read.**
- **NToV14.** The toy flattening lemma (§7, Lemma 2) and the flattening lemma (§11, Proposition 6) concern Riesz transforms of
  densities on a hyperplane and quantitative flatness. No classification of reflectionless measures with non-flat support; the
  word does not occur.
- **JN14 (planar AD-regular case).** The flatness statement is Proposition 8.5 in arXiv:1307.1156v1. The report and the sheet say
  "Proposition 9.1", but in v1 the number 9.1 belongs to Lemma 9.1 and to subsection 9.1 (see F6). Mechanism:
  - Lemma 9.1: C̃μ(1) = κ μ-a.e.
  - Lemma 9.2 (the resolvent identity, a variant of Melnikov–Poltoratski–Volberg, Theorem 2.2): [C̃μ(1)(z)]² = 2κ·C̃μ(1)(z)
    for z ∉ supp μ. So off the support C̃μ(1) takes only the values 0 and 2κ, and is constant on each component.
  - A tangent-measure analysis (§10) follows.

  Theorem A reaches the same structure, W = A ± b on the two sides (Step 4), in every dimension. It uses the two-sided
  hypothesis instead of complex analysis.
- **MMV16.** Hölder/VMO characterizations of Lyapunov domains with compact boundary via boundary Riesz transforms. There is no
  "constant Riesz transform ⇒ half-space" statement (the only half-space mention is local, §2).
- **PT15.** Their definition: no point masses, R^s_μ bounded on L²(μ) (hence s-growth), and ⟨R^sμ,ψ⟩ = 0 for mean-zero
  ψ ∈ Lip_0. Theorem 1.1: no nonzero such μ for 0 < s < 1. Theorem C assumes no L² bound, so for 0 < s < 1 it is not formally
  contained in PT15 (see F5).
- **Tolsa's ICM 2026 survey (arXiv:2607.16457, §4):** "It is not known if they are all n-flat even in the n-Ahlfors regular case
  with n = d−1", then Question 4.10. The same sentence is in Tolsa arXiv:2512.14534, where the sheet quotes it as [Tol25].
  The survey's definition: n-growth, R_μ bounded on L²(μ), and Rμ constant μ-a.e. in the BMO sense.
  - For μ = hσ with h ≤ C on a UR boundary, the first two conditions hold automatically.
  - The third says that the renormalized principal value R̃μ (one representative of the BMO class) is constant σ-a.e. That is
    the starting point of Steps 3–5 and, by Lemma A.4, is equivalent to the JN19 definition. So Theorem A applies with the
    survey's definition too.
  - Conversely, an n-Ahlfors regular μ with supp μ = ∂Ω, Ω a UR domain, has the form hσ with c ≤ h ≤ C.

  **So Theorem A answers Question 4.10 for n = d−1 and n-Ahlfors regular μ whenever supp μ bounds a UR domain.**
- **Two-phase problems (KT06, KPT09, AMTV19).** The basic mechanism: if u^± ≥ 0 vanish on Γ, are harmonic on Ω_± and have equal
  normal derivatives (ω^+ = ω^−), then u^+ on Ω_+ and −u^− on Ω_− glue to a harmonic function. Blow-ups are zero sets of
  homogeneous harmonic polynomials (KPT09). Non-flat ones exist in ℝ⁴, for example the cone {x_1² + x_2² = x_3² + x_4²}; its
  two complementary components are cones over solid tori, and both are two-sided chord-arc.
  By Remark R1 of the report, G = ∇w with w = ±(V − A·x), V a renormalized single-layer potential of μ. **Step 3 is exactly this
  gluing applied to V.** What is specific here:
  - reflectionlessness supplies the matching of the two normal derivatives;
  - h ≤ C supplies the logarithmic growth that excludes the non-linear harmonic polynomials. On the cone above, ±u with
    u = x_1² + x_2² − x_3² − x_4² glue to u itself, but the matching density is |∇u|, which is unbounded; such μ violate h ≤ C
    and even the JN19 restricted growth.
- **Scope check for Step 5.** Step 5 needs the normal to be constant σ-a.e., on a boundary with H^{d−1}(∂Ω∖∂_*Ω) = 0, and
  both conditions matter:
  - Tolsa (arXiv:2401.14568, abstract) builds a planar domain, not a half-plane, whose outward normal is constant ω^+-a.e.
  - The half-space {x_d > 0} with a closed (d−1)-disc in {x_d = 1} removed has constant normal on ∂_*Ω, but is not a
    half-space.

  Neither example is a UR domain, and Step 5 uses exactly these two conditions, so there is no conflict.

**Novelty verdict.** I found no written statement of Theorem A or of Theorem C.
- **Theorem A** extends CLL26 in codimension one (no Ḣ^{1/2} energy, no L² density deviation, no lower density bound c_0, no
  large-scale mass bound, supports beyond graphs). It settles Tolsa's Question 4.10 (n = d−1) for supports bounding UR domains.
  All the ingredients are standard: two-phase gluing, UR singular integrals, and the constant-normal lemma. The combination
  appears new. Experts might regard the gluing step as folklore, but I found no source that applies it to reflectionless
  measures.
- **Theorem C**: the closest source is JN19 §10 (finite energy). The shell sign lemma is the new ingredient.

**Proposed credit line.** "The proof of Theorem A combines the two-phase gluing argument (as in Kenig–Toro [KT06] and
Kenig–Preiss–Toro [KPT09]) with the theory of singular integrals on uniformly rectifiable domains ([HMT10]; [MMMMM22,
Proposition 3.4]) and the characterization of half-spaces among UR domains by a constant normal ([MMM22, §5.10], after [HMT07];
quoted in the Introduction of [MMMMM22] and in the remark before (5.24) there). In the plane the analogous two-value structure
was obtained by Jaye and Nazarov [JN14, Lemma 9.2] through a resolvent identity going back to Melnikov, Poltoratski and Volberg.
Theorem C tests reflectionlessness with radial truncations of the coordinate functions, as in [JN19, §10], and uses a sign
lemma for the interaction of two spheres (Newton's shell theorem when s = d−1)."

References for the credit line: [HMT07] S. Hofmann, M. Mitrea, M. Taylor, Geometric and transformational properties of Lipschitz
domains, Semmes–Kenig–Toro domains, and other classes of finite perimeter domains, J. Geom. Anal. 17 (2007), 593–647.
[MMM22] D. Mitrea, I. Mitrea, M. Mitrea, Geometric Harmonic Analysis I, Developments in Mathematics 72 (2022).
These are references [59] and [111] of MMMMM22. I identified them from how the book uses them: [59, Proposition 3.1, p. 610]
and the "transformational properties under bi-Lipschitz maps established in [59]"; [111, §§5.6, 5.10, 8.2, 8.4, 8.6] for
perimeter and nontangential maximal function results. The book's reference list itself was not available to me.

## 6. Verdicts (append 3)

| Claim | Verdict | Comment |
|---|---|---|
| Lemma A.4 (1), (2), (3) and the converse | **VALID** | interchanges, majorant, localisation and sign checked (§2); identity (2) confirmed from the definition on a wedge and a slab to 2e−13 (§4) |
| Lemma A.5 (a), (b) | **VALID** | sign and value ω_d/2 of the excision term, smooth truncation, no curl excision, transpose identity checked (§2); (a) confirmed on a non-convex polygon (d = 2) and an ellipsoid (d = 3) |
| Steps 3, 4, 5 | **VALID** | jump terms cancel, Weyl, log growth plus Liouville, constant normal ⇒ half-space; slabs and disconnected Ω are excluded by the proof itself |
| **Theorem A** | **VALID** | editorial fixes F1, F2, F7 (wording and credit; no change to the proof) |
| **Corollary A.1** (Lipschitz graphs, Claim 1a) | **VALID** | the cone argument gives ∂_*Ω = Γ |
| **Corollary A.2** (two-sided corkscrew domains with AR boundary, NTA with AR boundary, two-sided chord-arc; Claim 1a′) | **VALID** | MMMMM22 (2.47)–(2.48), from David–Jerison 1990, checked |
| Remarks R4 (compact boundaries), R5 (equivalent form), R6 (slabs) | **VALID** | R6 confirmed numerically |
| Lemma C.1, Lemma C.2′ | **VALID** | |
| Lemma C.2 (shell lemma) | **VALID WITH FIXES** | F4: the stabilizer argument fails for d = 2 as written; one-sentence repair |
| **Theorem C (i)**, 0 < s < d−1 | **VALID WITH FIXES** | F4 (d = 2 only); F3, F5 are credit and wording |
| **Theorem C (ii)**, s = d−1 | **VALID** | Newton's theorem, diagonal and domination checked |
| §4.1 "Known parts", ledger row C, PT15 bullet | **INVALID as worded** | F5: "no nonzero reflectionless measures at all" (s ∈ (d−1,d)) and "[PT15] (all measures)" overstate the cited results |
| Novelty "new as far as we can tell" | **VALID** (as far as I can tell) | with the credit line of §5 |
| Numerics of `code_A/` | **VALID** | re-run reproduces every output byte for byte |

No GAP, and no mathematical error in Theorem A or Theorem C.

## 7. Fixes (append 3)

- **F1** (report §1.2, Theorem A "either definition"). JN13 does not "define the pairing as the limit of the regularized pairings".
  JN13 Def. 4.2 with (4.1) requires ⟨T_μ(1),ψ⟩ = 0 for all mean-zero ψ ∈ Lip_0, with T_μ the weak limit of T_{μ,δ}. For
  Λ-good μ, antisymmetry gives ⟨T_μ(1),ψ⟩_{JN13} = −⟨T(ψμ),1⟩_{JN19}, and μ = hσ is Λ-good (UR boundary, h ≤ C). So the two
  definitions agree here; replace the sentence accordingly.
- **F2** (Step 5, credit). "A UR domain whose GMT outward unit normal is constant is a half-space" is in print: [MMM22, §5.10],
  after [HMT07], quoted in [MMMMM22, Introduction, and the remark before (5.24)]. Cite it; the report's own proof (mollification
  and Helly) may stay.
- **F3** (Theorem C, credit). Say that f_i = x_iφ(\|x\|) is a radial truncation of the coordinate tests of [JN19, §10,
  Proposition 10.2] (finite energy ⇒ μ = 0), and that the new ingredient is the sign lemma C.2/C.2′.
- **F4** (Lemma C.2, step 2). For d = 2 the stabilizer of y ≠ 0 in SO(2) is trivial. Replace by: "σ_r is O(d)-invariant, so
  E_r(Qy) = QE_r(y) for Q ∈ O(d); the reflection in the line ℝy fixes y, hence E_r(y) ∥ y."
- **F5** (§4.1 "Known parts", ledger row C, novelty bullet on PT15).
  - JN19 Proposition 3.3 is about *nice* measures (μ(B(x,r)) ≤ Λr^s), and JN13 Proposition 1.3 is inside the Λ-good class.
    Write "no nonzero nice reflectionless measures exist", not "at all".
  - PT15 assumes R^s_μ bounded on L²(μ). Replace "[PT15] (all measures)" by "[PT15] (all measures with L²-bounded s-Riesz
    transform)".
  - Replace "new only for 1 ≤ s ≤ d−1" by "new for 1 ≤ s ≤ d−1; for 0 < s < 1 it reproves the rotation-invariant case of
    [PT15] without the L² hypothesis".
- **F6** (numbering). The JN14 flatness statement is Proposition 8.5 in arXiv:1307.1156v1. The report (and the sheet) cite
  "Proposition 9.1", which in v1 is the number of Lemma 9.1 (C̃μ(1) = κ μ-a.e.) and of subsection 9.1 (the resolvent
  identity). Check against the published numbering (LNM 2116) before keeping 9.1.
- **F7** (novelty paragraph). Replace "could be regarded as folklore by experts. We found no written source" by the credit line
  of §5. Step 3 is the two-phase gluing (KT06, KPT09) applied to the renormalized single-layer potential (Remark R1), and
  JN14 Lemma 9.2 (resolvent identity) is the planar analogue of the two-value conclusion of Step 4.

Optional remarks (not needed for validity):
- (S3) follows from (S1)–(S2) and oddness of the kernel.
- Theorem C holds for every rotation-invariant μ in the JN19 class with μ({0}) = 0 (§3). The atom δ_0 shows that μ({0}) = 0
  cannot be dropped when s ≤ 1.
- The cone example of §5 shows where Step 4 needs h ≤ C.

## Suggested sheet wording

Status label: "claimed, audit pending" until the blind reconstruction is in. If it agrees, then "verified". Only the claims that
are VALID above are stated.

Theorem C for 0 < s < d−1 is included because its only defect is the d = 2 proof step repaired in F4. The statement is not in
doubt. For wording that is VALID exactly as the report wrote it, restrict Theorem C to s = d−1, or to d ≥ 3.

```latex
\textbf{Answer.} Partial: Question 1.2(b) holds in codimension one when the support bounds a
uniformly rectifiable domain, and Question 1.2(a)--(b) hold for rotation-invariant measures
with $0<s\le d-1$. The general case remains open.

\textbf{Progress.} \emph{Theorem A.} Let $d\ge2$, let $\Omega\subset\R^d$ be a UR domain
($\partial\Omega$ uniformly rectifiable and $\mathcal H^{d-1}(\partial\Omega\setminus\partial_*\Omega)=0$),
and let $\mu=h\,\mathcal H^{d-1}|_{\partial\Omega}$ with $0<h\le C$ a.e. If $\mu$ is reflectionless
for the $(d-1)$-Riesz transform, then $\Omega$ is an open half-space and $h$ is constant. This
covers Lipschitz graphs, two-sided chord-arc domains and two-sided corkscrew (e.g.\ NTA) domains
with Ahlfors regular boundary. For $(d-1)$-Ahlfors regular $\mu$ it answers
\cite[Question~4.10]{Tol26} ($n=d-1$) whenever $\operatorname{supp}\mu$ bounds a UR domain, and
in codimension one it removes the energy, $L^2$-deviation, lower-density and large-scale mass
hypotheses of \cite{CLL26}. Reflectionlessness is equivalent to the renormalized principal value
$\widetilde R\mu$ being a constant $A$ a.e.\ on $\partial\Omega$; the field $\widetilde R\mu-A$ on
$\Omega$ and $A-\widetilde R\mu$ on $\R^d\setminus\overline\Omega$ then glue to a harmonic field
on $\R^d$ (two-phase gluing as in Kenig--Toro), which grows at most logarithmically and is
therefore constant; hence the normal of $\Omega$ is constant and $\Omega$ is a half-space.
Tools: singular integrals on UR sets (Mar\'in--Martell--D.~Mitrea--I.~Mitrea--M.~Mitrea,
Prop.~3.4) and the constant-normal characterization of half-spaces among UR domains
(D.~Mitrea--I.~Mitrea--M.~Mitrea, after Hofmann--Mitrea--Taylor).
\emph{Theorem C.} If $0<s\le d-1$ and $\mu$ is rotation-invariant with $\mu(B(x,r))\le Cr^s$
and reflectionless for the $s$-Riesz transform, then $\mu=0$. The proof tests with
$f_i=x_i\varphi(|x|)$, a radial truncation of the coordinate test of \cite[\S10]{JN19}. Let
$\nu$ be the image of $\mu$ under $x\mapsto|x|$ and
$J(r,\rho)=\iint(x-y)\cdot y\,|x-y|^{-s-1}\,d\sigma_r(x)\,d\sigma_\rho(y)$ the interaction of
two normalized spheres. For $s<d-1$, $\sum_i\langle R_i(f_i\mu),1\rangle
=\iint\varphi(\rho)J(r,\rho)\,d\nu(r)\,d\nu(\rho)$, and $J<0$ because
$\operatorname{div}(x/|x|^{s+1})=(d-1-s)|x|^{-s-1}>0$. For $s=d-1$, Newton's shell theorem gives
$\sum_i\langle R_i(f_i\mu),1\rangle=-\tfrac12\iint\varphi(\max(r,\rho))\max(r,\rho)^{2-d}\,
d\nu(r)\,d\nu(\rho)$. If $\mu\ne0$, choose $\varphi\ge0$ positive on an interval $[a,b]$ with
$\nu([a,b])>0$; in both cases the sum is then negative, which contradicts reflectionlessness.
This is new for
$1\le s\le d-1$ (for non-integer $s\in(1,d-1)$ it is the rotation-invariant case of (a)); for
$0<s<1$ it reproves the rotation-invariant case of \cite{PT15} without the $L^2$ hypothesis.
Still open: codimension-one supports that do not bound a UR domain, codimension $\ge2$, and
(a) for general measures with $s\in(1,d-1)$.
```
