# Hostile audit D — chemotaxis-bound (N178), fourth pass (constructor_D.md v1)

Audited file: `constructor_D.md` (246 lines, md5 `191c82714c3d1b388755ccfe7227ad49`, checked before starting). Context read: `ROLES.md`,
`NOTE.md`, `AUDIT.md`, `constructor_A.md` (Theorem A1, Proposition C), `constructor_C.md` (Theorem 5.1, Cor. 4.2, Lemmas 4.3–4.5, Remark 2.3,
case (ζ)), `audit_hostile_C.md`, `blind_statements_D.md`, `paper/chemotaxis-bound/main.tex` (lem:rep, lem:radial, (D1), eq:inward, eq:firstpassage, prop:C, rem:route),
the source TeX `data/src/P126/main.tex` (§6, proof of Theorem 6.2). Not read: the blind reconstructions and `code_blind_*`. Auditor code and outputs:
`code_hostile_D/` (three scripts, one thread each, every run under 10 minutes). Intended for the coordinator to append to `AUDIT.md`.

**Overall verdict.** The main new results are proved. **Theorem D1 is VALID; Corollary D1′ and Theorem D2 (γ ≥ 100, t ≥ 2:
‖P_t‖_{1→∞} ≤ 10³γ^{3/4}) are VALID WITH FIXES.** All fixes are minor and fully specified in §9: one hypothesis slip in the exponent statement
and a few one-line justifications. Every inequality was re-derived and every constant recomputed (`constants_D_out.txt`; all pass). Every cited
result is used within its exact hypotheses. So the exponent bracket **½ ≤ β₂ ≤ ¾** for N(γ,2) is proved, using the paper's lower bound with
γ ≥ 4·10⁸. One serious finding outside the main line: the proposed "smallest missing lemma" **(M2D) is false as stated, for every γ** (the
on-diagonal singularity is not integrable in time). So the **conditional Theorem D3 is vacuous**: true only because its hypothesis is false, so
it reduces nothing. **Item 6, which names (M2D) as the missing lemma, is INVALID.** Repairing it needs a reformulation (§6.3). D1, D1′ and D2
do not use (M2D).

## 1. Per-claim verdicts

| id | claim | verdict |
|---|---|---|
| D0 | item 0: the goal "N(γ,1) ≤ Cγ^{1/4}, all data" is false; β ≥ ½ (A's Theorem A1) | VALID WITH FIXES (F1; not new: the paper v3 already states γ^{1/2} ≲ sup_{t≥1}‖P_t‖ ≲ γ) |
| D-L2.1 | skew product; E_x f(X_t) ≤ (1/2π)E[ϑ(A_t)F(R_t)] | VALID (F4 citation nit); confirmed numerically (§7) |
| D-L3.1 | E_r[M_s²] ≤ (√(8s)+√(r²+12s))², E[A_s^{-1/2}] ≤ r/√s + 6.3, all γ > 0 | VALID |
| D1 | p_t(x,y) ≤ (1/2π)E[ϑ(A_s)D_{t−s}(R_s,\|y\|)] ≤ κ_γ E ϑ(A_s) ≤ κ_γ(12.2+1.78\|x\|/√s) | VALID |
| D1′ | data in B̄_ρ, t ≥ 2: ‖P_tρ_0‖_∞ ≤ κ_γ(12.2+1.78ρ)‖ρ_0‖_1 | VALID WITH FIXES (F2) |
| D-L4.1 | tails P_ρ(M_t>2ρ) ≤ e^{−ρ²/16t}, P_ρ(τ_{ρ/2}<t) ≤ 2e^{−ρ²/256t} (ρ² ≥ 2γt) | VALID |
| D-L4.2 | bathtub with mass | VALID |
| D-P4.3 | far starts \|x\| ≥ 2(γt)^{1/2}: p_t ≤ 18.3κ_γ + 700 + 680γ^{1/4} | VALID WITH FIXES (F3) |
| **D2** | **γ ≥ 100, t ≥ 2: ‖P_t‖_{1→∞} ≤ 10³γ^{3/4}; ½ ≤ β₂ ≤ ¾** | **VALID WITH FIXES** (F1, F2) |
| D2-T | "any fixed T > 1 works with a T-dependent constant" [proved] | VALID WITH FIXES (F5: the modifications for T ∈ (1,2) must be written) |
| D2′ | N(γ,1) ≤ Cγ^{3/4} [conditional on (C5.1) at t ≥ ½] | the reduction is VALID; correctly labelled conditional |
| D5 | delay: log γ coefficient 2/c → 3/(2c) (all data), 1/(2c) (fixed ball) [conditional on rem:route] | VALID as a conditional statement WITH FIXES (F6) |
| M2D / item 6 | ∫_0^2 sup_{\|z\|=a} p_u(z,y) du ≤ C log γ for all a ≥ 1, \|y\| ≤ a ("open"; "smallest missing lemma") | **INVALID: (M2D) is false** (§6.3): the integral is +∞ at \|y\| = a, for every γ |
| D3 | ‖P_t‖ ≤ C(γ^{1/2}log γ + γ^{1/4}), t ≥ 3 [conditional on (M2D)] | **VACUOUS**: true only because the hypothesis is false; no reduction. Its proof uses exactly the singular case a = \|y\| |
| item 7 | [failed] routes (i), (ii) | (i) checked, correct as a failed route; (ii) heuristic, not checked |

## 2. Lemma 2.1 (skew product)

- *Strong solution and non-hitting of 0.* ∇H is globally Lipschitz (constant γ, as stated in the paper), so (a) of lem:rep applies. The text's "inside
  B_{r_1} the path is √2 × planar BM, which does not hit 0" needs the strong Markov property at successive entrance times into B_{r_1/2}.
  This is exactly lem:rep(f) of the paper (verified); cite it (F4).
- *Independence.* W^r = ∫(X/|X|)·dB and W^θ = ∫(X^⊥/|X|)·dB have brackets t, t, 0, so (W^r,W^θ) is a planar BM (Lévy) and W^r ⊥ W^θ. The radial
  drift b = H' + 1/r is locally Lipschitz on (0,∞) and R never leaves (0,∞) (no hitting of 0, no explosion since b ≤ 1/r_1 for r ≥ r_1). The
  strong solution driven by W^r agrees with R up to its exit time, which is ∞, so R = F(r_x, W^r) is σ(W^r)-measurable and independent of W^θ.
  Correct.
- *Conditioning.* For the continuous adapted integrand √2/R, left-point Riemann sums converge in probability to the Itô integral. Given
  σ(W^r) each sum is a centred Gaussian with variance Σ2R_{u_i}^{-2}Δu_i → 2A_t a.s. Conditional characteristic functions converge (test against
  1_G, G ∈ σ(W^r)), so Θ_t − θ_x | σ(W^r) ~ N(0, 2A_t), with A_t < ∞ a.s. (E A_t = ∞ is possible and irrelevant; see §7). Disintegration gives
  the integral formula. Correct.
- *Wrapped normal.* The Fourier coefficients of φ_{2A_t} are e^{−l²A_t} > 0, so φ_{2A_t} ≤ φ_{2A_t}(0) = ϑ(A_t)/2π ≤ ϑ(A_s)/2π, since ϑ decreases
  and A_t ≥ A_s. ϑ(a) ≤ 1 + 2∫_0^∞e^{−w²a}dw = 1 + √(π/a). Correct.

## 3. Theorem D1, Lemma 3.1, Corollary D1′

- *Markov split.* A_s is F_s-measurable and nonnegative. R is a time-homogeneous strong Markov process for the filtration of B (pathwise
  uniqueness). So E[ϑ(A_s)F(R_t)] = E[ϑ(A_s)(Q_{t−s}F)(R_s)]. Polar coordinates give Q_vF(ρ) = ∫f(y)D_v(ρ,|y|)dy with the continuous version of
  q_v from (D1). Tonelli then gives ∫f p_t(x,·) ≤ ∫f g for all Borel f ≥ 0, with g(y) = (1/2π)E[ϑ(A_s)D_{t−s}(R_s,|y|)] Borel (joint continuity of
  D). Hence p_t(x,·) ≤ g a.e. (test with f = 1_{\{p>g, g<n, |y|<n\}}). Correct.
- *(C5.1).* Used at time t − s ≥ 1, for all (r_0, r) and at the random point R_s. This is within its hypotheses (γ ≥ 100, t ≥ 1, all r_0, r > 0,
  continuous version). The value of the cited result: verified by hostile C and by blind C (R5).
- *Lemma 3.1.* d(R²) = (4 + 2RH')dt + dN, with N = 2√2∫R dW^r and ⟨N⟩ = 8∫R². H' ≤ 0 gives R_u² ≤ r² + 4u + N_u. Stopped at σ_n, N is an L²
  martingale (integrand ≤ 2√2n). Doob gives E sup|N| ≤ 2(E⟨N⟩)^{1/2} ≤ 2(8s m_n)^{1/2}. The quadratic inequality m_n ≤ r² + 4s + √(32 s m_n) gives
  √m_n ≤ √(8s) + √(r² + 12s), and Fatou passes to the limit. Then A_s ≥ s/M_s², E A_s^{−1/2} ≤ (E M_s²)^{1/2}/√s ≤ r/√s + 2√2 + 2√3, and
  2√2 + 2√3 = 6.2925 ≤ 6.3. Valid for every γ > 0. Correct.
- *Constants.* 1 + 6.3√π = 12.166 ≤ 12.2 and √π = 1.7725 ≤ 1.78. Remark (a): 1.78·2√2 = 5.0346 ≤ 5.04.
- *Corollary D1′.* Take s = t − 1 ≥ 1. Passing from "for every x ≠ 0, p_t(x,·) ≤ K a.e." to ‖P_tρ_0‖_∞ ≤ K‖ρ_0‖_1 is not written out (F2). The
  passage is immediate by duality: ∫f P_tρ_0 = ∫ρ_0(x)E_x f(X_t)dx ≤ K‖f‖_1‖ρ_0‖_1 for f ≥ 0 (x = 0 is a null set), and |P_tρ_0| ≤ P_t|ρ_0|. The
  same step is used in Theorem D2.

## 4. Far starts: Lemmas 4.1, 4.2, Proposition 4.3, Theorem D2

- *Lemma 4.1(i).* At σ = first hit of 2ρ ≤ t we have N_σ ≥ 3ρ² − 4t ≥ 2ρ² (using ρ² ≥ 4t, which follows from ρ² ≥ 2γt and γ ≥ 2) and
  ⟨N⟩_σ ≤ 32ρ²t. Dambis–Dubins–Schwarz and the reflection principle give 2P(Z ≥ 2ρ²/√(32ρ²t)) ≤ e^{−ρ²/16t}. *(ii).* 2rH'(r) ≥ −γ/2 everywhere
  (= −γ/2 on r ≥ 1, −γ(r² − ½) on [r_1,1], 0 on the plateau). So R_u² ≥ ρ² − γu/2 + N_u, and on {τ_{ρ/2} < t, M_t ≤ 2ρ} we have
  N_τ ≤ −¾ρ² + γt/2 ≤ −ρ²/2 and ⟨N⟩_τ ≤ 32ρ²t, so the probability is at most e^{−ρ²/256t}. Correct. (Part (i) uses only ρ² ≥ 4t, as the
  proof of D3 remarks.)
- *Lemma 4.2.* Correct (bathtub; m ≤ At/2 holds automatically because the density is at most A on an interval of length t/2).
- *Proposition 4.3.* Split on G = {M_s ≤ 2ρ}, s = t − 1 ∈ [t/2, t). On G, ϑ(A_s) ≤ 1 + 2√(2π)z, and E_ρ D_{t−s}(R_s,r) = D_t(ρ,r)
  (Chapman–Kolmogorov, continuous kernel; D ≥ 0 lets the indicator be dropped). On G^c: D ≤ K_γ, Cauchy–Schwarz, Lemma 3.1 and Lemma 4.1(i)
  at time s (hypothesis ρ² ≥ 2γs holds). This gives 1 + √π(√2·4e^{−1/2} + 6.3) = 18.248 ≤ 18.3. The cases cover all of r ≥ r_1/2, because
  ρ/2 > 14 > a_1. Checks of each case:
  - (a) r ≥ ρ: C4.2 with (z,y) = (r,ρ) and symmetry of q. The total is 11.139 ≤ 11.2.
  - (b) ρ/2 ≤ r < ρ, r > 14 ≥ 1: C4.3 and C2.3. The density is at most 2C_Fγ^{1/2}/t on [t/2,t), and 2√(2C_F) = 2.2891. The terms are 32.81 ≤ 33
    and 46.38 ≤ 47.
  - (c) a_1 ≤ r < ρ/2: paths from ρ hit ρ/2 before r, so P ≤ 2e^{−z²/256} ≤ 0.4192. C4.5 applies on [t/2,t) ⊂ [1,∞). The bounds 2·max ze^{−z²/256} and
    √2·max ze^{−z²/512} both equal 13.724 ≤ 13.8. The terms are 1512.4 ≤ 1513 and 2209.6 ≤ 2210.
  - (d) r_1/2 ≤ r < a_1: (Cζ) keeping P′ = P(τ_{a_1} < t) instead of bounding it by 1; this follows from the same first-passage identity. The terms
    are 4356.2 ≤ 4360 and 4257.4 ≤ 4260, and divided by 2π they give 693.9 ≤ 700 and 678.0 ≤ 680.
  - Targets |y| ≤ r_1/2: (PC) with δ = r_1/2 and t ≥ 1/8 gives 320. (PC) is stated for P_tρ_0 with ρ_0 ∈ L¹. For a *fixed* start x, apply it to
    ρ_0 := law of X_ε (which has a density) at time t − ε, or note that the duality step F2 only needs a.e. x (F3).
- *Theorem D2.* Starts with |x| ≤ 2(γt)^{1/2} use Remark (a) after D1′; starts with |x| ≥ 2(γt)^{1/2} use Proposition 4.3; x = 0 is a null set.
  This covers every start. The final sum is 987.26γ^{3/4} ≤ 10³γ^{3/4} for γ ≥ 100 (using κ_γ ≤ 320 + 9.7γ^{1/4} and γ^{1/4} ≥ √10). On a grid in
  [10², 10¹⁴] the exact bound divided by γ^{3/4} is at most 908.8. Where γ^{3/4} arises: the angular factor E ϑ(A_s) ≍ |x|/√s ≍ γ^{1/2} for
  |x| ≍ (γt)^{1/2}, multiplied by the radial supremum K_γ ≍ γ^{1/4}. Larger |x| is harmless because of the tails (the mass has not arrived).
  Confirmed numerically in §7.

## 5. Cited results: exact hypotheses

| cited | hypotheses | use in D | status |
|---|---|---|---|
| (C5.1) C Thm 5.1 | γ ≥ 100, t ≥ 1, all r_0, r > 0 | D1 (t − s ≥ 1), P4.3 on G^c (t − s = 1) | within hypotheses; verified (hostile C + blind C) |
| (C4.2) C Cor 4.2 | 0 < y ≤ z | P4.3(a), y = ρ ≤ z = r | ✓ |
| (C4.3) C Lemma 4.3 | 0 < a < r_0 | P4.3(b), (c), a = r < ρ | ✓ |
| (C2.3) C Rem 2.3 | γ ≥ 100, a ≥ 1, r_0 > a | P4.3(b) (r > 14), D3 | ✓ (rests on conj:F, verified by both passes) |
| (C4.5) C Lemma 4.5 | γ ≥ 100, a ≥ a_1, r_0 > a, on [½,∞) | P4.3(c), (d), on [t/2,t) ⊂ [1,∞) | ✓; the value 7.76 uses ε(γ) ≤ 51.4 (hostile only), but the blind's ≤ 570 gives Cγ^{1/2}: exponents unaffected |
| (Cζ) C proof of Thm 5.1 | y ∈ [r_1/2, a_1), r_0 > a_1 | P4.3(d) | ✓ (form with P′ follows from the same identity) |
| (PC) A Prop C | any γ, 0 ≤ ρ_0 ∈ L¹, δ = r_1/2, t ≥ 1/8 | P4.3 targets \|y\| ≤ r_1/2 | ✓ with F3 |
| (A1) A Thm A1 / paper Thm A | γ ≥ 10⁸, 1 ≤ T ≤ 10^{-4}γ^{1/2} | exponent statement with T = 2 | **needs γ ≥ 4·10⁸** (F1) |

## 6. Item 0, the exponent, the conditional items

### 6.1 Item 0 and β₂
A1 at T = 2 requires 2 ≤ 10^{−4}γ^{1/2}, i.e. **γ ≥ 4·10⁸**. The text says "(γ ≥ 10⁸)" (F1). The window [2, 2(1 + 12γ^{−1/2})] ⊂ [2, ∞), so
N(γ,2) ≥ 1.2·10^{−4}γ^{1/2} for γ ≥ 4·10⁸. The paper's Theorem A gives 2.25·10^{−4}γ^{1/2} at exactly t = 2, under the same condition. With D2,
liminf log N(γ,2)/log γ ≥ ½ and limsup ≤ ¾. That is the correct form of "β₂ ∈ [½,¾]"; the limit need not exist (F1). N(γ,T) = ‖P_T‖ by L¹
contractivity: correct. The problem's N(γ,1) still has only ½ ≤ β ≤ 1 unconditionally, as the constructor says.

### 6.2 D2′, "any fixed T > 1", D5
- *D2′.* With s = t − ½ ≥ t/2 for t ≥ 1, every step of §§3–4 goes through: z ≥ 2γ^{1/2}, √(2/t) ≤ √2, and the densities on [t/2,t) ⊂ [½,∞).
  So the reduction is correct, conditional on (C5.1) for t ≥ ½ with order γ^{1/4}.
- *T ∈ (1,2).* With s = t − 1 we only have s/t ≥ (T−1)/T. In (4.1), ρ/√s ≤ z√(T/(T−1)); the G^c bound gains the same factor; Lemma 4.2's split
  at t/2 and the density bounds on [t/2,t) ⊂ [½,∞) are unchanged; and 8√(2π)/t ≤ 8√(2π). The constants grow like (T−1)^{−1/2}, and the claim
  holds. It is tagged [proved] without these lines (F5).
- *D5.* In KNRY's proof (source TeX l. 2290–2434: Q_1, Q_2 at l. 2296–2301, (diff_ineq4) at l. 2339–2342, delays at l. 2391–2434) the L^∞
  bound enters only through Q_1, Q_2 in the differential inequality (diff_ineq4), stated "for all t ≥ 1". The accounting t_11, t_12, t_13
  starts at t = 1 and uses Z(1) ≤ Z(0); t_12 depends only on Q_2/Q_1. The paper's rem:route is also stated for t ≥ 1. A bound valid for t ≥ 2
  makes (diff_ineq4) hold for t ≥ 2, and the same accounting from t = 2 (Z(2) ≤ Z(0)) adds at most 1 to t_1. The constructor's "bounded shift"
  is therefore right. It should be said explicitly that rem:route is granted with start time 2 (F6). The coefficients 3/(2c) and 1/(2c) and the
  lower bound (1/c)log γ (from A1) are correct. The clause "with (M2D) the coefficient would be 1/c" must go (§6.3).

### 6.3 (M2D) is false; D3 is vacuous
**Claim.** For every γ > 0 and every y ∈ ℝ², ∫_0^2 p_v(y,y)dv = +∞. Hence for every a ≥ 1 and |y| = a,
∫_0^2 sup_{|z|=a}p_u(z,y)du ≥ ∫_0^2 p_u(y,y)du = ∞, and (M2D) fails for every γ. Targets strictly inside do not help either. Take
z = a·y/|y| at distance δ = a − |y|. A standard small-time Gaussian lower bound for bounded drift gives p_u(z,y) ≳ 1/u for
δ² ≤ u ≤ γ^{−2}, hence ≳ log(1/(γδ)²) → ∞ as δ → 0.

*Proof.* Let u ≤ γ^{−2}. Then |∫_0^u∇H(X)| ≤ γu/4 ≤ √u/4, so P_y(|X_u − y| < √u) ≥ P(|√2B_u| < 0.75√u) = 1 − e^{−0.75²/4} = 0.1312. Detailed
balance gives p_u(w,y) = e^{H(y)−H(w)}p_u(y,w), and |H(w) − H(y)| ≤ γ√u/4 ≤ ¼ on B(y,√u). Cauchy–Schwarz then gives
p_{2u}(y,y) = ∫p_u(y,w)²e^{H(y)−H(w)}dw ≥ e^{−1/4}(0.1312)²/(πu) ≥ 0.004/u. So p_v(y,y) ≥ 0.008/v for v ≤ 2γ^{−2}, which is not integrable at 0. ∎
(Continuous versions: the drift is Lipschitz. `constants_D.py` uses the cruder factor e^{−1}, giving 0.002/u; either suffices.)

*Where D3 uses it.* D3 sets a = max(1,|y|), so for every target with |y| ≥ 1 the circle passes through y. The term on {t−2 < T < t} is then bounded
by C_Fγ^{1/2}∫_0^2 sup_{|w|=a}p_u(w,y)du = ∞. The constructor's own remark that the Carlen–Loss bound "diverges on the diagonal" applies to (M2D)
itself. Even for a = 1, targets in the annulus near |y| = 1 make the supremum over |y| ≤ a infinite. **The conditional Theorem D3 is therefore
vacuous as stated, and (M2D) is not the right missing lemma.** A correct reformulation must keep the angular distribution of the hitting point
X_{τ_a}. The singularity p_u(w,y) ~ (4πu)^{−1} is integrable against an angular density: by detailed balance,
∫_0^{2π}p_u(ae^{iφ},y)a dφ = a D_u(a,|y|), which is O(u^{−1/2}) as u → 0. Alternatively the reformulation must separate the targets from the
circle and handle the remaining pairs (x,y) another way. For example, with |y| < |x| < |y| + 1 and 1 < |x| < 2(γt)^{1/2}, D1 alone gives only
γ^{3/4}. Both options require re-checking the reduction; this is not a minor fix. Secondary slips in D3's proof: on {T ≤ t−2},
"κ_γ(12.2 + 1.78a) if a ≤ 2√u" should read κ_γ(12.2 + 1.78a/√(u−1)) ≤ 17.3κ_γ (as written it is not uniform in a). The strong-Markov identity
at the circle through y holds only for a.e. target, and the circle is a null set; one needs a ∈ (|y|,|x|) or a continuity argument.
The heuristic "evidence for (M2D)" concerns targets in the rim layer, at distance ≈ 0.29 from the circle |z| = 1, where no divergence occurs. A statement restricted to such targets may well be true,
but it is not what D3 needs.

## 7. Numerics (evidence only; `code_hostile_D/`)

1. **Skew product, direct planar test** (`skew_product_2d.py`; Cartesian Euler–Maruyama, no polar coordinates; γ = 100; starts |x| ∈ {0.5,
   0.9, 3}; t ∈ {0.25, 1}; 2·10⁴ paths each; dt = 2·10⁻⁴ and 10⁻⁴). The prediction is E cos(lΔΘ_t) = E e^{−l²A_t} and E sin(lΔΘ_t) = 0 for
   l = 1,2,3. At dt = 10⁻⁴ all 18 cosine differences are within 1.9 MC standard errors, and all sine means are below 0.009 (s.e. ≈ 0.005). The
   largest dt = 2·10⁻⁴ deviations (2.1–2.3 s.e.) drop to ≤ 1.3 s.e. at dt = 10⁻⁴, so they are discretisation bias. The conditional version
   (binning on quartiles of A_t) agrees within about 2 s.e. at dt = 10⁻⁴ (24 values, max 2.05). The naive check
   E ΔΘ² = 2E A_t does *not* match, as expected: for paths that visit the plateau E A_t = ∞ (planar Brownian motion near 0), and the
   discretised estimates are heavy-tailed. Lemma 2.1 never uses E A_t.
2. **Angular factor and the origin of γ^{3/4}** (`radial_theta.py`; radial SDE, dt = 0.05/γ, t = 2, s = 1). The quantities are E ϑ(A_s); the
   exact on-ray density (1/2πr)d/dr E[ϑ(A_t); R_t ≤ r] (Lemma 2.1); D1's first bound (same with A_s); and sup_r D_t(ρ,r). Worst starts are tuned
   to arrive at the unit circle near t.

   | γ | E ϑ(A_s), arrival start c = 0.97 (bound) | D1 first bound, max over starts | exact on-ray peak, max over starts | far start 2(γt)^{1/2}: E ϑ / ρ |
   |---|---|---|---|---|
   | 100 | 13.8 (29.1) | 4.30 | 0.61 | 1.744 |
   | 400 | 29.0 (47.0) | 13.2 | 1.09 | 1.744 |
   | 1600 | 58.7 (82.2) | 37.3 | 2.51 | 1.744 |

   E ϑ(A_s) is always below the Lemma 3.1 bound. Its far-start slope 1.744 is close to √π = 1.772, so the coefficient 1.78 is essentially sharp.
   The D1 bound grows by factors 3.06 and 2.83 per factor 4 in γ (local exponents 0.81 and 0.75, i.e. ≈ γ^{3/4}). The exact density grows like
   γ^{0.4–0.6}, consistent with A's γ^{1/2}×(slowly varying) numerics. The loss is the replacement A_t → A_s in the Markov split, as the
   constructor explains. The Lemma 4.1 tails are respected: for example, at γ = 100 and ρ² = 2γt, P(τ_{ρ/2} < t) = 7.2·10⁻⁴ against a bound of 0.92.
3. **Constants** (`constants_D.py`): all 26 recomputed constants pass. The only failure is the T = 2 hypothesis (F1).

## 8. Novelty

- Citing works of KNRY (OpenAlex `filter=cites:W4302571180`, the journal record "Chemotaxis and reactions in biology", 2022; re-run at the end
  of this audit: 17 works). All titles were checked, plus the abstracts of the closest: anomalous-diffusion chemotaxis (2026; fractional
  Laplacian), 1D chemotactic reaction enhancement (2024), "Stirring speeds up chemical reaction" (2022), and flux-limited chemotaxis (2026;
  no abstract in the record, title only). None addresses the L¹→L^∞ constant of this flow or Remark 6.3.
- **The γ^{3/4} bound for all data (t ≥ 2) and the γ^{1/4}(1+ρ) bound for data in B_ρ: NEW AS FAR AS WE CAN TELL.** The paper v3 states only
  γ^{1/2} ≲ N ≲ γ for general data.
- **The skew product and its Feynman–Kac form: KNOWN** (Galmarino 1963; Itô–McKean; Pauwels–Rogers 1988; for rotation-invariant diffusions the
  kernel factorizes as radial kernel × circle heat kernel at time A_t). The Markov split E[ϑ(A_s)D_{t−s}(R_s,·)] and Lemmas 3.1, 4.1, 4.2 are
  elementary. The technique is standard; its use here is new as far as we can tell.

## 9. Required fixes

- **F1** (l. 164; also l. 30 and ledger row D2): replace "(γ ≥ 10⁸)" by "(γ ≥ 4·10⁸, so that T = 2 ≤ 10^{−4}γ^{1/2})". Define β₂ by liminf/limsup of
  log N(γ,2)/log γ, or say "if it exists". Note that item 0 restates a result already in the paper (v3, after Cor. cor:B).
- **F2** (Cor. D1′, Thm. D2): add the duality line of §3: for f ≥ 0, ∫f P_tρ_0 = ∫ρ_0(x)E_x f(X_t)dx ≤ K‖f‖_1‖ρ_0‖_1, and |P_tρ_0| ≤ P_t|ρ_0|.
- **F3** (Prop. 4.3, first line): "p_t(x,y) ≤ 320 for |y| ≤ r_1/2": apply (PC) to ρ_0 = law of X_ε, ε ∈ (0, t − ⅛), at time t − ε, or use F2 (a.e. x
  suffices).
- **F4** (Lemma 2.1 proof): cite lem:rep(f) of the paper for non-hitting of 0 (strong Markov at successive entrances into B_{r_1/2}).
- **F5** (item 4, "any fixed T > 1 … [proved]"): write the modifications of §6.2, or tag the sentence as a remark.
- **F6** (§5, D5): state that rem:route is granted with start time 2 (KNRY's (diff_ineq4) for t ≥ 2; accounting from t = 2; t_1 grows by ≤ 1).
  Delete "with (M2D) the coefficient would be 1/c".
- **F7** (item 6, §6, ledger rows D3, M2D): (M2D) is false as stated (§6.3). Retag M2D as [failed] (false as stated), and D3 as conditional on a
  lemma still to be formulated (or delete it). Reformulate with the hitting distribution of X_{τ_a}, or with targets separated from the circle,
  and redo the reduction (not minor). Also fix "1.78a" → "1.78a/√(u−1)" and the null-set issue at |y| = a.

F1–F6 are minor and fully specified; with them D0, D1′, D2, the T > 1 claim and D5 are VALID (D1, Lemma 2.1, Lemmas 3.1, 4.1, 4.2
and the D2′ reduction need none). F7 concerns only the conditional/open part and is not minor.
