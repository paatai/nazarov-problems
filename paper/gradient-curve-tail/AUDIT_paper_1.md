# Paper audit 1 (independent): `paper/gradient-curve-tail/`

**Paper.** *Tails of the length of the gradient curve to the sink for the Gaussian entire function potential*,
Curated by Paata Ivanisvili.

**Files audited.**
- `main.tex`: 601 lines, md5 `6c4c25234d169e57992486a6b717bc71`.
- `main.pdf`: 12 pages.
- `code/check_constants.py` and `code/sim_flow.py`, with their outputs.

**Auditor.** Paper auditor 1. This audit is independent: I read no other paper audit, of this paper or of any other.

**Context read.**
- `targets/ROLES.md`.
- `targets/gradient-curve-tail/{NOTE.md,STATUS.md,AUDIT.md}`.
- The source of NSV07: `data/src/P037/` and `data/pdf/P037.txt`.
- The companion papers `paper/gef-basins/main.tex` [Iva] and `paper/basin-tails/main.tex` [Iva2].
- The external papers CPPR10a, CPPR10b, HPZ21 and Holroyd–Peres (Ann. Probab. 33 (2005)), downloaded to `/tmp` and not saved in the repository.

**Date.** 6 December 2026.

**Scratch and resources.** All scratch files are in `/tmp/aud1`. I used at most 2 cores and ran no git write command.

---

## 1. Summary

The paper addresses Question 12.2 of Nazarov–Sodin–Volberg (GAFA 17 (2007); arXiv:math/0510654v3, §12.2, pp. 49–50). The question asks for the order of decay of P{ℓ_z > R}, where ℓ_z is the length of the gradient curve of U = log|f| − |z|²/2 from z to its sink a_z, and f is the Gaussian entire function (GEF). The paper proves three results.

- **Theorem 1.** P{ℓ_z > R} ≤ 1.5·10⁶ R⁴ e^{−4R} for R ≥ 1. Combined with ℓ_z ≥ |z − a_z| and [NSV07, Theorem 1.5], this gives Corollary 1.1:
  4R − 4 log R − log(1.5·10⁶) ≤ Λ(R) := −log P{ℓ_z > R} ≤ C₀ R^{8/5}.
- **Theorem 2.** (a) τ_z is exponential with mean ½. NSV stated this without proof. (b) τ₀ is independent of every phase-invariant functional of T_{a₀}f, that is, of the landscape U(a₀ + ·) seen from the sink.
- **Proposition 3.** E ℓ_z = π/4 and E τ_z = ½.

The paper correctly states that the order of decay of P{ℓ_z > R} remains open.

**Assessment.**
- **Mathematics.** I checked every proof line by line and recomputed every constant independently in high precision. I found no mathematical error and no gap. This agrees with the verification record `targets/gradient-curve-tail/AUDIT.md`. The fix required there, an explicit definition of the depth, is implemented in §4.2.
- **Quotation and citations.** The quotation of NSV07 §12.2 is verbatim, complete and correctly located. Every cited theorem, section, lemma and equation number of NSV07, CPPR10a/b, HPZ21, [Iva] and [Iva2] is correct, and the bibliographic data are accurate.
- **Novelty.** I found no earlier bound on the tail of ℓ_z and no earlier statement of Theorem 2(b).
- **Build and writing rule.** The paper compiles cleanly to 12 pages with no warnings. The author line and the PDF metadata follow ROLES.md, and no company or product name appears anywhere except in the acknowledgment sentence prescribed in the audit brief.

**What has to change.** Only wording and attribution.
1. In four places, the matching lower bound P{Dep(a₀) > K} ≳ e^{−2K} is presented as a fact. These are the abstract, the "Ideas" section, the title of Remark 5.2 and §7. The same goes for its consequence, "the exponent 4 is the limit of the method". The paper proves only the upper bound, and Remark 5.2 says so itself. Optional suggestion S1 below gives a short proof of the lower bound. With it, the authors can keep their stronger wording instead of weakening it.
2. The reason given for proving Lemma 4.4 misstates what the cited weighted Rice formula covers.
3. One attribution sentence is missing. The bound "length ≤ √(time × drop of U)", combined with the exponential law of the travel time, is the mechanism of the length and area estimate [NSV07, Prop. 8.2] and of the upper bounds in [CPPR10b, §4].

## 2. FINAL VERDICT

**PASS WITH MINOR REVISIONS**

## 3. Required changes

Line numbers refer to `main.tex` (md5 above).

**R1. Abstract (l. 54): overstatement about the depth tail.** Only the upper bound is proved (Lemma 4.6).
- Replace "has a tail of order `$e^{-2K}$` under the Palm law of the zeros" with "has a tail at most of order `$e^{-2K}$` under the Palm law of the zeros".
- Alternative: add the lower bound of S1 to Lemma 4.6 and keep the present wording.

**R2. §1.3, "Ideas of the proofs" (display at l. 146 and the sentence at l. 148).** The `\approx` claims a two-sided estimate, and the sentence asserts that exponent 4 is the limit of the method. The lower half of both needs P{Dep(a₀) > K} ≥ c e^{−2K}, which is not proved.
- In the display, replace `\approx` with `\lesssim`.
- Replace "and this is the limit of the method (Remark~\ref{rem:limit})" with: "and, if the tail of `$\Dep(a_0)$` is of exact order `$e^{-2K}$`, as the simulations of Section~\ref{sec:numerics} suggest, no estimate that uses only `$\tau_0$`, `$U(0)$` and `$\Dep(a_0)$` can do better (Remark~\ref{rem:limit})".
- Alternative: add S1, keep `\approx` and the sentence, and point to the new lemma.

**R3. Title of Remark 5.2 (l. 497).** "The exponent `$4$` is the limit of this route" is unconditional. The body is conditional: "Conversely, suppose that P{D > K} ≥ ce^{−2K} … We have not proved such a lower bound".
- Replace the title with "On the exponent `$4$`".
- Alternative: keep the title, add S1, and make the body unconditional.

**R4. §7, "Where the method stops" (l. 558).**
- Replace "provided the depth tail of Lemma~\ref{lem:deptail} has the right order" with "provided `$\P\{\Dep(a_0)>K\}\ge ce^{-2K}$` for large `$K$`, which we have not proved".
- Alternative: delete the proviso if S1 is added.

**R5. Comment after Lemma 4.4 (l. 377): the scope of [AW09, Theorem 6.4] is misstated.** The paper says "We include the short proof because the weight `$\varphi(T_af)$` depends on the whole function." The weighted Rice formula [AW09, Theorem 6.4] explicitly allows such weights.
- Its statement is E Σ_{t ∈ I, Z(t) = u} g(t, Y^t) = ∫_I E(|det Z′(t)| g(t, Y^t) | Z(t) = u) p_{Z(t)}(u) dt.
- Here Y^t : W → ℝ^{d′} is a random field on an arbitrary topological space W, jointly Gaussian with Z and almost surely continuous in (t, w). The weight g is bounded and continuous for locally uniform convergence.
- Take Z = f, u = 0, I = Q̄ (almost surely there are no zeros on ∂Q), W = ℂ, Y^t = T_t f and g(t, Y) = φ(Y).
  - Here φ is extended from the closed subset H to the metrisable space C(ℂ, ℂ) by Tietze's theorem.
  - The hypotheses of [AW09, Theorem 6.2] hold for Z = f: Var f(t) = e^{|t|²}, and almost surely all zeros are simple.
- This gives Lemma 4.4 for bounded continuous φ, and Step 4 of the proof then extends it to Borel φ.
- Replace the two sentences with: "For bounded continuous `$\varphi$` this is an instance of the weighted Rice formula \cite[Theorem~6.4]{AW09}, applied to `$f$` with the auxiliary Gaussian field `$Y^t=T_tf$`. We include a short self-contained proof."

**R6. Attribution of the length–time–drop mechanism.** Add this attribution after Lemma 4.2 or in "Novelty and related work" (l. 135). The paper attributes only "the Cauchy–Schwarz step" of Lemma 4.1 to [NSV07, Prop. 8.2].
- In fact, the length and area estimate [NSV07, Prop. 8.2], S(l) ≤ S(l₀) exp(−2(l − l₀)²/(U(z_l) − U(z_{l₀}))), is exactly the combination of the area identity (density decaying like e^{−2t}) with this Cauchy–Schwarz step.
- The upper bounds of [CPPR10b, §4], in the "Proof of the upper bound in Theorem 1.2", use the same combination: the bound τ_x ≤ R^γ from their Lemma 4.2, followed by their Lemma 4.1 between two potential levels.
- Suggested text: "Combined with Theorem~2(a), Lemma~\ref{lem:terminal}(iv) is a probabilistic form of the length and area estimate \cite[Proposition~8.2]{NSV07}, which combines the area identity with the same Cauchy--Schwarz step; the same combination gives the upper bounds in \cite[\S4]{CPPR10b}. The new ingredients are the depth of the sink, which replaces the bound for `$U$` in the basin used in \cite[\S8.2]{NSV07}, and the independence in Theorem~2(b)."

## 4. Optional suggestions

**S1. A short proof of the matching lower bound P{Dep(a₀) > K} ≥ c e^{−2K} for K ≥ 9.** This makes Remark 5.2 unconditional and lets R1–R4 be resolved in the strong direction. I checked each step by hand. I also checked numerically, on 20 000 Palm samples in the event E below, that |a₁| < r and max_{|z|=r}|g| ≤ 10s² hold (margin ≥ 1.17).

1. **Setup.** Use the Palm model g = f^{(0)} of Corollary 4.5. Write s = |ξ₁|, where s² has density ue^{−u}, and T = Σ_{k≥3} |ξ_k|/√k!. Let E = {s ≤ 1/250, |ξ₂| ≥ 1, T ≤ 10} and r = 2√2 s/|ξ₂| ≤ 2√2 s.
2. **A second zero close to 0.** Let p(z) = ξ₁z + ξ₂z²/√2. On |z| = r we have |p| ≥ |ξ₂| r²/√2 − s r = s r. Also |g − p| ≤ T r³ ≤ 10 r³ < s r, because 10 r² ≤ 80 s² < s. By Rouché's theorem, g has exactly two zeros in D(0, r): 0 and some a₁ ≠ 0.
3. **The cone radius is smaller than r.** The cone condition C(0, ρ) requires g ≠ 0 on D̄(0, ρ)∖{0}, so ρ(0) < |a₁| < r.
4. **g is small on D(0, r).** For |z| ≤ r, |g(z)| ≤ s r + |ξ₂| r²/√2 + T r³ ≤ (2√2 + 4√2 + 1) s² ≤ 10 s². This uses |ξ₂| r² = 8s²/|ξ₂| ≤ 8s² and 10 r³ ≤ 230 s³ ≤ s².
5. **The depth is large.** So U ≤ log(10 s²) on the circle |z| = ρ(0), which gives Dep(0) ≥ log(1/(10 s²)).
6. **Conclusion.** For K ≥ 9, {s² < e^{−K}/10} ∩ E ⊂ {Dep(0) > K}. By Corollary 4.5 and the independence of ξ₁, ξ₂ and (ξ_k)_{k≥3}:
   P{Dep(a₀) > K} = E[|ξ₁|² 1{Dep(0) > K}] ≥ (∫₀^{x} u e^{−u} du)·P{|ξ₂| ≥ 1}·P{T ≤ 10}, with x = e^{−K}/10.
   This is at least (e^{−2K}/300)·e^{−1}·0.9, using E T ≈ 0.68.

This is exactly the heuristic already given in Remark 5.2: a second zero at distance of order e^{−K/2}.

**S2. Theorem 2(b) in context.**
- **The "heuristic" is provable.** The sentence "Heuristically, given the landscape seen from the sink, the origin is a uniform point of a basin … we prove only the averaged statement (b)" (l. 138) can be made rigorous with no extra work. Run the same mass transport with weights F(T_a f, z − a), where F is phase invariant in its first argument. This gives E F(T_{a₀}f, −a₀) = π⁻¹ E[∫_{B_g(0)} F(g, x) dx], where g has the law of T_{a₀}f. So, given T_{a₀}f, the point −a₀ is uniform on the basin of 0 for T_{a₀}f, and (b) follows from Lemma 3.1.
- **This is classical.** For balanced allocations of stationary point processes, this is the Palm-inversion / extra-head structure of Holroyd–Peres, Ann. Probab. 33 (2005), Theorem 13 and Lemma 14, and of Last–Thorisson, Ann. Probab. 37 (2009). Both are already cited in [Iva] for Proposition 2.3. The spherical-allocation analogue of (b) follows in the same way from [HPZ21, Lemma 12].
- **Suggested changes.** Mention these facts. Consider rephrasing "Theorem~2(b) is new as far as we can tell" as "Theorem~2(b) does not seem to have been stated before; it is a short consequence of Lemma~\ref{lem:liouville} and the mass transport principle".

**S3. Quotation, "(cf. Section 8)".** In the quotation (l. 84), "Section 8" refers to §8 of NSV07, but this paper has only 7 sections. Add a gloss outside the quotation, e.g. "(Section 8 in the quotation is that of [NSV07]; see §8.1 there)".

**S4. §7, "What seems to be needed" (l. 560): quantify "of comparable strength".**
- The bound in [NSV07, Theorem 4.3] is e^{−cρM^{3/2}}, for log²ρ ≤ M ≤ ρ².
- In [NSV07, §8.2], the level M = R^δ is chosen to balance R^{1+3δ/2} (the part below the level) against R^{2−δ} (the tentacles, controlled by Prop. 8.2); this gives δ = 2/5.
- A length version of Theorem 4.3 with bound e^{−cρM^α} would give, by the same balancing, κ = (1+2α)/(1+α) > 1. For α = 3/2 this is κ = 8/5, which matches the upper side and would determine the order of Λ(R) up to constants, provided the reduction works.
- Saying this would replace the vague "of comparable strength". The arithmetic is mine; like the authors, I have not checked the reduction itself.

**S5. Last sentence of §7 (l. 560).** "Estimates for the lengths … are also what is missing for the tails of the number of neighbouring basins [Iva2, §7]" overstates slightly, since [Iva2, §7] lists two missing estimates, (M1) and (M2). Suggested: "… are also one of the two missing estimates identified in [Iva2, §7] (estimate (M2) there)".

**S6. Corollary 4.5: "up to a unimodular factor" can be dropped.** The law of T_{a₀}f is itself phase invariant, because T_{a₀(cf)}(cf) = c T_{a₀(f)} f and f ↦ cf preserves γ. A phase-invariant law on H is determined by its values on phase-invariant Borel functions: average over the phase, which is Borel by Fubini. So T_{a₀}f has exactly the size-biased law. The same remark applies to "up to a unimodular constant factor" in §1.2, which is correct either way.

**S7. Numbering.** "Theorem 1", "Theorem 2" and "Proposition 3" coexist with "Proposition 2.3" and "Proposition 5.1". For example, "Proposition 3" and "Proposition 2.3" are easily confused. Consider Theorems A and B and Proposition C, or a single numbering scheme.

**S8. Constants in the abstract.** The abstract has "−15" while Corollary 1.1 has "−log(1.5·10⁶)" (= −14.22). Both are correct. One phrase such as "(log(1.5·10⁶) < 15)" would remove the apparent mismatch.

**S9. Remark 5.3.** "Trivial for R ≤ 5" is correct. The bound 1.5·10⁶R⁴e^{−4R} is at least 1 up to R ≈ 5.205.

**S10. §6, truncation.** `check_constants.py` (Part E) bounds the tail of the series over N(r) ≤ k < 400 only. The terms with k ≥ 400 are astronomically small: for |z| ≤ 7.5, the event {|ξ_k| ≤ k for all k ≥ 400} fails with probability below 10^{−60000} and on it the tail is below e^{−180}. One clause would make the stated bound complete.

**S11. Minor.** Page 12 contains only the end of the bibliography. Optionally add the GAFA page range of §12.2 next to the arXiv pages. MSC 60G60 (random fields) could be added.

## 5. Record of the checks

### 5.1 Mathematics

**§2: setting and measurability.**
- (P1) and (P2) are [Iva]'s set G ∩ (N2), and [Iva, §6.2] gives a Borel subset of full measure, invariant under T_w and under phases.
- Lemma 2.1(a): Gronwall with parameters in a metric space. O and W are open, Φ is continuous, and τ₊ is lower semicontinuous.
- Lemma 2.1(b): the Borel versions come from [Iva, Lemma 6.1(c)] on the open set {f(z) ≠ 0, f′(z) − z̄f(z) ≠ 0}. Points of basins are neither zeros nor critical points. ℓ_z is Borel by Tonelli.
- Lemma 2.2 is [Iva, Lemma 6.2] and Proposition 2.3 is [Iva, Prop. 6.3]; the hypotheses match.

**Lemma 3.1 (Liouville identity in each basin).**
- E_t(a) is open: it is the intersection of B*(a) with a slice of W.
- Forward direction: Φ^t(z) ∈ B*(a) with τ_{Φ^t z} = τ_z − t.
- Backward direction: the backward curve is bounded by (P1). It stays in {U ≥ U(w)}, a closed set disjoint from the zeros, hence in a compact subset of ℂ∖Z_f, so it exists for all time by [Iva, Lemma 2.1(b)]. Also τ_w < ∞, since the speed near a sink is ≍ 1/|z − a|.
- det DΦ^t = exp ∫ div X = e^{2t}, because div X = −ΔU = 2 off the zeros.
- m₂(E_t(a)) = πe^{−2t} by (P2).
- This matches the area identity dA/dt = −2A of NSV §8.1.

**Theorem 2 (mass transport proof).**
- The integrand is Borel on ℂ × P, so f ↦ μ_f(B₁ × B₂) is measurable.
- Covariance: I re-derived μ_{T_k f}(B₁ × B₂) = μ_f((B₁+k) × (B₂+k)) from a_z(T_k f) = a_{z+k}(f) − k, τ_z(T_k f) = τ_{z+k}(f), T_{a−k}T_k = cT_a and phase invariance. The sign convention matches Lemma 2.2.
- First marginal: μ_f(Q × ℂ) = πe^{−2t} Σ_{a ∈ Q} φ(T_a f), and Proposition 2.3 gives the expectation e^{−2t} E φ(T_{a₀}f).
- Second marginal: μ_f(ℂ × Q) = ∫_Q F(T_z f) dz, using T_{a₀(T_z f)}T_z f = cT_{a_z}f, and its expectation is E F(f) by Tonelli and the γ-invariance of T_z.
- Part (a) is the case φ ≡ 1.
- Independence: 𝒢 is the preimage of the σ-algebra of phase-invariant Borel sets, so it is a σ-algebra. The π–λ step uses the π-system {τ₀ > t}, together with Ω (trivial). U(a₀ + w) = log|T_{a₀}f(w)| − |w|²/2 is 𝒢-measurable. The converse is correct.
- I also derived the stronger conditional-uniformity statement in S2.

**Lemma 3.2, Remark 3.3 and Proposition 3.**
- Covariance of ν_f holds.
- ν_f(ℂ × Q) = e^{−2t} ∫_Q g(T_w f) dw follows by change of variables in each basin, summing over basins and using m₂(ℂ∖B_f) = 0.
- Remark 3.3 is correct: Lemma 3.2 with g ≡ 1 does not use the equal areas.
- g(T_w f) = |(T_w f)′(0)/(T_w f)(0)| = |∇U_f(w)|.
- E ℓ₀ = ∫ e^{−2t} E|∇U(0)| dt = ½ E|ξ₁| E|ξ₀|⁻¹ = ½ · (√π/2) · √π = π/4. I recomputed this numerically.
- After rescaling to unit density this is √π/4, the value in [HPZ21, Prop. 6] (also recomputed). The comparison with [HPZ21, (1.8)] is stated correctly.

**Lemma 4.1.** λ = ∫|∇U| dτ ≤ (Δτ)^{1/2} (∫|∇U|² dτ)^{1/2} = (Δτ · ΔU)^{1/2}. Correct.

**§4.2: cone condition, cone radius and depth.**
- From f′/f = 1/(z − a) + h′/h we get ∇U(z) · conj(z − a) = 1 + e(z), with e(z) = (conj(h′/h) − z) · conj(z − a).
- |e| ≤ ¼ implies Re(1+e) ≥ ¾ > ⅝ ≥ ½|1+e|, so the angle between ∇U(z) and z − a is at most π/3.
- ρ(a) and Dep(a) are well defined, because ρ(a) ∈ (0, ½] by Lemma 4.2(i).

**Lemma 4.2.**
- (i): take K = sup|h′/h − z̄| and use |e| ≤ Kρ′.
- (ii): d|Z − a|/dτ ≤ −½|Ż|. Both cases τ* > τ₁ and τ* = τ₁ of the continuation argument are handled. The length after τ₁ is at most 2|Z(τ₁) − a|. L = 0 by [Iva, Lemma 2.1(b)] and the linear decrease of |Z − a|.
- (iii): ∂_r U = ⟨∇U, z − a⟩/r > 0.
- (iv): the first hitting time τ₁ exists, U(q) ≥ −Dep(a), and Lemma 4.1 applies on [0, τ₁] with τ₁ ≤ τ_z; the rest of the curve has length at most 1.
- All correct.

**Lemma 4.3.**
- H₀ is closed, and g ↦ g/z is continuous by the maximum principle.
- e(z) = conj(zψ′/ψ) − |z|² extends continuously to 0.
- The cone condition is the intersection of an open set with a relatively closed set, so it is Borel. D̂ is Borel, both functionals are phase invariant, and the transfer by T_a is correct.

**Lemma 4.4 (weighted Kac–Rice formula).**
- Step 1: almost surely the zeros are simple and none lies on ∂Q. f(S_ε) = {|y| < ε e^{|w(y)|²/2}} for small ε, and m₂(f(S_ε)) = πε²e^{|a_i|²}(1 + o(1)).
- Step 2: g = T_w f has the law of ξ₀ + f^{(0)}, and f′(w)e^{−|w|²/2} = g′(0) + w̄g(0). Dominated convergence applies with the bound 2|ξ₁|² + 2|w|²|u|².
- Step 3: Scheffé's lemma gives uniform integrability of J_ε, and I_ε ≤ ‖φ‖_∞ J_ε.
- Step 4: two finite Borel measures on a metrisable space that agree on bounded continuous functions are equal, by [Iva, Lemma 6.1(b)].
- All correct; see R5 for the remark about [AW09].

**Corollary 4.5.** Correct (see S6). In particular |(T_{a₀}f)′(0)|² has density ue^{−u}.

**Lemma 4.6 (depth tail; constant recomputed independently).**
- sup_{|z| ≤ ½} |ψ′| ≤ B.
- With ρ_* = min(1/(2√2), s/(16B)): |ψ| ≥ s/2 and |e| ≤ 2ρ_*B/s + ρ_*² ≤ ⅛ + ⅛.
- A dyadic radius lies in [ρ_*/2, ρ_*]. Monotonicity from Lemma 4.2(iii) gives min U ≥ log(ρ_*s/4) − 1/16, hence Dep(0) ≤ log max(8√2/s, 64B/s²) + 1/16.
- Then s² < X = max(128e^{1/8}e^{−2K}, 64e^{1/16}Be^{−K}), and E[|ξ₁|² 1{|ξ₁|² < x}] ≤ x²/2. B is independent of ξ₁.
- By Minkowski, (E B²)^{1/2} ≤ S = 1.3290495987, so E B² ≤ S² = 1.7663728 ≤ 1.7664.
- ½(128²e^{1/4} + 64²e^{1/8} · 1.7664) = ½(21037.4724 + 8198.5267) = 14617.9996 ≤ 14620. With the exact S² the value is 14617.937.

**Proposition 5.1.**
- x ≥ S − ½ log S.
- If τ₀ ≤ x, U(0) ≤ K₁ and D ≤ x, then 0 < U(0) + D ≤ x + K₁, which contradicts τ₀(U(0) + D) > x(x + K₁).
- The three terms are each at most (const)·Se^{−2S}.
- C′ = e²(C₁ + 2) = 108042.78 ≤ 1.1·10⁵, and 3C′e^{−6} = 803.4 > 1.

**Theorem 1.**
- The inclusion (5.3) is correct.
- D = D̂(T_{a₀}f) is phase invariant and Borel, so Theorem 2 makes τ₀ independent of D, and P{M + D > 0, τ₀(M + D) > r²} = E h(D).
- E h(D) = ∫_{−M}^∞ h′(K) P{D > K} dK (layer cake).
- With u = M + K, the inequality 2r²/u + 2u ≥ 4r (AM–GM, min_x(2x + 2r²/x) = 4r) gives ∫₀^∞ h′e^{−2K} ≤ e^{2M}e^{−4r} · 2r²/M.
- (5.4) is correct.
- Constants: 2e⁴C₁/log 3 = 1453151.33 and sup_{R≥3} (e^{−R²} + e^{−2(R−1)²/log R}) e^{4R}R^{−4} = 1.6301151 at R = 3. The monotonicity proof is correct, using 2R − (R − 1)/log R ≥ R + 1 > 2 log R for R ≥ e. The total is 1453152.96 ≤ 1.5·10⁶, and 1.5·10⁶ · 81e^{−12} = 746.5 for R < 3.

**Corollary 1.1 and the abstract.**
- The lower bound is Theorem 1. Since R⁴e^{−4R} is decreasing, the bound holds for all R ≥ 1.
- The upper bound follows from ℓ_z ≥ |z − a_z| and the lower bound in [NSV07, Theorem 1.5], ce^{−CR^{8/5}} ≤ P{|z − a_z| > R}, checked in the NSV source, with C₀ = C + max(0, log(1/c)).
- The abstract's "−15" is valid because log(1.5·10⁶) = 14.221.

**Remark 5.2.** The conditional converse is correct. With K = r − M, h(K) P{D > K} ≥ e^{−2r} · ce^{2M}e^{−2r} = cR²e^{−4(R−1)}. The heuristic and the value "≈ 5" agree with Table 1 (5.16, 5.57, 5.04, 5.07, 5.41 for K = 2, …, 6).

### 5.2 Quotation and citations

- **Quotation.** I compared it word for word with `data/src/P037/section12.tex`. It is verbatim and complete: §12.2 ends with "…properties of the random partition." and §12.3 "Statistics of the basins" follows. In the arXiv v3 PDF it begins on printed p. 49 and ends on p. 50, as stated.
- **NSV07 pointers.** All checked in the source: Theorem 1.2 (basins of area π covering the plane), Theorem 1.5 (the 8/5 bounds), Lemmas 2.4–2.6 (translations), §8.1 (dA/dt = −2A), Prop. 8.2 (length and area estimate), §8.2 (cut at U = −R^{2/5}, with δ = 2/5), Theorem 4.3 (bound e^{−cρM^{3/2}} for curves of diameter ≥ βρ in {U < −M}), §9 (lower bound) and Questions 12.3 and 12.4.
- **Other pointers.**
  - CPPR10a §4 and CPPR10b Lemmas 4.1 (Cauchy–Schwarz) and 4.2 (travel time). CPPR10b §4 is relevant to R6.
  - HPZ21 Lemma 12, (1.8) and Prop. 6.
  - [AW09, Theorem 6.4] is the weighted Rice formula (see R5).
  - [Iva] §2.1, §2.3, Lemmas 2.1(b) and 2.2, Prop. 4.1, §6.1, §6.2, Lemma 6.1(b)(c), Lemma 6.2, Prop. 6.3 and (N2). [Iva2] §7.
  - All correct.
- **Bibliographic data.** These are correct for AW09 (2009; the publisher name is omitted, which is consistent with the writing rule), CPPR10a (Ann. of Math. 172 (2010) 617–671), CPPR10b (GAFA 20 (2010) 870–917), HKPV09 (AMS ULS 51), HPZ21 (Ann. Probab. 49 (2021) 287–321), NS10 (Proc. ICM 2010, Vol. III, 1450–1484), NSV07 (GAFA 17 (2007) 887–935) and ST04 (Israel J. Math. 144 (2004) 125–149). Every bibitem is cited and every citation resolves.
- **Companion papers.** Both are cited as "Curated by Paata Ivanisvili, *title*, companion preprint, 2026", and the titles match `paper/gef-basins` and `paper/basin-tails`. This follows the citation rule in ROLES.md.
- **Attribution of known results.** Theorem 2(a) is credited to NSV. The Liouville computation is credited to NSV §8.1, CPPR10a/b and HPZ21, the Cauchy–Schwarz step to NSV Prop. 8.2 and CPPR10b Lemma 4.1, the Palm identification to [Iva], and the analogue of Proposition 3 to HPZ21 (1.8) and Prop. 6. All of this is correct. The additions are in R6 (required) and S2 (optional).

### 5.3 Novelty

I searched the web and arXiv for: tail and length of gradient curves for GEF zeros; travel time in gravitational allocation; independence of the travel time from the configuration seen from the sink or star; flow-line length in gravitational allocation. I also scanned the titles of all 71 works citing NSV07 in OpenAlex. Among them I read the gravitational-allocation papers CPPR10a, CPPR10b and HPZ21. Of the 2018 announcement of HPZ21, I screened only the title.

No bound on the tail of ℓ_z and no statement of Theorem 2(b) appear in any of them. CPPR10b bounds distances for sets of small mass, not lengths, in the Poisson model. HPZ21 (1.8) and Prop. 6 concern means. The claims "new as far as we can tell" for Theorem 1 and for the lower bound in Corollary 1.1 are justified. For Theorem 2(b) the claim is literally justified, but see S2 for context.

### 5.4 Overclaiming

- **Remark 5.2 and §7.** Except for the points in R1–R4, the text is careful. "We have not proved such a lower bound", "We have not checked the details of such a reduction" and "We do not know whether Λ(R) is of order R^{8/5}" are accurate, and Question 12.2 is said to remain open (abstract, §1, §7).
- **Numerics.** These are clearly labelled as not used in the proofs.
- **Novelty claims.** Each is qualified by "as far as we can tell".

### 5.5 Exposition, compilation, metadata and writing rule

- **Compilation.** I compiled in `/tmp/aud1/gct` with pdflatex (three passes). The log has 0 warnings: no overfull or underfull boxes and no undefined references. The output has 12 pages and is identical in content to the committed `main.pdf`.
- **PDF metadata.** Author is "Curated by Paata Ivanisvili", Title is the paper title, and Creator and Producer are empty.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no `\address` and no `\email`.
- **Writing rule.** In both the TeX and the PDF text, the only company or product names are in the single acknowledgment sentence prescribed in the audit brief. It is present verbatim as the final line before the bibliography.
- **Writing quality.** The paper is concise and precise. The proofs are complete without being padded, and the constants are tracked and reproducible. The only exposition issues are those listed in S3 and S6–S11.

### 5.6 Code

- **`check_constants.py`.** I reran it on 2 cores and the output is identical to `check_constants.txt`. My independent recomputation of the constants (above) agrees.
- **`sim_flow.py`.** I reran it with 4·10⁴ samples on 2 cores. The results are consistent with the paper: mean τ₀ = 0.5049 ± 0.0025, Kolmogorov–Smirnov p = 0.16, mean ℓ₀ = 0.7882 ± 0.0019 against π/4.
- **Table 1 and §6.** Every number quoted matches `code/sim_flow.txt`, including the cone-radius percentages 68.9% and 98.0%, e^{2K}P{Dep(0) > K} ∈ [3.2, 5.6] and the ratios 1.2 to 5.4.

---

## Re-review

**Outcome.** PASS; the final verdict is at the end of this section.
- Required changes R1–R6 are all made.
- The two new mathematical items, Lemma 4.7 and Remark 3.4, are correct. I checked every step and every constant.
- The paper compiles cleanly, and the metadata and the writing rule are in order.
- Two optional wording fixes remain (S12 and S13 below).

**Version re-reviewed.**
- `main.tex`: 654 lines, md5 `972f7dc2c8bfabbb0e474534d24360d5`, which is the committed version. I compared it word by word with the audited version (md5 `6c4c2523…`).
- `main.pdf`: 13 pages, md5 `3b5a3d8f5a2c2813e9b7292247296212`.
- `REVISIONS.md`.
- `code/check_constants.py`, with a new Part F and an extended Part E.
- The new `code/check_grid.py` and its output `check_grid.txt`.
- `code/sim_flow.txt`.

**Independence and constraints.**
- I did not read `AUDIT_paper_2.md`.
- I ran no git write command. Read-only git commands were used only to retrieve the audited `sim_flow.txt` for comparison.
- Scratch files are in `/tmp/aud1/rev`, and I used at most 2 cores.
- The only change I made to the repository is this appended section.

Line numbers below refer to the new `main.tex`.

### R.1 Required changes R1–R6

- **R1 (abstract, l. 54): resolved.** The abstract now says "has a tail at most 14620 e^{−2K}". With Lemma 4.7 the tail is of exact order e^{−2K} for K ≥ 9, so either wording would now be correct.
- **R2 (§1.3, l. 145–148): resolved in the strong direction.** The `\approx` display is kept and now rests on Lemmas 4.6 and 4.7, "up to polynomial factors and for large R". I checked both sides.
  - By the independence in Theorem B(b), P{τ₀ Dep(a₀) > R²} = E[e^{−2R²/D}; D > 0].
  - Lemma 4.6 bounds this above by a quantity of order R^{1/2} e^{−4R} (Laplace's method at K = R).
  - Lemma 4.7, with K = R, bounds it below by e^{−2R}·e^{−2R}/600 for R ≥ 9.
  - The sentence "the event that the proof cannot exclude has probability e^{−4R+O(log R)}" is also correct. The upper side is (5.4), which is O(R⁴e^{−4R}); the lower side is Remark 5.2.
- **R3 (title of Remark 5.2): resolved.** The title is kept and the body is now unconditional for R ≥ 13; checked in R.2 below.
- **R4 (§7, l. 608): resolved.** The proviso is deleted. The sentence now cites Remark 5.2 and Lemma 4.7 for the probability e^{−4R+O(log R)}, which is correct as explained under R2.
- **R5 (comment after Lemma 4.4, l. 391): resolved.** The comment now says two things, and both are accurate:
  - for bounded continuous φ, the formula is an instance of the weighted Rice formula [AW09, Theorem 6.4] with the auxiliary field Y^t = T_t f;
  - Step 4 of the proof extends it to Borel φ.
- **R6 (attribution): resolved.** There is a new paragraph, "Comparison with [NSV07] and [CPPR10b]", after Lemma 4.2 (l. 372), and a new sentence in "Novelty and related work" (l. 135).
  - I checked them against [NSV07, §8.1, Proposition 8.2, §8.2 and Theorem 4.3] and against [CPPR10b, Lemmas 4.1 and 4.2 and §4]. Every attribution is accurate.
  - The stated new ingredients, the depth estimates and Theorem B(b), are the right ones.

### R.2 New Lemma 4.7: P{Dep(a₀) > K} ≥ e^{−2K}/600 for K ≥ 9

**Assessment: correct and complete.** This is the construction I proposed in S1, with sharper constants. I re-derived every inequality independently rather than relying on S1.

1. **Reduction.** P{Dep(a₀) > K} = E[|ξ₁|² 1{Dep_g(0) > K}] for g = f^{(0)}.
   - This is Corollary 4.5 applied to 1{D̂ > K}, which is Borel and phase invariant by Lemma 4.3.
   - The coefficients of g are standard, so |ξ₁|² is exponential with mean 1, and the size bias is carried by the weight |ξ₁|².
2. **A second zero near 0.** Assume 0 < s = |ξ₁| ≤ 1/250, |ξ₂| ≥ 1 and T = Σ_{k≥3} |ξ_k|/√k! ≤ 10. Let r = 2√2 s/|ξ₂| ≤ 2√2/250 ≈ 0.0113 < 1.
   - On |z| = r, we have exactly |ξ₂| r²/√2 = 2sr, so |p| ≥ sr.
   - Since r < 1, |g − p| ≤ T r³ ≤ 10 r³. Moreover 10 r³ < sr, because 10 r² ≤ 80 s² < s.
   - The zeros of p are 0 and −√2 ξ₁/ξ₂; the second has modulus √2 s/|ξ₂| = r/2.
   - By Rouché's theorem, g has two zeros in D(0, r), counted with multiplicity. The zero 0 is simple because g′(0) = ξ₁ ≠ 0, so there is a zero a₁ with 0 < |a₁| < r.
3. **Cone radius.**
   - C(0, ρ) requires g ≠ 0 on D̄(0, ρ)∖{0}, so every admissible dyadic radius is smaller than |a₁|.
   - Since g′(0) ≠ 0, C(0, ρ) holds for all small ρ (proof of Lemma 4.3). Hence ρ_g(0) > 0 is well defined, and ρ_g(0) < |a₁| < r.
   - The angle part of the cone condition is not needed here.
4. **g is small on D̄(0, r).**
   - sr ≤ 2√2 s², because |ξ₂| ≥ 1.
   - |ξ₂| r²/√2 = 4√2 s²/|ξ₂| ≤ 4√2 s².
   - T r³ ≤ 10(2√2 s)³ = 160√2 s³ ≈ 226.3 s³ ≤ s², because s ≤ 1/250 < 1/226.3.
   - So |g| ≤ (6√2 + 1)s² ≈ 9.485 s² < 10 s² on D̄(0, r). In particular U_g < log(10 s²) on the circle |z| = ρ_g(0), and Dep_g(0) > log(1/(10 s²)).
5. **Threshold.** Let x = e^{−K}/10.
   - If s² < x, then log(1/(10 s²)) > K.
   - Also x ≤ e^{−9}/10 = 1.2341·10^{−5} < 250^{−2} = 1.6·10^{−5}, so s < 1/250 holds automatically.
   - The argument works for every K ≥ log 6250 ≈ 8.74; K ≥ 9 is a round threshold.
6. **Probability.** ξ₁, ξ₂ and T are independent.
   - E[|ξ₁|²; |ξ₁|² < x] = ∫₀^x u e^{−u} du ≥ e^{−x} x²/2 = e^{−x} e^{−2K}/200.
   - P{|ξ₂| ≥ 1} = e^{−1}.
   - E T = (√π/2) Σ_{k≥3} 1/√k! = 0.675659 ≤ 0.676, so P{T ≤ 10} ≥ 0.9324 by Markov's inequality.
   - e^{−x} ≥ 1 − 1.24·10^{−5} ≥ 0.9999, and 0.9999 · e^{−1} · 0.9324 = 0.34298 ≥ 0.342.
   - Finally, 0.342/200 = 1/584.8 ≥ 1/600.
   - The exact constant at K = 9 is 1/583.06 (`check_constants.py`, Part F). I reran the script, and its output is identical to `check_constants.txt`.
7. **Consequences.**
   - The remark after the lemma is correct. On the event in the proof, r ≤ 2√2 s < 2√2 e^{−K/2}/√10 ≈ 0.894 e^{−K/2}. Also |log P{Dep(a₀) > K} + 2K| ≤ log 14620 for K ≥ 9, because log 600 < log 14620.
   - Remark 5.2 is correct.
     - For R ≥ 13, K = R − 1 − log R ≥ 9.43. This is increasing in R and equals 9 near R ≈ 12.6.
     - h(r − M) = e^{−2r}.
     - E h(D) ≥ h(K) P{D > K} ≥ e^{−2r} e^{−2(r−M)}/600 = (e⁴/600) R² e^{−4R}.
   - §1.3 and §7 are now unconditional, as stated (see R2 and R4 above).
8. **Numerical cross-check.** I used my own script, which is independent of the paper's code.
   - It draws 20 000 Palm-model samples from the event {s ≤ 1/250, |ξ₂| ≥ 1, T ≤ 10}, with s log-uniform on [10^{−8}, 1/250] and the series truncated at degree 39.
   - In every sample the second zero lay in D(0, r), and max_{|z|=r} |g| ≤ 10s²/1.176.
   - I reran it for this re-review and got the same output.

I have no objection to the lemma, blocking or otherwise, apart from the optional wording point S13 below.

### R.3 New Remark 3.4 (generalised mass-transport identity)

**Assessment: correct.** Only its last sentence is imprecise; see S12.

- **Hypotheses of Lemma 2.2.**
  - μ_f is measurable, by Lemma 2.1(b) and Tonelli's theorem.
  - μ_f is covariant. For k ∈ ℤ[i], a_z(T_k f) = a_{z+k}(f) − k and T_{a_z(T_k f)} T_k f = c T_{a_{z+k}(f)} f. Since F is phase invariant, μ_{T_k f}(B₁ × B₂) = μ_f((B₁ + k) × (B₂ + k)).
- **First identity.**
  - At fixed z, the integrand of μ_f(ℂ × Q) equals G(T_z f), where G(h) = 1{0 ∈ 𝔅_h} F(T_{a₀(h)} h, −a₀(h)). By stationarity, E μ_f(ℂ × Q) = E F(T_{a₀}f, −a₀).
  - On the other side, μ_f(Q × ℂ) = Σ_{a∈Q} ∫_{B(a)−a} F(T_a f, x) dx, and B(a) − a = B_{T_a f}(0).
- **Second identity.**
  - Ψ(g) = ∫_{B_g(0)} F(g, x) dx is phase invariant, and it is Borel on 𝒫 by Lemma 2.1(b) and Tonelli's theorem, so Proposition 2.3 applies.
  - For F(g, x) = φ(g), the first identity reduces to Proposition 2.3 through the equal areas, as stated.
- **Uniformity.** Condition on the σ-algebra of phase-invariant events of T_{a₀}f. The set B(a₀) − a₀ = B_{T_{a₀}f}(0) is measurable for this σ-algebra and has area π. So −a₀ is conditionally uniform on it, as claimed.
- **Theorem B(b) again.** By (2.2), τ₀(f) = τ_{−a₀}(T_{a₀}f). Take F(g, x) = φ(g) 1{x ∈ 𝔅_g, τ_x(g) > t}. Lemma 3.1 gives m₂{x ∈ B_g(0) : τ_x(g) > t} = π e^{−2t}, so the right-hand side equals e^{−2t} E φ(T_{a₀}f).
- **Effect on §1.3.** The former "Heuristically … we prove only the averaged statement" is now a proved statement: "In fact, … the origin is a uniform point of the basin of the sink (Remark 3.4)".
- **Remark 3.3 is also correct.** The identity with the weights m₂(B(a)) and its identification at t = 0 hold without the equal areas. The comparison with [HP05, Lemma 14] there is apt.

### R.4 Other changed passages

I checked every changed passage and found no error.

- **Renaming.** The results are now Theorems A and B and Proposition C. Every reference in the TeX and in the code outputs is updated, and no stale "Theorem 1", "Theorem 2" or "Proposition 3" remains.
- **Abstract.** The constant −log(1.5·10⁶) now matches Corollary 1.1 (S8).
- **Quotation.** A gloss after the quotation explains its "Section 8" (S3).
- **§1.4 (arXiv versions).** The paper names math/0510654v3, math/0611886v2, 0903.4647v1, 1704.08238v2 and math/0306402v4. These are the versions against which I checked the cited numbers; I confirmed this from the version stamps of my copies.
- **Novelty paragraph.** The rephrased novelty claim for Theorem B(b) (S2) is appropriate.
- **Lemma 4.3.** All three additions are correct:
  - the radius ranges over j ≥ 1;
  - the minimum takes values in [−∞, ∞), with the convention 0·(−∞) = 0;
  - D̂ is real valued, because C(0, 2^{−j}) excludes zeros on the circle.
- **Corollary 4.5 (S6).** The statement is now an equality of laws. Both laws are phase invariant, and the averaging argument with φ_A(g) = (2π)^{−1}∫ 1_A(e^{iθ}g) dθ is correct.
- **Proof of Theorem A.** The measurability of D with respect to the σ-algebra of Theorem B(b) is now explicit, and correct.
- **Remark 5.3.** Correct.
- **§6, grid paragraph.** I checked it against `check_grid.txt`.
  - In 1878 samples (0.188%), the coarse radius is twice the fine one, and the mean depth difference there is −0.352.
  - ρ = ½ holds for 68.98% of the samples with the coarse grid and 68.81% with the fine grid.
  - Over 0 ≤ K ≤ 7, the largest change in P{Dep > K} is 0.29%, at K = 3, so "less than 0.3%" is correct.
  - The paragraph does not mention the 11 samples (0.001%) in which the coarse radius is smaller; this is immaterial.
- **§6, truncation sentence (S10).** It matches the extended Part E:
  - 401 e^{−36} + Σ_{k>400} e^{−k²} = 9.30·10^{−14} < 10^{−13};
  - Σ_{k>400} k·7.5^k/√k! = 1.0·10^{−82}.
- **`sim_flow.txt`.** Against the audited output, only labels and timings differ. Hence all numbers quoted in §6 and Table 1 are unchanged.
- **§7, text for S4.** All of the following are correct:
  - the statement of [NSV07, Theorem 4.3], including the conditions log²ρ ≤ M ≤ ρ² and γ ⊂ D(0, ρ⁴);
  - the two costs, e^{−cR^{2−δ}} and e^{−cR^{1+3δ/2}};
  - δ = 2/5;
  - κ = (1 + 2α)/(1 + α), which equals 8/5 at α = 3/2;
  - the hedge "We have not checked the details of such a reduction".
- **§7, text for S5.** "(estimate (M2) there)" matches [Iva2, §7].
- **Bibliography and MSC.** The [HP05] entry and MSC 60G60 were added, and both are correct.

### R.5 Compilation, metadata and writing rule

- **Build.** I compiled a fresh copy of `main.tex` in `/tmp/aud1/rev/build` with three pdflatex passes, all with exit status 0.
  - The log has no warnings, no undefined references or citations, and no overfull or underfull boxes.
  - The output has 13 pages (491160 bytes), and its text contains no "??".
  - Its `pdftotext` output is identical to that of the committed `main.pdf`.
- **Metadata.** My build and the committed PDF agree:
  - Title is the paper title;
  - Author is "Curated by Paata Ivanisvili";
  - Subject, Keywords, Creator and Producer are empty.
- **Author line.** The title page and the running heads give "Curated by Paata Ivanisvili", with no affiliation and no e-mail.
- **Writing rule.** I searched for company and product names in `main.tex`, the PDF text, `REVISIONS.md`, `STATUS.md`, the code and its outputs, and this report. The only occurrence is the prescribed acknowledgment sentence at the end of the paper.

### R.6 Optional suggestions (non-blocking)

**S12. Last sentence of Remark 3.4.** Two points are imprecise.
- [HP05, Lemma 14] holds for every allocation rule, not only for balanced ones.
- It is the analogue of the first identity only when F does not depend on x, and then the volume of the cell appears as a weight. That is the identity of Remark 3.3, where the comparison is already made correctly.

Suggested text: "For allocation rules of stationary point processes, the analogue of the first identity for `$F$` not depending on `$x$` is \cite[Lemma~14]{HP05}, in which the volume of the cell appears as a weight; for balanced rules it gives \cite[Theorem~13]{HP05}."

**S13. Remark 5.2, first sentence.** The phrase "costs between `$e^{-2K}/600$` and `$C_1e^{-2K}$`" should add "(the lower bound for `$K\ge9$`)", since Lemma 4.7 is stated only for K ≥ 9. The precise statement that follows already uses K ≥ 9.

### R.7 Final verdict

**PASS**

- R1–R6 are resolved.
- Lemma 4.7 is correct, and every constant checks; the exact constant at K = 9 is 1/583.06. The lemma makes §1.3, Remark 5.2 and §7 unconditional.
- Remark 3.4 is correct.
- S12 and S13 are optional wording fixes.
