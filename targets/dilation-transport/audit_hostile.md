# Hostile audit — dilation-transport (N105 / P051-Q2)

Curated by Paata Ivanisvili. Hostile auditor with literature-novelty duty. Audited version: `constructor_A.md` as of 2026-12-07
(first pass), together with `NOTE.md` (locked note, first version 2026-12-07). Scratch code: `code_audit/`.

Status of this file: **work in progress** (saved incrementally; sections 1–3 complete, 4–6 pending).

## 0. Sources actually read for this audit

- [BN] Zapiski text (`data/pdf/P051_bobkov.txt`, pp. 54–78): Thm 1.1 (p. 55), §2 (pp. 57–59: closed intervals, endpoint remark,
  measurability, Thm 2.1 dual form), Lemma 3.2–3.3 (pp. 60–62), Lemma 4.2 + Prop. 4.1 (pp. 63–66), §5 (pp. 67–70), Lemma 6.1 (p. 72).
- [NSV] arXiv:math/0108212 TeX (`data/src/P020/main.tex`): Proposition, Remark (endpoint intervals), Claim (cylindrical sets),
  Lemma, Appendix (Observations 1–4, regular/exceptional intervals, surgery, decreasing rearrangement f*).
- [Bob03] Bobkov, Large deviations via transference plans (author's homepage PDF, /tmp): Thm 2.1 (pp. 153–155), Remarks 2.2–2.3.
- [Bob07] Bobkov, EJP 12 (2007) (author's homepage PDF, /tmp): §4, Thm 4.1 and its proof (pp. 1079–1082).
- [Fr] Fradelizi, arXiv:0807.0080v1 (/tmp): Thm 1, §4 Step 1 (Fradelizi–Guédon localization), Step 2 (1D, monotone densities).

## 1. T1 — line-by-line check

### 1.1 Setting, φ, χ (§1)
- Formula φ'(u) = δ(δ+(1−δ)u^{−κ})^{(1−κ)/κ}: re-derived (φ' = δu^{κ−1}(δu^κ+1−δ)^{1/κ−1} and u^{κ−1} = (u^{−κ})^{(1−κ)/κ}). Monotonicity
  of φ' for κ ∈ (0,1) and κ < 0: correct. κ = 0, 1: explicit. So φ concave, nondecreasing, φ(1) = 1; φ(0) = 0 (κ ≤ 0),
  (1−δ)^{1/κ} (κ > 0). χ = 1 − φ(1−·) convex, nondecreasing, χ(0) = 0.
- Superadditivity of χ: finite sums via χ(u_i) ≤ u_iχ(U)/U (χ(u)/u nondecreasing), countable sums by monotone limit using that χ is
  nondecreasing (continuity not even needed). Correct.
- "κ-concavity used only in the form (1.4) for half-lines and positivity of the density": correct, and in fact this is all that is
  used anywhere in T1 (see 1.6 below; P4 uses (1.4) for upper half-lines of K_R ⊂ K and lower half-lines of K_L ⊂ K, which are
  half-lines of K).

### 1.2 Closed core and gaps (§2.1–2.2)
- Ã (all nondegenerate compact Δ ∋ x, x not required to lie in A). A_δ ⊂ Ã: yes. Conventions: for nondegenerate intervals,
  open / half-open / closed Δ give the same Ã (|A∩Δ| and |Δ| are continuous in the endpoints and K is open; open Δ touching
  ∂K are limits of compact ones; unbounded Δ are not admissible since the ratio is undefined). With BN's convention (closed
  intervals, degenerate Δ carrying the Dirac mass [BN p. 57]) one gets **A_δ = A ∩ Ã exactly**, so in 1D A_δ is Borel and
  μ(A_δ) = μ(Ã) (by (iii)). The constructor's "bypass" of measurability is therefore not needed, but harmless.
- (ii) Closedness: checked, including the case x = y (left endpoint of Δ) with x_j < y, where Δ_j = [x_j, z] ⊂ K because K is
  an interval. Correct.
- (iii) |Ã∖A| = 0 via lower density ≥ 1−δ and Lebesgue's density theorem; Ã∩B is Borel (Ã closed). Correct; μ ≪ Lebesgue is
  needed and holds (positive density, Borell).
- (iv) and the gap structure: components J of U = K∖Ã are open intervals, J ≠ K, finite endpoints in K belong to Ã (U open).
  (P_a), (S_b): from Δ = [a,x], [x,b] ⊂ K. Correct.
- Infinitely many gaps / Cantor-type cores of positive measure: handled (countable decomposition, countable superadditivity,
  μ(B) = Σ_k μ(B∩J_k) because μ(B∩Ã) = 0). No issue.

### 1.3 Reduction to single gaps (§2.3) vs. [BN Lemma 4.2]
[BN Lemma 4.2, p. 63]: φ: [0,1] → [0,1] concave, φ(1) = 1, F ⊂ (0,1) closed with F_δ ≠ ∅, I_j the components of (0,1)∖F_δ;
if μ(F∩I_j) ≥ ψ(μ(I_j)) for all j, ψ(u) = φ(1−u) − (1−u), then μ(F) ≥ φ(μ(F_δ)). Since μ(F∩I_j) = μ(I_j) − μ(B∩I_j) and
χ(u) = u − ψ(u), the hypothesis is exactly μ(B∩I_j) ≤ χ(μ(I_j)): the constructor's §2.3 is the complementary form, with the
closed core Ã in place of F_δ (BN need F closed so that F_δ is closed; the constructor needs no closedness of A). The
constructor proves it directly (two lines), so no hypothesis of BN is imported. Correct. (The parallel citation "[NSV, Appendix,
Observation 1]" is loose: Observation 1 is the numerical inequality NSV use to sum the regular intervals in the κ = 0 case, not
the superadditivity statement itself — cosmetic.)

### 1.4 Model measure and monotone map (§2.4)
- S, p_κ, c_κ: checked for κ < 0 (S = (1+|κ|ξ)^{−1/|κ|} → 0, density decreasing), 0 < κ < 1, κ = 0, κ = 1 (uniform on (0,1)).
- (M1): S^κ affine (log S affine) ⇒ S(tξ+(1−t)η) = M_κ(S(ξ),S(η);t), both signs of κ. Correct.
- (M2): φ(S(ξ))^κ = δ(1−κξ)+1−δ = S(δξ)^κ. Correct; this is [BN (6.1)].
- Lemma 2.4: T = G^{-1}∘S with G(x) = μ((x,β)) a continuous strictly decreasing bijection K → (0,1) (positive density, no atoms)
  and S likewise, so T is an increasing homeomorphism; T_#ν = μ because the push-forward agrees with μ on the π-system of upper
  half-lines. Concavity: t(a,β)+(1−t)(b,β) = (ta+(1−t)b, β) (also for β = +∞), (1.4) for these two half-lines, (M1), strict
  monotonicity of G. Correct; this is [BN Lemma 6.1, proof], there for K = (0,c) only, here for any K (the proof does not use
  T(0+) = α > −∞, which BN need only for their final step T(δξ) ≥ δT(ξ)).
- Consequences: concave ⇒ locally Lipschitz, T'_+ finite, nonincreasing, right-continuous; positivity of T'_+ by the
  "T(ξ) ≤ T(ξ1) for ξ > ξ1" argument (strict increase). |T(G)| = ∫_G w for Borel G: both sides are Borel measures on (0,c_κ)
  agreeing on intervals (T locally absolutely continuous), hence equal. Correct.
- κ ≤ 0 with unbounded K: T: (0,∞) → K, T(0+) = −∞ allowed when α = −∞ (e.g. μ = e^x dx on (−∞,0): T(ξ) = log(1−e^{−ξ}),
  concave). Only (η,ξ0) with η > 0 is ever used, where everything is finite. No issue. κ > 0: c_κ = 1/κ, K bounded. No issue.

### 1.5 Lemma L2 (§3)
Checked line by line: on [η,ξ0] f = 1/w is positive, bounded, nondecreasing, right-continuous; f(ξ) = f(η) + df((η,ξ]);
Tonelli gives |E∩(η,ξ0)| = f(η)W(E∩(η,ξ0)) + ∫_{(η,ξ0)} W(E∩[ζ,ξ0)) df(ζ); both coefficients f(η) and df are ≥ 0, so (3.1) at η and
at every ζ (W atomless) gives ≤ δ∫_{(η,ξ0)} f dW = δ(ξ0−η). Let η ↓ 0. Correct. Interpretation: a nonnegative nondecreasing function on
(η,ξ0) is a positive mixture of suffix indicators, and suffix sparsity is tested against each of them. The hypothesis
"w nonincreasing" is exactly concavity of T.

### 1.6 P3 (boundary gap)
- W(E∩(η,ξ0)) = |T(E∩(η,ξ0))| = |B∩(T(η),x0)| (T bijective onto K, T(E) = B) ≤ δ(x0−T(η)) = δW((η,ξ0)). L2 ⇒ |E| ≤ δξ0.
- Bathtub for the nonincreasing continuous p_κ: ν(E) ≤ ν((0,|E|)), with |E| ≤ δξ0 < c_κ so p_κ(|E|) is defined. Correct.
- ν((0,δξ0)) = 1 − S(δξ0) = 1 − φ(S(ξ0)) = 1 − φ(μ((x0,β))) = χ(μ((α,x0))) (μ{x0} = 0). Correct.
- Mirror form via x ↦ −x: correct. Equality case (ν_κ, B = (0,δξ0)): (4.1) holds since (δξ0−y)_+ ≤ δ(ξ0−y). Correct.
- What P3 really uses: only that G(x) = μ((x,β)) is "κ-concave" (G^κ concave for κ > 0, log G concave, G^κ convex for κ < 0) and
  that μ has a positive density. No monotonicity or unimodality of p on (α,x0) is needed. **Hostile numerical test**
  (`code_audit/test_tail_only.py`, exact cell masses, LP over relaxed sets, N = 1000/4000): for κ = 0 measures with log-concave
  G = e^{−Φ} (Φ convex piecewise linear) whose density *jumps up* inside the gap (not log-concave, not unimodal), the LP maximum
  of μ(B)/χ(μ(J)) is ≤ 1 in all 48 cases (= 1.000000 exactly when x0 lies in the first linear piece, i.e. the gap carries the
  model measure — the equality case; < 1 otherwise). Control: when Φ is concave (density jumps *down*, G not log-concave) the
  same LP gives ratios up to 1.618. So the operative hypothesis is indeed the concavity of T, exactly as the proof says.

### 1.7 P4 (interior gap)
- Existence/uniqueness of z: μ((α,a)) = u < u/s and μ((α,b)) = 1−v > u/s ⟺ v(1−u−v) > 0. Correct.
- μ_L, μ_R are κ-concave (restriction to convex sets + 1-homogeneity of M_κ; for Borel A',B' not inside K_R intersect first).
  Only (1.4) for upper half-lines of K_R and lower half-lines of K_L is used, which are half-lines of K.
- Right half: B∩(z,b) satisfies the suffix constraint on (z,b) (from (S_b), restricting to y ∈ (z,b)); P3 for (K_R, μ_R, x0 = b):
  μ_R(B∩(z,b)) ≤ 1 − φ(μ_R((b,β))) = 1 − φ(v/(v/s)) = 1 − φ(s). Left half symmetric with (P_a): 1 − φ(s). Sum with weights
  u/s + v/s = 1: μ(B∩J) ≤ 1 − φ(s) = χ(μ(J)), s = 1 − μ(J). Correct.
- The split point is the image of the gap under the increasing map μ_{K∖J} → μ (both a and b map to z): correct (Remark (1)).
- The proof needs no case distinction "mode inside / outside the gap" — this is exactly what replaces NSV's exceptional interval.
- Numerics (`code_audit/test_p3_p4.py`, κ ∈ {−2,−1,−0.5,0,0.25,0.5,0.9}, δ ∈ {0.2,0.5,0.8}, unimodal κ-concave densities with the
  mode **inside** the gap, N = 1500): max LP ratio 0.99389 (P3, boundary gap containing the mode) and 0.99855 (P4, interior gap
  containing the mode); exponential model, boundary gap: 1.000000. Consistent with P3/P4.

### 1.8 Assembly (§6) and edge cases
- Each component J of K∖Ã is of type (α,b), (a,β) or (a,b) with endpoints in K ∩ Ã; J = K excluded. P3 / mirror P3 / P4 give
  μ(B∩J) ≤ χ(μ(J)); §2.3 gives μ(A) ≥ φ(μ(Ã)) ≥ φ(μ(A_δ)). Correct.
- Edge cases checked: U = ∅ (μ(B) = 0); Ã ≠ ∅ but μ(Ã) = 0, e.g. Ã = {x0} (then μ(A) ≥ φ(0) = (1−δ)^{1/κ} for κ > 0, which is
  true and is what [BN p. 59] note); μ(A_δ) small (φ continuous at 0); κ = 1 (T affine); κ ≤ 0 with α = −∞ and/or β = +∞;
  sets with infinitely many gaps; open/closed endpoint conventions (1.2). No gap found.
- Sharpness: for ν_κ and A = (a,c_κ) one gets A_δ = [a/δ,c_κ) (worst interval [y,x], y ↓ 0) and equality by (M2); every value
  μ(A_δ) ∈ (0,1) occurs. Correct ([BN §6]).

**Verdict on T1 (with L2, P3, P4): VALID.** Optional presentational fixes (none affects correctness):
(a) state in T1 that K is the *supporting* interval of μ (as in §1); (b) record A_δ = A∩Ã (so μ(A_δ) = μ(Ã)); (c) record that
the proof uses κ-concavity only for half-lines, so T1 holds verbatim for every probability on an interval with positive density
whose two tail functions μ((x,β)), μ((α,x)) are κ-concave — a strictly larger class than κ-concave measures (e.g. κ = 0,
density ∝ 1 − 0.2 sin 3x on (0,1): both tails log-concave, density not log-concave); this is a genuine (small) strengthening
over [BN], whose 1D argument needs unimodality; (d) drop "[NSV, Appendix, Observation 1]" as the source of §2.3 or call it
"the analogue of".

## 2. P6, P7 (+ Knothe/product extension), N7, P8

### 2.1 P6 (cylindrical sets)
- Inclusion A_δ ⊂ K∩P^{-1}(E_{δ,P(K)}): correct, but the justification "a bad interval J ∋ Px lifts to a segment in K through x" needs
  the endpoint form: if J = [y1,y2] ∋ Px is bad, one of [y1,Px], [Px,y2] is bad ([NSV Remark]); lift it to [k,x] ⊂ K with Pk the
  far endpoint; P is affine along [k,x] and nonconstant, so the A-density on [k,x] equals the E-density on the bad half. This is
  exactly [NSV, proof of the Claim in §1]. Fix: one sentence.
- κ-concavity of μ_1 = μ∘P^{-1}: the written justification "P(tA'+(1−t)B') = tP(A')+(1−t)P(B')" is the wrong identity; what is needed
  is P^{-1}(tA'+(1−t)B') ⊇ tP^{-1}(A')+(1−t)P^{-1}(B') (P linear), whence μ_1(tA'+(1−t)B') ≥ M_κ(μ_1(A'),μ_1(B');t) (inner measure
  if needed). Fix: one line. μ_1 has positive density on the open interval P(K) (Fubini). Then μ(A) = μ_1(E) ≥ φ(μ_1(E_δ)) ≥ φ(μ(A_δ)).
- **Verdict P6: VALID WITH FIXES** (the two one-line fixes above). It is a routine corollary (NSV's own reduction of cylindrical
  sets to 1D, plus T1); the phrase "first Knothe coordinate" adds nothing beyond "push-forward under P".

### 2.2 P7 (obstruction to the Bourgain–Bobkov information)
- (H_T) is the right formalization of what [Bob03, Thm 2.1] and [Bob07, Thm 4.1] use: in [Bob07, p. 1082] the only property of F
  used after (4.7) is "for all x ∈ G_δ and y ∈ K, mes{t : tx+(1−t)y ∈ G} ≥ 1−δ. Hence, with y = T(x), for any x ∈ A∩G_δ ..."
  ([Bob03, (2.6)] is the same in functional form); κ-concavity enters only through (4.4)–(4.7) (Jacobian of T_t and the κ(n)-concave
  density), which are consequences of the κ-concavity of μ. So any proof that combines (4.7) over t in any way proves a statement
  "μ κ-concave, C ⊂ A, T: μ_C → μ the Knothe map, (H_T) on C ⟹ μ(A) ≥ F(μ(C))"; P7 shows F = φ is impossible. Meaningful.
- Proof re-derived: e^{T(x)} = (e^x−m)/(1−m), X(y) = log(m+(1−m)e^y) > x0, (H_T) ⟺ G(y) := |B∩(y,x0)| ≤ δ(X(y)−y) (B ⊂ (−∞,x0),
  the segment is [T(x),x]), X(x0−t) − (x0−t) = Λ(t) = log(e^t+1−m); g = δΛ − t strictly decreasing, root ℓ*(m) decreasing in m,
  ℓ*(m) → ℓ*(0) > 0. Three ranges of t checked; the periodic excess min(r,δh) − δr ≤ δ(1−δ)h is right, and the choice
  D = (1−δ)(ℓ/δ+h) makes the bracket vanish exactly. Mass bound (top δ-portion of each period of an increasing density),
  χ(m) ≤ δm(1−m)^{δ−1} (mean value theorem), Ψ_0(ℓ) > δ for ℓ > 0, limit (m,h) → 0. All correct.
- Exact independent check (`code_audit/p7_check.py`, `p7_scan2.py`, mpmath 40 digits): G is piecewise linear with slopes 1 / 0 and
  0 < δΛ' < 1, so the minimum of δΛ − G over each piece is at the end of a B-block; checked at all block ends up to t = 60 (59060
  breakpoints for the concrete instance) plus a 20001-point grid. Concrete instance (δ = 1/2, m = 1/100, ℓ = 0.47, h = 10^{-3}):
  ℓ*(m) = 0.4784385, all margins > 0, μ(B)/χ(m) = 1.137667, μ(A) = 0.9942974 < μ(C)^δ = 0.9949874. Scan with ℓ = 0.9ℓ*(m),
  δ ∈ {0.1,0.5,0.8,0.95}, m ∈ {0.001,0.01,0.05,0.2}: (H_T) margins > 0, μ(B)/χ(m) ∈ [1.011, 1.153], μ(A) < φ(μ(C)) in all 16 cases.
  (For m = 0.5 the construction does not give a violation — consistent with the proof, which needs m small.)
- Product / Knothe / Brenier extension (Consequence (a)): μ = e^{x_1}dx_1 ⊗ γ, C = [x0,0)×R^{n−1}; the Knothe map is (T_1(x_1),x')
  (conditionals of μ_C and μ given x_1 are both γ), and it is also the Brenier (McCann) map, being the gradient of the convex
  function Φ(x_1) + |x'|²/2 (uniqueness; no moment condition needed for the monotone-gradient form). Segments [x,T(x)] are parallel
  to e_1, so (H_T) reduces to the 1D one, and μ(A), μ(C) are the 1D values. Correct; μ is log-concave.
- **Verdict P7 (incl. the product-measure Knothe/Brenier extension): VALID.**

### 2.3 N7 (cones) — numerical
Independent LP (`code_audit/n7_check.py`, cone marginal density ∝ (x+n)^{n−1} on (−n,0), gap mass exactly 0.05, N = 1000/4000,
stable): (H_T)-only LP / χ = 1.236/1.179/1.098 (n = 2, δ = 0.2/0.5/0.8), 1.267/1.202/1.108 (n = 3), 1.278/1.210/1.112 (n = 4);
with the true one-sided constraint: ≤ 0.9975 in all cases. Qualitatively confirms N7. Minor discrepancy: `code_A/ht_explicit.py`
maximizes over gap *length* fractions {0.05,…,0.7}, not over a gap of mass ≈ 5% as the text says (hence its slightly larger
numbers 1.31, 1.34). Fix: correct the description. The reduction of the n-dimensional Knothe (H_T) to the 1D (H_{T_1}) for
cylindrical sets is correct (linear functionals are affine on segments). Tag [numerical] is appropriate.

### 2.4 P8 (naive set transfer)
- Criterion for A = K∖(y1,y2), x ≤ y1: re-derived (three cases for Δ = [w,z] ∋ x; monotonicity of (y1−w)/(z−w) in w and z;
  attained at [x,y2] ⊂ K since y2 < sup K). Correct.
- Taylor step: ratio = (1−δ−η)(1 + |T''|(δ+η)L/(2T') + o(L)), uniform in η = O(L); with η = (1−δ)c0L/2 the image ratio is
  (1−δ)(1 + c0L/2 + o(L)) ≥ 1−δ. Correct. Reflection x ↦ −T(−x) handles T'' > 0. Numerical instance: T = log on (1,3), x' = 2,
  δ = 1/2, L = 0.1, η = 0.003125: preimage ratio 0.496875 < 1/2, image ratio 0.50297 ≥ 1/2.
- **Verdict P8: VALID** (for C² maps, as stated).

(Sections 3–6 — C5/R5′, interpretation, literature novelty, final verdicts — follow.)
