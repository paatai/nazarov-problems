# Constructor A — N105 / P051-Q2 (transport proof of the sharp dilation inequality)

Author: Curated by Paata Ivanisvili. First pass, 2026-12-07. Statement, notation and sources: `NOTE.md`. Code: `code_A/`.

## 0. Results (tags)

| # | Statement | Tag |
|---|-----------|-----|
| T1 | (1.5) for every κ-concave probability μ on an interval, κ ∈ (−∞,1], every Borel A, δ ∈ (0,1), μ(A_δ) > 0, by model transport (no localization, no rearrangement, no surgery) | [proved] (§6) |
| L2 | Transfer lemma: suffix δ-sparsity w.r.t. a nonincreasing weight implies Lebesgue suffix δ-sparsity | [proved] (§3) |
| P3 | Boundary gap: μ(B) ≤ 1 − φ(μ(x0,β)) for B ⊂ (α,x0) δ-sparse from x0, via the monotone map ν_κ → μ | [proved] (§4) |
| P4 | Interior gap: split at the transport center z, apply P3 on both sides | [proved] (§5) |
| C5 | (1.5) in R^n: T1 + localization [BN Lemma 3.3]; localization is not a transport step | [proved] (§8, by citation) |
| R5' | (1.5) in R^n with Klartag's L¹-transport needles + T1 (every step a transport construction) | [conditional on the hypotheses of Klartag's theorem, §8] |
| P6 | Cylindrical sets in R^n: first Knothe coordinate + T1 | [proved] (§8) |
| P7 | Obstruction: the Bourgain–Bobkov information (H_T) + κ-concavity does not imply (1.5) (κ = 0, every δ; also Knothe maps in R^n, product measures) | [proved] (§9) |
| N7 | Same obstruction for uniform measures on cones in R^2, R^3, R^4 (κ = 1/2, 1/3, 1/4) | [numerical] (§9, §11) |
| P8 | Naive set transfer T^{-1}(A_δ) ⊂ (T^{-1}A)_δ for all A fails for every C² increasing T with T'' ≢ 0 | [proved] (§10) |
| — | A single global transference plan (one map for all gaps; or a Knothe/Brenier plan in R^n) giving the sharp form | **open**; P7 says such a plan must use the δ-property off its own transport segments |

## 1. Setting

K = (α,β), −∞ ≤ α < β ≤ +∞; μ a κ-concave probability on K with supporting interval K, κ ∈ (−∞,1]. By Borell's
characterization ([BN, Lemma 3.1, p. 59] with n = 1) μ has a density p > 0 on K with p^{κ/(1−κ)} concave (0<κ<1), log p concave
(κ=0), p^{κ/(1−κ)} convex (κ<0), p constant (κ=1, K bounded); for κ > 0, K is bounded. We use κ-concavity only in the form (1.4) for
half-lines (§2.4) and the fact that μ has a positive density on K (so x ↦ μ((α,x)) is a continuous strictly increasing bijection
K → (0,1)).

δ ∈ (0,1) fixed (δ = 1 is trivial; δ = 0: μ(A) = 1 [BN p. 57–58]). A ⊂ K Borel, B := K ∖ A, |·| = Lebesgue measure.

M_κ(u,v;t) = (tu^κ+(1−t)v^κ)^{1/κ} (κ ≠ 0), u^t v^{1−t} (κ = 0). φ(u) := M_κ(u,1;δ), u ∈ [0,1] (φ(0) := lim, = 0 for κ ≤ 0,
= (1−δ)^{1/κ} for κ > 0). χ(u) := 1 − φ(1−u).

**Facts on φ, χ.** φ is continuous and nondecreasing on [0,1], φ(1) = 1, and concave: for κ ∉ {0,1},
φ'(u) = δ(δ + (1−δ)u^{−κ})^{(1−κ)/κ}, which is nonincreasing in u for κ ∈ (0,1) (base decreasing, exponent > 0) and for κ < 0
(base increasing, exponent < 0); φ(u) = u^δ (κ = 0) and φ(u) = δu + 1 − δ (κ = 1) are concave. Hence χ is continuous,
nondecreasing, convex on [0,1], χ(0) = 0, so χ(u)/u is nondecreasing and χ is superadditive:
Σ_k χ(u_k) ≤ χ(Σ_k u_k) for u_k ≥ 0, Σu_k ≤ 1 (finite sums: χ(u_i) ≤ u_i χ(U)/U with U = Σu_k; countable sums: monotone limit). [proved]

## 2. Preliminaries

### 2.1 The closed core
Ã := {x ∈ K : |A∩Δ| ≥ (1−δ)|Δ| for every nondegenerate compact interval Δ ⊂ K with x ∈ Δ}.

(i) A_δ ⊂ Ã (the definition of A_δ contains these conditions). (ii) Ã is closed in K: let x_j ∈ Ã, x_j → x ∈ K, and
Δ = [y,z] ⊂ K nondegenerate with x ∈ Δ. If y < x < z then x_j ∈ Δ for large j. If x = y (the case x = z is symmetric): for large j
either x_j ∈ [y,z], or x_j < y and Δ_j := [x_j,z] ⊂ K (K open) contains x_j with |A∩Δ_j| → |A∩Δ|, |Δ_j| → |Δ|. In all cases
|A∩Δ| ≥ (1−δ)|Δ|. (iii) |Ã∖A| = 0: for x ∈ Ã and small r > 0, |A∩[x−r,x+r]| ≥ (1−δ)2r, so the lower density of A at x is
≥ 1−δ > 0; by Lebesgue's density theorem a.e. point of K∖A has A-density 0. Hence μ(Ã ∩ B) = 0. (iv) A_δ ≠ ∅ ⟹ Ã ≠ ∅. [proved]

Since φ is nondecreasing, it suffices to prove **μ(A) ≥ φ(μ(Ã))** (this also bypasses measurability questions for A_δ).

### 2.2 Gaps and their constraints
U := K∖Ã is open; let {J_k} be its connected components (countably many disjoint open intervals). J_k ≠ K since Ã ≠ ∅. An endpoint
of J_k that lies in K belongs to Ã (else the component would extend). If J = (a,b) is a component:
- (P_a) if a ∈ K: |B∩(a,x)| ≤ δ(x−a) for all x ∈ (a,b) (apply the definition of Ã at a to Δ = [a,x] ⊂ K);
- (S_b) if b ∈ K: |B∩(x,b)| ≤ δ(b−x) for all x ∈ (a,b).
[proved]

### 2.3 Reduction to single gaps (this is [BN, Lemma 4.2, p. 63] in complementary form; [NSV, Appendix, Observation 1])
**Claim.** If μ(B∩J_k) ≤ χ(μ(J_k)) for every k, then μ(A) ≥ φ(μ(Ã)).
*Proof.* By 2.1(iii), μ(B) = Σ_k μ(B∩J_k) ≤ Σ_k χ(μ(J_k)) ≤ χ(Σ_k μ(J_k)) = χ(1−μ(Ã)) = 1 − φ(μ(Ã)) (superadditivity, §1). ∎
[proved]

### 2.4 The model measure and the monotone map
c_κ := 1/κ (κ > 0), +∞ (κ ≤ 0). ν = ν_κ on (0,c_κ): tail S(ξ) := ν((ξ,c_κ)) = (1−κξ)^{1/κ} (κ ≠ 0), e^{−ξ} (κ = 0); density
p_κ(ξ) = (1−κξ)^{1/κ−1}, positive, continuous and **nonincreasing** on (0,c_κ) (exponent ≥ 0 and base decreasing for 0 < κ ≤ 1;
e^{−ξ}; exponent < 0 and base increasing for κ < 0). ν is κ-concave (p_κ^{κ/(1−κ)} = 1−κξ is affine).

(M1) S(tξ+(1−t)η) = M_κ(S(ξ),S(η);t) (S^κ affine for κ ≠ 0, log S affine for κ = 0).
(M2) **Model identity** [BN (6.1), p. 71]: φ(S(ξ)) = S(δξ), i.e. ν((0,δξ)) = 1 − φ(ν((ξ,c_κ))). Indeed
φ(S(ξ))^κ = δ(1−κξ)+1−δ = 1−κδξ = S(δξ)^κ (κ = 0: (e^{−ξ})^δ = e^{−δξ}).

**Lemma 2.4 (concavity; [BN, proof of Lemma 6.1, p. 72], stated for general K).** Let T: (0,c_κ) → K be defined by
μ((T(ξ),β)) = S(ξ). Then T is an increasing homeomorphism onto K, T_#ν = μ, and T is concave.
*Proof.* x ↦ μ((x,β)) is a continuous strictly decreasing bijection K → (0,1), and S: (0,c_κ) → (0,1) is likewise; so T is an
increasing homeomorphism, and μ((T(ξ),β)) = ν((ξ,c_κ)) gives T_#ν = μ. For ξ,η ∈ (0,c_κ), t ∈ (0,1), a = T(ξ), b = T(η):
t(a,β)+(1−t)(b,β) = (ta+(1−t)b, β), so by (1.4) and (M1),
μ((ta+(1−t)b,β)) ≥ M_κ(S(ξ),S(η);t) = S(tξ+(1−t)η) = μ((T(tξ+(1−t)η),β)),
and since x ↦ μ((x,β)) is strictly decreasing, ta+(1−t)b ≤ T(tξ+(1−t)η). ∎ [proved]

Consequences: T is locally Lipschitz; its right derivative w := T'_+ is finite, **positive** (a strictly increasing concave function
cannot have T'_+(ξ1) = 0, else T(ξ) ≤ T(ξ1) for ξ > ξ1) and **nonincreasing** on (0,c_κ); for every Borel G ⊂ (0,c_κ),
|T(G)| = ∫_G w (T is absolutely continuous and injective). If α = −∞ then T(0+) = −∞, which is allowed.

## 3. Transfer lemma (one-sided sparsity survives concave reparametrization)

**Lemma L2.** Let 0 < ξ0 < ∞, w: (0,ξ0] → (0,∞) nonincreasing and right-continuous, W(dξ) = w(ξ)dξ, and let E ⊂ (0,ξ0) be Borel
with
  W(E∩(η,ξ0)) ≤ δ W((η,ξ0))  for every η ∈ (0,ξ0).    (3.1)
Then |E∩(η,ξ0)| ≤ δ(ξ0−η) for every η ∈ (0,ξ0); in particular |E| ≤ δξ0.

*Proof.* Fix η. On [η,ξ0] the function f := 1/w is positive, bounded (w ≥ w(ξ0) > 0 there), nondecreasing and right-continuous, so
f(ξ) = f(η) + df((η,ξ]) for ξ ∈ (η,ξ0), with df a finite positive Borel measure on (η,ξ0). By Tonelli,
|E∩(η,ξ0)| = ∫_{E∩(η,ξ0)} f dW = f(η) W(E∩(η,ξ0)) + ∫_{(η,ξ0)} W(E∩[ζ,ξ0)) df(ζ)
 ≤ δ [ f(η) W((η,ξ0)) + ∫_{(η,ξ0)} W([ζ,ξ0)) df(ζ) ] = δ ∫_{(η,ξ0)} f dW = δ(ξ0−η),
using (3.1) at η and at every ζ (W has no atoms, so W(E∩[ζ,ξ0)) = W(E∩(ζ,ξ0))). Let η ↓ 0. ∎ [proved]

(The same integration by parts appears in [NSV, Appendix] and [BN (4.6)–(4.7)] for monotone densities; the point here is that it is
applied to the *Jacobian* of a concave transport map, not to the density of μ, so no monotonicity of p is needed.)

## 4. Boundary gaps

**Proposition P3.** Let μ be κ-concave on K = (α,β), x0 ∈ K, and B ⊂ (α,x0) Borel with
  |B∩(y,x0)| ≤ δ(x0−y)  for every y ∈ (α,x0).    (4.1)
Then μ(B) ≤ 1 − φ(μ((x0,β))) = χ(μ((α,x0))). Mirror form: if B ⊂ (x0,β) and |B∩(x0,y)| ≤ δ(y−x0) for y ∈ (x0,β), then
μ(B) ≤ 1 − φ(μ((α,x0))). Equality holds for μ = ν_κ, x0 = ξ0, B = (0,δξ0).

*Proof.* Let T be the map of Lemma 2.4, ξ0 := T^{-1}(x0), E := T^{-1}(B) ⊂ (0,ξ0), w := T'_+. For η ∈ (0,ξ0),
W(E∩(η,ξ0)) = |T(E∩(η,ξ0))| = |B∩(T(η),x0)| ≤ δ(x0 − T(η)) = δ|T((η,ξ0))| = δW((η,ξ0)),
by (4.1) with y = T(η). Lemma L2 gives |E| ≤ δξ0. Since p_κ is nonincreasing (bathtub principle:
∫_E p_κ − ∫_{(0,|E|)} p_κ = ∫_{E∖(0,|E|)} p_κ − ∫_{(0,|E|)∖E} p_κ ≤ p_κ(|E|)(|E∖(0,|E|)| − |(0,|E|)∖E|) = 0),
μ(B) = ν(E) ≤ ν((0,|E|)) ≤ ν((0,δξ0)) = 1 − φ(S(ξ0)) = 1 − φ(μ((x0,β))),
by (M2) and S(ξ0) = ν((ξ0,c_κ)) = μ((x0,β)). The mirror form follows by applying this to the image of μ under x ↦ −x (κ-concave
on (−β,−α)). For μ = ν_κ, T = id and every inequality is an equality when B = (0,δξ0). ∎ [proved]

Note what is new compared with [BN Lemma 6.1]: there the concavity of T is used only for the half-line B = (α, α+δ(x0−α)); here it
is used for **arbitrary** B satisfying (4.1), with no assumption on the monotonicity of p on (α,x0). This is exactly the
"exceptional interval" situation that NSV and BN treat by surgery and decreasing rearrangement.

## 5. Interior gaps

**Proposition P4.** Let μ be κ-concave on K = (α,β), α < a < b < β, and B ⊂ (a,b) Borel satisfying (P_a) and (S_b) of §2.2. Then
μ(B) ≤ χ(μ((a,b))).

*Proof.* Put u := μ((α,a)), v := μ((b,β)), s := u+v ∈ (0,1). Let z ∈ (a,b) be the point with μ((α,z)) = u/s; it exists and is
unique because x ↦ μ((α,x)) is continuous and strictly increasing, μ((α,a)) = u < u/s and μ((α,b)) = 1−v > u/s (the last is
v(1−u−v) > 0). Let K_L = (α,z), K_R = (z,β), μ_L, μ_R the normalized restrictions; μ(K_L) = u/s, μ(K_R) = v/s. Normalized
restrictions of κ-concave measures to convex subsets are κ-concave (tA'+(1−t)B' ⊂ K_R for A',B' ⊂ K_R, and M_κ is 1-homogeneous).

On K_R the set B_R := B∩(z,b) satisfies |B_R∩(y,b)| ≤ |B∩(y,b)| ≤ δ(b−y) for y ∈ (z,b) by (S_b); P3 applied to (K_R, μ_R, x0 = b)
gives μ_R(B_R) ≤ 1 − φ(μ_R((b,β))) = 1 − φ(v/(v/s)) = 1 − φ(s). Symmetrically (P_a) and the mirror form of P3 on (K_L, μ_L, x0 = a)
give μ_L(B∩(a,z)) ≤ 1 − φ(μ_L((α,a))) = 1 − φ(s). Hence
μ(B) = (u/s) μ_L(B∩(a,z)) + (v/s) μ_R(B_R) ≤ (1 − φ(s)) = 1 − φ(1 − μ((a,b))) = χ(μ((a,b))). ∎ [proved]

**Remarks.** (1) The split point z is the transport center of the gap: the increasing map pushing μ_{K∖(a,b)} to μ sends a and b
to z (it is the map of the Bourgain–Bobkov scheme for the single-gap core). The two normalized halves then have the *same* core
mass s, which is why the perspective function (y,x) ↦ yφ(x/y) — concave and 1-homogeneous, hence superadditive — adds up
without loss; splitting at any other point loses (strict superadditivity). Equivalently, the proof uses one monotone map from the
"two-sided model" (u/s)·(reflected ν_κ) + (v/s)·ν_κ (κ-affine on each side of 0) to μ, with 0 ↦ z.
(2) Only (S_b) on (z,b) and (P_a) on (a,z) are used. We do not expect equality for interior gaps (the natural half-extremizers
(z−δ(z−a),z) and (z,z+δ(b−z)) together violate (S_b) just left of z), but we have not characterized the equality cases;
numerically the LP maximum of μ(B)/χ(μ(J)) stays < 1 (§11).

## 6. Theorem T1 and its proof

**Theorem T1.** Let μ be a κ-concave probability measure on an open interval K ⊂ R, −∞ < κ ≤ 1, A ⊂ K Borel, δ ∈ (0,1), and
μ(A_δ) > 0. Then μ(A) ≥ φ(μ(Ã)) ≥ φ(μ(A_δ)) = (δμ(A_δ)^κ + 1 − δ)^{1/κ}. The constant function φ_{κ,δ} is sharp.

*Proof.* By §2.1–2.3 it suffices to show μ(B∩J) ≤ χ(μ(J)) for every component J of K∖Ã. J ≠ K. If J = (α,b) with b ∈ K, then
B∩J satisfies (S_b) and P3 (with x0 = b) gives μ(B∩J) ≤ χ(μ(J)). If J = (a,β) with a ∈ K, use the mirror form of P3. If
J = (a,b) with a,b ∈ K, use P4. Sharpness: [BN §6] (A = (a,c_κ) for ν_κ). ∎ [proved]

**Ingredients, explicitly.** (a) elementary real analysis: closedness of Ã, Lebesgue density, decomposition of an open set into
intervals; (b) convexity of the explicit function χ (superadditivity) — this is [BN Lemma 4.2]; (c) **transport**: for each gap
and each side of it, the increasing map T: ν_κ → μ_{side} (Lemma 2.4), whose concavity is the only place where κ-concavity
enters; (d) the model identity (M2) and the bathtub principle for the decreasing model density; (e) Lemma L2. Not used:
Lovász–Simonovits/needle localization, decreasing rearrangement [BN §5], the NSV surgery of the exceptional interval [BN Prop.
4.1 / NSV Appendix], Fradelizi–Guédon extreme points, the restriction to s ≤ 1/2.

## 7. In what sense is this "a proof by transference plans"?

- It is a proof by **transport maps pushing μ (more precisely, normalized restrictions of μ to the two sides of each gap) to the
  model measure ν_κ**, in which κ-concavity is used only through the concavity of these maps; this is the kind of proof asked for
  in the problem sheet ("another map pushing μ to a suitable model measure"), for n = 1, and it gives the sharp form.
- It is **not** a single global plan in the Bourgain–Bobkov sense: the maps depend on the gap (one two-sided model per gap), and
  the gaps are combined by the superadditivity of χ, an elementary convexity step. Whether one global map can be used is open;
  §9 shows that the *Bourgain–Bobkov plan* μ_{A_δ} → μ cannot work if one only uses the δ-property along its own transport
  segments, so any global plan must use segments anchored at the endpoints of the gaps, as P3 does.
- Relation to [BN]: [BN, Lemma 6.1] already contains the transport step for half-lines. The new points are Lemma L2 (concave
  maps preserve one-sided sparsity, so P3 holds for arbitrary sparse sets and arbitrary unimodal densities) and the splitting of
  interior gaps at the transport center (P4). These replace [BN §4 exceptional case, §5] / [NSV Appendix, exceptional interval].
  Novelty not yet checked by the literature role (searches done in this pass: [BN], [NSV], [Fr], [Bob03], [Bob07] read; none
  contains L2/P3 for non-monotone densities or P4).

## 8. Higher dimensions

**C5 [proved, by citation].** For κ-concave μ on R^n (−∞ < κ ≤ 1) and Borel A ⊂ K, (1.5) holds. Indeed [BN, Lemma 3.3, pp. 61–62]
reduces the dual form μ(B^δ) ≥ R^{(κ)}(μ(B)) (equivalent to (1.5) by [BN §2, Theorem 2.1 and the remark after it]) in R^n to the
same inequality for all κ-concave probabilities on (0,1) and open B ⊂ (0,1), which is T1. The reduction uses the
Lovász–Simonovits localization lemma ([BN Lemma 3.2]), proved by bisection: this step is *not* a transport argument.

**R5' [conditional].** Replace [BN Lemma 3.3] by Klartag's needle decomposition (Mem. AMS 2017, Thm 1.2), which is built from an
L¹-optimal transport plan: for f = 1_B − μ(B) one gets needles (segments I ⊂ K with conditional measures μ_I) with μ_I(B) = μ(B);
then (B∩I)^{δ,I} ⊂ B^δ ∩ I (intervals of I are intervals of K), T1 in dual form on each needle, and integration give
μ(B^δ) ≥ R(μ(B)) (this is the route of [Tsuji 2021, Remark 4.2], with T1 in place of the decreasing rearrangement). Conditional on:
Klartag's hypotheses (smooth positive density so that (R^n, |·|, μ) is CD(0,N) with N = 1/κ ∈ (−∞,0) ∪ [n,∞]; a first moment;
needles being κ-concave), plus an approximation argument for general κ-concave μ (e.g. κ ≤ −1 has no first moment). Under these
hypotheses every step is a transport construction (one L¹ plan in R^n, then 1D monotone maps on each needle). It is still not a
single Knothe/Brenier plan.

**P6 [proved] (Knothe, first coordinate).** If A = K ∩ P^{-1}(E) with P a linear functional and E ⊂ P(K) Borel, then
A_δ ⊂ K ∩ P^{-1}(E_{δ,P(K)}) ([NSV, proof of the Claim in §1]: a bad interval J ∋ Px in P(K) lifts to a segment in K through x
with the same density of A), and μ_1 := μ∘P^{-1} is κ-concave on P(K) (P(tA'+(1−t)B') = tP(A')+(1−t)P(B')). So
μ(A) = μ_1(E) ≥ φ(μ_1(E_δ)) ≥ φ(μ(A_δ)) by T1. μ_1 is the marginal transported by the first component of the Knothe map; so for
cylindrical sets the whole proof is "first Knothe component + T1". For non-cylindrical A no Knothe-type reduction is known to us;
see §9 for why the Bourgain–Bobkov use of Knothe maps cannot be sharp.

## 9. Obstruction: the Bourgain–Bobkov scheme cannot reach the sharp form

In [Bob03, Thm 2.1] and [Bob07, Thm 4.1] the plan T pushes μ_C (C a regular subset of A_δ) to μ, T_t = t·id + (1−t)T, and the
only information on A is C ⊂ A and
  (H_T) for x ∈ C: |A∩[x,T(x)]| ≥ (1−δ)|x − T(x)|   (equivalently mes{t ∈ (0,1): T_t(x) ∈ A} ≥ 1−δ).
(This is literally the sentence "with y = T(x)" in [Bob07, p. 1082].) The loss in [Bob07] comes from a pigeonhole in t. The next
proposition shows that *no* way of combining the times t can give the sharp form from this information.

**Proposition P7.** Let κ = 0, μ(dx) = e^x dx on K = (−∞,0), and δ ∈ (0,1). There are m ∈ (0,1) and a Borel B ⊂ (−∞,log m) such
that, with C := [log m, 0), A := K∖B ⊃ C and T the increasing map pushing μ_C to μ, (H_T) holds for every x ∈ (log m, 0), but
μ(A) < μ(C)^δ = φ(μ(C)).

*Proof.* x0 := log m, s = μ(C) = 1−m. e^{T(x)} = (e^x−m)/(1−m) (so T(x) < x on C), inverse X(y) = log(m+(1−m)e^y), y ∈ K. As B ⊂
(−∞,x0), (H_T) at x = X(y) reads G(y) := |B∩(y,x0)| ≤ δ(X(y)−y) for y < x0 (trivial for y ≥ x0). With y = x0 − t:
X(y) − y = Λ(t) := log(e^t + 1 − m) > t.
Let g(t) = δΛ(t) − t: g(0) = δ log(2−m) > 0, g' = δe^t/(e^t+1−m) − 1 < 0, g(t) → −∞; let ℓ*(m) be its root (e^{ℓ*/δ} = e^{ℓ*}+1−m).
For 0 < ℓ ≤ ℓ*(m), h > 0, D := (1−δ)(ℓ/δ + h), y0 := x0 − ℓ − D, put
B := [x0−ℓ, x0) ∪ B2,  B2 := ∪_{j≥0} [y0 − jh − δh, y0 − jh).
(H_T): for t ∈ (0,ℓ], G = t ≤ δΛ(t) as g ≥ 0 on [0,ℓ*]; for t ∈ [ℓ, ℓ+D], G = ℓ ≤ δΛ(ℓ) ≤ δΛ(t) (Λ increasing); for t > ℓ+D,
the periodic structure gives |B2∩(x0−t, y0)| ≤ δ(t−ℓ−D) + δ(1−δ)h (write t−ℓ−D = qh + r, 0 ≤ r < h; the excess over the density δ is
min(r,δh) − δr ≤ δ(1−δ)h), so G ≤ ℓ + δ(t−ℓ−D) + δ(1−δ)h = δt + [ℓ(1−δ) + δ(1−δ)h − δD] = δt < δΛ(t).
Mass: each block of B2 is the top δ-portion of its period, where e^x is increasing, so μ(B2) ≥ δμ((−∞,y0)) = δm e^{−ℓ−D}, and
μ(B) ≥ m Ψ_{m,h}(ℓ),  Ψ_{m,h}(ℓ) := 1 − e^{−ℓ} + δ e^{−ℓ/δ − (1−δ)h}.
On the other side χ(m) = 1 − (1−m)^δ ≤ δm(1−m)^{δ−1} (mean value theorem). As (m,h) → (0,0): ℓ*(m) → ℓ*(0) > 0 and
Ψ_{m,h}(ℓ) → Ψ_0(ℓ) = 1 − e^{−ℓ} + δe^{−ℓ/δ}, with Ψ_0(0) = δ and Ψ_0'(ℓ) = e^{−ℓ} − e^{−ℓ/δ} > 0 for ℓ > 0. Fix ℓ = ℓ*(0)/2; for m, h
small, ℓ ≤ ℓ*(m) and Ψ_{m,h}(ℓ) > δ(1−m)^{δ−1}, i.e. μ(B) > χ(m), i.e. μ(A) < 1 − χ(m) = φ(1−m) = φ(μ(C)). ∎ [proved]

Concrete instance: δ = 1/2, m = 1/100 (ℓ*(m) = 0.47844), ℓ = 0.47, h = 10^{-3}: μ(B)/m ≥ 0.37500 + 0.19522 = 0.57022 while
χ(m)/m = 0.50126; so μ(B) ≥ 1.137 χ(m). Numerically (code_A/ht_explicit.py) (H_T) holds with margin ≥ 8·10^{-8} on 7000 test
points and μ(B)/χ(m) ∈ [1.04, 1.18] over m ∈ {0.001,…,0.2}, δ ∈ {0.2,0.5,0.8}. [numerical check of a proved statement]

**Consequences.** (a) In R^n: take μ = e^{x_1}dx_1 ⊗ γ (γ log-concave on R^{n−1}), C = [x0,0) × R^{n−1}, A = (K∖B) × R^{n−1}. Then
μ_C = (μ_1)_{C_1} ⊗ γ and the Knothe map (and the Brenier map) from μ_C to μ is (T_1(x_1), x'), so (H_T) in R^n is (H_T) in R^1 and
P7 applies: the Bourgain–Bobkov argument with Knothe or Brenier plans cannot be made sharp, however the times t are combined.
[proved] (b) The cut cannot be fixed by reweighting t: the information (H_T) is genuinely insufficient. (c) Our proof (T1) uses
the δ-property along segments [y,x0] anchored at the gap endpoint x0, which are not transport segments of the BB plan — this is the
information P7 shows to be indispensable.

**N7 [numerical].** For the uniform measure on a cone in R^n (κ = 1/n; marginal density ∝ (1+κx)^{n−1} on (−1/κ,0)), the LP
maximum of μ(B) over (relaxed) sets B in a boundary gap of mass ≈ 5% subject only to (H_T) exceeds χ(μ(J)) by the factors
1.26/1.20/1.10 (κ = 1/2, δ = 0.2/0.5/0.8), 1.31/1.23/1.12 (κ = 1/3), 1.34/1.24/1.12 (κ = 1/4), while with the true constraints the
LP never exceeds χ (ratios ≤ 1.0000). For a cylindrical set A = P^{-1}(A_1), P(x) = x_1, and the Knothe map T of the cone (whose
first component T_1 is the 1D monotone map of the marginals), the x_1-coordinate is affine along each segment [x,T(x)], so
|A∩[x,T(x)]|/|x−T(x)| = |A_1∩[x_1,T_1(x_1)]|/|x_1−T_1(x_1)|: (H_T) in R^n is exactly the 1D (H_{T_1}). Hence the Knothe-plan
scheme cannot reach (1.3) for convex bodies either — numerical evidence only (relaxed sets, grid constraints); an analytic
version of P7 for these marginals was not attempted.

## 10. Why naive transfer of A ↦ A_δ fails

**Proposition P8.** Let T: I → K be an increasing C² diffeomorphism of open intervals with T''(x0') ≠ 0 for some x0' ∈ I, and
δ ∈ (0,1). Then there is A ⊂ K (complement of one interval) with T^{-1}(A_δ) ⊄ (T^{-1}A)_δ.

*Proof.* Say T''(x0') < 0 (else reflect). For A = K∖(y1,y2) with y2 < sup K and x ∈ K, x ≤ y1, one has
x ∈ A_δ ⟺ (y1−x)/(y2−x) ≥ 1−δ. Indeed, for Δ = [w,z] ∋ x: if z ≤ y1 the density of A is 1; if y1 < z ≤ y2 it is
(y1−w)/(z−w), decreasing in w and in z, so ≥ (y1−x)/(y2−x); if z > y2 it is 1 − (y2−y1)/(z−w) ≥ 1 − (y2−y1)/(y2−x) =
(y1−x)/(y2−x); the value (y1−x)/(y2−x) is attained in the limit Δ = [x,y2]. Take x' = x0', small L > 0, η > 0,
A' = I∖(x'+(1−δ−η)L, x'+L), A = T(A'). By the criterion, x' ∉ A'_δ (ratio 1−δ−η). In the image, by Taylor's formula (T'' < 0
near x'), with c0 := |T''(x')|δ/(2T'(x')) > 0,
(T(x'+(1−δ−η)L) − T(x'))/(T(x'+L) − T(x')) = (1−δ−η)(1 + |T''(x')|(δ+η)L/(2T'(x')) + o(L)) ≥ (1−δ−η)(1 + c0L + o(L)).
With η := (1−δ)c0L/2 the right side is (1−δ)(1 + c0L/2 + o(L)) ≥ 1−δ for small L; so x = T(x') ∈ A_δ while
x' ∉ (T^{-1}A)_δ. ∎ [proved]

So two-sided dilation structure is never preserved by non-affine maps; Lemma L2 shows that **one-sided** structure is preserved
(in the right direction) by concave maps, and this is all the proof needs.

## 11. Numerics (code_A/, evidence only)

- `lp_gaps.py`: 240 random κ-concave densities (κ ∈ {−2,−1,−0.5,0,0.3,0.6,0.9}, δ ∈ {0.2,0.4,0.6,0.8}, N = 600 cells). LP
  (relaxed sets) for boundary gaps with the true constraint (4.1): max μ(B)/χ = 0.9999979 (≤ 1, consistent with P3); interior gaps
  with (P_a),(S_b): max 0.99970 (consistent with P4); model measure κ = 1/2: ratio 1.00000 (equality in P3). With only (H_T):
  max 1.454 (boundary) and 1.429 (interior) — the obstruction of §9. Refinement N = 600/1200/2400 for the worst (H_T) case:
  1.337/1.320/1.312 (stable above 1).
- `ht_explicit.py`: exact check of the P7 example and the cone LPs of N7.
- `full_1d_test.py`, `full_1d_refine.py`: end-to-end test of T1 (400 configurations: A = K minus 1–5 random intervals, or
  near-extremal sets for the model measure; κ ∈ {−1.5,−0.5,0,0.25,0.5,0.8,1}, δ ∈ {0.15,…,0.9}); the core Ã is computed exactly
  from the one-sided conditions at the interval endpoints, masses on a grid. min(μ(A) − φ(μ(Ã))) = −3.7·10⁻⁵ (N = 20000) and
  −4.5·10⁻⁶ (N = 160000): scales like the cell mass 1/N, attained in near-equality configurations, i.e. discretization; no
  violation.
- Precision: LP relaxation on a uniform grid; constraints imposed at grid points (or at 300–6000 transport points for (H_T));
  values are evidence only.

## 12. Remaining gaps / next steps

1. **Single global plan in 1D.** Is there one monotone (or measure-preserving) map, independent of the gap structure, that yields
   T1? Smallest concrete sub-question: for the BB plan T: μ_Ã → μ and the variable-time map Z(x) = τ(x)x + (1−τ(x))T(x), does
   there always exist a nondecreasing-in-the-right-sense τ with Z(x) ∈ A a.e. and ∫τ dμ_Ã ≤ δ? (By Jensen and BBL this would give
   T1 with one plan; P7 shows the existence of τ must use (P_a),(S_b), not only (H_T).) Status: [open].
2. **n ≥ 2 with one Knothe/Brenier plan.** Open; P7(a) shows the BB use of the plan cannot work. A Knothe-type proof would need an
   n-dimensional analogue of Lemma L2 (one-sided sparsity preserved by the inverse of a triangular map with concave components),
   which we have not formulated precisely.
3. Literature check of the novelty of L2/P3/P4 (role "literature").
4. Audit: hostile audit and blind reconstruction of T1 (the key points to check: Lemma 2.4 for unbounded K; Lemma L2's
   integration by parts; the choice of z in P4; the reduction 2.1–2.3 for arbitrary Borel A).

## Post-audit fixes (applied by the coordinator, 2026-12-07 02:33 PT; from `audit_hostile.md`)
- **P6.** Lift bad intervals in endpoint form [NSV, Remark after the Proposition in §1]; justify κ-concavity of μ∘P^{−1} via
  P^{−1}(tA′+(1−t)B′) ⊇ tP^{−1}(A′)+(1−t)P^{−1}(B′).
- **P7, scope (§9(a)).** Necessarily C ⊄ A_δ (by T1, μ(A) ≥ φ(μ(A_δ)), so μ(A) < φ(μ(C)) forces C ⊄ A_δ); P7 excludes only proofs that use
  (H_T) alone. Read Consequence (a) as: the Bourgain–Bobkov scheme "cannot be made sharp using only (H_T)".
- **N7.** `code_A/ht_explicit.py` scans gap-length fractions, not a gap of mass 5%; read its description accordingly.
- **T1 (optional, presentational).** K is the supporting interval of μ; A_δ = A∩Ã; the proof uses only κ-concavity of the two tail functions
  (a slightly larger class); the citation [NSV, Observation 1] for the gap reduction is loose (the reduction is [BN, Lemma 4.2]).
- **R5′.** κ-concavity of the needles is automatic; the first-moment truncation and smoothing steps remain to be written (stays conditional).

