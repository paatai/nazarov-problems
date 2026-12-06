# nazarov-q9 — blind reconstruction (level 1) of the additional statements D2, Rd, S34, SM, C51

Role: blind reconstructor, level 1 (only the hypotheses and the claimed conclusions were given).
Files read before Phase 1 was saved: `targets/ROLES.md` and `targets/nazarov-q9/constructor_A.md` (allowed). Not opened
before Phase 1 was saved: `paper/nazarov-q9/`, `NOTE.md`, `AUDIT.md`, `blind_reconstruction.md`,
`blind_reconstruction_F1.md`, `audit_hostile*.md`. Scratch code is in `/tmp/br_add/` and is not part of the repository;
numerics are evidence only and are not used in any proof.

# Phase 1 — independent reconstruction

## 0. Conventions and the one black box

- A(f,x,h) := (2h)^{−1}∫_{x−h}^{x+h} f, and M(x) := sup_{s>0} Σ_k A(f_k, x, λ_k s).
- C(K) := sup y·|{M > y}| / Σ_k‖f_k‖₁. The sup is over y > 0, positive sequences (λ_k), and nonnegative f_k ∈ L¹(R)
  with at most K of them nonzero and Σ‖f_k‖₁ > 0. (If C(K) is instead defined for the fixed sequence λ_k = 2^{−k},
  nothing below changes: only that sequence is used for C51.)
- **Nazarov's question, as read here.** For a given positive sequence (λ_k), is there C < ∞ with
  |{M > A}| ≤ (C/A) Σ_k ‖f_k‖₁ for all A > 0 and all nonnegative f_k? "The answer is negative for (λ_k)" means that
  no such C exists. A negative answer for one sequence also refutes every version with a constant independent of (λ_k).
- D_j(x), dens(E, I) = |E ∩ I|/|I|, the binary digits b_i(x), and 𝓕_j are as in constructor_A §1.
- For an integer q ≥ 1, d_i(x) ∈ {0,…,2^q−1} are the base-2^q digits of x ∈ [0,1), taken in the expansion that does not
  end in an infinite string of digits 2^q−1. D^{(q)}_j(x) := {x′ ∈ [0,1) : d_i(x′) = d_i(x) for i ≤ j}. This is the
  interval [k2^{−qj}, (k+1)2^{−qj}) that contains x, and it equals D_{qj}(x).
- **Construction W(m)** (constructor_A §3.1). For an integer m ≥ 1 there are positive integer weights w_1,…,w_D. Their
  total is T = T_m := Σ_i w_i, the labels are τ(y) := Σ_{i≤D} w_i b_i(y), and E_t := {y ∈ [0,1) : τ(y) = t} for
  0 ≤ t ≤ T. Put E_t := ∅ for t ∉ [0,T].
- 𝒮(y) := sup_{a∈Z} Σ_{j≥0} dens(E_{j−a}, D_j(y)).

**Black box BB** (constructor_A Lemma 3.3, used without re-proof, as the task allows). For integers 1 ≤ ℓ ≤ m,
construction W(m) satisfies |{y ∈ [0,1) : 𝒮(y) ≥ γℓ}| ≥ 1 − (1 − q₀^ℓ)^{⌊m/ℓ⌋}, with γ = 3·10⁻⁴ and q₀ = 1/450.

**Corollary BB′** [proved from BB]. For every v ≥ 0 and δ ∈ (0,1) there is m such that W(m) satisfies
|{y ∈ [0,1) : 𝒮(y) > v}| ≥ 1 − δ.
*Proof.* Put ℓ := ⌊v/γ⌋ + 1, so that γℓ > v. Since 0 < q₀^ℓ < 1 and ⌊m/ℓ⌋ → ∞ as m → ∞, some m ≥ ℓ has
(1 − q₀^ℓ)^{⌊m/ℓ⌋} ≤ δ. By BB, |{𝒮 > v}| ≥ |{𝒮 ≥ γℓ}| ≥ 1 − δ. ∎

Everything below other than BB is proved here.

## 1. Three lemmas: densities, a base-2^q copy, and a transfer with a ratio window

**Lemma 1.1 (densities)** [proved]. In W(m), put μ_j(y) := Σ_{i≤j} w_i b_i(y). Let π_j(z) := Pr[Σ_{j<i≤D} w_i β_i = z]
for i.i.d. fair bits β_i. Then for y ∈ [0,1) and t ∈ Z:
- dens(E_t, D_j(y)) = π_j(t − μ_j(y)) for 0 ≤ j ≤ D;
- dens(E_t, D_j(y)) = 1[τ(y) = t] for j ≥ D.

*Proof.* Under normalised Lebesgue measure on D_j(y), the digits b_1,…,b_j equal those of y, and b_{j+1}, b_{j+2}, …
are i.i.d. fair bits. So τ has the law of μ_j(y) + Σ_{j<i≤D} w_i β_i. For j ≥ D, τ is constant on
D_j(y) ⊂ D_D(y). ∎

**Base-2^q copy of W(m).** Fix q ≥ 1.
- c_i(x) := ⌊d_i(x)/2^{q−1}⌋ ∈ {0,1} is the leading bit of the i-th base-2^q digit.
- τ′(x) := Σ_{i≤D} w_i c_i(x), and E′_t := {x ∈ [0,1) : τ′(x) = t}.
- Each E′_t is a finite union of intervals [k2^{−qD}, (k+1)2^{−qD}), which are dyadic intervals, and (E′_t)_{0≤t≤T}
  partitions [0,1). For q = 1, E′_t = E_t.
- 𝒮′(x) := sup_{a∈Z} Σ_{j≥0} dens(E′_{j−a}, D^{(q)}_j(x)).

**Lemma 1.2 (same distribution)** [proved]. |{x ∈ [0,1) : 𝒮′(x) > v}| = |{y ∈ [0,1) : 𝒮(y) > v}| for every v ∈ R.

*Proof.*
- Under normalised Lebesgue measure on D^{(q)}_j(x), the digits d_1,…,d_j are fixed, and d_{j+1}, d_{j+2}, … are i.i.d.
  uniform on {0,…,2^q−1}. Hence c_{j+1}, c_{j+2}, … are i.i.d. fair bits, because each value of c is taken by exactly
  2^{q−1} digit values.
- As in Lemma 1.1, dens(E′_t, D^{(q)}_j(x)) = π_j(t − Σ_{i≤j} w_i c_i(x)) for j ≤ D, and = 1[τ′(x) = t] for j ≥ D.
- For β ∈ {0,1}^D put G_{j,t}(β) := π_j(t − Σ_{i≤j} w_iβ_i) for j ≤ D, and G_{j,t}(β) := 1[Σ_i w_iβ_i = t] for j ≥ D.
  The two definitions agree at j = D, because π_D = δ₀. Put Φ(β) := sup_a Σ_{j≥0} G_{j,j−a}(β).
- Then 𝒮′(x) = Φ(c_1(x),…,c_D(x)) and 𝒮(y) = Φ(b_1(y),…,b_D(y)) for every x and y.
- Under Lebesgue measure on [0,1), both (c_1,…,c_D) and (b_1,…,b_D) are uniformly distributed on {0,1}^D. So 𝒮′ and
  𝒮 have the same distribution. ∎

**Lemma 1.3 (transfer with a ratio window)** [proved]. Let q ≥ 1, θ ≥ 1, c > 0 and T ≥ 0. Let F_0,…,F_T ⊂ [0,1) be
measurable, and let k_0,…,k_T be pairwise distinct indices with c2^{−qt} ≤ λ_{k_t} ≤ θc2^{−qt} for 0 ≤ t ≤ T. Put
f_{k_t} := 1_{F_t} and f_k := 0 for every other k. Then for every x ∈ [0,1),
  M(x) ≥ (2θ)^{−1} sup_{a∈Z} Σ_{j≥0} dens(F_{j−a}, D^{(q)}_j(x)),  where F_t := ∅ for t ∉ [0,T].

*Proof.*
- Fix a ∈ Z and the dilation s := 2^{−qa}/c. For 0 ≤ t ≤ T put ℓ_t := 2^{−q(t+a)}; then r_t := λ_{k_t}s ∈ [ℓ_t, θℓ_t].
- Let t + a ≥ 0. The interval I := D^{(q)}_{t+a}(x) = [e, e + ℓ_t) contains x. So x − r_t ≤ x − ℓ_t < e and
  e + ℓ_t ≤ x + ℓ_t ≤ x + r_t, which gives I ⊂ (x − r_t, x + r_t).
- Hence A(1_{F_t}, x, r_t) ≥ |F_t ∩ I|/(2r_t) ≥ |F_t ∩ I|/(2θ|I|) = dens(F_t, I)/(2θ).
- The k_t are distinct and all other f_k vanish, so Σ_k A(f_k, x, λ_k s) = Σ_{t=0}^T A(1_{F_t}, x, r_t). Dropping the
  (nonnegative) terms with t + a < 0 and writing j = t + a,
  Σ_k A(f_k, x, λ_k s) ≥ (2θ)^{−1} Σ_{j≥0} dens(F_{j−a}, D^{(q)}_j(x)).
- M(x) is at least the left side. Take the supremum over a. ∎

For q = 1, θ = c = 1 and k_t = t, this is constructor_A's Lemma 1.1, M ≥ 𝒮/2.

*Numerical sanity check* (`/tmp/br_add/d2_check.py`, evidence only). For (q, D) = (1,6), (2,4), (3,3), (2,5) with
random weights, the exact distributions of 𝒮′ and 𝒮 coincide. With random λ_t ∈ [c2^{−qt}, θc2^{−qt}], at 300 random
(x, a) each, the inequality of Lemma 1.3 holds with margin ≥ 0.004.

## 2. Claim (D2) — [proved]

**Theorem D2.** Let (λ_k) be positive. Suppose there are an integer q ≥ 1 and θ ≥ 1 with the following property: for
arbitrarily large T there are c_T > 0 and pairwise distinct indices k_0,…,k_T with c_T2^{−qt} ≤ λ_{k_t} ≤ θc_T2^{−qt}
(0 ≤ t ≤ T). Then for every A > 0 there are nonnegative f_k, finitely many nonzero, with Σ_k‖f_k‖₁ = 1 and
|{M > A}| ≥ ½.

*Proof.*
1. By BB′ with v := 2θA and δ := ½, fix m such that W(m) has |{𝒮 > 2θA}| ≥ ½. Let T_m be its total weight.
2. By hypothesis there is T ≥ T_m with some c_T > 0 and distinct k_0,…,k_T satisfying the window for 0 ≤ t ≤ T. Keep
   only t ≤ T_m.
3. Put f_{k_t} := 1_{E′_t} for 0 ≤ t ≤ T_m, using the base-2^q copy of W(m), and f_k := 0 otherwise. These are finitely
   many nonnegative functions, and Σ_k‖f_k‖₁ = Σ_t |E′_t| = 1 because the E′_t partition [0,1).
4. Lemma 1.3 (with F_t = E′_t and c = c_T) gives M ≥ 𝒮′/(2θ) on [0,1). Lemma 1.2 gives
   |{𝒮′ > 2θA}| = |{𝒮 > 2θA}| ≥ ½.
5. Hence |{M > A}| ≥ |{x ∈ [0,1) : 𝒮′(x) > 2θA}| ≥ ½. ∎

**Consequences** [proved]. Let ϑ > 1, q := ⌈log₂ϑ⌉ ≥ 1 (so 2^q ≥ ϑ), ρ := q ln 2/ln ϑ ≥ 1, and θ := ϑ. Then
ϑ^{−ρt} = 2^{−qt}. Since ρ ≥ 1, ⌈ρ(t+1)⌉ ≥ ⌈ρt⌉ + 1, so t ↦ ⌈ρt⌉ is strictly increasing. Also ρt ≤ ⌈ρt⌉ < ρt + 1.
- (a) λ_k = ϑ^{−k}, k ≥ 1 (the cases k ≥ 0 and k ∈ Z are the same). Put k_t := 1 + ⌈ρt⌉, which are distinct. Then
  λ_{k_t} = ϑ^{−1−⌈ρt⌉} ∈ (ϑ^{−2}2^{−qt}, ϑ^{−1}2^{−qt}]. So c_T := ϑ^{−2} gives c_T2^{−qt} ≤ λ_{k_t} ≤ ϑc_T2^{−qt}
  for every T.
- (b) λ_k = ϑ^{k}, k ≥ 1. For a given T put K_T := 1 + ⌈ρT⌉ and k_t := K_T − ⌈ρt⌉ ∈ [1, K_T], which are distinct. Then
  λ_{k_t} = ϑ^{K_T}ϑ^{−⌈ρt⌉} ∈ (ϑ^{K_T−1}2^{−qt}, ϑ^{K_T}2^{−qt}]. So c_T := ϑ^{K_T−1} works, with θ = ϑ.
- (c) Negative answer. Suppose some C < ∞ satisfied |{M > A}| ≤ (C/A)Σ‖f_k‖₁ for one of these sequences. Take
  A > 2C in Theorem D2: then ½ ≤ |{M > A}| ≤ C/A < ½, a contradiction. So the answer to Nazarov's question is negative
  for λ_k = ϑ^{−k} and for λ_k = ϑ^{k}, for every ϑ > 1.

The hypothesis also covers λ_k = k (k_t = 2^{T−t}, c_T = 2^T, q = 1, θ = 1) and λ_k = 1/k (k_t = 2^t).

## 3. Claim (Rd) — [proved]

Setting: d ≥ 2.
- Cube average: A^□(f,x,h) := (2h)^{−d}∫_{x+(−h,h)^d} f.
- Ball average: A^○(f,x,h) := |B(x,h)|^{−1}∫_{B(x,h)} f.
- M_d(x) := sup_{s>0} Σ_k A_d(f_k, x, λ_k s), where A_d is either average.
- V_n is the volume of the unit ball of R^n.

**Theorem Rd.** Let (λ_k) satisfy the hypothesis of D2. This includes λ_k = 2^{−k} (q = 1, θ = c_T = 1, k_t = t) and
λ_k = ϑ^{±k}. Then for every A > 0 there are measurable sets F_k ⊂ R^d, finitely many nonempty and pairwise disjoint,
with Σ_k|F_k| = 1, such that with f_k = 1_{F_k} we have |{M_d > A}| ≥ ½. This holds for cubes and for balls.

*Proof.* Constants:
- cubes: σ := 1 and κ := 1/(2θ);
- balls: σ := 2 and κ := κ_d/θ, with κ_d := (V_{d−1}/(2V_d))(3/4)^{(d−1)/2} > 0.

*Step 1 (configuration).*
- By BB′ with v := A/κ and δ := ¼, take W(m) with |{𝒮 > A/κ}| ≥ ¾, and let E′_t be its base-2^q copy.
- Take T ≥ T_m, c_T and k_0,…,k_T from the hypothesis.
- Put N := 6σθ(d−1) and F_t := E′_t × [0,N)^{d−1}. Set f_{k_t} := 1_{F_t} for t ≤ T_m and f_k := 0 otherwise.
- The total measure is V := Σ_t|F_t| = N^{d−1}.

*Step 2 (pointwise bound).* Let x = (x_1, x′) with x_1 ∈ [0,1) and x′ ∈ [σθ, N − σθ]^{d−1}.
- Fix a ∈ Z and the dilation s := σ2^{−qa}/c_T. For 0 ≤ t ≤ T_m with t + a ≥ 0 put ℓ_t := 2^{−q(t+a)} ≤ 1 and
  I := D^{(q)}_{t+a}(x_1), so |I| = ℓ_t. Then r_t := λ_{k_t}s ∈ [σℓ_t, σθℓ_t], so r_t ≤ σθ.
- *Cubes.* Since r_t ≤ θ, x′ + (−r_t, r_t)^{d−1} ⊂ [0,N)^{d−1}. So
  A^□(1_{F_t}, x, r_t) = (2r_t)^{−1}|E′_t ∩ (x_1 − r_t, x_1 + r_t)|.
  Also I ⊂ (x_1 − r_t, x_1 + r_t), as in Lemma 1.3, because r_t ≥ ℓ_t. Hence
  A^□ ≥ |E′_t ∩ I|/(2θℓ_t) = κ·dens(E′_t, I).
- *Balls.* Every y ∈ B(x, r_t) has |y_i − x_i| < r_t ≤ 2θ, so B(x, r_t) ⊂ R × [0,N)^{d−1}.
  - Slicing, ∫_{B(x,r_t)} 1_{F_t} = ∫_{x_1−r_t}^{x_1+r_t} 1_{E′_t}(y_1) V_{d−1} (r_t² − (y_1 − x_1)²)^{(d−1)/2} dy_1.
  - Since ℓ_t ≤ r_t/2, the argument of Lemma 1.3 gives I ⊂ (x_1 − r_t/2, x_1 + r_t/2). There the slice factor is
    ≥ V_{d−1}(3/4)^{(d−1)/2} r_t^{d−1}.
  - Dividing by |B(x,r_t)| = V_d r_t^d and using r_t ≤ 2θℓ_t:
    A^○(1_{F_t}, x, r_t) ≥ (V_{d−1}/V_d)(3/4)^{(d−1)/2}|E′_t ∩ I|/r_t ≥ κ·dens(E′_t, I).
- Sum over these t and drop the other nonnegative terms:
  Σ_k A_d(f_k, x, λ_k s) ≥ κ Σ_{j≥0} dens(E′_{j−a}, D^{(q)}_j(x_1)).
- Taking the supremum over a gives M_d(x) ≥ κ 𝒮′(x_1).

*Step 3 (measure).*
- By Lemma 1.2, G := {x_1 ∈ [0,1) : 𝒮′(x_1) > A/κ} has |G| ≥ ¾.
- By Step 2, {M_d > A} ⊃ G × [σθ, N − σθ]^{d−1}.
- Its measure is ≥ ¾ (N − 2σθ)^{d−1} = ¾ (1 − 1/(3(d−1)))^{d−1} N^{d−1}. By Bernoulli's inequality this is
  ≥ ¾·⅔·V = V/2.

*Step 4 (normalisation).*
- Put Λ := V^{1/d} and F̃_k := Λ^{−1}F_k. Both averages satisfy A_d(1_{Λ^{−1}F}, x, h) = A_d(1_F, Λx, Λh): both the
  intersection and the window scale by Λ^{−d}.
- As s ranges over (0,∞), so does Λs. Hence M̃_d(x) = M_d(Λx).
- Therefore |{M̃_d > A}| = V^{−1}|{M_d > A}| ≥ ½, while Σ_k|F̃_k| = V^{−1}·V = 1.
- The F̃_k are pairwise disjoint, because the E′_t are. ∎

## 4. Claim (S34) — [proved]

**Theorem S34.** For every A > 0 there is a partition of [0,1) into finitely many sets E_t, each a finite union of
dyadic intervals, with the following property: with f_t = 1_{E_t} and λ_t = 2^{−t},
|{x ∈ [0,1) : M(x) > A}| ≥ ¾. The same holds with ¾ replaced by 1 − δ, for any δ ∈ (0,1).

*Proof.*
- BB′ with v := 2A and δ := ¼ (or any δ) gives W(m) with |{𝒮 > 2A}| ≥ ¾.
- Put f_t := 1_{E_t} and λ_t := 2^{−t} for 0 ≤ t ≤ T_m, and f := 0 for all other indices.
- Lemma 1.3 (q = 1, θ = c = 1, k_t = t) gives M ≥ 𝒮/2 on [0,1). So {x ∈ [0,1) : M(x) > A} ⊃ {𝒮 > 2A}, which has
  measure ≥ ¾.
- The E_t are finite unions of dyadic intervals of length 2^{−D} and partition [0,1). ∎

The proof uses BB at a smaller failure probability (larger m for the same ℓ), not Theorem A's ½ directly.

## 5. Claim (SM) — [proved, in the exact form without a shift]

**Definitions.**
- 𝒟 is the set of dyadic intervals [k2^{−q}, (k+1)2^{−q}) with q, k ∈ Z; such an interval has level q. For p ∈ R and
  j ∈ Z, D_j(p) is the element of 𝒟 of level j that contains p.
- A *labelled partition* of Q ∈ 𝒟 is a family E = (E_t)_{t∈Z} of pairwise disjoint measurable subsets of Q, only
  finitely many of them nonempty, with ⋃_t E_t = Q.
- For p ∈ Q: 𝒮_Q^E(p) := sup_{a∈Z} Σ_{j≥level(Q)} dens(E_{j−a}, D_j(p)). Note that the level of Q itself is included.
  For Q = [0,1) this is 𝒮.
- *Restriction:* for R ∈ 𝒟 with R ⊂ Q, E|_R := (E_t ∩ R)_t is a labelled partition of R.
- A class 𝒞 of pairs (Q, E) is *restriction-closed* if (Q,E) ∈ 𝒞 and R ⊂ Q dyadic imply (R, E|_R) ∈ 𝒞. Examples:
  - 𝒞_all, all pairs;
  - 𝒞_K, at most K nonempty labels;
  - 𝒞_dy, every E_t a finite union of dyadic intervals;
  - intersections of these.
- ω_𝒞(λ) := sup_{(Q,E)∈𝒞} |{p ∈ Q : 𝒮_Q^E(p) > λ}|/|Q| for λ ≥ 0, and ω := ω_{𝒞_all}, which is the ω of the claim.

**Theorem SM.** For every restriction-closed class 𝒞 and all λ, λ′ ≥ 0, ω_𝒞(λ + λ′) ≤ ω_𝒞(λ)·ω_𝒞(λ′). In particular
this holds for ω (the claim, exactly as stated) and for the K-label functions ω_K := ω_{𝒞_K}.

*Proof.* Fix (Q, E) ∈ 𝒞, write q := level(Q) and 𝒮 := 𝒮_Q^E.
- *Partial sums.* For J ≥ q let V_J(p) := sup_a Σ_{j=q}^{J} dens(E_{j−a}, D_j(p)), and V_{q−1} := 0.
  - V_J(p) depends only on D_J(p), since D_q(p), …, D_J(p) are the ancestors of D_J(p).
  - V_J is nondecreasing in J. Since the terms are nonnegative, 𝒮 = sup_a sup_J Σ_{j=q}^J = sup_J V_J.
  - In particular 𝒮 is measurable.
- *Stopping.* Fix λ ≥ 0. For p with 𝒮(p) > λ, let J*(p) := min{J ≥ q : V_J(p) > λ}; it exists because
  sup_J V_J(p) > λ. Let 𝒬 := {D_{J*(p)}(p) : 𝒮(p) > λ}.
  - If p′ ∈ D_{J*(p)}(p), then D_J(p′) = D_J(p) for q ≤ J ≤ J*(p). So V_J(p′) = V_J(p) for those J, and J*(p′) = J*(p).
  - Hence two members of 𝒬 are disjoint or equal: if they meet, one contains the other, and the previous point
    identifies them.
  - ⋃𝒬 = {𝒮 > λ}. Each p lies in its own D_{J*(p)}(p). Conversely, p′ ∈ D_{J*(p)}(p) gives
    𝒮(p′) ≥ V_{J*(p)}(p′) = V_{J*(p)}(p) > λ.
  - Therefore Σ_{R∈𝒬}|R| = |{𝒮 > λ}| ≤ ω_𝒞(λ)|Q|. 𝒬 is countable.
- *Key inequality: for R ∈ 𝒬 of level J and p′ ∈ R, 𝒮(p′) ≤ λ + 𝒮_R^{E|_R}(p′).* Fix a and split
  Σ_{j≥q} = Σ_{j=q}^{J−1} + Σ_{j≥J}.
  - The first part is ≤ V_{J−1}(p′) = V_{J−1}(p) ≤ λ, by minimality of J = J*(p). (If J = q it is the empty sum.)
  - For j ≥ J, D_j(p′) ⊂ R, so dens(E_{j−a}, D_j(p′)) = dens(E_{j−a} ∩ R, D_j(p′)). Hence the second part is
    ≤ 𝒮_R^{E|_R}(p′), which includes the level J = level(R).
  - Take the supremum over a.
- *Conclusion.* Let λ′ ≥ 0.
  - Then {𝒮 > λ + λ′} ⊂ {𝒮 > λ} = ⊔_{R∈𝒬} R.
  - On each R, {𝒮 > λ + λ′} ⊂ {𝒮_R^{E|_R} > λ′}. Since (R, E|_R) ∈ 𝒞, this set has measure ≤ ω_𝒞(λ′)|R|.
  - Summing, |{𝒮 > λ + λ′}| ≤ ω_𝒞(λ′) Σ_R|R| ≤ ω_𝒞(λ′) ω_𝒞(λ) |Q|.
  - Divide by |Q| and take the supremum over (Q, E) ∈ 𝒞. ∎

**Corollary SM′ (dichotomy)** [proved]. For a restriction-closed class 𝒞, exactly one of the following holds.
- (α) ω_𝒞(λ₁) < 1 for some λ₁ > 0. Then ω_𝒞(λ) ≤ ω_𝒞(λ₁)^{⌊λ/λ₁⌋} for λ ≥ 0, by induction and monotonicity. Hence
  sup_{(Q,E)∈𝒞} ⨍_Q 𝒮_Q^E ≤ ∫_0^∞ ω_𝒞 ≤ λ₁/(1 − ω_𝒞(λ₁)) < ∞.
- (β) ω_𝒞 ≡ 1 on [0, ∞).

**Status for the full class.** By BB′, for every λ ≥ 0 and every δ > 0 there is a labelled partition of [0,1) with
|{𝒮 > λ}| ≥ 1 − δ. So ω ≡ 1, alternative (β) holds, and the inequality of the claim is also trivially true (1 ≤ 1·1).
The a priori proof above is what carries content: it applies to restricted classes such as 𝒞_K, where ω_K is not ≡ 1.

**Comparison with the verified version W(s+1+t) ≤ W(s)W(t).** The shift +1 arises from splitting the diagonal sum
*after* the stopping level, using V_{J*} ≤ V_{J*−1} + 1 ≤ s + 1. Splitting *before* it uses V_{J*−1} ≤ s, and the
level J* is then absorbed in 𝒮_R, which counts the level of R. So the shift is unnecessary. The shift-free inequality
implies the shifted one, by monotonicity of ω. Both are correct.

*Numerical sanity check* (`/tmp/br_add/sm_check.py`, `sm_teeth.py`, evidence only).
- Setup: 180 random labelled partitions at depth D ≤ 8 (random, weighted-digit and blocky labels), with 𝒮 computed
  exactly, including the levels below the leaves.
- Result: over ≈ 1.7·10⁷ triples (λ, p, p′ ∈ D_{J*(p)}(p)), the maximum of 𝒮(p′) − λ − 𝒮_R(p′) is 0, never positive.
- Control: dropping level(R) from the remainder (that is, using 𝒮 relative to the children of R) gives 11330 violations
  out of 528164, with maximal excess 0.406. So the test is not vacuous, and including the level of R is essential.

## 6. Claim (C51) — [proved]

**Label count of W(m).** W(m) has m phases. Phase k has n_k = s_k² digits of weight 2s_k, with s_k = 1000·2^{2m−k}, and
the tail has L = (18s_1)² digits of weight 1.
- Number of digits ("depth"): D_m = Σ_k s_k² + L = (10⁶/3)(16^m − 4^m) + 81·10⁶·16^m.
- Total weight: T_m = 2Σ_k s_k³ + 324 s_1² = (2·10⁹/7)(64^m − 8^m) + 81·10⁶·16^m.
- **All T_m + 1 labels 0,…,T_m are used, each by a set of positive measure.**
  - τ = P + B, where P = Σ_k 2s_k N_k (N_k is the number of ones in phase k) and B ∈ {0,…,L} is the number of ones in
    the tail. Every digit pattern occurs on a dyadic interval of length 2^{−D}.
  - Raise N_m from 0 to n_m, then N_{m−1}, and so on. This walks P from 0 to T_m − L in steps 2s_k ≤ 2s_1 ≤ L.
  - So every integer z ∈ [0, T_m] equals p + B for some p on the walk and some B ∈ [0, L].
- **Size.** 2^{6m+28} < T_m + 1 < 2^{6m+29} for all m ≥ 1.
  - Upper: T_m < (16/7)s_1³ + s_1³ < 4s_1³ = 5·10⁸·64^m < 2^{29}·64^m, using 324 ≤ s_1.
  - Lower: for m ≥ 2, (2·10⁹/7)(1 − 8^{−m}) ≥ (2·10⁹/7)(63/64) > 2^{28}. For m = 1, T_1 + 1 = 17 296 000 001 > 2^{34}.
  - Exact integers for m ≤ 12 (`/tmp/br_add/c51_check.py`) confirm the closed forms and both bounds;
    log₂(T_m + 1) ≈ 6m + 28.09.

**Theorem C51.** C(K) ≥ 6.1·10⁻⁶ ln ln K − 10⁻⁴ for every integer K ≥ 2.

*Proof.* Let ψ(K) := 6.1·10⁻⁶ ln ln K − 10⁻⁴ and m(K) := max{m ∈ Z : 2^{6m+29} ≤ K}.

*Case 1: m(K) < 450² = 202500.*
- Then log₂K < 6(m(K) + 1) + 29 ≤ 1 215 029, so ln ln K < ln(1 215 029·ln 2) < 13.644.
- Hence ψ(K) < 6.1·10⁻⁶·13.644 − 10⁻⁴ < 0 ≤ C(K).

*Case 2: m := m(K) ≥ 202500.*
- log₂K ≥ 6m + 29 ≥ 245 and m ≥ (log₂K − 35)/6 ≥ log₂K/7. So ln m ≥ ln ln K − ln(7 ln 2) ≥ ln ln K − 1.58.
- Put ℓ := ⌊ln m/(2 ln 450)⌋. Then 1 ≤ ℓ ≤ m, and q₀^ℓ = 450^{−ℓ} ≥ m^{−1/2}.
- Since m/ℓ ≥ 1, ⌊m/ℓ⌋ ≥ m/(2ℓ). So q₀^ℓ⌊m/ℓ⌋ ≥ √m/(2ℓ) ≥ √m·ln 450/ln m ≥ ln 450 > ln 2, using √m ≥ ln m for m ≥ 1.
- Hence (1 − q₀^ℓ)^{⌊m/ℓ⌋} ≤ exp(−q₀^ℓ⌊m/ℓ⌋) < ½, and by BB, |{𝒮 ≥ γℓ}| > ½ for W(m).
- Take f_t := 1_{E_t} and λ_t := 2^{−t} for 0 ≤ t ≤ T_m. This uses T_m + 1 ≤ 2^{6m+29} ≤ K nonzero functions, with
  Σ‖f_t‖₁ = 1.
- Lemma 1.3 (q = 1, θ = 1) gives M ≥ 𝒮/2 ≥ γℓ/2 on a set of measure > ½. So for every y < γℓ/2, C(K) ≥ y·½.
  Letting y ↑ γℓ/2 gives C(K) ≥ γℓ/4.
- With ℓ ≥ ln m/(2 ln 450) − 1 and 2 ln 450 = 12.21849… < 12.2185:
  γℓ/4 ≥ 7.5·10⁻⁵(ln m/12.2185 − 1) ≥ 7.5·10⁻⁵((ln ln K − 1.58)/12.2185 − 1)
  ≥ 6.138·10⁻⁶ ln ln K − 8.47·10⁻⁵ ≥ ψ(K). The last step uses ln ln K > 0. ∎

Remarks.
- The bound is vacuous (ψ < 0) unless ln ln K > 16.39, that is, log₂K > 1.9·10⁷.
- The construction becomes active (ℓ ≥ 1) only from log₂K ≈ 1.2·10⁶ on.
- C(K) ≥ C(1) = C_HL ≥ 1 trivially. So the content of C51 starts only at ln ln K > (1 + 10⁻⁴)/(6.1·10⁻⁶) ≈ 1.64·10⁵.

## 7. Phase 1 summary

| claim | Phase 1 tag | uses |
|---|---|---|
| D2 | [proved] | BB, Lemmas 1.2 and 1.3 (base-2^q copy, window θ) |
| Rd | [proved] (cubes and balls, any (λ_k) as in D2) | BB, Lemmas 1.2 and 1.3 |
| S34 | [proved] (any proportion 1 − δ) | BB, Lemma 1.3 |
| SM | [proved] in the exact form ω(λ+λ′) ≤ ω(λ)ω(λ′), a priori, for every restriction-closed class; for the full class also trivially, since ω ≡ 1 by BB | nothing (a priori part); BB (ω ≡ 1) |
| C51 | [proved] for all K ≥ 2; W(m) uses exactly T_m + 1 ∈ (2^{6m+28}, 2^{6m+29}) labels | BB, its constants γ and q₀, the label count |

Phase 1 saved before any forbidden file was opened.
