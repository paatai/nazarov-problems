# Constructor B (second pass) — N105 / P051-Q2: one global transference plan

Author: Curated by Paata Ivanisvili. Second pass, 2026-12-09. Statement, notation and sources: `NOTE.md`; first pass:
`constructor_A.md` (cited as [A]); audit: `AUDIT.md`. Code: `code_B/`.

## 0. Results (tags)

| # | Statement | Tag |
|---|-----------|-----|
| R | **Ray theorem.** μ κ-concave on an interval (κ ≤ 1), C closed, μ(C) = s ∈ (0,1), A ⊃ C, T: μ_C → μ the monotone (Bourgain–Bobkov) plan. If A has density ≥ 1−δ on every initial piece [x,y] of every transport segment [x,T(x)], x ∈ C (information (I2)), then μ(A) ≥ φ(s) = (δs^κ+1−δ)^{1/κ}. No constant is lost. | [proved] §3 |
| R′ | Corollary: the sharp Bobkov–Nazarov inequality μ(A) ≥ φ(μ(A_δ)) in n = 1, all κ ∈ (−∞,1], with all the information, the decomposition and the orientation of every estimate read off from the single plan T: μ_{Ã} → μ, and every piece estimated by an explicit model interval in the coordinate of one canonical map ν_κ → μ (and the model's reflection); no gap-dependent map, no superadditivity across gaps | [proved] §3.4 |
| S | Share inequality: the half-line weight of every piece is at least the piece's share μ(piece)/(1−s) of the total gap mass; it is an identity in terms of the plan, e.g. (1−s)v − sm = s(u−t) + Γ⁺ | [proved] §3.2 |
| L2.2 | Reduction: (I2) ⟺ one-sided constraints from each gap endpoint, up to the plan's centre z_J = T(a) = T(b) | [proved] §2 |
| E | Equality in R (κ < 1) forces every piece weight to equal its share; hence at most two gaps | [proved] §3.3 |
| I | Information hierarchy (H_T) ⊊ (I2) ⊊ (C ⊂ Ã): (H_T) is insufficient ([A] P7), (I2) is sufficient (R), and (I2) is strictly weaker than the core property | [proved] §4 |
| V0 | Without a restriction on the information about A, plan-based lower bounds are vacuous (the plan proves μ(A) ≥ μ(A)) | [proved] §5.1 |
| H | Pointwise equality in the Hölder–Jacobian estimate along T forces p(T(x)) = s^{κ−1}p(x) on C (in effect, T must be affine and μ the model) | [proved] §5.2 |
| V | The Hölder–Jacobian estimate along T alone, with a single variable time chosen knowing A (no auxiliary map), does not give the sharp form, already for **one boundary gap**. For a truncated exponential law the forced optimal time function gives 0.652538 < φ(s) = 0.720233 | [numerical] (closed-form, 30 digits, margin 0.068) §5.3 |
| K | n ≥ 2, Knothe plan: for product configurations the Knothe rays reduce to R on lines. Fibrewise use of R for non-constant fibre mass loses by Jensen; the Knothe slant is what has to compensate. 2D LP: all values below the target for non-constant h (max 0.994), and 1.000 for constant h | [proved] (product case and the Jensen loss), [open] (general), [numerical] (2D LP) §6 |
| K2 | n = 2, Knothe plan, supergraph cores C = {x₂ ≥ h(x₁)}: if the boundary rays foliate K∖C and the μ-density along each of them increases toward its far end, then (H_T) at the boundary points of C already gives the sharp form. The proof is a bathtub on each ray plus the Bourgain–Bobkov Jacobian estimate at the fixed time δ; the time-δ Jacobian absorbs exactly the Jensen loss. For μ₁ ⊗ Exp(1) the bound is attained: the extremal set for the Knothe ray information is K ∖ T^{(δ)}(C), the complement of the BB interpolant. For Unif ⊗ Exp the hypotheses reduce to two pointwise inequalities on h; they hold for linear, V-shaped and cap-shaped h and fail for a steep h | [proved] §6 (margins in the examples: [numerical]) |
| K′ | n ≥ 2, L¹-optimal (Monge) plan μ_C → μ, monotone on rays: its ray information (I2) implies the sharp form in R^n (Theorem R on Klartag's needles, which are its transport rays and have core fraction exactly s) | [conditional] on the hypotheses of Klartag's needle theorem (as in [A] R5′) §6 |
| N | LP with (I2) only: no violation of R in 300 random configurations (2–6 gaps, κ ∈ {−1,…,0.9}); max ratio 0.99996 | [numerical] §7 |

**Smallest missing lemma (n ≥ 2, Knothe plan):** Proposition K2 without its monotonicity hypothesis (b). For κ-concave μ on
K ⊂ R² and a supergraph core C = {x₂ ≥ h(x₁)}, (I2) along the rays of the Knothe map μ_C → μ should imply μ(B) ≤ 1 − φ(μ(C)) when
the density along the rays is not monotone. In n = 1 this step is P3, done by the concave reparametrization L2; a 2D
analogue of L2 along the ray foliation is what is missing (§6). In n = 1 nothing is missing beyond the audit of R. In R^n the
L¹-optimal plan already works, modulo Klartag's hypotheses (K′).

## 1. Setting and tools

K = (α,β) (−∞ ≤ α < β ≤ ∞); μ a κ-concave probability with supporting interval K, κ ∈ (−∞,1]; density p > 0 on K;
F(x) := μ((α,x)), a continuous increasing bijection K → (0,1), extended by F(α) = 0, F(β) = 1; F^{−1}(0) := α, F^{−1}(1) := β.
δ ∈ (0,1). φ(u) := M_κ(u,1;δ), χ(w) := 1 − φ(1−w) on [0,1]. As in [A §1]: φ is nondecreasing and concave, so **χ is convex,
nondecreasing, χ(0) = 0** (strictly convex if κ < 1: φ′ is strictly decreasing for κ < 1, κ ≠ 0, and φ = u^δ for κ = 0).
|·| is Lebesgue measure. For A ⊂ K Borel, B := K∖A.

**Closed core** [A §2.1]. Ã := {x ∈ K : |A∩Δ| ≥ (1−δ)|Δ| for every nondegenerate compact interval Δ ⊂ K containing x}.
A_δ ⊂ Ã, Ã is closed in K, and |Ã∖A| = 0.

**Model** [A §2.4]. ν = ν_κ on (0,c_κ), tail S(ξ) = (1−κξ)^{1/κ} (e^{−ξ} for κ = 0), density p_κ nonincreasing; model identity
(M2) φ(S(ξ)) = S(δξ). **Self-similarity:** S(η + (1−κη)ξ) = S(η)S(ξ) for η, ξ ∈ (0,c_κ) with η + (1−κη)ξ < c_κ
(1 − κ(η+(1−κη)ξ) = (1−κη)(1−κξ); κ = 0: S(η+ξ) = S(η)S(ξ)). So ν restricted to (η,c_κ) and normalized is the image of ν under
the increasing affine map ξ ↦ η + (1−κη)ξ.

**P3 in half-line form** (from [A] P3 + normalized restriction). Let H = (y,β) with y ∈ [α,β), W := μ(H), x0 ∈ H, and let
E ⊂ (y,x0) be Borel with |E∩(w,x0)| ≤ δ(x0−w) for every w ∈ (y,x0). Then
  μ(E) ≤ W χ(μ((y,x0))/W).    (1.1)
Mirror form: H = (α,y), x0 ∈ H, E ⊂ (x0,y) with |E∩(x0,w)| ≤ δ(w−x0) for w ∈ (x0,y): μ(E) ≤ Wχ(μ((x0,y))/W), W = μ(H).
*Proof.* μ_H := μ(·∩H)/W is a κ-concave probability on the open interval H ([A] proof of P4: normalized restrictions to convex
sets are κ-concave). [A] P3 applied to (H, μ_H, x0, E) gives μ_H(E) ≤ 1 − φ(μ_H((x0,β))) = χ(μ_H((y,x0))). ∎ [proved]

**Lemma 1.1 (perspective monotonicity).** If 0 < w ≤ W′ ≤ W ≤ 1, then Wχ(w/W) ≤ W′χ(w/W′).
*Proof.* λ := W′/W ∈ (0,1] and x := w/W′ ∈ (0,1]. Convexity and χ(0) = 0 give χ(λx) ≤ λχ(x); multiply by W. If κ < 1 and
λ < 1 the inequality is strict (strict convexity). ∎ [proved]

## 2. The single plan and its ray information

Let C ⊂ K be relatively closed with s := μ(C) ∈ (0,1), A ⊃ C Borel, B = K∖A (so B ∩ C = ∅). Put F_C(x) := μ(C∩(α,x))/s
(continuous, nondecreasing) and define the **plan**
  T(x) := F^{−1}(F_C(x)),  x ∈ C  (values in K̄ = [α,β]).
T is nondecreasing and F∘T = F_C on C. Since μ_C := μ(·∩C)/s has no atoms, F_C pushes μ_C to the uniform measure on (0,1), so
T_#μ_C = μ: T is the monotone plan of the Bourgain–Bobkov scheme (BB) in n = 1 [Bob03, Bob07; NOTE §2], for the core C.

**Gaps and centres.** The components J = (a,b) of K∖C are countably many disjoint open intervals; an endpoint lies in C unless it
is α or β; J ≠ K. F_C is constant on [a,b] (μ(C∩J) = 0), so with
  t_J := F_C(a) = F_C(b),  z_J := F^{−1}(t_J),
we have T(a) = T(b) = z_J whenever a, b ∈ C. z_J is the **centre** of J: the plan sends both endpoints of J to z_J.

**Definition ((I2), ray information of T).** For every x ∈ C and every y ∈ K on the closed segment between x and T(x), y ≠ x:
  |B ∩ (min(x,y), max(x,y))| ≤ δ|x−y|.
The Bourgain–Bobkov information (H_T) [NOTE §2] is the case y = T(x) only (for T(x) ∈ K).

**Lemma 2.1.** If C ⊂ Ã, then (I2) holds (for A, hence for every A′ ⊃ A).
*Proof.* For x ∈ C ⊂ Ã and y ∈ K∖{x}, Δ := [min(x,y),max(x,y)] ⊂ K is a nondegenerate compact interval containing x, so
|B∩Δ| ≤ δ|Δ|. ∎ [proved]

**Lemma 2.2 (reduction to gap endpoints).** (I2) is equivalent to: for every gap J = (a,b),
  (S_J) if b ∈ C and z_J < b: |B∩(y,b)| ≤ δ(b−y) for all y ∈ K with z_J ≤ y < b;
  (P_J) if a ∈ C and z_J > a: |B∩(a,y)| ≤ δ(y−a) for all y ∈ K with a < y ≤ z_J.
*Proof.* (⇒) is (I2) at x = b (T(b) = z_J) and at x = a. (⇐) Let x ∈ C, y ∈ K with T(x) ≤ y < x (the case T(x) > x is the
mirror image). G := (y,x)∖C is open. If G = ∅, then B∩(y,x) = ∅. Otherwise let c := sup G ≤ x. Since B∩C = ∅,
|B∩(y,x)| ≤ |B∩(y,c)|. Every component of G is of the form (max(a′,y), b′) with J′ = (a′,b′) a gap of C and b′ ∈ C∩(y,x]
(b′ ≤ x, b′ ∉ G). For such b′, T(b′) ≤ T(x) ≤ y < b′ (T nondecreasing), so (S_{J′}) applies at y:
|B∩(y,b′)| ≤ δ(b′−y). The right endpoints b′ of the components of G have supremum c; taking b′_n ↑ c (or b′ = c),
|B∩(y,c)| = lim_n |B∩(y,b′_n)| ≤ δ(c−y) ≤ δ(x−y). ∎ [proved]

So (I2) consists of **one-sided** constraints from the gap endpoints, oriented by the plan and reaching exactly up to the
centre: from b to the left if z_J < b, from a to the right if z_J > a.

## 3. Theorem R

**Theorem R.** Let μ be a κ-concave probability on K, −∞ < κ ≤ 1, δ ∈ (0,1), C ⊂ K relatively closed with s = μ(C) ∈ (0,1),
A ⊃ C Borel, and T the plan of §2. If (I2) holds, then
  μ(A) ≥ φ(s),  equivalently μ(B) ≤ χ(1−s).

### 3.1 Proof

Since B ∩ C = ∅, μ(B) = Σ_J μ(B∩J) over the gaps. We show for every gap
  μ(B∩J) ≤ (μ(J)/(1−s)) χ(1−s).    (3.1)
Summing, μ(B) ≤ χ(1−s) Σ_J μ(J)/(1−s) = χ(1−s), since Σ_J μ(J) = μ(K∖C) = 1−s.

Fix J = (a,b) and write t = t_J, z = z_J,
  u := F(a) = μ((α,a)),  m := μ(J) > 0,  v := 1−u−m = μ((b,β)),
  Γ⁻ := μ((α,a)∖C) = u − st,  Γ⁺ := μ((b,β)∖C) = v − s(1−t)
(μ(C∩(α,a)) = sF_C(a) = st). Then Γ⁻, Γ⁺ ≥ 0 and Γ⁻ + m + Γ⁺ = 1−s. Because F is increasing: z ≤ a ⟺ t ≤ u, and
z ≥ b ⟺ t ≥ u+m = 1−v. Exactly one of the following three cases occurs.

**Case L: t ≤ u** (the centre lies at or left of a). Then b ∈ C: if b = β, all of C lies left of a, so t = 1 ≤ u = F(a) < 1
(a ∈ K because J ≠ K), a contradiction. Since T(b) = z ≤ a < b, (I2) at x = b (or (S_J)) gives |B∩J∩(w,b)| ≤ δ(b−w) for every
w ∈ (a,b). By (1.1) with H = (a,β), W = μ(H) = m+v, x0 = b:
  μ(B∩J) ≤ (m+v) χ(m/(m+v)).
*Share.* Using m = 1−s−Γ⁻−Γ⁺ and v = s(1−t)+Γ⁺,
  (1−s)(m+v) − m = (1−s)v − sm = −s(1−s)t + sΓ⁻ + Γ⁺ = s(u−t) + Γ⁺ ≥ 0.    (3.2)
So W = m+v ≥ m/(1−s) =: W′, and W′ ≤ 1. Lemma 1.1 (w = m, W′χ(m/W′) = (m/(1−s))χ(1−s)) gives (3.1).

**Case R: t ≥ 1−v** (centre at or right of b). Mirror image of Case L: a ∈ C, (I2) at x = a gives the prefix constraint from a
on all of J, the mirror form of (1.1) with H = (α,b), W = u+m gives μ(B∩J) ≤ (u+m)χ(m/(u+m)), and
  (1−s)(u+m) − m = (1−s)u − sm = s(t−(1−v)) + Γ⁻ ≥ 0,    (3.3)
so (3.1) follows from Lemma 1.1.

**Case I: u < t < 1−v** (centre inside J). Then a ∈ C (a = α would give u = 0 = t) and b ∈ C. Split J into
J⁻ = (a,z) and J⁺ = (z,b) (the point z is μ-null).
- J⁻: T(a) = z > a, so (I2) at x = a gives |B∩(a,y)| ≤ δ(y−a) for y ∈ (a,z]. Mirror form of (1.1) with H = (α,z),
  W⁻ = F(z) = t, w⁻ := μ(J⁻) = t−u > 0: μ(B∩J⁻) ≤ tχ(w⁻/t). Share: (1−s)t − w⁻ = u − st = Γ⁻ ≥ 0.
- J⁺: (I2) at x = b gives the suffix constraint on [z,b). (1.1) with H = (z,β), W⁺ = 1−t, w⁺ := μ(J⁺) = 1−t−v > 0:
  μ(B∩J⁺) ≤ (1−t)χ(w⁺/(1−t)). Share: (1−s)(1−t) − w⁺ = v − s(1−t) = Γ⁺ ≥ 0.
By Lemma 1.1 on each piece, μ(B∩J) ≤ ((w⁻+w⁺)/(1−s))χ(1−s) = (m/(1−s))χ(1−s). ∎ [proved]

All constants are exact: the only inequalities are P3 (sharp, equality for the model), Lemma 1.1, and the share inequalities.

### 3.2 The share inequality and what the plan contributes

In each case the estimate (1.1) is applied on a half-line H whose free end is a point of the plan (a gap endpoint or a centre),
and the bound Wχ(w/W) is converted into the **linear** bound (w/(1−s))χ(1−s) because W ≥ w/(1−s): "every piece carries at
least its share of the total gap mass". In terms of the plan, (3.2)–(3.3) and the Case I identities say:
- the plan maps C∩(α,a) onto (α,z), so the mass of (α,z) is t = (u−Γ⁻)/s, and the shares are exact up to the gap mass
  Γ⁻ (to the left of a) or Γ⁺ (to the right of b) not seen by the piece;
- the orientation (which endpoint's ray is used) is the direction in which the plan moves that endpoint.
Neither choice can be made without the plan: if every gap used, say, the left-pointing ray of b over all of J, the share
condition would be (1−s)v ≥ sm, which fails e.g. for a single interior gap ((1−s)v − sm = −s(1−s)t < 0). Splitting each gap at
the single-gap centre z*_J (μ((α,z*_J)) = u/(u+v), [A] P4) gives χ(μ(J)) per gap and needs the superadditivity of χ to
combine; with the plan's centres, the per-gap bounds are generally larger than χ(μ(J)), but they **add up linearly** with no
loss. For a single interior gap the two centres coincide (t = u/s = u/(u+v)), and Theorem R is [A] P4.

### 3.3 Equality

Let κ < 1 and suppose μ(B) = χ(1−s). Then equality holds in Lemma 1.1 for every piece. Since λ < 1 gives strict inequality,
every piece has W = w/(1−s). By (3.2), (3.3) and the Case I identities, that means: Γ⁺ = 0 and t = u (Case L), Γ⁻ = 0 and
t = 1−v (Case R), Γ⁻ = Γ⁺ = 0 (Case I). Every gap has positive mass, so a gap with Γ⁺ = 0 is the last gap and a gap with
Γ⁻ = 0 is the first gap. **Hence there are at most two gaps**, and a gap of type I is the only gap. Equality also requires
equality in P3 on each piece, which we do not characterize. The Bobkov–Nazarov extremal configuration (μ = ν_κ,
C = [ξ0,c_κ), B = (0,δξ0); one gap, of type L with z = a = 0) attains equality. [proved]

### 3.4 Corollary R′ and the global structure

**Corollary R′.** For every κ-concave probability μ on an interval, −∞ < κ ≤ 1, every Borel A, δ ∈ (0,1) and μ(A_δ) > 0:
μ(A) ≥ φ(μ(A_δ)).
*Proof.* Let C := Ã (closed, ⊃ A_δ) and A′ := A ∪ Ã. Since |Ã∖A| = 0, μ(A′) = μ(A). If μ(Ã) = 1 the claim is trivial.
Otherwise (I2) holds for (A′,C) by Lemma 2.1, and Theorem R gives μ(A) = μ(A′) ≥ φ(μ(Ã)) ≥ φ(μ(A_δ)) (φ nondecreasing). ∎
[proved]

**What is global.** The proof uses three maps, none of which depends on the gap under consideration:
1. the plan T: μ_{Ã} → μ (it depends on A). It supplies the information (only its rays), the decomposition (its centres)
   and the orientation of each one-sided estimate;
2. the canonical increasing parametrization T_+: (0,c_κ) → K, μ((T_+(η),β)) = S(η) ([A] Lemma 2.4, concave), and
3. its mirror T_−: μ((α,T_−(η))) = S(η), which depends only on μ.

All suffix pieces (Case L, the J⁺ of Case I) are estimated in the single coordinate η = T_+^{−1}(x). For a piece (y,x0) with
η_y := T_+^{−1}(y) and η_0 := T_+^{−1}(x0), the P3 map of the half-line (y,β) is T_+∘A_y with A_y(ξ) = η_y + (1−κη_y)ξ,
by self-similarity (§1). Lebesgue sparsity and the bathtub principle are invariant under the increasing affine map A_y. So the
estimate of [A] P3, read in the global coordinate, is
  |T_+^{−1}(B∩(y,x0)) ∩ (η,η_0)| ≤ δ(η_0−η) for η ∈ (η_y,η_0)  ([A] L2 with weight T_+′),  and
  μ(B∩(y,x0)) ≤ ν_κ((η_y, η_y+δ(η_0−η_y))) = S(η_y)[1 − φ(S(η_0)/S(η_y))] = Wχ(w/W)
(the last equality is (M2) after the affine change). Here L2 applies directly in the coordinate η, because T_+ is concave on
all of (0,c_κ), so T_+′ is nonincreasing on (η_y,η_0). The prefix pieces use T_− in the same way. Moreover T_− = T_+∘R with
R(η) := S^{−1}(1−S(η)), the decreasing ν_κ-preserving involution of the model: μ((T_+(R(η)),β)) = S(R(η)) = 1−S(η), so
μ((α,T_+(R(η)))) = S(η). So the estimates use **one canonical map T_+: ν_κ → μ together with the model's own reflection R**.
The whole proof is: **one plan T: μ_{Ã} → μ to select the pieces, one canonical map ν_κ → μ to estimate each piece by an
explicit model interval, and a linear sum.** No gap-dependent transport map, no superadditivity across gaps, no localization,
no rearrangement.

What it is *not*: the estimate is not the Bourgain–Bobkov Jacobian estimate along T_t = t·id + (1−t)T. Section 5 shows that this
estimate alone (with any variable time) cannot be sharp.

## 4. Information hierarchy (n = 1)

(H_T) ⊂ (I2) ⊂ {C ⊂ Ã} (Lemma 2.1). [proved]
- (H_T) does not imply the sharp form ([A] P7, audited): there, B contains [x0−ℓ, x0), adjacent to the left endpoint x0 of C,
  which (I2) at x0 forbids (the ray of x0 is (α,x0], and |B∩(y,x0)| = x0−y > δ(x0−y) for y close to x0).
- (I2) implies the sharp form (Theorem R).
- (I2) is strictly weaker than C ⊂ Ã. Example: a single interior gap, C = K∖(a,b), so z ∈ (a,b), and
  B := (z, z+δ(b−z)). (I2): from b, |B∩(y,b)| = max(0, z+δ(b−z)−y) ≤ δ(b−y) for y ∈ [z,b) (⟺ (1−δ)z ≤ (1−δ)y); from a,
  B∩(a,y) = ∅ for y ≤ z. But for y := z+δ(b−z), |B∩(a,y)| = δ(b−z) > δ(y−a) as soon as (1−δ)(b−z) > z−a, so a ∉ Ã.
  (Uniform μ on (0,1), gap (a,b) with a small: z = a/(1−b+a), and z−a = a(b−a)/(1−b+a) → 0 as a → 0, so the condition holds.)
  The LP of §7 quantifies the difference: for C = [0,2] ∪ [3,∞) under the exponential law, the maxima of μ(B)/χ(1−s) are
  0.97932 (I2) versus 0.97813 (full core property). [proved; LP values numerical]

So, for the Bourgain–Bobkov plan, "the δ-property along the transport segments" is sufficient for the sharp form exactly when it
is read on initial pieces of the rays, and insufficient when read on the whole segments. This settles which information a
single-plan argument needs in n = 1.

## 5. Limits of the pure Bourgain–Bobkov estimate

### 5.1 Unrestricted plans are vacuous [proved]
Bounds of the form "μ(A) ≥ μ(Z(C′)) ≥ ∫_{C′} (Jacobian estimate)" for injective Z with Z(C′) ⊂ A can always be made exact if
the construction may use A arbitrarily. Take Z = T on C′ := T^{−1}(A) (time 0): Z(C′) = A∩T(C), μ(T(C)) = 1, and the Jacobian
estimate at time 0 is the identity p(T)T′ = p/s. So the bound is μ_C(T^{−1}(A)) = μ(A), and it proves nothing. Hence an
obstruction theorem for plan-based proofs must restrict **the information on A** that the plan may use, as [A] P7 does
((H_T)) and as Theorem R does in the positive direction ((I2)).

### 5.2 Hölder equality along T [proved]
For x ∈ C at which T is differentiable with T′(x) = p(x)/(s p(T(x))), and t ∈ [0,1], with γ = κ/(1−κ):
p(T_t x)T_t′ ≥ M_γ(p(x),p(Tx);t)·M_1(1,T′;t) ≥ M_κ(p(x), p(Tx)T′; t) = (p(x)/s)·M_κ(s,1;t) =: (p(x)/s)g(t)
(Borell's γ-concavity of p, then Hölder's inequality for power means). Equality in the second step for t ∈ (0,1) holds iff
p(x)^γ/1 = p(Tx)^γ/T′, i.e. p(T(x)) = s^{κ−1}p(x) (γ+1 = 1/(1−κ)). For the model with C = [ξ0,c_κ) the plan is affine,
T(ξ) = (ξ−ξ0)/(1−κξ0), and p_κ(T(ξ)) = (1−κξ0)^{1−1/κ}p_κ(ξ) = s^{κ−1}p_κ(ξ) since s = (1−κξ0)^{1/κ}. For a general μ the
ratio p(T(x))/p(x) varies and the BB estimate loses pointwise; the loss has to be recovered by times τ(x) < δ elsewhere.

### 5.3 Variable-time plans: numerical obstruction [numerical]
**Class VT.** τ: C → [0,1], Z(x) := τ(x)x + (1−τ(x))T(x), with (a) Z(x) ∈ A for μ_C-a.e. x; (b) Z nondecreasing on C;
(c) on each component of C, τ is of bounded variation and its continuous part satisfies dτ·(x−T(x)) ≥ 0, so that the absolutely
continuous part of Z′ is ≥ τ + (1−τ)T′. Jumps of τ are allowed when they keep Z nondecreasing. Then
μ(A) ≥ μ(Z(C)) ≥ ∫ g(τ) dμ_C by §5.2, with g(t) = M_κ(s,1;t). The times may be chosen **with full knowledge of A**. Since
g is decreasing, the best bound comes from the pointwise smallest admissible τ. Where x > T(x), Z increases with τ; where
x < T(x), Z decreases with τ; and across a gap of type I, Z ≤ z on the left end and Z ≥ z on the right end for every τ. So the
pointwise minimum of two admissible τ is admissible, and a greedy sweep computes the optimum (`code_B/vt_greedy.py`: runs with
x > T processed left to right, runs with x < T right to left, jumps over the intervals of B, reset across gaps).

**Example (one boundary gap).** κ = 0; μ with density ∝ e^{−λx} on (0,1), λ = 4.60710 (a truncated exponential law,
log-concave); δ = 0.245519; B = (0.17100,0.20540) ∪ (0.53220,0.59360) ∪ (0.71150,0.74940) ∪ (0.82600,0.87510)
(exact values in `code_B/configs.py`, `config(0,19)`). The core is Ã = [0,x0] with x0 = min_j(r_j − Σ_{i≤j}|B_i|/δ) = 0.0653850,
binding at the first interval; a grid check confirms that there are no other core points. Then s = 0.2627167, φ(s) = s^δ = 0.7202335 and
μ(A) = 0.9005913. T(x) = F^{−1}(F(x)/s) maps [0,x0] onto [0,1], with T(x) > x on (0,x0], so all rays point right and by (c)
τ is nonincreasing in x. **The optimal τ is forced pointwise.** Sweeping from x0 to the left, τ = 0 until Z reaches the right
end r of the last interval of B. For x below that point, Z(x) < r (Z is increasing for constant τ, and Z decreases with τ),
so Z(x) ≤ l and τ(x) ≥ (T(x)−l)/(T(x)−x). Monotonicity of τ then forces the value at the crossing point on everything to the
left, and so on for each interval. So τ is a step function with values 0, 0.06063, 0.11264, 0.21535, 0.38143, on
(0.064787,x0], (0.064167,0.064787], (0.062507,0.064167], (0.042987,0.062507], (0,0.042987]. The optimal VT bound is
  Σ_j μ_C(step_j) s^{τ_j} = 0.652538 < φ(s) = 0.720233 (< μ(A) = 0.900591).
(`code_B/vt_exact.py`: closed-form F, T and crossing points, 30-digit arithmetic; the grid greedy `t3_inspect.py 0 19` gives
0.6523/0.6525 at two resolutions.) Tag: [numerical], i.e. a closed-form computation evaluated in high precision, with margin 0.068.
So the Jacobian estimate along the single plan cannot reach the sharp form, **already for one boundary gap**, even with times
chosen knowing A. Theorem R, which uses the same plan's rays but estimates by P3, does reach it.
Mechanism: the forced time jumps add up to (r_j − l_j)/(T(x_j) − x_j) at each crossing point x_j, and the monotonicity (c)
carries the accumulated time to the heavy end of the core. At that end τ = 0.381 > δ, on 69% of μ_C. The Hölder loss of §5.2
comes on top.
Positive side, for contrast: for one boundary gap and one interval of B the VT bound succeeds. With B = (b1,b2) ⊂ (α,x0) and
x* given by T(x*) = b1, the optimal time is 0 on (x0,x*) and τ* = (b2−b1)/(x*−b1) < (b2−b1)/(x0−b1) ≤ δ on (x*,β) (the suffix
constraint at y = b1). So the bound is F_C(x*) + (1−F_C(x*))g(τ*) > g(δ) = φ(s). [proved]

## 6. n ≥ 2 (Knothe plans)

Let μ be κ-concave on K ⊂ R^n, C ⊂ K closed, T: μ_C → μ the Knothe map (triangular, increasing components). (I2) generalizes
verbatim: |B∩[x,y]|₁ ≤ δ|x−y| for y ∈ [x,T(x)] (one-dimensional measure on the segment).
- **Product configurations** [proved]. (i) μ = μ_1 ⊗ μ′ on K_1 × K′ and C = C_1 × K′. The Knothe map is (T_1(x_1), x′) with T_1
  the 1D plan of C_1, so every ray lies in a line {x′ = const}, and on each such line (I2) is the 1D (I2) for (μ_1, C_1),
  s = μ_1(C_1). (ii) μ = μ_1 ⊗ μ_2 and C with constant fibre masses μ_2(C_{x_1}) ≡ s. The first Knothe component is the identity
  and every ray lies in a fibre {x_1 = const}. In both cases the line measures are factors of μ, hence κ-concave (marginals of a
  κ-concave measure), and Theorem R on each line plus Fubini give μ(A) ≥ φ(s). Case (i) is the setting of [A] P7(a), where
  (H_T) fails.
- **Fibrewise use of R fails in general** [proved]. If the fibre masses s(x_1) of C vary, the fibrewise bound gives
  μ(A) ≥ ∫φ(s(x_1))dμ_1(x_1), which is < φ(s) by the strict concavity of φ (κ < 1). Example: μ = Unif(0,1) ⊗ Exp(1) (log-concave),
  C = {x_2 ≥ h(x_1)}, B = {x_2 < δh(x_1)} (the fibrewise extremal sets). Then μ(B) = ∫(1−e^{−δh}) > 1 − (∫e^{−h})^δ = χ(1−s)
  for non-constant h. Here the Knothe map is T(x) = (T_1(x_1), x_2 − h(x_1)), with T_1 pushing the density ∝ e^{−h} to the uniform
  one. For monotone h its rays point from small h toward large h (T_1(x_1) − x_1 has the sign of h′). Parametrize the ray from
  (x_1,h(x_1)) by λ ∈ [0,1] (arc length ∝ λ) and suppose, for monotone h, that it meets B in one interval (λ*,1], where
  h(x_1)(1−λ*) = δh(x_1+λ*D), D = T_1(x_1)−x_1. Then (I2) at λ = 1 reads 1−λ* ≤ δ, i.e. h(x_1+λ*D) ≤ h(x_1), and this fails since h
  increases along D. So the slant of the Knothe plan excludes the fibrewise extremizers. K2 below shows that the slant
  suffices under two checkable hypotheses; whether it always suffices is open.
- **Proposition K2 (Knothe plan, supergraph cores, monotone ray density)** [proved]. Let K ⊂ R² be convex with vertical fibres
  (b(x_1), t(x_1)), x_1 ∈ I (I an open interval, b finite). Let μ be κ-concave on K (κ ≤ 1/2) with continuous density p > 0, and
  let C = {x ∈ K: x_2 ≥ h(x_1)} with b < h < t and h locally Lipschitz (for corners, the area formula replaces the change of
  variables below). Set s = μ(C) ∈ (0,1) and U = K∖C. Let T = (T_1(x_1), T_2(x_1,x_2)) be
  the Knothe map μ_C → μ. Then T_1 is an increasing C¹ bijection of I, T_2(x_1,·) is increasing, and T_2(x_1,h(x_1)) = b(T_1(x_1)).
  The boundary rays are Φ(x_1,λ) = (1−λ)(x_1,h(x_1)) + λ·T(x_1,h(x_1)), λ ∈ [0,1]. Assume:
  (a) Φ is a C¹ diffeomorphism of I × (0,1) onto U (up to a null set), and on every vertical segment of U the ray parameter
  λ∘Φ^{−1} is decreasing in x_2;
  (b) for a.e. x_1, the density of μ along the ray in the coordinates (x_1,λ), ρ_{x_1}(λ) := p(Φ(x_1,λ))·|det DΦ(x_1,λ)|, is
  nondecreasing in λ ∈ (0,1).
  If B ⊂ U is measurable and |B∩[x,T(x)]|₁ ≤ δ|x−T(x)| for every boundary point x = (x_1,h(x_1)) (this is (H_T) at the boundary
  points, implied by (I2)), then μ(B) ≤ 1 − φ(s). Equivalently μ(A) ≥ φ(μ(C)) for A = K∖B.
  *Proof.* Step 1 (bathtub on each ray). By (a), μ(B) = ∫_I dx_1 ∫_0^1 1_B(Φ(x_1,λ)) ρ_{x_1}(λ) dλ. For fixed x_1 the set
  B_{x_1} = {λ: Φ(x_1,λ) ∈ B} has Lebesgue measure ≤ δ, because λ is proportional to arc length on [x,T(x)]. By (b),
  ∫_{B_{x_1}} ρ_{x_1} ≤ ∫_{1−δ}^1 ρ_{x_1}. Hence μ(B) ≤ μ(R_δ) with R_δ := Φ(I × (1−δ,1)).
  Step 2 (R_δ misses T^{(δ)}(C), where T^{(δ)} := δ·id + (1−δ)T). G := δ·id + (1−δ)T_1 is an increasing bijection of I.
  T^{(δ)} maps the fibre segment {x_1} × [h(x_1),t(x_1)) increasingly into the fibre over G(x_1), starting at
  T^{(δ)}(x_1,h(x_1)) = Φ(x_1,1−δ). So T^{(δ)}(C) lies on or above the curve Γ := Φ(I × {1−δ}), which is the graph of
  γ(G(x_1)) := δh(x_1) + (1−δ)b(T_1(x_1)) over I. By (a), λ∘Φ^{−1} equals 1−δ on Γ and decreases along verticals, so
  R_δ = {λ∘Φ^{−1} > 1−δ} is the part of U strictly below Γ. Hence R_δ ∩ T^{(δ)}(C) = ∅.
  Step 3 (the Bourgain–Bobkov estimate at the fixed time δ). T is triangular with ∂_1T_1, ∂_2T_2 > 0 and
  p(T(x))∂_1T_1(x)∂_2T_2(x) = p(x)/s on C. T^{(δ)} is triangular, injective on C, and det DT^{(δ)} = Π_i(δ + (1−δ)∂_iT_i) ≥
  M_{1/2}(1, ∂_1T_1∂_2T_2; δ) by the two-term Minkowski inequality. Borell's characterization of κ-concavity gives
  p(T^{(δ)}x) ≥ M_γ(p(x), p(Tx); δ) with γ = κ/(1−2κ). By Hölder (1/γ + 2 = 1/κ),
  p(T^{(δ)}x)·det DT^{(δ)}(x) ≥ M_κ(p(x), p(x)/s; δ) = (p(x)/s)·φ(s). Integrating over C gives μ(T^{(δ)}(C)) ≥ φ(s).
  Step 4. μ(B) ≤ μ(R_δ) ≤ 1 − μ(T^{(δ)}(C)) ≤ 1 − φ(s). ∎
  *Remarks.* (1) For μ = μ_1 ⊗ Exp(1) (b ≡ 0, t ≡ ∞) one has T_2 = x_2 − h(x_1) by memorylessness, T^{(δ)}(C) = K∖R_δ exactly, and
  Step 3 is the only loss. For μ_1 = Unif(0,1) it reads μ(R_δ) = ∫(1−e^{−δh(x)})(δ + (1−δ)a(x))dx with a = e^{−h}/s, and
  1 − μ(R_δ) = s^δ∫a^δ(δ + (1−δ)a) ≥ s^δ∫a = s^δ, since δ + (1−δ)a ≥ a^{1−δ} (weighted AM–GM). Equality holds iff a ≡ 1, i.e.
  iff the fibre masses are constant. So the BB time-δ Jacobian absorbs exactly the Jensen loss of the fibrewise bound: the
  time-δ interpolation G of the first Knothe component redistributes the fibre bounds χ(1−s(x_1)) with weight G'.
  (2) In n = 1, K2 is the one-boundary-gap case in which the density increases along the ray away from the core (for a gap
  (α,x_0) on the left: p nonincreasing on (α,x_0)). The obstruction V (§5.3) has the opposite orientation (density decreasing
  away from the core), and there P3 (that is, L2) is needed.
  (3) *Checkable criteria for μ = Unif(0,1) ⊗ Exp(1)* [proved]. Write D = T_1(x_1) − x_1 and T_1' = e^{−h}/s. Then
  ∂_1Φ_1 = (1−λ) + λT_1' > 0 and det DΦ = −{h[(1−λ) + λT_1'] + D(1−λ)h'}.
  (a) holds whenever D·h' ≥ 0 on I, for instance for monotone h and for h symmetric about ½ and monotone on each half. Indeed,
  then det DΦ < 0. On the vertical over y_1 let x_1 = ξ(λ) solve Φ_1(ξ(λ),λ) = y_1. The height Φ_2(ξ(λ),λ) has derivative
  det DΦ/∂_1Φ_1 < 0 in λ and runs from h(y_1) at λ = 0 down to 0 at λ = 1. So Φ is a bijection onto U, and λ∘Φ^{−1} decreases in x_2.
  Given that, (b) ⟺ T_1'·h(1+h) ≥ h + D·h' on I. Indeed ρ = e^{−(1−λ)h}(c_0 + c_1λ) with c_0 = h + Dh' and c_0 + c_1 = hT_1', so
  d log ρ/dλ = h + c_1/(c_0 + c_1λ). This is ≥ h when c_1 ≥ 0; when c_1 < 0 it is smallest at λ = 1, where it equals h + c_1/(hT_1').
  Margins min_I[T_1'h(1+h) − h − Dh']: 0.370 (h = 0.3 + 1.2x_1), 0.317 (h = 0.3 + 2|x_1 − ½|), 0.641 (h = 1.4 − 4(x_1 − ½)²), all
  ≥ 0; −0.507 for the steep h = 0.1 + 2.5x_1, where (b) fails at x_1 = 1. `code_B/k2_check.py` confirms this on a 20001 × 401
  grid of (x_1,λ).
  In the first three cases μ(R_δ)/χ(1−s) = 0.954, 0.972, 0.990 (linear), 0.964, 0.978, 0.992 (V-shape) and 0.968, 0.981, 0.993
  (cap) for δ = 0.25, 0.5, 0.8 [numerical evaluation of a proved bound].
  (4) *Sharpness for μ = μ_1 ⊗ Exp(1)* [proved, given (a)]. R_δ itself satisfies (I2) along **all** Knothe rays, so under (a)
  and (b) we get sup{μ(B): B ⊂ U satisfies (I2) along the Knothe rays} = μ(R_δ) = 1 − μ(T^{(δ)}(C)). The extremal set for the
  plan's ray information is the complement of the Bourgain–Bobkov interpolant T^{(δ)}(C). Proof: the boundary ray from x_1
  meets R_δ exactly in λ ∈ (1−δ,1), by injectivity of Φ, so its initial pieces carry (λ'−1+δ)⁺ ≤ δλ'. Here
  T(x) − x = (T_1(x_1) − x_1, −h(x_1)) does not depend on x_2. So the ray from an interior point (x_1, h(x_1)+c) is the vertical
  translate by c of the boundary ray from x_1, and R_δ = {b < y_2 < γ(y_1)} is downward closed. Hence the translate meets R_δ
  only at parameters where the boundary ray does, i.e. inside (1−δ,1), and the same bound holds. ∎ `code_B/k2_extremal.py`
  confirms this on 400 × 61 rays per shape (worst ratio 1.000–1.001, which is the λ-grid resolution). For the steep h,
  R_δ is admissible but not optimal.
- **2D numerics** [numerical]. `code_B/knothe2d_lp.py` uses the exact Knothe map of μ = Unif(0,1) ⊗ Exp(1) for staircase
  supergraph cores (h constant on columns) and an LP over relaxed B with (I2) imposed along sampled rays. Rays start at points
  of each column (including both column edges, which face the B-region of the next column) and at up to 121 heights. Shapes
  tested: h linear, steep linear, V-shaped, concave cap, two-level, constant; δ ∈ {0.25, 0.5, 0.8} (`knothe_sweep_output.txt`).
  With edge rays every LP maximum for non-constant h is below χ(1−s): the largest is 0.994 (V-shape, δ = 0.8, against
  μ(R_δ)/χ(1−s) = 0.992). Constant h gives 1.000, the product case where R is sharp. The fibrewise extremizers exceed χ(1−s) by
  up to 14.1%. The LP optimizers are near-subgraphs
  close to R_δ of K2: for the V-shape the filled heights equal δh at the outer columns and drop below δh near the vertex, as
  γ = δh∘G^{−1} predicts. LP values rise slowly above μ(R_δ) under cell refinement at fixed ray density (V-shape, δ = 0.25: 0.960,
  0.974, 0.984 for 30, 40, 60 columns versus μ(R_δ)/χ(1−s) = 0.964), and fall with ray density (0.943 with 6+2 rays per column).
  For the shapes covered by K2 this drift is a discretization effect: finitely many rays leave room between them, and K2 bounds
  the continuum problem. Without edge rays or with sparse heights there were spurious "violations" up to 1.10. For the steep
  shape, which is outside K2, the LP gives 0.881 (δ = 0.25), above μ(R_δ)/χ(1−s) = 0.869 and below 1.
- **A single plan whose rays suffice in R^n: the L¹-optimal plan** [conditional on the hypotheses of Klartag's needle theorem,
  exactly as in [A] R5′]. Let μ be κ-concave on R^n satisfying those hypotheses (smooth positive density, so that μ is CD(0,N),
  N = 1/κ; a first moment). Let C be closed, μ(C) = s ∈ (0,1), and let T be the Monge plan μ_C → μ for the cost |x−y|, chosen
  monotone along each transport ray. Suppose (I2) holds along the transport segments of T. Then μ(A) ≥ φ(s).
  *Proof.* The function f := 1_C/s − 1 has ∫f dμ = 0, and μ_C − μ = fμ. So the transport rays of T are the needles of Klartag's
  decomposition for f [Kl, Thm 1.2]. That gives μ = ∫ μ_I dν(I) with κ-concave needle measures μ_I and ∫_I f dμ_I = 0, i.e.
  μ_I(C) = s for ν-a.e. needle I. Since f ≠ 0 everywhere, a.e. point lies on a nondegenerate needle. On I, T transports
  μ_I(·∩C)/s to μ_I monotonically, so it is the 1D plan of §2 for (μ_I, C∩I), and (I2) for T restricts to the 1D (I2) on I.
  Theorem R on I gives μ_I(A) ≥ φ(s); integrate over I. ∎ (On each needle all mass moves one way, so all gaps there are of type
  R or L, plus boundary gaps.) Compared with [A] P7(a): there the Knothe, Brenier and Monge plans coincide (horizontal rays),
  (H_T) fails, and (I2) suffices. This shows that in R^n the sharp form follows from the ray information of **one** global plan,
  the L¹-optimal one, modulo Klartag's hypotheses and the approximation steps listed in [A] R5′. Whether the Knothe plan (or
  the Brenier plan) has the same property is open.
- **Smallest missing lemma (n = 2, Knothe).** Proposition K2 without hypothesis (b): for κ-concave μ on K ⊂ R², a supergraph
  core C = {x_2 ≥ h(x_1)} and B ⊂ K∖C satisfying (I2) along all Knothe rays of μ_C → μ, show μ(B) ≤ χ(1−s). Without (b), (H_T)
  at boundary points no longer suffices (already in n = 1, [A] P7). The initial-piece constraints, including those on rays from
  interior points of C that end in U, must be used. In n = 1 this step is exactly P3, proved through the concave
  reparametrization L2. P3 on each boundary ray would suffice if the disintegration of μ|_U along the rays (densities ρ_{x_1})
  extended to a disintegration of μ along full lines through C with κ-concave conditional measures and core fraction ≥ s on
  each line. Then (1.1) and Lemma 1.1 sum as in §3.1. The needles of the L¹-optimal plan have exactly this property (K′); the
  Knothe rays do not in general (for Unif ⊗ Exp, ρ_{x_1} is log-concave in λ, but the extension and the core fraction are
  missing). So what is missing is a two-dimensional L2: a transfer of one-sided sparsity along the ray foliation Φ to a model
  in which the bathtub of Step 1 becomes monotone. Hypothesis (a) is a regularity assumption. Cores that are not supergraphs
  (several gaps per fibre) would then also need a 2D share inequality.

## 7. Numerics (`code_B/`, evidence only)

- `common.py` (measures by tabulated cdf, power means, core computation; vectorized core checked against the loop version, 0
  mismatches), `configs.py` (reproducible random κ-concave densities, κ ∈ {−1,−0.5,0,0.3,0.6,0.9}).
- `ray_lp2.py`, `t10_ray2.py`, `t11_ray2_random.py`: LP relaxation (b ∈ [0,1] on cells, cumulative B-length variables) of
  max μ(B) under (I2), using Lemma 2.2. The grid is uniform (3000–8000 cells) plus 1500–4000 equal-mass cells plus all endpoints
  and centres. Model checks: one boundary gap ratio 0.99999 (P3 sharp), one interior gap 0.97932, three components 0.91609,
  each identical under 4× refinement. Random search (seeds 1, 2; 150 configurations each; 2–6 gaps; κ-concave random and model
  densities): 0 violations, max ratio 0.99958 and 0.99996. Earlier coarse-grid "violations" with the general ray LP
  (`ray_lp.py`) decreased like 1/(grid size) (1.417 → 1.187 → 1.066 for Ny = 400 → 1000 → 2500) and disappeared with the
  reduced constraints: discretization.
- `pieces_R.py`, `t13_pieces.py`: the piece bounds of the proof of R. Over 800 random configurations (3798 pieces of all three
  types): max Σ_p W_pχ(w_p/W_p)/χ(1−s) = 1 + 5·10⁻¹⁵, min(W_p − w_p/(1−s)) = −9·10⁻¹⁵ (rounding), and the LP optimum never exceeds
  the piece sum.
- `pergap.py`, `t12_pergap.py`: with the wrong piece rule (P3 on (z,b) for type L gaps, i.e. overlapping pieces), sums exceed
  χ(1−s) by factors up to 3.8. The choice of pieces in §3.1 matters.
- `vt_greedy.py`, `t2_random.py`, `t3_inspect.py`: the VT class of §5.3 (grid greedy); `vt_exact.py`: the closed-form,
  30-digit evaluation of the example. `pt_lp.py`, `t4_lp_check.py`: the vacuity of §5.1 (the LP over piecewise-time plans
  returns μ(A)).
- `knothe2d_lp.py`, `t14_knothe_dense.py`, `t15_knothe_vshape.py`, `t16_knothe_sweep.py`: the 2D Knothe-ray LPs of §6
  (HiGHS interior point; ≤ 4·10⁵ variables). `k2_check.py`: the hypotheses (a), (b) of Proposition K2 and the value of its
  bound μ(R_δ) for four shapes of h; `k2_extremal.py`: (I2) for R_δ along all sampled Knothe rays.
- Precision: LP relaxations on grids, (I2) imposed at grid points; values are evidence, not proofs.

## 8. Novelty

**Searches done in this pass (2026-12-09)**, on top of the first-pass searches listed in `audit_hostile.md` §5.1:
- OpenAlex `filter=cites:` lists. BN 2008 (W2031568495): 20 citing works, titles screened; abstracts read for Lafi–Zvavitch 2025,
  Tsuji 2024 (EJP), Tsuji 2021 (AGMS), Marsiglietti–Melbourne 2023 and Fradelizi 2009. Bobkov 2007 (W2109336881): 73 citing works,
  titles screened; abstracts read for Alqasem–Aravinda–Marsiglietti 2026 and Fradelizi–Langharst–Liu–Marín Sola–Tang 2026.
  Bobkov 2003 ("Large deviations via transference plans") has an OpenAlex record (W7248391012) with no citing works.
- arXiv API: `abs:"dilation inequality"`, `abs:dilation AND abs:concave AND abs:transport`,
  `abs:dilation AND abs:Nazarov AND abs:Sodin`, `abs:"Borell lemma" AND abs:transport`, `au:Bobkov AND abs:dilation`,
  `abs:"dilation profile"`, `abs:Remez AND abs:log-concave AND abs:transport`. Hits checked: arXiv:2305.07268, 2004.12005,
  0807.0080, 1405.2961 (Bobkov–Melbourne, localization), 2104.04705, 2609.14832 (Gaussian convexification, unrelated).
- Bobkov's later papers on dilations: Bobkov–Nazarov 2008 [BN], Bobkov–Melbourne (Probab. Surveys 2016, arXiv:1405.2961:
  localization and dilation for hyperbolic measures). Both use localization, not a transport plan.

None of these works contains a proof of the sharp inequality through the rays of the monotone plan μ_{A_δ} → μ, a decomposition
of K∖A_δ by the centres of that plan, or the share inequality. The Bourgain–Bobkov scheme [Bob03, Bob07] uses (H_T) and loses a
constant. The sharp proofs ([NSV], [BN], [Fr], needles + rearrangement [Tsuji 2021]) orient the one-sided estimates by the
monotonicity of the density on each interval, plus a surgery and rearrangement for the exceptional interval.

**Verdicts.**
- KNOWN: the plan T (Bourgain–Bobkov, n = 1); the half-line transport step [BN Lemma 6.1]; the reduction to gaps [BN Lemma 4.2];
  P3 / L2 ([A], audited; L2 partly known through NSV's integration by parts).
- NEW AS FAR AS WE CAN TELL: Theorem R (the ray information (I2) of the single plan suffices); the decomposition of the gaps by
  the plan's centres with the share inequality (3.2)–(3.3), which makes the per-piece bounds add up linearly without
  superadditivity; Lemma 2.2; the information hierarchy (H_T) ⊊ (I2) ⊊ core property with the sharp form exactly at (I2); the
  variable-time obstruction V for one boundary gap; the observations of §6. In K′, Klartag's needles and their identification
  with the rays of the L¹-optimal plan are KNOWN; combining them with R into a one-plan statement is new as far as we can tell.
  In K2, the Jacobian estimate for Knothe maps at a fixed time is KNOWN [Bob07]. The comparison μ(B) ≤ μ(K∖T^{(δ)}(C)) by a
  bathtub along the boundary rays, which replaces BB's inclusion T^{(δ)}(C) ⊂ A and makes the scheme sharp under (a) and (b),
  is new as far as we can tell.
- Caveat: works indexed neither by OpenAlex nor by arXiv could be missed; MathSciNet and zbMATH were not available.

## 9. Remaining gaps
- V (§5.3) is a closed-form computation evaluated in 30-digit floating point (margin 0.068), not interval arithmetic, and the
  class VT is defined with the regularity stated there; a "soft" version (e.g. τ only measurable, with a different Jacobian
  estimate) is not covered.
- n ≥ 2: the missing lemma of §6 for the Knothe plan (K2 without (b)). The margins of the criteria of K2 in the examples are
  computed on a grid (they are ≥ 0.31, far from 0). For K′: the hypotheses of Klartag's theorem and the approximation steps
  (as in [A] R5′).
- Theorem R needs the usual audit (hostile + blind), in particular: Lemma 2.2 with accumulating gaps, the case analysis
  (Case L forces b ∈ C), the identities (3.2)–(3.3), and P3 on half-lines whose free end is a centre z ∈ K.
