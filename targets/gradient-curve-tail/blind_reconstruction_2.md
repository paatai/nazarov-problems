# Blind reconstruction 2 — gradient-curve-tail (level 2)

Role: blind reconstructor, **level 2** (claim statements and key-lemma statements supplied by the coordinator, no proofs).
Date 2026-12-06. Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only (and only the section headings of §§4–7, from a header search);
`paper/gef-basins/main.tex` §2 (translations, Lemma `flow`, Lemma `sink`, (N1)–(N3)), Prop `global`, §6 (Palm expectations,
Lemma `meas`, Lemma `mtp`, Prop `palm`); NSV source `data/src/P037/section4_a.tex`, `section8_b.tex`, `section12.tex`.
Not opened: `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, `code_A/`. Scratch code: `/tmp/gct2/`
(ephemeral, at most 2 cores used).

## 0. Verdicts

| Claim | Verdict | Short reason |
|---|---|---|
| (I) Lemma I (τ₀ ~ Exp(2), independent of the phase-invariant environment at the sink) | **VALID** | Reconstructed from a weighted mass transport. In fact the stronger statement Lemma I* (§3) holds: given the sink environment, the origin is uniform in its basin. |
| (L4) Theorem 1′: P(ℓ_z>R) ≤ CR⁴e^{−4R} | **VALID WITH FIXES**, conditional on (2.7) | The proof goes through. Fixes: `Dep` must be cut by **arclength** (§2), and it must be a Borel phase-invariant function of the sink environment. The argument actually gives R^{3/2}, not R⁴. (2.7) is an input I did not verify. |
| (E) E ℓ₀ = π/4 | **VALID** | E ℓ₀ = ½ E\|∇U(0)\| and E\|∇U(0)\| = E\|ξ₁\|·E\|ξ₀\|⁻¹ = (√π/2)(√π) = π/2. |

Rate 4 is the limit of this route **given (2.7) with exponent 2**. The costs add exactly, because τ₀ is exactly independent of `Dep`. The rate is not intrinsic: a depth tail e^{−βK} gives rate 2√(2β), and a tail e^{−cK^γ} gives exp(−cR^{2γ/(1+γ)}). Numerically the arclength-cut depth has a tail far lighter than e^{−2K} (§8).

## 1. Setting and inputs actually used

f(z)=Σξ_k z^k/√k!, U=log|f|−|z|²/2, ∇U=U_x+iU_y=2∂_{z̄}U=\overline{f'/f}−z (main.tex (2.1)), X=−∇U, div X=+2 off 𝒵_f.
𝒫 is the full-measure set of main.tex §6: f ∈ 𝒢 (Prop `global`: every gradient curve is bounded in both time directions, critical points are nondegenerate and discrete, zeros are simple, there are no saddle connections), and (N2) holds (every basin has area π, and the basins cover ℂ up to a null set). 𝒫 is invariant under every T_w and under unimodular constants. T_wf(z)=f(z+w)e^{−zw̄−|w|²/2}, T_{a−k}T_k=cT_a with |c|=1, and U_{T_wf}=U_f(·+w).

For z in a basin with z ∉ 𝒵∪Crit, Z_z(τ) is the trajectory, τ_z<∞ is the time to reach a_z (Lemma `sink`), and ℓ_z = ∫₀^{τ_z}|∇U(Z_z(s))|ds.

Inputs used:
- (N2); Prop `global`; Lemma `sink`.
- Lemma `meas`(c),(d) and the method of its proof, Lemma `mtp`, Prop `palm`.
- P(U(0)>M) = P(|ξ₀|²>e^{2M}) = exp(−e^{2M}). This is exact at a single point; NSV Lemma 4.1 is not needed.
- **(2.7) as a black box**: P^0_𝒵(Dep>K) ≤ C₁e^{−2K}, with C₁ ≥ 1 without loss of generality.

**Two facts used repeatedly.** For f ∈ 𝒫, a ∈ 𝒵_f, B=B(a) and B* = B∖{a}:
- (F1) The backward flow Φ^{−t} exists on B* for all t ≥ 0. A backward orbit stays bounded (𝒢(a)) and stays in {U ≥ U(w)}, so its closure is a compact set avoiding 𝒵.
- (F2) Φ^t is a diffeomorphism from {z ∈ B*: τ_z>t} onto B* with Jacobian det DΦ^t = e^{2t} (Liouville, div X = 2). Indeed z = Φ^{−t}w with w ∈ B* has τ_z = t+τ_w.

## 2. Definition of Dep (NOTE §§1–3 does not define it)

For f ∈ 𝒫 and a ∈ 𝒵_f:

  **Dep(a) := sup{ −U(p) : p ∈ B(a), ℓ_p ≥ 1 }** ∈ [−∞,∞), with sup ∅ = −∞.

This is the depth of the basin at remaining arclength 1. Basic properties:

- **Finite.** In the trapping disk D(a,δ) of Lemma `sink` we have d|z−a|²/dτ ≤ −1 and |X| ≤ 1/r + 1/(2δ). Hence dℓ/d(−r) ≤ 2 + r/δ ≤ 3, so ℓ_p ≤ 3|p−a| on D(a,δ). Therefore ℓ_p ≥ 1 forces |p−a| ≥ min(δ,1/3). U is bounded below on the compact set \overline{B(a)}∖D(a,min(δ,1/3)), which contains no zero.
- **Supremum over a strict condition.** For p with ℓ_p ≥ 1, the points Φ^{−s}p (s↓0) have ℓ > 1 and U → U(p). So the supremum equals sup{−U(p): ℓ_p>1}, i.e. it is taken over an **open** set: p ↦ ℓ_p is continuous on B*, because ℓ up to the first hit of ∂D(a,ρ) is continuous and the remainder is ≤ 3ρ.
- **Covariance.** Dep(a) = 𝒟(T_af) with 𝒟(g) := sup{−U_g(p): p ∈ B_g(0), ℓ_p(g)>1}.
- **Borel version.** 𝒟̃(g) := sup over rational p of [−U_g(p) if p ∉ 𝒵∪Crit, p lies in a basin, a_p(g)=0 and ℓ_p(g)>1; −∞ otherwise]. Here a_p is Borel by Lemma `meas`(c). ℓ_p(g) = lim_k L_k(p,g) is Borel, where L_k is the arclength up to level U(p)−k, continuous on the open set W_k of Lemma `meas`. 𝒟̃ is Borel and phase-invariant, and 𝒟̃(T_af) = Dep(a) for f ∈ 𝒫, by openness and continuity. Hence φ = 1_B∘𝒟̃ is admissible in Lemma I and Prop `palm`.

**Remark (definition matters).** Suppose `Dep` is normalised in Euclidean terms instead, e.g. sup_{B(a)}(log|w−a| − U(w)), or with the curve cut on the circle |w−a|=1. Then (2.4(iv)) does **not** follow as stated, because the arclength of Γ₀ inside D(a₀,1) is not bounded by 1: the curve may pass near a saddle inside the disk and turn. Cutting by arclength is what makes the "(R−1)²" exact. (2.7) must therefore hold for this functional, or for a phase-invariant sink functional dominating it.

## 3. (2.1), Lemma I* and Lemma I

**(2.1).** For f ∈ 𝒫 and a ∈ 𝒵_f, (F2) gives m₂{z ∈ B(a): τ_z>t} = ∫_{B*}e^{−2t}dw = πe^{−2t}. This is NSV §8.1 Liouville in the form A(t) = A(0)e^{−2t}.

**Lemma I\* (disintegration).** Let ψ: ℂ×H → [0,∞] be Borel with ψ(w,cg) = ψ(w,g) for |c|=1. Then

  E ψ(−a₀, T_{a₀}f) = E^0_𝒵[ π^{−1}∫_{B_g(0)} ψ(w,g) dw ].

Proof. Put μ_f(E) := Σ_{a∈𝒵_f}∫1_E(a,z)1_{B_f(a)}(z)ψ(z−a,T_af)dz.

- *Measurability.* As in Lemma `meas`(d), by Tonelli: on 𝒫, μ_f(B₁×B₂) = ∫_{B₂}1{z in a basin}1_{B₁}(a_z)ψ(z−a_z, T_{a_z}f)dz. The map (z,f) ↦ (z−a_z(f), T_{a_z(f)}f) is Borel.
- *Covariance under ℤ[i].* Zeros and basins shift by −k, z−a is unchanged, T_{a−k}T_kf = cT_af, and ψ is phase-invariant.
- *Left side.* μ_f(Q×ℂ) = Σ_{a∈Q}∫_{B_{T_af}(0)}ψ(w,T_af)dw, with expectation λ_Z·E^0_𝒵[∫_{B_g(0)}ψ].
- *Right side.* μ_f(ℂ×Q) = ∫_Qψ(z−a_z,T_{a_z}f)dz. For fixed z, a_z(f)−z = a₀(T_zf) and T_{a₀(T_zf)}T_zf = cT_{a_z}f, and T_z preserves γ. So the expectation is E ψ(−a₀,T_{a₀}f).
- Lemma `mtp` and λ_Z = 1/π finish the proof. ∎

With ψ(w,g) = φ(g), this is exactly Prop `palm`. There is **no size bias** beyond the basin area, and the area is π = 1/λ_Z for every basin.

**Lemma I.** Take ψ(w,g) = φ(g)1{τ_w(g)>t}. Then ψ(−a₀,T_{a₀}f) = φ(T_{a₀}f)1{τ₀>t}, because τ is translation-covariant and depends only on U. By (2.1) applied to g, π^{−1}m₂{w ∈ B_g(0): τ_w>t} = e^{−2t}. Hence

  E[φ(T_{a₀}f)1{τ₀>t}] = e^{−2t}E^0_𝒵φ = e^{−2t}Eφ(T_{a₀}f).

The second equality is Prop `palm`. The sets {τ₀>t} form a π-system, so τ₀ ~ Exp(2) is independent of σ{φ(T_{a₀}f): φ phase-invariant Borel}. The case φ ≡ 1 is (2.2). The measurability of τ is the same as for ℓ: τ_z = lim_k t_k(z,f), with t_k the hitting time of level U(z)−k, continuous on W_k.

**Caveat.** The independence is only with respect to sink functionals. τ₀ is strongly dependent on U(0) and on the position of 0 in its basin (§8: Spearman correlation 0.72). Theorem 1′ must therefore bound U(0) deterministically and must not condition on it.

**Verdict (I): VALID.**

## 4. Energy bound (2.4(iv)), re-derived

Claim: if 0 lies in a basin and ℓ₀ > R > 1, then τ₀(U(0)+Dep(a₀)) > (R−1)², and U(0)+Dep(a₀) > 0.

Proof. s ↦ ℓ(s) = ∫₀^s|∇U(Z₀)| is continuous and increasing from 0 to ℓ₀. Pick s₁ with ℓ(s₁) = ℓ₀−1 and put p = Z₀(s₁). Then ℓ_p = 1 and p ∈ B(a₀), so −U(p) ≤ Dep(a₀). By Cauchy–Schwarz and dU/dτ = −|∇U|²,

  (ℓ₀−1)² ≤ s₁∫₀^{s₁}|∇U|² = s₁(U(0)−U(p)).

Hence (R−1)² < (ℓ₀−1)² ≤ s₁(U(0)−U(p)) < τ₀(U(0)+Dep(a₀)). ∎

Note that Cauchy–Schwarz cannot be applied over the whole curve, since ∫|∇U|² = ∞ at the sink; this is why there is a cut. **Discrepancy:** the bound holds for every R > 1, not only R ≥ 3, and the positive part (·)₊ is automatic.

## 5. Theorem 1′

Fix R > 1, put r = R−1, and take M ∈ ℝ. Write D := Dep(a₀) = 𝒟̃(T_{a₀}f). By §4,

  P(ℓ₀>R) ≤ P(U(0)>M) + P(τ₀(M+D) > r², M+D > 0).

On {U(0) ≤ M} we have M+D ≥ U(0)+D > 0. By Lemma I with φ = 1_B∘𝒟̃, τ₀ is Exp(2) and independent of D. Hence the second term equals E h(D), where h(K) = exp(−2r²/(M+K)) for K > −M and h(K) = 0 otherwise.

h is increasing and h(−M⁺) = 0, so E h(D) = ∫_{−M}^∞ h'(K)P(D>K)dK. By Prop `palm`, P(D>K) = P^0_𝒵(𝒟̃>K) with no correction factor, and by (2.7) this is ≤ min(1, C₁e^{−2K}). Substituting x = M+K,

  E h(D) ≤ C₁e^{2M}∫₀^∞(2r²/x²)e^{−2x−2r²/x}dx = C₁e^{2M}·4rK₁(4r) ≤ C C₁e^{2M}√r·e^{−4r}.

Two checks on this integral:
- The identity ∫₀^∞y^{ν−1}e^{−(β/2)(y+1/y)}dy = 2K_ν(β) applies with ν = −1 and β = 4r. I checked the value numerically for r ∈ {0.5,1,2,4}; the ratio to √r·e^{−4r} tends to √(2π).
- The exponent is 2x + 2r²/x = 4r + 2(x−r)²/x, with minimum 4r at x = r, as stated.

Choose M = ½log(4R). Then P(U(0)>M) = e^{−4R} and e^{2M} = 4R, so

  **P(ℓ₀>R) ≤ C R^{3/2} e^{−4R}** for R ≥ 1.

For R ∈ [1,2] this is trivial once C ≥ e⁸. With M = log R instead, the first term is e^{−R²} ≤ e^{4−4R} and the bound is CR^{5/2}e^{−4R}. Either way the stated CR⁴e^{−4R}, and hence −log P ≥ 4R − 4log R − C, holds. The argument actually gives −log P ≥ 4R − (3/2)log R − C. By stationarity ℓ_z(f) = ℓ₀(T_zf), so the same bound holds for every z.

**Verdict (L4): VALID WITH FIXES, conditional on (2.7).** The fixes are minor and fully specified:
1. Define `Dep` by the arclength cut of §2, or require (2.7) for a functional dominating it.
2. Use the Borel phase-invariant version 𝒟̃ so that Lemma I applies.
3. Use the correct polynomial factor, R^{3/2}.
4. (2.4(iv)) holds for R > 1.

I did not verify (2.7), because no proof was supplied at level 2.

## 6. Is rate 4 the limit of this route?

Yes, if the route consists of the inclusion {ℓ₀>R} ⊂ {τ₀(M+D)>r²}, Lemma I, and (2.7) with exponent 2. Because τ₀ ⊥ D exactly, for every K,

  E h(D) ≥ e^{−2r²/(M+K)}P(D>K).

If (2.7) were sharp, i.e. P(D>K) ≥ ce^{−2K}, then taking K = r−M gives ≥ c e^{2M}e^{−4r}. The two costs, 2s for τ₀>s and 2K for D>K, add, and min{2s+2K : sK ≥ r²} = 4r. So no better exponent can come out of these inputs.

The rate is not intrinsic to the structure, and the inclusion is very lossy (§8):
- A depth tail e^{−βK} gives rate 2√(2β).
- A tail e^{−cK^γ} gives exp(−c'R^{2γ/(1+γ)}); for example γ = 2 gives R^{4/3}, still compatible with the known lower bound e^{−CR^{8/5}}.
- Heuristic (not proved): D > K means the sink carries a gradient curve of arclength ≥ 1 lying entirely in {U < −K}. This plausibly costs e^{−cK²}, by a unit-scale version of NSV Claim 4.0, *if* the curve has diameter ≳ 1. The missing ingredient is a length-versus-diameter (Łojasiewicz-type) bound for gradient curves of U.

## 7. (E): E ℓ₀ = π/4

**Push-forward identity.** For g(w,f) = g₀(T_wf) ≥ 0, E[g(Z₀(s))1{τ₀>s}] = e^{−2s}E g(0). Proof: apply Lemma `mtp` to μ_f(E) = ∫1_E(z,Φ^s z)1{τ_z>s}g(Φ^s z)dz. Its covariance follows from Φ^s_{T_wf}(z−w) = Φ^s_f(z)−w. Then μ(ℂ×Q) = e^{−2s}∫_Q 1{w in a basin, w ∉ 𝒵}g(w)dw by (F1)–(F2).

Equivalently, Lemma I\* with ψ = ℓ, together with ∫_{B(a)}ℓ_z dz = ½∫_{B(a)}|∇U| (Tonelli plus (F2)), gives the same result.

By Tonelli, E ℓ₀ = ∫₀^∞e^{−2s}ds·E|∇U(0)| = ½E|∇U(0)|.

**Normalisation.** ∇U(0) = \overline{ξ₁/ξ₀}. Here |ξ|² ~ Exp(1), so E|ξ₁| = Γ(3/2) = √π/2 and E|ξ₀|^{−1} = Γ(1/2) = √π. Hence E|∇U(0)| = π/2 and **E ℓ₀ = π/4**. Using |∂_zU| = |∇U|/2 by mistake would give π/8. The case g ≡ 1 gives E τ₀ = ½.

**Verdict (E): VALID.**

## 8. Monte Carlo (evidence only)

**Method.** Gaussian polynomial of degree 100 with coefficients ξ_k/√k!. On |z| ≤ 3 the truncation error is about e^{−71}; every descending curve stayed in |z| < 2.98.
- *Descending flow.* Adaptive Dormand–Prince 5(4) with rtol 1e−9, integrated until |∇U| > 10³. Then the sink is located by Newton's method, and r²/2 and r are added to τ and ℓ.
- *Exact test.* For f = z, τ = −½log(1−r₀²) and ℓ = r₀ are reproduced to 1e−10.
- *Tolerance test.* rtol 1e−12 versus 1e−9 changes τ by at most 1.9e−5 and ℓ by at most 3e−6 over 10⁵ samples.
- *Dep.* Computed by unit-speed ascending curves from the sink: a 160-angle grid with golden-section refinement at the 3 best peaks. Against a 2048-angle grid the maximum deviation is 3.5e−4, including the 30 deepest samples.

**Results.**

| Test | Result | Prediction |
|---|---|---|
| E τ₀ (pooled n = 723,999) | 0.50121 ± 0.00059 | 1/2 |
| E ℓ₀ (pooled) | 0.78607 ± 0.00044 | π/4 = 0.78540 |
| E ℓ₀, per batch | 0.7870, 0.7872, 0.7852, 0.7846 (± 0.0008–0.0012) | π/4 |
| P(τ₀>t), t = 0.25 / 0.5 / 1 / 2 / 3 | 0.6078 / 0.3690 / 0.1358 / 0.0185 / 0.00244 | e^{−2t} = 0.6065 / 0.3679 / 0.1353 / 0.0183 / 0.00248 |
| Palm check: q = \|(T_{a₀}f)'(0)\|² (n = 624k) | mean 2.0001 ± 0.0018; KS p = 0.43 against Gamma(2,1) | Gamma(2,1), the size-biased Exp(1) Palm law; no extra bias |
| Lemma I: P(τ₀>t \| Dep>K), K = 0.55 / 1.04 / 1.55 (top 50 / 10 / 1 %, n = 24k) | all \|z\| < 1 for t ≤ 2; KS p = 0.39 / 0.74 / 0.39 | e^{−2t} |
| Lemma I: Spearman(τ₀,Dep), Spearman(τ₀,q) | 0.007 (p = 0.25), −0.008 (p = 0.22) | 0 |
| Control, U(0) > 0.5 (not a sink functional) | P(τ₀>1) = 0.488 against 0.135 (z = +40); Spearman(τ₀,U(0)) = 0.72 | dependence expected |
| (2.4(iv)) on 6423 samples with ℓ₀ > 1 | 0 violations of τ₀(U(0)+Dep) > (ℓ₀−1)²; min ratio 1.69. Also −U(cut point) ≤ Dep always | holds |
| P(Dep>K), K = 0.5 / 1 / 1.5 / 2 / 2.5 | 0.55 / 0.12 / 0.0125 / 8.8e−4 / 4e−5 | e^{−2K} = 0.37 / 0.135 / 0.050 / 0.018 / 0.0067 |
| P(ℓ₀>R), R = 1 / 1.5 / 2 / 2.5 / 3 | 0.269 / 0.0391 / 3.1e−3 / 1.6e−4 / 6.9e−6 (5 samples) | — |
| Route event P(τ₀(U(0)+Dep) > (R−1)²), R = 1.5 / 2 / 2.5 | 0.35 / 0.084 / 0.014 | compare P(ℓ₀>R) above |

Comments on the results:
- E τ₀ and E ℓ₀ are within about 2σ of the predictions (relative deviation ≤ 0.24%). The pooled KS test of 2τ₀ against Exp(1) gives p = 0.02; I read this as chance across 5 batches, since the tolerance test rules out integration error.
- In the Dep tail, the local log-slope rises from 4.5 to 5.3, so the tail is far lighter than e^{−2K}. Small K needs C₁ ≥ 1.5.
- In the ℓ₀ tail, the local slope of −log P rises (3.9, 5.1, 5.9, 6.3). There is no linear regime yet, consistent with the bound and uninformative about the true rate.
- The route's event is 10–160 times more probable than {ℓ₀ > R} at these values of R.

## 9. Discrepancies with the statements as supplied

1. NOTE.md §§1–3 does not define `Dep`. (2.4(iv)) needs the arclength cut of §2; a Euclidean normalisation does not give (R−1)² without a length bound inside D(a₀,1). (2.7) must be established for that functional; I did not verify it.
2. (2.4(iv)) holds for all R > 1, not only R ≥ 3.
3. Theorem 1′ actually gives CR^{3/2}e^{−4R}, i.e. −log P ≥ 4R − (3/2)log R − C. The stated R⁴ is correct but weaker.
4. No size-biasing correction is needed: every basin has area π = 1/λ_Z, so Law(T_{a₀}f) is exactly the Palm law on phase-invariant sets (Prop `palm`).
5. P(U(0) > log R) = e^{−R²} exactly; NSV Lemma 4.1 is not needed.
6. Lemma I gives independence only from phase-invariant sink functionals, not from U(0) or the position of 0 in its basin.
7. E|∇U(0)| = (√π/2)·√π = π/2 with |∇U| = |2∂_{z̄}U|, hence E ℓ₀ = π/4. This agrees with the supplied statement.
8. Rate 4 is the limit of the route only because of the exponent 2 in (2.7); numerically (2.7) is far from sharp for the arclength-cut depth.
