Curated by Paata Ivanisvili

# Blind reconstruction A — target `ns09-lower-tail` (problem N095, lower tails at the volume speed)

Role: blind reconstructor A, **level 1** (hypotheses and claimed conclusions only, from `blind_statements_A.md`).
Read: `targets/ROLES.md`, `blind_statements_A.md`, the problem sheet `problems/N095-*/problem.tex`, and third-party literature
(kept in /tmp). No other file of this target, no other target folder, no paper folder, no planning notes were opened.
Started 2026-12-21 08:06 PT. Writing started 08:47 PT.

Verdicts (details in Section 9):
- Z1, Z2(a)–(d), Z3, Z4 and Z5(a): VALID.
- Z5(b): VALID, unconditionally.
- Z6: VALID, with the list of what is not given.
- Z7: Z1, Z3 (m ≥ 2), Z4 and Z5(b) are NEW AS FAR AS WE CAN TELL. Z3 for m = 1 and special cases of Z5(b) are KNOWN.

Items marked **NEW** go beyond the claims as stated.

---------------------------------------------------------------------------------------------------------------------------

## 0. Conventions and imported results (with their exact hypotheses)

Throughout, F is a centred stationary Gaussian field on ℝ^m with continuous paths, covariance K(x) = ∫ e^{iλ·x} dρ(λ),
σ² := K(0) = ρ(ℝ^m). We regard F as a random element of the Polish space E := C(ℝ^m) (topology of uniform convergence on
compacts); its law μ_F is a centred Gaussian Radon measure on E (every continuous linear functional on E is integration against a
compactly supported signed measure, and ∫F dσ is an a.s. limit of Riemann sums, hence centred Gaussian).
Q_k := k + [0,1]^m (k ∈ ℤ^m) are the closed unit lattice cubes, Λ_t := (−t/2, t/2)^m, B(x,r) are open Euclidean balls,
ω_m := |B(0,1)|, Φ is the standard normal distribution function. For S (bounded, open, convex, 0 ∈ S) put
r_S := sup{r : B(0,r) ⊂ S} > 0 and D_S := sup{|x| : x ∈ S} < ∞.

**(I1) Cameron–Martin space.** The Cameron–Martin space of μ_F is the reproducing-kernel Hilbert space of K with the same
norm, i.e. the space H of the brief. (For a Radon Gaussian measure γ on a locally convex space X, H(γ) = {h : |h|_H < ∞},
|h|_H = sup{l(h) : l ∈ X*, ∫l² dγ ≤ 1} [Bogachev, *Gaussian Measures*, §2.4]. For X = C(ℝ^m), l(u) = ∫u dσ with σ a compactly
supported signed measure, ∫l² dμ_F = ∫∫K(x−y)dσ(x)dσ(y), and the supremum over σ — already over finite combinations of Dirac
masses — is the RKHS norm by the reproducing property.) Elements of H are continuous (indeed h_g is continuous since g ∈ L¹(ρ)).

**(I2) Cameron–Martin theorem** [Bogachev, *Gaussian Measures*, §2.4 (Cameron–Martin formula)]: for h ∈ H the law of F + h is
equivalent to the law of F, with density exp(ξ_h − ‖h‖²_H/2), where ξ_h is a centred Gaussian random variable (a measurable
linear functional of F) with E ξ_h² = ‖h‖²_H. Consequences used below, for Borel B ⊂ E:
 - (I2a) P(F ∈ B) ≥ P(F + h ∈ B)² e^{−‖h‖²_H}. Proof: P(F+h ∈ B) = E[1_B(F) e^{ξ_h − ‖h‖²/2}] ≤ P(F∈B)^{1/2}
   (E e^{2ξ_h − ‖h‖²})^{1/2} = P(F∈B)^{1/2} e^{‖h‖²/2} (Cauchy–Schwarz).
 - (I2b) if B = −B, then P(F + h ∈ B) ≥ e^{−‖h‖²_H/2} P(F ∈ B). Proof: P(F+h∈B) = E[1_B(F)e^{ξ_h−‖h‖²/2}] =
   E[1_B(F)e^{−ξ_h−‖h‖²/2}] (symmetry F ↦ −F, ξ_h odd); average the two and use cosh ≥ 1.

**(I3) Gaussian isoperimetry** (Sudakov–Tsirelson 1974, Borell 1975 *Invent. Math.* 30; Bogachev Thm. 4.3.3; Ledoux,
*Isoperimetry and Gaussian analysis*, 1996). (a) Finite dimension: for the standard Gaussian measure γ_D on ℝ^D, every Borel
A ⊂ ℝ^D and r ≥ 0, γ_D({x : dist(x,A) < r}) ≥ Φ(Φ^{−1}(γ_D(A)) + r). (b) Infinite dimension, in the form used: if μ is a
centred Gaussian Radon measure on a separable Fréchet space with Cameron–Martin space H and unit ball B_H, and A, B are Borel
sets with A + rB_H ⊂ B, then μ(B) ≥ Φ(Φ^{−1}(μ(A)) + r) (Borell's theorem with inner measure).
*Self-contained reduction of (b) to (a)*, for the reader who wants it: write F = Σ_k ξ_k e_k with (e_k) an orthonormal basis of
H and ξ_k i.i.d. N(0,1) (the series converges a.s. uniformly on compacts for a Gaussian process with continuous paths, Itô–Nisio;
the convergence set is invariant under changes of finitely many ξ_k). For the tail σ-field 𝒯_n = σ(ξ_{n+1}, ξ_{n+2}, …) and a
fixed tail, the section of B in (ξ_1,…,ξ_n) contains the open r-neighbourhood of the section of A (a shift y ∈ ℝ^n, |y| < r, is the
H-shift Σ_{k≤n} y_k e_k of norm < r), so by (a) P(B | 𝒯_n) ≥ Ψ_r(P(A | 𝒯_n)), Ψ_r(p) := Φ(Φ^{−1}(p) + r). By reverse martingale
convergence and Kolmogorov's 0–1 law, P(A | 𝒯_n) → P(A) a.s.; Ψ_r is continuous and bounded on [0,1]; take expectations.
We use (I3) through the elementary bound 1 − Φ(y) ≤ e^{−y²/2} (y ≥ 0).

**(I4) Borell–TIS** [Adler–Taylor, *Random Fields and Geometry*, Thm. 2.1.1]: if X is a centred Gaussian process a.s. bounded on
T, then E sup_T X < ∞ and P(sup_T X − E sup_T X > s) ≤ exp(−s²/(2σ_T²)), σ_T² = sup_T Var X_t.

**(I5) Regularity from the spectral measure.** If ∫|λ|^{2+2α} dρ < ∞ for some α ∈ (0,1], then F has a version that is C¹ with
locally α′-Hölder gradient for every α′ < α. Proof: the mean-square gradient DF(x) = ∫iλ e^{iλ·x}dZ(λ) exists and
E|DF(x) − DF(y)|² = ∫|λ|²|e^{iλ·x} − e^{iλ·y}|² dρ ≤ ∫|λ|² min(4, |λ|²|x−y|²) dρ ≤ 4|x−y|^{2α}∫|λ|^{2+2α}dρ
(min(a,b) ≤ a^{1−α}b^α); by Gaussianity all moments are controlled, so Kolmogorov–Chentsov gives a version G of DF that is
locally α′-Hölder; F̃(x) := F(0) + ∫_0^1 G(sx)·x ds is a.s. equal to F(x) for each x (mean-square calculus), hence, both being
continuous, F̃ = F a.s.; line integrals of G over rational closed polygons vanish a.s., hence all vanish by continuity, so G = ∇F̃.
If moreover (ρ1) holds and paths are C², the derivatives of order ≤ 2 are Gaussian and coincide with the mean-square ones.

**(I6) Non-degeneracy.** By symmetry of ρ, all odd mixed moments of ρ vanish, so for each x: ∇F(x) is independent of
(F(x), ∇²F(x)) whenever these exist; Var F(x) = σ²; Cov ∇F(x) = M_2 := ∫λλ^T dρ, which is positive definite iff (ρ3) holds.
Hence under (ρ3) the vector (F(x), ∇F(x)) has a density bounded by a constant p_* independent of x (and of any deterministic
mean).

**(I7) Bulinskaya-type lemma** (own proof; NS16 Lemma 6 is a version under (ρ1)). *Let u = F + h, where h is a deterministic C¹
function with ∇h locally α′-Hölder, F is C¹ with ∇F locally α′-Hölder a.s., α′ > (m−1)/(m+1), and (ρ3) holds. Then a.s. there is no x with u(x) = 0 and ∇u(x) = 0.*
Proof. Fix a closed unit cube Q and K := Q + B̄(0,1). Let L be the α′-Hölder constant of ∇u on K (a.s. finite). Split Q into
n^m closed subcubes q of side 1/n with centres x_q, s := √m/(2n). If u(x) = 0, ∇u(x) = 0 for some x ∈ q, then
|∇u(x_q)| ≤ L s^{α′} and, by the mean value theorem, |u(x_q)| = |(∇u(ξ) − ∇u(x))·(x_q − x)| ≤ L s^{1+α′}. Hence, for every
L_0, P(∃x ∈ Q : u = 0, ∇u = 0, L ≤ L_0) ≤ Σ_q P(|u(x_q)| ≤ L_0 s^{1+α′}, |∇u(x_q)| ≤ L_0 s^{α′}) ≤ n^m p_* · 2L_0 s^{1+α′}
· ω_m (L_0 s^{α′})^m = C(L_0, m) n^{m − 1 − α′ − mα′} → 0, because (m+1)α′ + 1 > m. Let L_0 → ∞, then cover ℝ^m by countably many
cubes. ∎
Under (ρ1′) (α > m/(m+1) > (m−1)/(m+1)) we may take α′ ∈ ((m−1)/(m+1), α); under C² paths, α′ = 1.

**(I8) Topological lemma** (own). *Let Z ⊂ ℝ^m be closed, Q ⊂ ℝ^m bounded open, and Γ_1,…,Γ_k distinct connected components of
Z with Γ_i ⊂ Q. Fix a grid c + 2^{−n}ℤ^m. Then for all large n there are pairwise disjoint open sets V_1,…,V_k, each the interior
of a finite union of closed grid cubes, with Γ_i ⊂ V_i, V̄_i ⊂ Q and ∂V_i ∩ Z = ∅. Conversely, if such V_1,…,V_k exist with
V_i ∩ Z ≠ ∅, then Z has at least k distinct components contained in Q.*
Proof. Z′ := Z ∩ Q̄ is compact and each Γ_i is a component of Z′. In a compact Hausdorff space components equal
quasi-components, so for i ≠ j there is a clopen subset of Z′ containing Γ_i and missing Γ_j; since the clopen sets containing Γ_i
intersect to Γ_i and Γ_i ∩ ∂Q = ∅, compactness of Z′ ∩ ∂Q gives a clopen set containing Γ_i and missing ∂Q. Intersecting,
there are clopen C_i ⊃ Γ_i with C_i ∩ ∂Q = ∅ and C_i ∩ Γ_j = ∅ (j ≠ i). Put A_i := C_i ∖ ∪_{j≠i} C_j ⊃ Γ_i: these are pairwise
disjoint compact subsets of Q, and B := Z′ ∖ ∪_i A_i is compact. Let d > 0 be smaller than all mutual distances between
A_1,…,A_k, B and than dist(A_i, ℝ^m ∖ Q); take 2^{−n}√m < d/3 and V_i := interior of the union of the closed grid cubes meeting
A_i. Then A_i ⊂ V_i, V̄_i lies in the closed d/3-neighbourhood of A_i (so V̄_i ⊂ Q and the V̄_i are disjoint), and a point of
∂V_i lies in Q, is not in A_i (since A_i ⊂ V_i and V_i is open) and is at distance > d/3 from every A_j (j ≠ i)
and from B, hence not in Z. Conversely, for x_i ∈ V_i ∩ Z, the component of Z through x_i is connected, meets V_i and misses
∂V_i, hence lies in V_i ⊂ Q; disjointness of the V_i makes these components distinct. ∎

**(I9) Measurability.** *For a bounded open U ⊂ ℝ^m and ℓ ∈ ℝ, u ↦ N(u − ℓ; U) is a Borel map E → {0,1,…,∞}.*
By (I8), {N(u−ℓ; U) ≥ k} is the union, over the countably many k-tuples (V_1,…,V_k) of interiors of finite unions of closed
dyadic cubes with pairwise disjoint closures V̄_i ⊂ U, of the sets {min_{∂V_i}|u − ℓ| > 0 ∀i} ∩ {∃x ∈ V_i : u(x) = ℓ ∀i}; the
first is open in E, the second is a countable union of closed sets {min_{K_j}|u−ℓ| = 0} (K_j compact, K_j ↑ V_i). The same proof
works on 𝕊^m (with a countable base of finite unions of small closed geodesic cubes of a fixed chart atlas) and for N^{robust} below.

**(I10) Robust domains and robust counts** (own; the mechanism is the "stable components" of NS09). Let 𝒢 be the countable family
of connected components of interiors of finite unions of closed dyadic cubes, and for a cube Q with centre c_Q let 𝒢_Q := c_Q + 𝒢.
For u ∈ E, ℓ ∈ ℝ, a > 0 and an open cube Q let X_a(u; Q) (the level ℓ is suppressed) be the supremum of k such that there are
pairwise disjoint G_1, …, G_k ∈ 𝒢_Q with Ḡ_i ⊂ Q and, for each i,
   min_{∂G_i}|u − ℓ| > 2a,   u(y) − ℓ > 2a for some y ∈ G_i,   u(y′) − ℓ < −2a for some y′ ∈ G_i.
Each condition is open in E, so {X_a(·;Q) ≥ k} is open; X_a is Borel, non-increasing in a, and X_a(u(·+v); Q) = X_a(u; Q+v).
 - **(R1) Perturbation.** If h ∈ C(Q̄) and sup_{Q̄}|h| < a, then N(u + h − ℓ; Q) ≥ X_a(u; Q).
   Proof: on G_i, u + h − ℓ takes a value > a and a value < −a, and G_i is connected (open, so path-connected), so it vanishes at
   some z_i ∈ G_i; |u + h − ℓ| > a on ∂G_i, so the component of Z(u+h−ℓ) through z_i meets G_i and misses ∂G_i, hence lies in
   G_i ⊂ Q. Disjoint G_i give distinct components. ∎
 - **(R2) Monotone limit.** If u ∈ C¹ and there is no x with u(x) = ℓ and ∇u(x) = 0, then for every finite k ≤ N(u − ℓ; Q) we have
   X_a(u; Q) ≥ k for all small a > 0. Proof: take k components Γ_i ⊂ Q of Z(u − ℓ) and V_i from (I8) (grid c_Q + 2^{−n}ℤ^m); let
   G_i be the component of V_i containing Γ_i, so G_i ∈ 𝒢_Q, Ḡ_i ⊂ Q, ∂G_i ⊂ ∂V_i, hence min_{∂G_i}|u−ℓ| > 0. At z_i ∈ Γ_i,
   ∇u(z_i) ≠ 0, so u − ℓ takes both signs in G_i. Take 2a below all these finitely many positive numbers. ∎
 - **(R3) Lower semicontinuity.** If sup_{Q̄}|u − v| < a then X_a(v; Q) ≥ X_{2a}(u; Q) (from the definition).
 - (R1) and (R2) hold verbatim for any bounded open set U in place of the cube Q (robust domains: connected open G with Ḡ ⊂ U and
   the three sign conditions); in particular, if u ∈ C¹ has no point with u = ℓ, ∇u = 0, then N(u − ℓ − s; U) ≥ min(k, N(u−ℓ;U))
   for every finite k and all |s| small enough (depending on u and k).

**(I11) Reverse Markov inequality.** If 0 ≤ Y ≤ B a.s. and b < B then P(Y ≥ b) ≥ (EY − b)/(B − b).

**(I12) Lattice cubes inside RS.** For t > 0 let J_R := {j ∈ ℤ^m : tj + Λ̄_t ⊂ RS}. Then
#J_R ≥ (1 − t√m/(R r_S))^m vol(RS)/t^m for R ≥ t√m/r_S. Proof: if λ := 1 − t√m/(R r_S) > 0, then λRS + B̄(0, t√m) ⊂ RS
(x + y = λ(x/λ) + (1−λ)(y/(1−λ)) with x/λ ∈ RS and y/(1−λ) ∈ B̄(0, Rr_S) ⊂ R S̄, and λa + (1−λ)b ∈ RS whenever a ∈ RS, b ∈ R S̄,
by convexity); every closed lattice cube meeting λRS has diameter t√m and so lies in RS; these cubes cover λRS. ∎

**(I13) Components versus critical points** (own). *If U is open and convex, u ∈ C¹(ℝ^m) and 0 is a regular value of u, then
N(u; U) ≤ #{x ∈ U : ∇u(x) = 0}.* Each component Γ ⊂ U of Z(u) is a compact connected C¹ hypersurface; by Jordan–Brouwer
separation ℝ^m ∖ Γ has exactly two components, the bounded one int(Γ) lying in conv(Γ) ⊂ U (a point outside conv(Γ) escapes to
infinity along a ray avoiding conv(Γ)). Z(u) ∖ Γ is closed and at positive distance from Γ, so the inner collar of Γ lies in one
component D_Γ of int(Γ) ∖ Z(u); u has constant sign on D_Γ and vanishes on ∂D_Γ ⊂ Z(u), so |u| has an interior maximum on D_Γ, a
critical point x_Γ ∈ D_Γ ⊂ U. If D_Γ = D_{Γ′} with Γ ≠ Γ′, then Γ′ ⊂ int Γ or Γ′ ⊂ ext Γ; in each case one of Γ, Γ′ lies in the
exterior of the other, and D̄_Γ ⊂ int Γ ∪ Γ cannot meet it — contradiction. So Γ ↦ D_Γ is injective and the x_Γ are distinct. ∎

---------------------------------------------------------------------------------------------------------------------------

## 1. Z1 (the criterion) — VALID

Hypotheses: (CM), (ρ1′) with α ∈ (m/(m+1), 1], (ρ3). By (I5) we fix the version of F that is C¹ with locally α′-Hölder gradient,
α′ ∈ (m/(m+1), α); by (I6), (I7) a.s. no point has F = ℓ and ∇F = 0, for each fixed ℓ.

### 1.1 Measurability and the limit
N_S(R; F − ℓ) = N(F − ℓ; RS) is a random variable by (I9). For the limit: by (I9) and stationarity of μ_F,
E N(F − ℓ; v + Λ_t) = E N(F − ℓ; Λ_t) =: a(t) ∈ [0, ∞] for every v. For t′ ≥ t the cube Λ_{t′} contains k^m := ⌊t′/t⌋^m pairwise
disjoint translates of Λ_t, and components contained in disjoint open subcubes are distinct components contained in Λ_{t′}, so
a(t′) ≥ ⌊t′/t⌋^m a(t). Hence liminf_{t′→∞} t′^{−m} a(t′) ≥ t^{−m} a(t) for every t, so lim_{t→∞} t^{−m}a(t) exists in [0, ∞] and
equals sup_t t^{−m} a(t) = ν(ℓ). ∎

### 1.2 The lower tail
Fix ℓ and κ < ν(ℓ). If κ ≤ 0 there is nothing to prove (N ≥ 0 and the event is empty). Let κ > 0 and δ > 0 with κ + 3δ < ν(ℓ).

*Step 1 (choice of t, M, a; depends only on κ, ℓ, F).* Choose t ≥ 2 with t^{−m} E N(F − ℓ; Λ_t) > κ + 3δ (possible since ν(ℓ) is a
supremum; this also covers E N = ∞). By monotone convergence choose M ∈ ℕ with t^{−m} E min(M, N(F − ℓ; Λ_t)) > κ + 3δ. By (R2)
and the Bulinskaya lemma, a.s. liminf_{a↓0} min(M, X_a(F; Λ_t)) ≥ min(M, N(F − ℓ; Λ_t)); X_a is monotone in a, so by monotone
convergence choose a > 0 with
   p_t := t^{−m} E min(M, X_a(F; Λ_t)) > κ + 2δ.

*Step 2 (positive probability of a good configuration; no mixing used).* Let Q_j := tj + Λ_t, j ∈ J_R (I12), and
   Y(u) := Σ_{j∈J_R} min(M, X_a(u; Q_j)),   A := {u ∈ E : Y(u) ≥ (κ + δ) t^m #J_R}.
By stationarity E Y(F) = #J_R t^m p_t, and 0 ≤ Y ≤ M #J_R. By (I11),
   P(F ∈ A) ≥ (p_t − κ − δ) t^m / (M − (κ+δ)t^m) ≥ c_1 := δ t^m / M > 0
(note p_t t^m ≤ M, so M > (κ+δ)t^m). c_1 depends only on (κ, ℓ, F) — not on R or S.

*Step 3 (deterministic: a Cameron–Martin shift spoils few cubes).* Let u ∈ A and h ∈ H with ‖h‖_H ≤ r. Call j bad if
sup_{Q̄_j}|h| ≥ a. A closed cube Q̄_j is covered by the unit cubes Q_k meeting it, and a unit cube meets at most 3^m of the cubes
Q̄_j (t ≥ 2), so by (CM)
   #{bad j} ≤ 3^m #{k : sup_{Q_k}|h| ≥ a} ≤ 3^m a^{−2} Σ_k sup_{Q_k}|h|² ≤ 3^m C_CM r²/a².
For good j, (R1) gives N(u + h − ℓ; Q_j) ≥ X_a(u; Q_j) ≥ min(M, X_a(u; Q_j)). The Q_j are disjoint open subsets of RS, so
   N(u + h − ℓ; RS) ≥ Σ_{j good} min(M, X_a(u; Q_j)) ≥ Y(u) − M 3^m C_CM r²/a² ≥ (κ+δ)t^m #J_R − M 3^m C_CM r²/a².
Put r² := η vol(RS) with η := δ a²/(2·3^m M C_CM). By (I12), for R ≥ R_1(t, S, κ, δ) we have (κ+δ) t^m #J_R ≥ (κ + δ/2)vol(RS),
so N(u + h − ℓ; RS) ≥ κ vol(RS). Thus A + rB_H ⊂ B := {u : N(u − ℓ; RS) ≥ κ vol(RS)} (Borel by (I9)).

*Step 4 (isoperimetry).* By (I3b),
   P{N_S(R; F − ℓ) < κ vol(RS)} = 1 − μ_F(B) ≤ 1 − Φ(Φ^{−1}(c_1) + r) ≤ exp(−(r + Φ^{−1}(c_1))²/2) ≤ exp(−r²/8) = e^{−(η/8) vol(RS)}
as soon as r ≥ 2|Φ^{−1}(c_1)|, i.e. vol(RS) ≥ 4Φ^{−1}(c_1)²/η. Hence the claim holds with c := η/8, which depends only on
(κ, ℓ, F) (through δ, t, M, a, C_CM), and with R_0 depending in addition on S (through R_1 and the volume condition). ∎

### 1.3 The identification ν(0) = ν_NS
NS16, Theorem 1 (arXiv v1 p. 3; hypotheses (ρ1) ∫|λ|⁴dρ < ∞, (ρ2) no atoms, (ρ3) — checked: they are the assumptions of this
sentence of Z1; (ρ2) is also implied by (CM) through Z2(c)) states that for **every** bounded open convex S ∋ 0,
E N_S(R; F)/vol S(R) → ν_NS, where N_S counts the components of Z(F) contained in the open set S(R) = RS. Taking S = Λ_1, so that
S(t) = Λ_t, gives t^{−m} E N(F; Λ_t) → ν_NS, and by 1.1 the same limit is ν(0). ∎

### 1.4 Remarks
- **NEW (weakening of (ρ1′)).** The proof uses (ρ1′) only through (I5) and the qualitative Bulinskaya lemma (I7), which need
  α > (m−1)/(m+1) instead of α > m/(m+1); for m = 1 any α > 0 suffices. (The threshold m/(m+1) is what the *quantitative*
  statement "no point with |F − ℓ| ≤ μ and |∇F| ≤ μ, with probability close to 1" needs by the same covering count, which
  suggests the written proof uses quantitative stability; the robust domains of (I10) avoid it.)
- **NEW (κ above a finite mean is allowed).** ν(ℓ) = +∞ is allowed, and the argument never uses E N < ∞.
- No decay of correlations and no ergodicity is used: the only probabilistic inputs are stationarity (equal means of the cube
  variables), the reverse Markov inequality, (CM) and isoperimetry. It is a variant of the lower-deviation half of NS09, Part II
  (checked in arXiv:0706.2409, §1 and Claim 2.11): there, N is shown to be uniformly lower continuous with respect to the
  L²(𝕊²)-norm outside an exceptional set of exponentially small measure (this is where the Helmholtz equation and the
  Bernstein-type bounds for spherical harmonics enter), and Gaussian isoperimetry on ℋ_n ≅ ℝ^{2n+1} is applied around the
  median. Here the exceptional set is replaced by the robust counts X_a, which are lower semicontinuous everywhere; the median by
  a level reached with probability ≥ c_1 (reverse Markov); and the L²–sup comparison by (CM).

---------------------------------------------------------------------------------------------------------------------------

## 2. Z2 (the condition (CM)) — (a) VALID, (b) VALID, (c) VALID, (d) VALID

Fourier convention as in the brief: h_g(x) = ∫ e^{iλ·x} g(λ) dρ(λ), ‖h_g‖_H = ‖g‖_{L²(ρ)}; Plancherel: if
f(x) = ∫e^{iλ·x}G(λ)dλ with G ∈ L¹ ∩ L², then ∫|f|²dx = (2π)^m ∫|G|²dλ.

### (a) F = q*W with q^♮(x) := sup_{|y|≤1}|q(x+y)| ∈ L¹(ℝ^m)
Here H = {q*Φ : Φ ∈ L²} with ‖q*Φ‖_H = min ‖Φ′‖₂ (Aronszajn: K(x,y) = ⟨q(x−·), q(y−·)⟩_{L²}, so the RKHS is the image of L² with
the quotient norm). For s > 0 put q_s(z) := sup_{|w|≤s}|q(z+w)|. Covering B̄(0,s) by N(m,s) unit balls B̄(w_i,1) gives
q_s(z) ≤ Σ_i q^♮(z + w_i), so q_s ∈ L¹ with ‖q_s‖₁ ≤ N(m,s)‖q^♮‖₁ (in particular q is bounded and integrable).
Let h = q*Φ with ‖Φ‖₂ = ‖h‖_H and let c_k be the centre of Q_k, s₁ := √m/2. For x ∈ Q_k, |h(x)| ≤ ∫ q_{s₁}(c_k − y)|Φ(y)|dy, so by
Cauchy–Schwarz
   sup_{Q_k}|h|² ≤ ‖q_{s₁}‖₁ ∫ q_{s₁}(c_k − y)|Φ(y)|² dy.
For fixed y and z in the unit cube C_k(y) := c_k − y + [−½,½]^m we have q_{s₁}(c_k − y) ≤ q_{2s₁}(z), so
q_{s₁}(c_k − y) ≤ ∫_{C_k(y)} q_{2s₁}, and the cubes C_k(y), k ∈ ℤ^m, tile ℝ^m: Σ_k q_{s₁}(c_k − y) ≤ ‖q_{2s₁}‖₁. Summing over k,
   Σ_k sup_{Q_k}|h|² ≤ ‖q_{s₁}‖₁ ‖q_{2s₁}‖₁ ‖Φ‖₂² = C_CM ‖h‖²_H. ∎

### (b) ρ = p dλ with P := Σ_j P_j < ∞, P_j := ess sup_{j+[0,1)^m} p
Let h = h_g, G := g p (so ∫|G| ≤ ‖g‖_{L²(ρ)} ρ(ℝ^m)^{1/2} < ∞ and ‖h‖²_H = ∫|g|²p). With c_j := j + [0,1)^m,
G_j := G 1_{c_j}, h_j(x) := ∫ e^{iλ·x}G_j dλ we have h = Σ_j h_j (absolutely convergent) and h_j(x) = e^{ij·x} f_j(x) with
f_j(x) = ∫_{[0,1)^m} e^{iμ·x} G(j+μ) dμ, |h_j| = |f_j|.
*Plancherel–Pólya for f_j*: with s := ⌊m/2⌋ + 1, the Sobolev embedding H^s(Q) ⊂ C(Q̄) on the unit cube gives
sup_{Q_k}|f|² ≤ C_m Σ_{|β|≤s} ‖∂^β f‖²_{L²(Q_k)}; summing over k and using Plancherel and |μ| ≤ √m on the spectrum,
   Σ_k sup_{Q_k}|h_j|² = Σ_k sup_{Q_k}|f_j|² ≤ C′_m ‖G_j‖²_{L²(dλ)} = C′_m ∫_{c_j}|g|²p² ≤ C′_m P_j ∫_{c_j}|g|² p.
*Summation*: h_j ≡ 0 if P_j = 0; otherwise Cauchy–Schwarz gives |h(x)|² ≤ (Σ_j P_j)(Σ_j |h_j(x)|²/P_j), hence
   Σ_k sup_{Q_k}|h|² ≤ P Σ_j P_j^{−1} Σ_k sup_{Q_k}|h_j|² ≤ C′_m P Σ_j ∫_{c_j}|g|²p = C′_m P ‖h‖²_H. ∎
In particular: if p(λ) ≤ C(1+|λ|)^{−m−η}, then for λ ∈ c_j, 1 + |λ| ≥ max(1, |j| − √m + 1) ≥ c_m(1 + |j|), so
P ≤ C c_m^{−m−η} Σ_j (1+|j|)^{−m−η} < ∞; if p is bounded with compact support, only finitely many P_j are non-zero.

### (c) (CM) ⇒ ρ is absolutely continuous with bounded density
Let E be a bounded Borel set with E = −E, g := 1_E (real, even, in L²(ρ)), h := h_g = ∫_E e^{iλ·x}dρ, ‖h‖²_H = ρ(E). Since
|Q_k| = 1, ∫|h|²dx ≤ Σ_k sup_{Q_k}|h|² ≤ C_CM ρ(E). The finite measure 1_Eρ has inverse Fourier transform h ∈ L²; by Plancherel
there is f ∈ L² with ∫e^{iλ·x}f(λ)dλ = h, and injectivity of the Fourier transform on tempered distributions gives 1_Eρ = f dλ,
with (2π)^m ∫|f|² = ∫|h|² ≤ C_CM ρ(E). Then ρ(E) = ∫_E f ≤ |E|^{1/2}‖f‖₂ ≤ |E|^{1/2}((2π)^{−m}C_CM ρ(E))^{1/2}, i.e.
ρ(E) ≤ (2π)^{−m}C_CM |E|. For an arbitrary bounded Borel E apply this to E ∪ (−E): ρ(E) ≤ 2(2π)^{−m}C_CM|E|. Hence ρ ≪ Lebesgue,
with density ≤ 2(2π)^{−m}C_CM a.e. ∎

### (d) A bounded, rapidly decaying density with (ρ3) for which (CM) fails (explicit example)
Let ε_n := e^{−n}, and let J_n (n ≥ 1) be consecutive blocks of n positive integers (J_1 = {1}, J_2 = {2,3}, …; max J_n ≤ n²),
λ_j := 2πj e_1 and
   p := Σ_{n≥1} Σ_{j∈J_n} (1_{B(λ_j, ε_n)} + 1_{B(−λ_j, ε_n)}),   ρ := p dλ.
The balls are pairwise disjoint (radii < π, centres distinct points of 2πℤ^m), so 0 ≤ p ≤ 1; p is even; ρ is finite and
∫|λ|^k dρ ≤ Σ_n 2n ω_m e^{−nm}(2πn² + 1)^k < ∞ for every k; ρ charges open sets, so (ρ3) holds (and (ρ1), (ρ1′), (ρ2)).
Fix n, let E_n := ∪_{j∈J_n}(B(λ_j,ε_n) ∪ B(−λ_j,ε_n)), g := 1_{E_n}, h := h_g. With ψ(y) := ∫_{B(0,1)}e^{iμ·y}dμ (real,
ψ(0) = ω_m, |ψ(y) − ω_m| ≤ ω_m|y|),
   h(x) = 2 ε_n^m ψ(ε_n x) Σ_{j∈J_n} cos(λ_j·x),   ‖h‖²_H = ρ(E_n) = 2nω_m ε_n^m.
For k ∈ ℤ^m all cos(λ_j·k) = 1, so h(k) = 2nε_n^mψ(ε_n k) ≥ nω_mε_n^m when |k| ≤ 1/(2ε_n), and there are at least
c_m ε_n^{−m} such k. As k ∈ Q_k,
   Σ_k sup_{Q_k}|h|² ≥ c_m ε_n^{−m}(nω_mε_n^m)² = (c_mω_m/2) n ‖h‖²_H.
Since n is arbitrary, (CM) fails. ∎
Sharper (NEW, not needed): ψ² is continuous with |ψ(y)|² = O(|y|^{−m−1}) and its Fourier transform is supported in B(0, 2);
since 2π/ε_n > 2, Poisson summation (valid under these conditions, e.g. Stein–Weiss, *Fourier Analysis on Euclidean Spaces*,
Ch. VII, Cor. 2.6) keeps only the zero frequency: Σ_k ψ(ε_n k)² = ε_n^{−m}∫ψ² = ε_n^{−m}(2π)^m ω_m. Hence, exactly,
Σ_{k∈ℤ^m} h(k)² = 4n²ε_n^{m}∫ψ² = 2(2π)^m n ‖h‖²_H.
Numerical illustration (`code_blind_A/z2d_example.py`, run 2026-12-21 09:01 PT under `nice -n 10`, 2 threads, ≈ 2 s):
- Quadrature check of ψ for m = 2: max error 8e−15.
- Truncated lattice sums divided by ‖h‖²_H:
  - m = 1, n = 1…7: 12.564, 25.129, …, 87.951 against 4πn = 12.566, …, 87.965, with the truncation tail ≤ 0.004n;
  - m = 2, n = 1, 2, 3: 78.66, 157.31, 235.97 against 8π²n = 78.96, 157.91, 236.87 (truncated at |ε_n k| ≤ 150).
- Directly on a fine grid, for m = 1 and n = 1…4, Σ_k sup_{Q_k}|h|²/‖h‖²_H = 14.26, 26.34, 38.29, 50.45: linear growth.

---------------------------------------------------------------------------------------------------------------------------

## 3. Z3 (Kostlan's ensemble) — VALID

Notation. 𝒫_n: real homogeneous polynomials of degree n in m+1 variables, D := dim 𝒫_n = binom(n+m, m) ≥ n^m/m!.
f_n = Σ_{|α|=n} ξ_α e_α, e_α := (n!/α!)^{1/2}x^α, ξ ∈ ℝ^D standard Gaussian. The Cameron–Martin space of f_n is 𝒫_n with the
Kostlan (Bombieri) norm ‖Σ c_α e_α‖_K := |c|; adding h = Σ y_α e_α to f_n is the shift ξ ↦ ξ + y with |y| = ‖h‖_K. The law of
f_n is O(m+1)-invariant ((Ox·Oy)^n = (x·y)^n). G denotes the Bargmann–Fock field on ℝ^m.
Charts: for x_0 ∈ 𝕊^m, an orthonormal frame E: ℝ^m → T_{x_0}𝕊^m and s > 0, ψ_{x_0,E,s}(y) := (x_0 + Ey/s)/|x_0 + Ey/s|
(gnomonic chart, a diffeomorphism of ℝ^m onto the open hemisphere {x·x_0 > 0}; ψ(B(0,r)) is the geodesic ball of radius
arctan(r/s)). Cells: C(x_0,E) := ψ_{x_0,E,√n}(Λ_t). By O(m+1)-invariance the law of g := f_n ∘ ψ_{x_0,E,√n} does not depend on
(x_0, E).

### 3.1 Lemma K (a Kostlan version of (CM)) — own
*Let m ≥ 1, b, B > 0. There is C_K = C_K(m, b, B) such that for every n ≥ 1, every family of pairwise disjoint sets C_j ⊂ 𝕊^m,
each containing a geodesic ball of radius b/√n and of diameter ≤ B/√n, and every h ∈ 𝒫_n:  Σ_j sup_{C̄_j}|h|² ≤ C_K ‖h‖²_K.*
Proof. (i) Norm identity: the monomials w^α are orthogonal in L²(S^{2m+1}), S^{2m+1} ⊂ ℂ^{m+1} the unit sphere, with
⨍|w^α|² = α! m!/(n+m)!; hence for P = Σ c_α e_α (extended to ℂ^{m+1}), ‖P‖²_K = Σ|c_α|² = D ⨍_{S^{2m+1}}|P|²dσ.
(ii) Local bound: let x ∈ 𝕊^m (real), T_x := {v ∈ ℂ^{m+1} : Σ v_i x_i = 0} (complex dimension m), r := n^{−1/2}. |P|² is
plurisubharmonic, so subharmonic on the affine space x + T_x ≅ ℝ^{2m}:  |P(x)|² ≤ ⨍_{v∈T_x, |v|<r}|P(x+v)|². Since
|x + v|² = 1 + |v|² and P is homogeneous, |P(x+v)|² ≤ (1 + r²)^n |P(Ψ_x(θ,v))|² ≤ e|P(Ψ_x(θ,v))|² for every θ, where
Ψ_x(θ,v) := e^{iθ}(x+v)/|x+v|. The map Ψ_x is a diffeomorphism of S¹ × T_x onto {w ∈ S^{2m+1} : ⟨w,x⟩ ≠ 0} (inverse via
⟨w,x⟩), equivariant under the circle and under the unitary maps fixing x, so its Jacobian depends only on |v| and is bounded
below by a constant c_m > 0 on |v| ≤ ½. Averaging over θ: |P(x)|² ≤ C_m n^m ∫_{N(x)}|P|²dσ, N(x) := Ψ_x(S¹ × {|v| < r}).
(iii) Overlap: N(x) ⊂ {w : |w − e^{iθ}x| < 2r for some θ}. If w ∈ N(x) ∩ N(x′) (x, x′ real) then |e^{iθ}x − e^{iθ′}x′| < 4r for
some θ, θ′, hence 2 − 2|x·x′| < 16r², i.e. x′ is within 4r of x or of −x. With Ñ_j := ∪_{x∈C̄_j}N(x), a point w lies in Ñ_j for at
most M_0(m, b, B) indices j (the cells meeting the (4+B)/√n-neighbourhood of ±C̄_{j₀} are disjoint, contain balls of radius
b/√n and lie in a set of volume ≤ C(m)((8+2B)/√n)^m).
(iv) Σ_j sup_{C̄_j}|P|² ≤ C_m n^m Σ_j ∫_{Ñ_j}|P|² ≤ C_m n^m M_0 σ(S^{2m+1}) ⨍|P|² = C_m M_0 σ(S^{2m+1}) n^m ‖P‖²_K/D ≤ C_K‖P‖²_K. ∎

### 3.2 Lemma P (packing) — own
*Let U ⊂ 𝕊^m be open and non-empty, t > 0, θ ∈ (0,1). For n ≥ n_1(U, t, θ, m) there are J ≥ (1−θ) vol(U) n^{m/2} t^{−m} cells
C(x_j, E_j) that are pairwise disjoint and contained in U.*
Proof. By the Vitali covering theorem for closed geodesic balls (𝕊^m is a doubling metric measure space) there are finitely many
pairwise disjoint closed geodesic balls B̄_i = B̄(x_i, s_i) ⊂ U, s_i ≤ s_* (s_* small, fixed below), with Σ vol(B̄_i) ≥
(1 − θ/3)vol(U). Work in the chart φ_i := ψ_{x_i,E_i,1}, in which B̄_i = φ_i(B̄(0, tan s_i)). For z ∈ ℝ^m with |z| ≤ tan s_* let
x′ := φ_i(z), and let E′ be the orthogonal factor of the polar decomposition Dφ_i(z) = E′P_z; the singular values of Dφ_i(z) lie
in [(1+|z|²)^{−1}, (1+|z|²)^{−1/2}], so ‖P_z^{−1} − I‖ ≤ |z|². The transition map Θ := φ_i^{−1} ∘ ψ_{x′,E′,1} (a projective map)
has Θ(0) = z, DΘ(0) = P_z^{−1}, and ‖D²Θ‖ ≤ C_2 on |y| ≤ ½ for |z| ≤ ½ (smooth dependence on a compact parameter set). Hence,
for |y| ≤ t√m/(2√n), Θ(y) ∈ z + P_z^{−1}y + B(0, C_2 t²m/n), and so
   C(x′, E′) = φ_i(Θ(Λ_t/√n)) ⊂ φ_i(z + Λ_{t′}/√n),   t′ := t(1 + √m s_*′ + 2C_2 t m/√n),  s_*′ := tan² s_*.
The chart cubes z + Λ_{t′}/√n, z ∈ (t′/√n)ℤ^m, are disjoint; keep those inside B(0, tan s_i); each contains a cell. The Jacobian
of φ_i is ≤ 1, so vol(B̄_i) ≤ |B(0, tan s_i)|, and the number of kept cubes is ≥ (|B(0, tan s_i)| − O(n^{−1/2}))(√n/t′)^m.
Summing over i and choosing s_* small and n large, J ≥ (1−θ)vol(U)n^{m/2}t^{−m}. ∎

### 3.3 Convergence of the local fields
For fixed t, g = f_n ∘ ψ_{x_0,E,√n} converges in law to G in C(Λ̄_t): the covariance
(ψ(y)·ψ(y′))^n = [(1 + y·y′/n)/((1+|y|²/n)(1+|y′|²/n))^{1/2}]^n → e^{−|y−y′|²/2} uniformly on compacts (finite-dimensional
convergence), and tightness follows from Kolmogorov–Chentsov, since for n ≥ t²m, E|g(y) − g(y′)|² = 2 − 2(ψ(y)·ψ(y′))^n ≤
2n(1 − ψ(y)·ψ(y′)) ≤ n|ψ(y) − ψ(y′)|² ≤ |y − y′|² (ψ is n^{−1/2}-Lipschitz; s^n ≥ 1 − n(1−s) on [0,1]).
Since {X_a(·; Λ_t) ≥ k} is open (I10), the portmanteau theorem gives, for every t, a, M,
   liminf_n E min(M, X_a(g; Λ_t)) = liminf_n Σ_{k=1}^{M} P(X_a(g; Λ_t) ≥ k) ≥ E min(M, X_a(G; Λ_t)).
G satisfies (ρ1′), (ρ3) and (CM) (Gaussian spectral density, Z2(b)), so 1.1 and Step 1 of 1.2 apply to G.

### 3.4 Proof of Z3
Fix m, ℓ and κ < ν_BF(ℓ), κ > 0 (else trivial); let κ + 3δ < ν_BF(ℓ). As in Step 1 of 1.2 (for G) choose t ≥ 1, M, a with
t^{−m}E min(M, X_a(G; Λ_t)) > κ + 3δ; by 3.3 there is n_2(κ, ℓ, m) with t^{−m}E min(M, X_a(g; Λ_t)) > κ + 2δ for n ≥ n_2. These
choices depend on (κ, ℓ, m) only.
For n ≥ max(n_1, n_2) take the cells C_j = C(x_j,E_j), j ≤ J, of Lemma P with θ := δ/(4(κ+δ)); let
X_j(f) := min(M, X_a(f ∘ ψ_{x_j,E_j,√n}; Λ_t)) and Y := Σ_j X_j. By invariance E Y ≥ J(κ+2δ)t^m, and Y ≤ MJ, so by (I11)
P(Y ≥ (κ+δ)t^m J) ≥ c_1 := δt^m/M. If ‖h‖_K ≤ r, h ∈ 𝒫_n: the cells contain geodesic balls of radius arctan(t/(2√n)) ≥ t/(4√n)
and have diameter ≤ t√m/√n, so by Lemma K at most C_K r²/a² cells have sup_{C̄_j}|h| ≥ a; on the others (R1) (applied in the
chart, the robust domains being mapped by ψ into C_j) gives N(f_n + h − ℓ; C_j) ≥ X_j(f_n). The C_j are disjoint subsets of U, so
   N(f_n + h − ℓ; U) ≥ (κ+δ)t^m J − M C_K r²/a² ≥ (κ + δ)(1−θ)vol(U)n^{m/2} − M C_K r²/a².
With r² := η vol(U) n^{m/2}, η := δa²/(4MC_K), this is ≥ κ vol(U)n^{m/2}. By (I3a) in ℝ^D (the event {N(f_n − ℓ; U) ≥
κ vol(U)n^{m/2}} is Borel by (I9) and contains the open r-neighbourhood of {Y ≥ (κ+δ)t^mJ}),
   P{N(f_n − ℓ; U) < κ vol(U)n^{m/2}} ≤ 1 − Φ(Φ^{−1}(c_1) + r) ≤ e^{−(η/8)vol(U)n^{m/2}}
once r ≥ 2|Φ^{−1}(c_1)|. So c := η/8 depends only on (κ, ℓ, m), and n_0 on (κ, ℓ, m, U). (For m = 1 the components are points
and the same proof applies verbatim.) ∎

---------------------------------------------------------------------------------------------------------------------------

## 4. Z4 (band-limited limit fields) — VALID

ρ_α = p dλ, p := |A_α|^{−1}1_{A_α}, A_α := {α ≤ |λ| ≤ 1}, d ≥ 2. p is bounded with compact support, so (CM) holds by Z2(b);
all moments are finite, so (ρ1), (ρ1′) hold and F_α has C^∞ paths; A_α has non-empty interior, so (ρ3) and (ρ2) hold.

*ν(ℓ) < ∞ for every ℓ.* By (I7) ℓ is a.s. a regular value, so by (I13) N(F_α − ℓ; Λ_t) ≤ #{x ∈ Λ_t : ∇F_α(x) = 0}. The Kac–Rice
formula [Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Thm. 6.2] applies to Z := ∇F_α : ℝ^d → ℝ^d:
hypotheses (i) Z is Gaussian with C¹ paths — yes; (ii) Z(x) has a non-degenerate law — yes by (ρ3); (iii) a.s. no x with Z(x) = 0
and det Z′(x) = 0 — yes by their Prop. 6.5 (Z ∈ C², density of Z(x) bounded). By (I6), ∇F(x) is independent of ∇²F(x), so
E #{x ∈ Λ_t : ∇F_α = 0} = t^d E|det ∇²F_α(0)| p_{∇F_α(0)}(0) < ∞, hence ν(ℓ) ≤ E|det∇²F_α(0)| p_{∇F_α(0)}(0) < ∞.

*ν(ℓ) > 0 for every ℓ (in particular ν(0) > 0).* Fix μ₀ := (1+α)/2 and 0 < ε₀ < (1−α)/2. Let σ_{μ₀} be the surface measure on
{|λ| = μ₀} and φ ≥ 0 a smooth even bump supported in B(0, ε₀) with ∫φ = 1. Then G₀ := σ_{μ₀} * φ is a bounded even function
supported in A_α, so h₀(x) := ∫e^{iλ·x}G₀(λ)dλ = b(x)φ̂(x) lies in H (g = G₀/p ∈ L²(ρ_α)), where
b(x) = ∫e^{iλ·x}dσ_{μ₀} = (2π)^{d/2}μ₀^{d−1}(μ₀|x|)^{1−d/2}J_{d/2−1}(μ₀|x|), φ̂(x) := ∫e^{iλ·x}φ(λ)dλ, φ̂(0) = 1.
b is radial, b(0) > 0, and its first two positive zeros r₁ < r₂ are simple (zeros of J_ν, ν > −1, are simple), so b < 0 on
(r₁, r₂). Replacing φ by φ_s(λ) := s^{−d}φ(λ/s), s ≤ 1, keeps supp G₀ ⊂ A_α and φ̂_s(x) = φ̂(sx) → 1 uniformly on compacts.
Let G := B(0, (r₁+r₂)/2) (connected), choose 4a′ < min(b(0), −b((r₁+r₂)/2)) and s so small that |h₀ − b| < a′ on Ḡ. Then
min_{∂G}|h₀| > 3a′, h₀(0) > 3a′, h₀ < −3a′ on ∂G. For L > |ℓ|/(2a′) the function h := L h₀ ∈ H satisfies, with
a″ := La′/2: min_{∂G}|h − ℓ| ≥ 3La′ − |ℓ| > 2a″, h(0) − ℓ > 2a″, and h − ℓ < −2a″ near ∂G inside G. By (R1), every
u with sup_{Ḡ}|u − h| < a″ has N(u − ℓ; Λ_t) ≥ 1 when Ḡ ⊂ Λ_t (take t > r₁ + r₂). By (I2b) applied to the symmetric set
{u : sup_{Ḡ}|u| < a″}, P(sup_{Ḡ}|F_α − h| < a″) ≥ e^{−‖h‖²_H/2} P(sup_{Ḡ}|F_α| < a″) > 0 (a centred Gaussian measure on the
separable Banach space C(Ḡ) charges every ball centred at 0: some ball of radius a″/2 has positive measure, and by Anderson's
inequality the centred ball has at least that measure). Hence ν(ℓ) ≥ t^{−d}P(N(F_α − ℓ; Λ_t) ≥ 1) > 0.

*The lower tail.* For ε > 0 apply Z1 with κ := ν(ℓ) − ε (trivial if κ ≤ 0): P{N_S(R; F_α − ℓ) < (ν(ℓ) − ε)vol(RS)} ≤
e^{−c vol(RS)} for R ≥ R_0, with c = c(α, d, ℓ, ε) independent of S and R_0 depending also on S. ∎

---------------------------------------------------------------------------------------------------------------------------

## 5. Z5 (the converse) — (a) VALID; (b) VALID (full proof, no Kac–Rice upper bound needed)

### (a) Mass of ρ at the origin
Hypotheses (ρ1)–(ρ3) ((ρ2): no atoms; only continuity of paths, σ² < ∞ and E sup_{Q_0}|F| < ∞ are used). Let
c := 1/D_S, ρ_R := ρ(B(0, c/R)) (> 0 for large R by the hypothesis) and R ≥ 2.
*Cameron–Martin shift.* g := 1_{B(0,c/R)}/ρ_R (even, real), h₀ := h_g = ρ_R^{−1}∫_{B(0,c/R)}cos(λ·x)dρ. For x ∈ RS̄ and
|λ| < c/R, |λ·x| ≤ 1, so h₀ ≥ cos 1 > ½ on RS̄; ‖h₀‖²_H = ‖g‖²_{L²(ρ)} = 1/ρ_R. Put h := 2T h₀ (T > 0 below): h ≥ T on RS̄,
‖h‖²_H = 4T²/ρ_R.
*Size of F on RS̄.* RS̄ is covered by n_R ≤ C_S R^m unit cubes Q_k; sup_{Q_k}|F| has the law of sup_{Q_0}|F| =: Ξ, and by
(I4) (applied to (x,±) ↦ ±F(x)) P(Ξ > EΞ + s) ≤ e^{−s²/(2σ²)}. With T := EΞ + σ(2 log(2n_R))^{1/2} ≤ C(log R)^{1/2},
P(sup_{RS̄}|F| ≥ T) ≤ n_R e^{−(T − EΞ)²/(2σ²)} = ½.
*Conclusion.* On {sup_{RS̄}|F − h| < T} we have F > h − T ≥ 0 on RS̄, so Z(F) ∩ RS = ∅ and N_S(R; F) = 0. By (I2b) with the
symmetric set {sup_{RS̄}|u| < T} and −h ∈ H,
   P{N_S(R; F) = 0} ≥ e^{−‖h‖²_H/2} P(sup_{RS̄}|F| < T) ≥ ½ exp(−2T²/ρ_R) ≥ ½ exp(−C log R / ρ(B(0, c/R))),
which is the claimed bound (with ½ ≥ ¼). If ρ(B_r)/(r^m log(1/r)) → ∞, then with r = c/R, log R/ρ_R =
o(R^m log R/ log(R/c)) = o(R^m), i.e. the bound is e^{−o(R^m)}. ∎
(For R ≤ 1 the stated inequality need not hold — e.g. it would force P{N = 0} ≥ ¼ — so it is to be read for R ≥ 2.)

### (b) Spectral measure without locally bounded density, m ≥ 2, C² paths
**Lemma G (Gauss-map bound; own).** *Let U ⊂ ℝ^m be open and convex, u ∈ C²(ℝ^m), s a regular value of u|_U. Then
N(u − s; U) ≤ |S^{m−1}|^{−1} ∫_{u^{−1}(s)∩U} |𝒦| dH^{m−1}, where 𝒦 is the Gauss–Kronecker curvature of the level set,
|𝒦| = |det(Π∇²uΠ|_{∇u^⊥})| / |∇u|^{m−1}, Π the orthogonal projection onto ∇u^⊥.*
Proof. Let Γ ⊂ U be a component of u^{−1}(s): a compact connected C² hypersurface, with outward normal n_out (Jordan–Brouwer).
For w ∈ S^{m−1}, at a point x* of Γ maximizing w·x the ray x* + τw (τ > 0) misses Γ and escapes, so n_out(x*) = w: n_out is onto.
∇u/|∇u| = ±n_out with a sign that is constant on Γ (∇u·n_out ≠ 0 and Γ is connected), so the Gauss map
ν = ∇u/|∇u| : Γ → S^{m−1} is a C¹ surjection with Jacobian |𝒦|. By the area formula,
|S^{m−1}| ≤ ∫_{S^{m−1}} #ν^{−1}(w) dw = ∫_Γ |𝒦| dH^{m−1}. Sum over the components contained in U. ∎

**Lemma KR (expected number of components of a shifted field; replaces the Kac–Rice upper bound).** *Let F satisfy (ρ1)–(ρ3)
with C² paths, m ≥ 2, and h ∈ C²(ℝ^m) deterministic. For bounded open convex U,
   E N(F + h; U) ≤ C_F ∫_U (1 + |h(x)| + ‖∇²h(x)‖)^{m−1} e^{−h(x)²/(2σ²)} dx,
with C_F depending only on the law of F.*
Proof. Put u := F + h. (1) By (I7) (α′ = 1), a.s. 0 is not a critical value of u; by (R2) and (R1) (with the constant
perturbation −s) every finite k ≤ N(u; U) satisfies N(u − s; U) ≥ k for |s| small. Hence
N(u; U) ≤ liminf_{ε→0}(2ε)^{−1}∫_{−ε}^{ε}N(u − s; U)ds, and by Fatou E N(u; U) ≤ liminf_ε (2ε)^{−1}∫_{−ε}^{ε} E N(u − s; U)ds
(joint measurability: (s,ω) ↦ u − s is continuous in s and N is Borel by (I9)).
(2) For each fixed s, (I7) applied to F + (h − s) shows that s is a.s. a regular value; by Fubini, a.s. almost every s is a regular
value of u. For those s, Lemma G applies. By the co-area formula for the locally Lipschitz u [Federer 3.2.12; Evans–Gariepy
Thm. 3.11] with the integrand |𝒦|1_U 1{|u| < ε} (the set {∇u = 0} contributes nothing on either side),
   ∫_{−ε}^{ε} N(u − s; U) ds ≤ |S^{m−1}|^{−1} ∫_U |𝒦(x)| |∇u(x)| 1{|u(x)| < ε} dx,  |𝒦||∇u| = |det(Π∇²uΠ|_{∇u^⊥})| |∇u|^{2−m}.
(3) Take expectations (Fubini) and condition on u(x) = F(x) + h(x): by (I6), ∇F(x) ~ N(0, M_2) is independent of
(F(x), ∇²F(x)); given F(x) = y, ∇²F(x) is Gaussian with mean −y M_2/σ² and a fixed covariance. Hence for |y + h(x)| < ε,
   E[|det(Π∇²uΠ)| |∇u|^{2−m} | F(x) = y] ≤ E[‖∇²F(x) + ∇²h(x)‖^{m−1} | F(x) = y] · sup_v E|Y + v|^{2−m}
     ≤ C(1 + |y| + ‖∇²h(x)‖)^{m−1},
where Y ~ N(0, M_2) is non-degenerate in ℝ^m and |·|^{2−m} is locally integrable (2 − m > −m), so sup_v E|Y+v|^{2−m} < ∞
(Anderson's inequality: the sup is at v = 0). The density of F(x) is (2πσ²)^{−1/2}e^{−y²/(2σ²)}. Dividing by 2ε and letting
ε → 0 (dominated convergence in x; continuity in y) gives the claim. ∎

**Proof of Z5(b).** Let V be bounded open with ρ|_V not absolutely continuous with a bounded density, Λ_V := sup_{λ∈V}|λ|.
*Step 1: φ(δ) := sup_{λ∈V} ρ(B(λ,δ))/|B(0,δ)| → ∞ as δ → 0.* Otherwise φ(δ_k) ≤ M for some δ_k → 0. For compact E ⊂ V and open
O ⊃ E, take k with the δ_k-neighbourhood of E inside O and a maximal δ_k-separated set {λ_i} ⊂ E: the balls B(λ_i, δ_k) cover E and
the balls B(λ_i, δ_k/2) are disjoint and lie in O, so ρ(E) ≤ M Σ_i|B(λ_i, δ_k)| ≤ 2^m M|O|. Hence ρ(E) ≤ 2^mM|E| for compact
E ⊂ V, and by inner regularity for all Borel E ⊂ V: ρ|_V has density ≤ 2^mM — a contradiction.
*Step 2: the shift.* Let A ≥ 1 (chosen below), τ := 1/A, δ_R := τ/(R D_S). Pick λ_R ∈ V with ρ(B(λ_R, δ_R)) ≥ ½φ(δ_R)|B(0,δ_R)|,
E_R := B(λ_R,δ_R) ∪ (−B(λ_R,δ_R)), g_R := 1_{E_R}/ρ(E_R), and
   h_R(x) := 2A ∫ e^{iλ·x} g_R dρ = (2A/ρ(E_R)) ∫_{E_R} cos(λ·x) dρ(λ),   ‖h_R‖²_H = 4A²/ρ(E_R) ≤ 8A²(D_S/τ)^m R^m/(ω_m φ(δ_R)).
So ‖h_R‖²_H = o(R^m) (A fixed). Let Λ := Λ_V + 1 and R ≥ 1/D_S (so δ_R ≤ 1 and Aδ_R ≤ 1). For x ∈ RS and λ ∈ ±B(λ_R, δ_R)
(by evenness of cos(λ·x) and of λλ^T it suffices to take λ ∈ B(λ_R, δ_R), where |λ| ≤ Λ): |cos(λ·x) − cos(λ_R·x)| ≤ δ_R R D_S = τ
and |λλ^T − λ_Rλ_R^T| ≤ 2Λδ_R. Hence on RS:  |h_R − 2A cos(λ_R·x)| ≤ 2Aτ = 2, and
‖∇²h_R‖ ≤ 2A(|cos(λ_R·x)|Λ² + τΛ² + 2Λδ_R) ≤ Λ²|h_R| + C_V, so (1 + |h_R| + ‖∇²h_R‖)^{m−1}e^{−h_R²/(2σ²)} ≤
C′ e^{−h_R²/(4σ²)} with C′ independent of A and R.
*Step 3: few components after the shift.* A slab count gives, for every λ ∈ ℝ^m and 0 < s ≤ ½,
vol{x ∈ RS : |cos(λ·x)| ≤ s} ≤ C_S s vol(RS) (if |λ|RD_S ≤ 1 the set is empty since cos(λ·x) ≥ cos 1 > ½; otherwise it lies in at
most 2RD_S|λ|/π + 2 slabs of width πs/|λ|, each meeting RS in volume ≤ C(RD_S)^{m−1}). Fix L > 0. If |h_R(x)| ≤ L then
|cos(λ_R·x)| ≤ (L + 2)/(2A). By Lemma KR,
   E N(F + h_R; RS) ≤ C_F C′ [C_S (L+2)/(2A) + e^{−L²/(4σ²)}] vol(RS).
Given ε > 0 choose L, then A, so that the bracket times C_FC′ is ≤ ε/2. By Markov, P(N(F + h_R; RS) < ε vol(RS)) ≥ ½.
*Step 4: undo the shift.* By (I2a) with the Borel set {u : N(u; RS) < ε vol(RS)},
   P{N_S(R; F) < ε vol(RS)} ≥ ¼ e^{−‖h_R‖²_H} = e^{−o(R^m)}.
Since the probability is ≤ 1, lim_{R→∞} R^{−m} log P{N_S(R;F) < ε vol(RS)} = 0. ∎

*What replaced the missing Kac–Rice upper bound.* The brief says the written proof of (b) is conditional on a Kac–Rice upper bound
(presumably for the special points of the shifted field, which with only C² paths can be degenerate). Lemma KR avoids zero counting
altogether: the number of compact components is bounded by the total absolute curvature of the level set (Lemma G), and the
expectation of a level-set integral is computed by the co-area formula and Fubini, which need only C² paths and no
non-degeneracy of the zeros; the passage from the averaged level to level 0 uses only the robust-domain lower semicontinuity.
**NEW**: Lemma KR and hence an unconditional proof of Z5(b). The proof also shows the quantitative form
P{N_S(R;F) < ε vol(RS)} ≥ ¼ exp(−C_ε R^m/φ(c_ε/R)).

---------------------------------------------------------------------------------------------------------------------------

## 6. Z6 (consequences for the recorded items) — VALID as stated below

Only the statements of items (1), (8), (11) on the sheet were read (not their proofs).

### 6.1 Items (1) and (11): the lower-tail displays follow from Z1 + Z2(a), at every level, with c independent of S
Let F = q*W satisfy (W1_m), (W2_m) (β > m), (W3). Check of the hypotheses of Z1:
- **(CM)** via Z2(a): q^♮(x) = sup_{|y|≤1}|q(x+y)| ≤ A sup_{|y|≤1}(1+|x+y|)^{−β} ≤ 2^β A(1+|x|)^{−β}, which is integrable since β > m.
- **(ρ1′) with α = 1, and (ρ1)**: ρ = (2π)^{−m}|q̂|²dλ (any fixed Fourier normalisation), and by Plancherel
  ∫|λ|⁴dρ = Σ_{i,j}∫λ_i²λ_j²dρ = Σ_{i,j}‖∂_i∂_j q‖²_2 < ∞ by (W1_m). α = 1 ∈ (m/(m+1), 1].
- **(ρ2), (ρ3)**: ρ is absolutely continuous (|q̂|² ∈ L¹), hence has no atoms and is not carried by a hyperplane, and ρ ≠ 0 by (W3).
- Continuity of paths: (I5).
Hence Z1 gives, for every ℓ, every bounded open convex S ∋ 0 and every finite κ < ν(ℓ),
P{N_S(R; F − ℓ) < κ vol(RS)} ≤ e^{−c vol(RS)} (R ≥ R_0) with c = c(κ, ℓ, q) **not depending on S** and R_0 = R_0(κ, ℓ, q, S).
Taking κ = ν(ℓ) − ε (this needs ν(ℓ) < ∞, see 6.3(i)) gives the display of item (11) at every level, even without the factor 2;
for m = 2, ℓ = 0 it gives item (1), because ν(0) is the Nazarov–Sodin constant ν_NS (Z1, §1.3; finiteness of ν_NS is part of NS16,
Theorem 1). **Verdict: yes**, Z1 + Z2(a) give the displayed lower-tail inequalities of (1) and (11) at every level, with c
independent of S (given finiteness of ν(ℓ) for ℓ ≠ 0, which is not part of Z1–Z3; see 6.3(i)).

### 6.2 Item (8): the lower tail follows from Z3
Take U = 𝕊^m, ℓ = 0 and κ := ν_BF(0) − ε in Z3. The Bargmann–Fock field satisfies (ρ1)–(ρ3) and (CM) (Z2(b)), so by Z1 (§1.3)
ν_BF(0) is its Nazarov–Sodin constant, which is the ν_BF of item (8). N(f_n; 𝕊^m) = N(f_n) since every component of Z(f_n) is a
compact subset of 𝕊^m. Z3 gives P{N(f_n) < (ν_BF − ε)vol(𝕊^m)n^{m/2}} ≤ e^{−c′n^{m/2}} for n ≥ n_0, where c′ := c vol(𝕊^m) and
c, n_0 depend only on (ε, m). With C := e^{c′n_0^{m/2}} the bound holds for all n ≥ 1. **Verdict: yes**, including the dependence of
c, C on (m, ε) only.

### 6.3 What Z1–Z3 do not give
(i) **0 < ν(ℓ) < ∞ in item (11).**
   - Finiteness is not in Z1–Z3. It follows from Lemma KR of §5(b) with h ≡ −ℓ (m ≥ 2, C² paths by (W1_m)):
     E N(F − ℓ; Λ_t) ≤ C(1 + |ℓ|)^{m−1}t^m.
   - Positivity for ℓ = 0 is NS16 (ρ has a non-trivial absolutely continuous part). For ℓ ≠ 0 it is not in Z1–Z3; it follows from
     the argument of §4 with a different profile (sketch):
     - q ∈ L¹, so q̂ is continuous, and |q̂| ≥ c₀ > 0 on balls B(±λ₀, r₀).
     - Put μ_1e_1 := λ₀ in suitable coordinates (μ_1 := r₀/(2√m) if λ₀ = 0) and μ_i := r₀/(2√m) for i ≥ 2. Then
       P(x) := Π_i cos(μ_i x_i) has all its frequencies in B(λ₀, r₀) ∪ B(−λ₀, r₀).
     - In the box Q₀ := Π_i(−π/(2μ_i), π/(2μ_i)), P is positive with P = 0 on ∂Q₀, and 0 is its only critical point. So for
       s ∈ (0, 1), {P = s} ∩ Q₀ is a compact regular hypersurface: a robust bounded component.
     - Normalised wave packets around the 2^m frequencies give h_δ ∈ H with h_δ → P uniformly on Q̄₀. With h := (ℓ/s)h_δ,
       (R1), (I2) and Anderson's inequality give P{N(F − ℓ; Λ_t) ≥ 1} > 0 for Λ_t ⊃ Q̄₀, hence ν(ℓ) > 0.
(ii) **ν(0) = Nazarov–Sodin constant**: given (Z1).
(iii) **L¹ convergence along cubes in item (11)**: given by Z1 together with §1.1 and ν(ℓ) < ∞. Put X_R := N(F − ℓ; Λ_R)/R^m,
   with S := Λ_1. Then E X_R → ν(ℓ), and since X_R ≥ 0,
   E|X_R − ν(ℓ)| = E(X_R − ν(ℓ)) + 2E(ν(ℓ) − X_R)_+ ≤ o(1) + 2ε + 2ν(ℓ)P{X_R < ν(ℓ) − ε} → 2ε for every ε > 0.
(iv) **Almost sure and L² convergence (McAuley)**: not given. Z1 with Borel–Cantelli over integer R, together with the monotonicity
   of R ↦ N(F − ℓ; Λ_R), gives only liminf_{R→∞} X_R ≥ ν(ℓ) a.s.
(v) **Sharpness of β > m in item (11)**: not in Z1–Z3; it follows from Z5(a).
   - For q = (1+|x|²)^{−β/2} with m/2 < β ≤ m, the classical formula q̂(λ) = c_{m,β}|λ|^{(β−m)/2}K_{(m−β)/2}(|λ|) and the
     asymptotics of K_ν at 0 give q̂(λ) ~ c|λ|^{β−m} (β < m) and q̂(λ) ~ c log(1/|λ|) (β = m).
   - So ρ(B_r(0)) ≍ r^{2β−m} (β < m) and ≍ r^m log²(1/r) (β = m), and Z5(a) applies. It gives
     P{N_S(R;F) = 0} ≥ ½e^{−CR^{2β−m}log R} (β < m) and ≥ ½e^{−CR^m/log R} (β = m), as on the sheet (with ½ in place of ¼).
   - (W1_m), (W3) and the bound in (W2_m) with this β are immediate (|∂^αq| ≲ (1+|x|)^{−β−|α|} ∈ L² since β > m/2).
(vi) **Optimality at every level for the Bargmann–Fock field (item (11))**: not given. Z5(a) gives only e^{−CR^m log R}; the bound
   p_0^{(1+√m/(r_SR))^m vol(RS)} needs positive association of a Gaussian field with non-negative covariance (Pitt's theorem), which
   is not among Z1–Z5.
(vii) **Item (8)**: the optimality of n^{m/2} along even and odd degrees, and the convergence in mean N(f_n)/n^{m/2} → ν_BF vol(𝕊^m)
   (cited from NS16), are not given by Z1–Z3.
(viii) **Item (1)**: everything displayed in item (1) is given (6.1).

---------------------------------------------------------------------------------------------------------------------------

## 7. Z7 (novelty) — literature check

### 7.1 Searches done (2026-12-21, 08:52–09:00 PT)
Web searches:
1. "exponential lower concentration number of nodal components stationary Gaussian field Cameron-Martin isoperimetry R^d"
2. "\"lower concentration\" nodal domains band-limited Gaussian ensembles exponential"
3. "Kostlan polynomials number of connected components exponential concentration lower tail n^{m/2}"
4. "large deviations number of nodal domains Gaussian field spectral measure singular lower tail speed volume"
5. "Bargmann-Fock nodal components exponential concentration lower deviation probability exp(-c R^d) all dimensions"
6. "random real algebraic hypersurfaces Kostlan number of components concentration exponential lower bound probability Gayet
   Welschinger rarefaction"
7. "arXiv 2025 2026 lower concentration nodal component count Gaussian field Cameron-Martin space sup norm cubes"
8. "Beliaev Muirhead Rivera covariance formula topological events smooth Gaussian fields lower concentration nodal components
   Kostlan stretched exponential"

Texts read at the relevant places (local copies in /tmp only):
- NS09 (arXiv:0706.2409): §1 plan of proof; Claim 2.11.
- NS16 (arXiv:1507.02017): §1.6.3.
- Sodin, *Lectures on random nodal portraits*: §4.2–4.3, Question 7.
- BDFZ20 (arXiv:1709.06760): Theorem 1.1, Proposition 1.3.
- RV19 (arXiv:1711.05009): Theorem 1.4 and the comments after it.
- BMR20 (arXiv:1811.08169): Corollaries 1.6 and 2.19.
- BMW19 (arXiv:1901.09000): Definition 1.4, §2.1.1 and §2.1.3.
- Lakshmi Priya (arXiv:2012.10302): Theorems 1.6, 1.8, 1.9 and 4.1, and assumption (A1).
- McAuley (arXiv:2601.04002): §1, "Concentration bounds".
- Aguirre–Nguyen–Wang (arXiv:2402.08773): Theorem 2.9.
- Gayet–Welschinger (2011), *Exponential rarefaction of real curves with many components*: Theorem 1.
- Hegde, *Critical point holes in smooth Gaussian fields* (arXiv:2612.12353, 8 Dec 2026): Theorems 1.1, 1.3 and 1.4, §2.

### 7.2 What is in print
- **NS09, and the works built on it** (Rozenshein on the torus, known to us only through NS16 §1.6.3 and Lakshmi Priya §1; Lakshmi
  Priya on plane waves and on balls in 𝕊², 𝕋²):
  - These prove exponential concentration in both directions, around the median.
  - The method is lower continuity of N outside an exceptional set, plus Gaussian isoperimetry.
  - All of them only for **Laplace eigenfunction** fields: Lakshmi Priya's assumption (A1) is Δ_g F_n + F_n = 0.
- **NS16 §1.6.3**: "We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is
  caused by the small components, which do not exist when f_L is an eigenfunction of the Laplacian."
- **Sodin's notes, Question 7**: is the extension to random functions that do not solve the Helmholtz equation possible? The
  notes say this is open even for m = 1; zeros in m = 1 were later treated by BDFZ20.
- **BDFZ20 (m = 1)**:
  - Exponential concentration for zeros of stationary processes (compact spectrum with integrable covariance, or exponential
    moments).
  - The lower tail (Proposition 1.3) holds for any bounded continuous spectral density with ∫λ²p < ∞. The method is
    approximation by m-dependent sequences, not isoperimetry.
  - So in dimension one, (CM) is sufficient but not necessary for the lower tail.
- **RV19, Theorem 1.4 (m = 2)**: lower tail e^{−c₀s} at speed s, the side length, not the area s², for |κ(x)| ≤ Ce^{−c|x|²}. The
  bound is polynomial for power decay. RV19 also say that for Kostlan polynomials the concentration inequality is "not known
  (neither from below nor from above)".
- **BMR20**:
  - Corollary 1.6: for covariance ≤ c e^{−β|x|^α}, the speed is s^{dα/(d+α)}; for the Bargmann–Fock field, s^{2d/(d+2)}.
  - Corollary 2.19: for Kostlan's ensemble, P[N_n/(n^{d/2}vol) ≤ c_N − ε] ≤ c₁e^{−c₂n^{d/(d+2)}}.
  - The problem sheet cites the same result as Corollary 2.18 of arXiv v3.
- **BMW19**: "nodal lower concentration" is defined only at the rate o(R^{−d}). §2.1.3, on band-limited functions: for the limit
  field F it is "not known … whether the nodal lower concentration property (1.11) holds"; it is conjectured for all α ∈ [0, 1] and
  d ≥ 2.
- **McAuley (Jan. 2026), §1**:
  - "both works rely heavily on specific properties of Laplace eigenfunctions".
  - "For general Gaussian fields, somewhat weaker lower concentration bounds were proven", namely polynomial bounds and
    exp(−c′R^{dα/(d+α)}).
- **ANW (m = 1)**: Theorem 2.9 treats elliptic polynomials, i.e. Kostlan with m = 1 in an affine chart, on I = [−C_E√n, C_E√n]:
  P(|N_I − EN_I| ≥ ε√n) ≤ exp(−(ε^{D₁}/log^{D₂}n)√n).
- **Gayet–Welschinger**: rarefaction of curves with nearly maximal numbers of components. This is the opposite extreme and is not a
  lower-tail statement.
- **Hegde (Dec. 2026)**:
  - Critical-point holes. Theorem 1.1 gives p_R ≤ exp(−c/m_R), where m_R is the largest mass of a frequency ball of radius 1/R
    for the weighted measure |ξ|²(1+|ξ|²)^k dμ.
  - The proof combines a local Sobolev bound, a restriction estimate (Lemma 4.1: Σ of squared suprema over balls is
    ≤ C R^d m_R ‖h‖²_H) and Gaussian concentration. This is a close relative of Z2(b), (c) and of Step 3 of Z1, but for a
    different functional: critical-point holes, not a lower tail for nodal counts.
  - Theorem 1.3: for compactly supported s-Ahlfors-regular spectra (with condition (A) or (B)), −log p_R ≤ CR^s(log R)^{d+1}.
  - A critical-point hole in B(0, R D_S) forces N_S(R; F) = 0: a compact component of Z(F) inside RS bounds a domain in
    conv(RS), which contains an extremum. So these spectra give special cases of Z5(b), at the better rate e^{−R^{s+o(1)}}.

### 7.3 Verdicts
- **Z1 (m ≥ 2, fields that are not eigenfunction fields): NEW AS FAR AS WE CAN TELL.**
  - No printed result gives a lower tail at the volume speed R^m for nodal counts of any non-eigenfunction stationary field in
    m ≥ 2. The best printed speeds are s in m = 2 (RV19) and s^{2d/(d+2)} for the Bargmann–Fock field (BMR20).
  - The latest survey (McAuley 2026) lists nothing stronger.
  - The ingredients are known: isoperimetry plus lower continuity (NS09), CM–sup restriction estimates (Lakshmi Priya, Lemma 5.1;
    Hegde, Lemma 4.1).
  - What we did not find is the combination: robust counts, the summable form (CM), and the reverse-Markov start that removes
    the exceptional set and any decorrelation hypothesis.
- **Z3: NEW AS FAR AS WE CAN TELL for m ≥ 2**: speed n^{m/2} against the printed n^{m/(m+2)} (BMR20, Corollary 2.19).
  - **For m = 1, essentially KNOWN**: Aguirre–Nguyen–Wang, arXiv:2402.08773, Theorem 2.9, give speed √n/log^{D₂}n in both
    directions on |x| ≤ C_E√n. Z3 removes the logarithmic loss, for the lower tail only.
- **Z4: NEW AS FAR AS WE CAN TELL.**
  - BMW19 §2.1.3 states that even the weak o(R^{−d}) lower concentration was unknown for these limit fields.
  - We found no later result for α ∈ [0, 1), d ≥ 2.
  - The case α = 1 (monochromatic waves) is different: d = 2 is Lakshmi Priya's Theorem 1.6, at speed R, which is optimal by
    her Theorem 1.8.
- **Z5(b): NEW AS FAR AS WE CAN TELL in the stated generality**, i.e. any ρ whose restriction to a bounded open set has no bounded
  density, for m ≥ 2. Special cases are in print:
  - m = 2, ρ with a positive C⁵ density on the unit circle: Lakshmi Priya, Theorem 1.8 (P(N_R/πR² ≤ κ) ≥ e^{−C_κR}).
  - Compactly supported s-Ahlfors-regular ρ with s < m, under condition (A) or (B) there: Hegde, Theorem 1.3, via the remark in
    7.2.
  - Neither covers, for example, an absolutely continuous ρ with an unbounded density, or singular ρ that are not Ahlfors regular.
- Z2 is not asked for, but for the record:
  - (a) and (b) are Plancherel–Pólya / Strichartz-type restriction estimates, KNOWN in spirit; compare Hegde, Lemma 4.1, and
    Lakshmi Priya, Lemma 5.1.
  - We did not see (c) or the example (d) stated in print.
- Caveat: the problem sheet records items (1), (8) and (11) as results of this project. We did not read the corresponding papers
  (forbidden by the brief), so "new" here means: not in the published literature we found.

---------------------------------------------------------------------------------------------------------------------------

## 8. Items proved beyond the claims (marked NEW above)
1. **Z1 under weaker regularity**: (ρ1′) with α > (m−1)/(m+1), any α > 0 for m = 1, suffices; ν(ℓ) = +∞ is allowed (§1.4).
2. **Lemma K** (§3.1): a Kostlan analogue of (CM), with a constant depending only on m and the cell shape, for any family of
   disjoint cells of size ≍ n^{−1/2} on 𝕊^m. Proof: the Bombieri-norm identity plus the sub-mean-value property of |P|² on complex
   tangent planes. (Not searched for separately; a local L²–sup estimate of this kind may exist in the literature on random real
   algebraic geometry.)
3. **Z2(d) made explicit** (§2(d)): ε_n = e^{−n}, blocks of n atoms on 2πℤe_1.
   - The proof gives Σ_k sup_{Q_k}|h|² ≥ c n‖h‖²_H.
   - Poisson summation gives the exact identity Σ_{k∈ℤ^m} h(k)² = 2(2π)^m n‖h‖²_H for the test functions h: the Fourier transform of
     ψ² is supported in B(0, 2) and 2π/ε_n > 2.
   - The script `code_blind_A/z2d_example.py` checks this identity numerically.
4. **Unconditional Z5(b)** (§5(b)):
   - Lemma G: the Gauss map of a compact level component is onto S^{m−1}, so N ≤ |S^{m−1}|^{−1}∫|𝒦|.
   - Lemma KR: a first-moment bound for E N(F + h; U) with a deterministic shift h. It uses co-area, Gaussian regression and the
     independence of ∇F(x) from (F(x), ∇²F(x)); no Kac–Rice upper bound is needed.
   - Quantitative form: P{N_S(R;F) < ε vol(RS)} ≥ ¼exp(−C_εR^m/φ(c_ε/R)).
5. **Z6 add-ons** (§6.3):
   - L¹ convergence along cubes follows from Z1.
   - Positivity of ν(ℓ) at every level ℓ for q*W: a sketch via the profile Π cos(μ_i x_i).
   - The sheet's sharpness bounds for β ∈ (m/2, m] follow from Z5(a), with ½ in place of ¼.
6. **Remark (§7.2)**: a critical-point hole in B(0, RD_S) forces N_S(R;F) = 0. Hence hole-probability lower bounds (Hegde,
   Theorem 1.3) give special cases of Z5(b) at rate e^{−R^{s+o(1)}}.
7. Z5(a) holds with ½ in place of ¼, for all R ≥ 2 such that ρ(B_{c/R}(0)) > 0.

---------------------------------------------------------------------------------------------------------------------------

## 9. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Z1 | VALID (own complete proof; NEW weakening of (ρ1′)) | §1 |
| Z2(a) | VALID | §2(a) |
| Z2(b) | VALID | §2(b) |
| Z2(c) | VALID (density ≤ 2(2π)^{−m}C_CM) | §2(c) |
| Z2(d) | VALID (explicit example) | §2(d), code |
| Z3 | VALID | §3 |
| Z4 | VALID | §4 |
| Z5(a) | VALID | §5(a) |
| Z5(b) | VALID, unconditionally (Lemma KR replaces the Kac–Rice upper bound; NEW) | §5(b) |
| Z6 | VALID: yes for the displays of (1) and (11) at every level, with c independent of S (finiteness of ν(ℓ) from Lemma KR); yes for (8); the parts not given are listed in §6.3 | §6 |
| Z7 | Z1: NEW AS FAR AS WE CAN TELL. Z3: NEW AS FAR AS WE CAN TELL for m ≥ 2; for m = 1 essentially KNOWN up to a logarithm (ANW, arXiv:2402.08773, Thm 2.9). Z4: NEW AS FAR AS WE CAN TELL (BMW19 §2.1.3 calls it unknown). Z5(b): NEW AS FAR AS WE CAN TELL in this generality; special cases KNOWN (Lakshmi Priya, Thm 1.8; Hegde, arXiv:2612.12353, Thm 1.3 with §7.2) | §7 |

Limits of this reconstruction:
- It is blind: the written proofs were not seen, so no step-by-step comparison was possible.
- Constants were not tracked.
- The script is a numerical illustration only; nothing above depends on it.

Finished 2026-12-21 09:05 PT.
