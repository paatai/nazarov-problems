Curated by Paata Ivanisvili

# Blind reconstruction (level 1), statements A3, items A–E (N161)

22 December 2026. Started 06:59 PT. This version: 07:33 PT (first version).

**Read:** `/tmp/work/RULES_BLIND2.md` and `targets/density-zero-spectrum-3/MAIN_READY_A3.txt` (items A–E only; I did not open `MAIN_READY_A2.txt`). No paper, sheet, constructor, audit or blind file of this target was opened.

**Disclosure.** At 07:15 PT I ran `ls` on the target folder, piped into a filter that printed only my own output names (`blind_reconstruction_A3`, `code_blind_A3`), to check that they were free. The filter printed nothing, so no other file name was displayed. Nothing else in the folder was listed or opened.

## 0. Verdict table (first version)

| Item | Verdict | Where |
|---|---|---|
| A (Theorem 1) | NOT RECONSTRUCTED (so far) | §3: reductions and a necessary condition; the construction is missing |
| B (Theorem 2) | NOT RECONSTRUCTED (so far) | §3 |
| C (Proposition 5.1) | NOT RECONSTRUCTED (so far) | §3; consistency checked (§1) |
| D (Theorem 3(a)) | NOT RECONSTRUCTED (so far) | §3 |
| E (Theorem 3(b)) | **VALID**, complete proof | §2 (uses Nazarov's quantitative Amrein–Berthier inequality, stated in §2.1) |

## 1. Consistency checks of the statements

- *Benedicks.* In A, {F ≠ 0} ⊂ {f ≠ 0} ∪ {F ≠ f} has finite measure, so by Benedicks' theorem spec F has infinite measure. The claims only ask for zero *density*, so there is no conflict. The same holds in B–D.
- *A (iii) forces large values.* F ∈ L¹, so F̂ is continuous; (iii) gives ∫F = F̂(0) = 0. If f = 1_{[0,1]}, then ∫_{E}F = −(1 − |E ∩ [0,1]|) on the exceptional set E, |E| ≤ δ, so F takes values of size ≳ 1/δ there. In C, where values in [−δ, 1+δ] are required, (iii) must be dropped: ∫F ≥ |S| − δ − δ(1+δ) > 0 for |S| > 3δ, so 0 ∈ spec F. The statements are consistent with this.
- *The second sentence of D needs a hypothesis.* "Every f with |f(t)| + |f̂(t)| ≤ C exp(−c|t|^{1/2}) can be changed on a set of measure δ into such an F" is false if "such an F" includes "vanishes off a set of finite measure", unless one adds |{f ≠ 0}| < ∞. Counterexample: f(t) = exp(−√(1+t²)). It satisfies |f(t)| ≤ e·e^{−|t|^{1/2}}; it is holomorphic and decaying in the strip |Im t| < 1, so |f̂(ξ)| ≤ C_η e^{−2πη|ξ|} for every η < 1. And f > 0 everywhere. If F = f off a set of measure δ, then F ≠ 0 on a set of infinite measure. With |{f ≠ 0}| < ∞ added (for example f of compact support in a Gevrey class), or if "such" refers only to the spectral bound, there is no conflict.
- *B against E.* B allows ω(R) = o(log R). By E, the function F of B then lies in no Sobolev space H^s with s > 0. B only asserts F ∈ C₀ ∩ L¹, so there is no conflict. D (Schwartz F, (log R)^C) and E (lower bound c·log R, and ≫ log R for Schwartz F) are consistent.

## 2. Item E: complete proof

### 2.1 Imported theorem

**Theorem (F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), 663–717; the one-dimensional case of Theorem A in P. Jaming, J. Approx. Theory 149 (2007), 30–41).** There is an absolute constant C such that for all measurable Σ, S ⊂ ℝ of finite measure and every f ∈ L²(ℝ),
 ∫_ℝ|f|² ≤ C e^{C|Σ||S|}(∫_{ℝ∖Σ}|f|² + ∫_{ℝ∖S}|f̂|²),
with f̂(ξ) = ∫f(x)e^{−2πixξ}dx. (Hypotheses: only |Σ|, |S| < ∞. This is the quantitative form of the Amrein–Berthier theorem, which itself rests on Benedicks' theorem. I quote it from memory; the source was not opened.)

### 2.2 Proof

Let F ∈ L²(ℝ), F ≠ 0, F = 0 a.e. off Σ with |Σ| < ∞, and ‖F‖²_{H^s} = ∫(1 + |ξ|²)^s|F̂(ξ)|²dξ < ∞ for some s > 0. Let S = spec F, the closed support of F̂; on the open set ℝ ∖ S, F̂ = 0 as a distribution, hence a.e. Put S_R = S ∩ (−R, R); |S_R| ≤ 2R < ∞, and |Σ| > 0 because F ≠ 0.

Apply the theorem with Σ and S_R. The first term vanishes. In the second, F̂ = 0 a.e. outside S, so
 ∫_{ℝ∖S_R}|F̂|² = ∫_{S∖(−R,R)}|F̂|² ≤ ∫_{|ξ|≥R}|F̂|² ≤ (1 + R²)^{−s}‖F‖²_{H^s}.
Hence ‖F‖² ≤ C e^{C|Σ||S_R|}(1 + R²)^{−s}‖F‖²_{H^s}, that is,
 |S_R| ≥ (1/(C|Σ|))·(s·log(1 + R²) − log(C‖F‖²_{H^s}/‖F‖²)).
The subtracted term does not depend on R. So |S_R| ≥ (s/(C|Σ|))·log R for all large R: the claim with c = s/(C|Σ|).

If F is a Schwartz function, then for every N there is C_N with ∫_{|ξ|≥R}|F̂|² ≤ C_N R^{−2N} (R ≥ 1). The same argument gives |S_R| ≥ (2N log R − log(C·C_N/‖F‖²))/(C|Σ|), so liminf_{R→∞}|S_R|/log R ≥ 2N/(C|Σ|) for every N, and the quotient tends to ∞. ∎

*Remark.* The constant c depends on s, |Σ| and ‖F‖_{H^s}/‖F‖; the statement allows this ("for large R").

## 3. Items A–D: what I have so far

**Reduction for A.** Let f be measurable with |{f ≠ 0}| < ∞. Choose L with |{f ≠ 0} ∖ [−L, L]| ≤ δ/4, and (Lusin) a compact K ⊂ [−L, L] with |[−L, L] ∖ K| ≤ δ/4 on which f is continuous. By Tietze there is g ∈ C_c(ℝ) with g = f on K. It suffices to find F with spec F of zero density, avoiding (−a, a), F ∈ C₀ ∩ L¹ and F = g off a set of measure δ/2. So one may assume f ∈ C_c(ℝ).

**A functional-analytic reformulation (L² version).** For a closed set S let X_S = {F ∈ L² : spec F ⊂ S}, and for a bounded set E let L²(E) be the functions supported in E. Then "F ∈ X_S and F = f off E" means f ∈ X_S + L²(E).
- *Closedness.* If D*(S) = 0, then ℝ ∖ S is relatively dense. For g ∈ L²(E), E ⊂ [−L, L], ĝ is of exponential type, so the Logvinenko–Sereda theorem gives ‖ĝ‖ ≤ C‖ĝ‖_{L²(ℝ∖S)}. Hence the angle between X_S and L²(E) is positive, and X_S + L²(E) is closed.
- *Density.* Therefore f ∈ X_S + L²(E) holds iff f is orthogonal to every u ∈ L² with û = 0 a.e. on S and u = 0 a.e. on E. In particular the whole L² problem holds for (S, E) iff no non-zero function with spectrum in the closure of ℝ ∖ S vanishes on E.
- *A necessary condition.* If u has spectrum in an interval J ⊂ ℝ ∖ S of length ℓ and is concentrated on {f ≠ 0} ∖ E with small leakage to E, then |⟨f,u⟩| ≤ ‖g‖‖u|_E‖ forces f̂ to be small on J. This links the gaps of S to the decay of f̂ and to the geometry of E. E must be unbounded and spread out (a fine net at many scales) for gaps as long as in B and D.

**A rigorous partial step: the comb lemma (for (iii) and for positive density).** Let h ∈ L¹ ∩ L² have spec h ⊂ [−b, b], let M > 2b and 0 < ε < 1. Put C_M = ε^{−1}·Σ_{j∈ℤ}1_{[j/M, (j+ε)/M)}, a 1/M-periodic comb of mean 1, and F = h·(1 − C_M).
- *Values.* F = h off the comb, which has density ε, and F = (1 − 1/ε)h on it.
- *Spectrum.* C_M = Σ_k γ_k e(kMx) with γ₀ = 1 and γ_k = e^{−iπkε}·sin(πkε)/(πkε), so F̂(ξ) = −Σ_{k≠0}γ_k ĥ(ξ − kM). Hence spec F ⊂ ∪_{k≠0}[kM − b, kM + b], and F̂ = 0 on (−(M − b), M − b).
So a modification of a band-limited function on a sparse comb removes all low frequencies, at the price of values of size 1/ε on the comb; compare §1. The resulting spectrum has density 2b/M, small but positive. The lemma does not apply to functions with unbounded spectrum: then the copies kM + spec h fill a set of positive density.

**Missing.** The construction of a set S of zero density together with the exceptional set E for which the density condition holds (or a direct construction of F). I have not found it. This is the core of A, B, C and D. C (the indicator version with values in [−δ, 1+δ]) looks like the building block: with it, A for continuous f would follow by approximating f uniformly by step functions and summing building blocks of geometrically decreasing size. The exceptional sets have summable measures, and the spectra lie in disjoint far-out parts of one zero-density set. (iii) needs an extra correction on the exceptional set (see §1).

## 4. Literature

Not searched yet (rules: only after the proofs).
