# Hostile audit — dilation-transport (N105 / P051-Q2)

Curated by Paata Ivanisvili. Hostile auditor with literature-novelty duty. Audited version: `constructor_A.md` as of 2026-12-07
(first pass), together with `NOTE.md` (locked note, first version 2026-12-07). Scratch code: `code_audit/`.

Status of this file: **complete** (saved incrementally; final version 2026-12-07). Verdict table: §6.

## 0. Sources actually read for this audit

- [BN] Zapiski text (`data/pdf/P051_bobkov.txt`, pp. 54–78): Thm 1.1 (p. 55), §2 (pp. 57–59: closed intervals, endpoint remark,
  measurability, Thm 2.1 dual form), Lemma 3.2–3.3 (pp. 60–62), Lemma 4.2 + Prop. 4.1 (pp. 63–66), §5 (pp. 67–70), Lemma 6.1 (p. 72).
- [NSV] arXiv:math/0108212 TeX (`data/src/P020/main.tex`): Proposition, Remark (endpoint intervals), Claim (cylindrical sets),
  Lemma, Appendix (Observations 1–4, regular/exceptional intervals, surgery, decreasing rearrangement f*).
- [Bob03] Bobkov, Large deviations via transference plans (author's homepage PDF, /tmp): Thm 2.1 (pp. 153–155), Remarks 2.2–2.3.
- [Bob07] Bobkov, EJP 12 (2007) (author's homepage PDF, /tmp): §4, Thm 4.1 and its proof (pp. 1079–1082).
- [Fr] Fradelizi, arXiv:0807.0080v1 (/tmp): Thm 1, §4 Step 1 (Fradelizi–Guédon localization), Step 2 (1D, monotone densities).
- [Kl] Klartag, Mem. AMS 249 (2017), arXiv:1408.6322 (/tmp): Def. 1.1, Thm 1.2. [Ts21] Tsuji, AGMS 9 (2021), arXiv:2104.04705:
  §1, Remark 4.2. Literature-novelty sources (full texts grepped, /tmp): see §5.1.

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

Numerical check of (c) (`code_audit/tail_class_check.py`; exact cell masses from F, LP relaxation, 2000 cells per gap). For
p ∝ 1 − 0.2 sin 3x on (0,1) (second differences: log F and log G concave up to rounding 4·10⁻¹², log p not concave), the worst
ratio μ(B∩J)/χ(μ(J)) is 0.979 / 0.987 / 0.995 over 18 boundary gaps and 0.962 / 0.976 / 0.991 over 30 interior gaps
(δ = 0.2 / 0.5 / 0.8). Controls where G is *not* log-concave (p ∝ e^{−x}(1+0.15 sin 6x) on (0,3), p ∝ e^{−2x}(1+0.1 sin(12x+0.5))
on (0,4)): boundary-gap ratios up to 1.049 and 1.052. An LP solution can be realized by an actual set: put B at the end of
each cell away from the anchoring endpoint (left end under suffix constraints, right end under prefix constraints). This keeps
every constraint exactly and changes the mass by O(h) in total, which is negligible against a 5% excess. Then A := K∖B has
A_δ ⊃ K∖J, so these control measures actually violate (1.5).
So the tail condition in (c) cannot be dropped.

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
- Scope (not stated in constructor_A, should be). In P7 necessarily C ⊄ A_δ: by T1, μ(A) ≥ φ(μ(A_δ)), so μ(A) < φ(μ(C)) forces
  μ(A_δ) < μ(C). Concretely, B ⊃ [x0−ℓ, x0) with x0 = log m, so points x ∈ C with x − x0 < ℓ(1−δ)/δ fail the δ-property on
  [x0−ℓ, x]. P7 therefore does not produce a configuration with C ⊂ A_δ. What it shows is that no argument using only
  "C ⊂ A, (H_T) on C, μ κ-concave" can reach φ. That is exactly the information the BB proofs use once the plan is fixed, so
  the obstruction applies to the scheme as written. It does not exclude a plan-based proof that also uses the δ-property of
  points of C along other segments (for instance segments anchored at gap endpoints, as in P3). Wording fix: in constructor_A §9,
  Consequence (a), "cannot be made sharp" → "cannot be made sharp using only (H_T)".
- **Verdict P7 (incl. the product-measure Knothe/Brenier extension): VALID** (one wording fix to the gloss, Consequence (a)).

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

## 3. C5 and R5′ (checked only as cited / conditional statements)

### 3.1 C5 (n ≥ 2 by [BN Lemma 3.3] + T1)
- [BN Lemma 3.3, pp. 61–62]: if (3.5) μ(B^δ) ≥ R^{(κ)}(μ(B)) holds for every δ ∈ (0,1), every open B ⊂ (0,1) and every κ-concave
  probability supported on (0,1), then it holds for every Borel B ⊂ K and every κ-concave μ on R^n with supporting convex set K.
  The proof combines Lovász–Simonovits-type localization ([BN Lemma 3.2], κ-needles) for finite unions of balls with outer
  approximation of compact B and exhaustion K_1 ↑ K.
- T1 supplies the hypothesis. (i) Dual form: with A = (0,1)∖B, A_δ = (0,1)∖B^δ [BN (2.1)]. This needs BN's closed-interval
  convention, which gives A_δ = A∩Ã (§1.2). Then (1.5) ⟺ (2.3) [BN p. 59, remark after Thm 2.1]; if μ(A_δ) = 0, then
  μ(B^δ) = 1 and (2.3) is immediate. (ii) "Supported on (0,1)": if the supporting interval K′ of a needle is smaller than (0,1), then B^δ computed in
  (0,1) contains B^δ computed in K′ (there are more test intervals), so T1 on K′ gives (3.5) on (0,1). This is why
  presentational fix (a) in §1.8 matters. (iii) Degenerate needles (point masses) satisfy (3.5) trivially.
- The constructor correctly says this step is Lovász–Simonovits bisection, not transport.
- **Verdict C5 (as cited): VALID.**

### 3.2 R5′ (Klartag needles + T1)
- [Kl, Thm 1.2]: n ≥ 2, N ∈ (−∞,1) ∪ [n,∞], (M,d,μ) an n-dimensional weighted Riemannian manifold of class CD(ρ,N) that is
  geodesically convex; f ∈ L¹(μ), ∫f dμ = 0, ∫|f|·d(x0,·) dμ < ∞. Conclusion: μ = ∫μ_I dν(I) over minimizing geodesics I, where
  each μ_I is a point mass or a CD(ρ,N)-needle and ∫_I f dμ_I = 0.
- Hypotheses as listed in constructor_A §8, checked. M = int K: an open convex set is geodesically convex, and completeness is
  not required. For μ = e^{−ψ}dx with ψ smooth, CD(0,N) ⟺ Hess ψ ≥ ∇ψ⊗∇ψ/(N−n) ⟺ μ is (1/N)-concave (N > n: e^{−ψ/(N−n)}
  concave; N < 0: e^{ψ/(n−N)} convex; N = ∞: ψ convex). So N = 1/κ, with κ < 0 ↔ N < 0, κ ∈ (0,1/n] ↔ N ∈ [n,∞),
  κ = 0 ↔ N = ∞. Correct.
- A CD(0,N)-needle has density f with f^{1/(N−1)} concave (N > 1) or convex (N < 0) ([Kl, Def. 1.1, Example 3]). That is, it
  is a κ-concave 1D measure with κ = 1/N ([BN Lemma 3.1], n = 1). So "needles being κ-concave" follows from the theorem and is
  not an extra hypothesis (cosmetic).
- Gluing: f = 1_B − μ(B) gives μ_I(B) = μ(B)μ_I(M) for ν-a.e. I. For intervals Δ ⊂ I, m_Δ(B∩I) = m_Δ(B), so
  (B∩I)^{δ,I} ⊂ B^δ ∩ I. T1 in dual form on each needle, then integration, gives μ(B^δ) ≥ R(μ(B)). Correct. (Measurability:
  B^δ is σ-compact for open B; general Borel B is handled as in [BN Lemma 3.3].)
- Correctly declared as missing:
  - First-moment condition. It fails for some κ-concave μ, e.g. the n-dimensional Cauchy law (κ = −1, since
    p^{−1/(n+1)} ∝ (1+|x|²)^{1/2} is convex). Fix: truncate to bounded convex K_1 (the normalized restriction is κ-concave), then
    let K_1 ↑ K as at the end of [BN Lemma 3.3]. Routine.
  - Smoothness of ψ. Either a κ-concavity-preserving approximation (enough in total variation on a fixed K, since A_δ depends
    only on A and K) or a nonsmooth needle decomposition is needed. Not written.
  [Ts21, Remark 4.2] (read) recovers the theorem along this route, with needles plus the NSV/BN rearrangement for κ = 0; with T1
  in place of the rearrangement the route is plausible.
- The needles come from an L¹-optimal-transport potential. So R5′ is transport-based localization, not a transference-plan proof
  in the Bourgain–Bobkov sense (constructor_A says so).
- **Verdict R5′: correctly labelled [conditional].** The listed hypotheses match [Kl, Thm 1.2]. One cosmetic fix: κ-concavity
  of the needles is automatic. The two approximation steps (first moment, needed e.g. for κ ≤ −1; smoothness) must be written
  out before R5′ can be upgraded.

## 4. Interpretation

### 4.1 What the source asks
[BN p. 56] (`data/pdf/P051_bobkov.txt`, lines 92–103): "Using a transportation argument, somewhat weaker forms of (1.2)–(1.3)
and (1.5) [...] were derived in [1–2]. The transport approach [...] goes back to [...] Knothe [...]. J. Bourgain developed it
[...]. It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference
plans, even in dimension one." In context, "transference plans" means plans in the Knothe–Bourgain–Bobkov sense, and "even in
dimension one" marks the 1D case itself as open for such methods. [Bob03, Remark 2.3] asks the same about "the argument based on
the transference plans".

### 4.2 What T1 answers, and in which sense
T1 proves (1.5) for n = 1, every κ ∈ (−∞,1] and every Borel A. κ-concavity enters only through the concavity of the increasing
maps ν_κ → μ and ν_κ → μ_L, μ_R (normalized restrictions to the two sides of the transport center of each interior gap). There is
no localization, no NSV surgery, and no rearrangement of μ ([BN §5]). This is a fair answer to the "even in dimension one" part
of the question in the sense (MT) fixed in NOTE §2, and constructor_A §7 states the scope correctly. Hostile qualifications:
- (a) In 1D every transport between atomless measures is the quantile map, and concavity of T = G^{-1}∘S is equivalent to
  κ-concavity of the tail G. So "T1 by transport" can be restated as "T1 by the change of variables ξ = S^{-1}(G(x)) plus Abel
  summation (L2)". The real gain is that in the model variable the weight w = T′ is always monotone. NSV's regular-interval
  integration by parts needs the density p itself to be monotone, hence their exceptional interval. This is a real
  simplification, but "transport" carries less weight in 1D than in R^n.
- (b) The skeleton (closed core, gaps, superadditivity of χ = [BN Lemma 4.2]) is BN/NSV's. T1 replaces only the per-gap
  estimate.
- (c) P3 uses the bathtub inequality for the model density p_κ, which is already decreasing. That compares a set against a fixed
  monotone function; it is not a rearrangement of μ. The (MT) clause "elementary" allows it, but a strict reader of
  "no rearrangement" should be told.
- (d) There is one map per gap side (two maps per interior gap), not a single global plan. C8 remains open.

### 4.3 What is not answered
- (i) A single global plan, in 1D or Knothe/Brenier in R^n (C8, open).
- (ii) n ≥ 2 by transport. C5 uses Lovász–Simonovits bisection. R5′ is conditional and is a needle localization (built from an
  L¹ plan) plus T1 on the needles. P6 covers only cylindrical sets, which reduce to 1D by a projection; nothing in it is specific
  to Knothe maps. So the multidimensional "transference plan" question in the Bourgain–Bobkov sense remains open.
- (iii) Equality cases and stability are not addressed.
- Side remark on NOTE §5 ("tensorization works only for convex sets", [Bob07 p. 1080]): for convex F, δF_δ + (1−δ)K ⊂ cl F,
  because for x ∈ F_δ and y ∈ K, F∩[x,y] is a segment starting at x of length ≥ (1−δ)|x−y|. Hence (1.4) with t = δ alone gives
  μ(F) ≥ φ(μ(F_δ)) (∂F is μ-null). The convex case is trivial and does not bear on the question.

### 4.4 Is P7 a meaningful obstruction to BB as in [Bob03, Thm 2.1], [Bob07, Thm 4.1]?
Yes, with the scope stated in §2.2. Once the plan is fixed, the BB proofs use exactly three things: C ⊂ A; (H_T) on C ([Bob07
p. 1082], "with y = T(x)"; [Bob03 (2.6)]); and κ-concavity through Jacobian estimates ([Bob07 (4.4)–(4.7)]; [Bob03 (2.3)–(2.5)]).
P7 exhibits (μ,A,C) satisfying all three with μ(A) < φ(μ(C)). Here μ is the extremal exponential model itself, and the example
also works in R^n through product measures, for which the Knothe and Brenier plans coincide. So no reweighting of the
time-integration (no replacement of the pigeonhole step) can reach φ. Since T1 holds, C ⊄ A_δ in P7. What is lost is the
δ-property of points of C along segments other than their own transport segments, which are exactly the segments anchored at
gap endpoints that P3 uses. P7 does not rule out a global plan whose analysis uses C ⊂ A_δ along more segments (C8).

### 4.5 Recommendation for the catalogue
Record P051-Q2 as **partially answered**, not "solved":
- n = 1: positive, in the (MT) sense (T1).
- The Bourgain–Bobkov single-plan scheme using only (H_T): negative (P7, in 1D and for product measures in R^n).
- n ≥ 2 by transference plans: open.

## 5. Literature novelty

### 5.1 Searches performed (2026-12-07)
- **OpenAlex `filter=cites:`** (complete lists, cursor paging), titles screened:
  - BN 2008 (W2031568495): 20 citing works.
  - Fradelizi 2009 (W2122977648): 29.
  - NSV arXiv record (W2257659477): 6.
  - NSV, Israel J. 2003, "Local dimension-free estimates ..." (W2076677123): 20.
  - [Bob07] (W2109336881): 74.
  - [Bob03] (book chapter) is not indexed in OpenAlex; the title search returns no record.
- **Full texts read or grepped** for "transport", "transference", "Knothe", "monotone", "rearrang", "dilation", "Bourgain":
  - Guédon–Nayar–Tkocz, IMPAN Lecture Notes 2 (2014), author PDF.
  - Bobkov–Melbourne, Probab. Surveys 2016 (arXiv:1405.2961).
  - Melbourne, PhD thesis, UMN 2015 (hdl 11299/175262).
  - Marsiglietti–Melbourne, DCG 2023 (arXiv:2004.12005).
  - Tsuji, AGMS 2021 (arXiv:2104.04705); Tsuji, EJP 2024 (arXiv:2305.07268).
  - Lafi–Zvavitch, CMB 2025 (arXiv:2403.15682).
  - Melbourne–Roberto (arXiv:2110.03641).
  - Alqasem–Aravinda–Marsiglietti 2026 (arXiv:2610.05439).
  - Huang–Tang–Wang 2026 (arXiv:2610.14880).
  - Kolesnikov 2026 (arXiv:2610.21669).
  - [Kl], [Fr], [Bob03], [Bob07], [BN], [NSV].
- **arXiv API queries:**
  - `abs:"dilation inequality"`; `abs:"dilation-type"`; `abs:dilation AND abs:concave AND abs:transport`
  - `abs:"dilation" AND abs:"s-concave"`; `abs:"dilation" AND abs:"log-concave" AND abs:"sharp"`; `abs:dilation AND abs:needle`
  - `abs:"Nazarov" AND abs:"Sodin" AND abs:"Volberg"`; `abs:"Remez" AND abs:"concave measure"`
  - `abs:"Bourgain" AND abs:"Knothe" AND abs:"polynomials"`; `ti:"transport-majorization"`
- **Web searches:** "sharp dilation inequality one-dimensional proof monotone transport map s-concave measure Bobkov Nazarov";
  "transference plans sharp form dilation inequality Bobkov question answered transport proof Nazarov-Sodin-Volberg"; "Knothe map
  Bourgain argument limitation counterexample sharp concentration log-concave dilation transport obstruction".
  Search-engine summaries were ignored (some misdescribed the sources); only primary texts were used.
- Not available: MathSciNet/zbMATH reviews. Works indexed neither by OpenAlex nor by arXiv could be missed.

### 5.2 What the literature says
- The question is stated as open in [BN p. 56], [Bob03 Remark 2.3] and [Bob07 p. 1080] (the last concerns the sharp form
  itself).
- Later works describe transport results as weaker:
  - [Fr §1]: "the concentration inequalities obtained in all these results using Knothe transport map are not optimal"; [Fr §4]
    uses localization instead.
  - Bobkov–Melbourne 2016, remark after Cor. 7.2 (same remark in Melbourne's thesis): a transport argument gives (7.5) and "a
    slightly weaker variant of (7.4)".
  - [Ts21 §1]: "Bobkov [2], [3] showed a weak type of (1.5) using triangular maps in mass transport theory, and Bobkov and
    Nazarov [6] and Fradelizi [13] used the localization method".
- Every sharp proof found uses localization: NSV (κ = 0), BN, Fr, Tsuji (needles), Bobkov–Melbourne and Kalinin
  (infinite-dimensional localization), Marsiglietti–Melbourne (discrete analogue: extreme points plus discrete Prékopa–Leindler).
  The 1D step is NSV surgery plus rearrangement (NSV, BN, [Ts21 Remark 4.2]) or monotone-density Brunn–Minkowski (Fr, which
  refers to NSV for s > 1/2).
- The only transport step inside a sharp proof is [BN Lemma 6.1] (half-lines). It uses the same map as constructor_A
  Lemma 2.4.

### 5.3 Conclusions
- **T1 as a whole: NEW AS FAR AS WE CAN TELL.** It is a 1D proof of the sharp (1.5) for all κ and all Borel sets, with
  κ-concavity used only through concave monotone maps from the model, and no rearrangement, surgery or localization. Status of
  the ingredients:
  - Gap reduction and superadditivity: KNOWN ([BN Lemma 4.2], [NSV Appendix]).
  - Concave monotone map from ν_κ: KNOWN ([BN Lemma 6.1]).
  - Bathtub principle: classical.
  - L2: PARTLY KNOWN. It is NSV's regular-interval integration by parts (Abel summation), moved to the model variable, where
    the weight T′ is monotone.
  - P4 (split at the transport center): NEW AS FAR AS WE CAN TELL.
- **Tail-class strengthening** (§1.8(c)): NEW AS FAR AS WE CAN TELL; minor.
- **P6:** KNOWN reduction ([NSV] Claim) plus T1; routine.
- **P7: NEW AS FAR AS WE CAN TELL.** No counterexample to, or obstruction for, the BB scheme was found. The closest statements
  are [Bob03 Remark 2.3] (optimizing γ in the pigeonhole step "does not give an improvement") and the open-question sentences
  above.
- **P8:** elementary; not found stated anywhere; folklore level.
- **N7:** numerical only; nothing to compare with.

## 6. Final verdicts

| Item | Verdict | Required fixes |
|---|---|---|
| T1 (with L2, P3, P4) | **VALID** | none required; optional presentational (a)–(d) in §1.8 |
| P6 | **VALID WITH FIXES** | endpoint-form lifting of bad intervals; correct preimage inclusion for κ-concavity of μ∘P^{-1} (§2.1) |
| P7 (incl. product Knothe/Brenier) | **VALID** | wording of constructor_A §9(a): "using only (H_T)"; add the scope remark (§2.2) |
| P8 | **VALID** | — |
| N7 | numerical evidence reproduced; tag [numerical] correct | correct the description of the gap parameter in `code_A/ht_explicit.py` |
| C5 (as cited) | **VALID** | say that T1 is applied on the needle's supporting interval and transferred to (0,1) by monotonicity in K |
| R5′ | correctly **[conditional]** | needle κ-concavity is automatic; first-moment truncation and smoothing still to be written |

**Interpretation.** T1 is a fair answer to "even in dimension one", in the model-transport sense. It is not a single global
plan, and n ≥ 2 is not done by transport. P7 is a meaningful but scoped obstruction for the Bourgain–Bobkov scheme. P051-Q2
should be recorded as partially answered.

**Novelty.** T1: NEW AS FAR AS WE CAN TELL (half-line transport step and gap skeleton KNOWN; L2 PARTLY KNOWN; P4 new).
P7: NEW AS FAR AS WE CAN TELL. P6: corollary of a KNOWN technique.
