# N036 — level-2 statements for Examples R and R′ (proofs withheld)

Notation and conventions are those of the problem (see your task). Below: the digit-kernel setup and calculus of §4 of the claimed proof
(definitions and statements; proofs withheld), Lemma Q, the data and the key lemmas of Example R, and the data and claims of Example R′.
Corrections from the hostile audit are included at the end. Prove every statement yourself.

## A. Digit-kernel setup and 1D calculus (§4.1–§4.2 of the claimed proof; proofs withheld)
## 4. Example S (N = 2, d = 1, symmetric kernel): (W3) ∧ (W4)_a ∧ ¬(W1) ∧ ¬(W2)_a

By F2 a counterexample whose conclusion is (W1) or (W3) needs a non-antisymmetric kernel. Here K is symmetric. The idea:
two parallel layers at distance 2η carry *complementary* densities χ_G and χ_{G^c}, so that every set containing both layers
over an interval J sees the density 1_J, on which the kernel is neutral, while a cube face between the layers sees χ_G
alone. A sparse-scale "digit" kernel and an exact periodisation identity make B(χ_G, χ_G) computable.

### 4.1 Periodisation and the digit kernel
Fix ω ∈ C_c^∞((−1/8,1/8)), ω ≥ 0, ∫ω = 1, and put g := ω * 1_{[3/4,7/4]}. Then g ∈ C_c^∞((5/8,15/8)), 0 ≤ g ≤ 1, ∫g = 1 and
Σ_{n∈ℤ} g(s+n) = (ω * Σ_n 1_{[3/4,7/4]}(·+n))(s) = 1 for all s. Put Θ(z) := g(|z|) (z ∈ ℝ², smooth since g = 0 near 0) and, on ℝ,
θ_j(s) := 2^j g(2^j|s|); ∫θ_j = 2.

**Lemma 4.1 (periodisation).** If P: ℝ → ℝ is bounded, measurable and 2^{−j}-periodic, then (θ_j * P)(t) = 2·2^j∫_0^{2^{−j}}P
for every t.

*Digits.* For t ∈ ℝ let b_1b_2… be the binary digits of frac(t) (a.e. unique). Fix an integer M ≥ 6 and an odd k ≥ 3. For
1 ≤ i ≤ k put s_i(t) := +1 if (b_{Mi+1}, b_{Mi+2}) ∈ {00, 11} and −1 otherwise (so s_i = sign cos(2π2^{Mi}t) a.e.),
S := Σ_i s_i, G := {t ∈ [−1/2,1/2): S(t) > 0}. Under Lebesgue measure on [−1/2,1/2) the digits are i.i.d. fair bits, so the s_i
are i.i.d. uniform signs (disjoint digit pairs). Write c_i(t) := cos(2π2^{Mi}t), θ_i := θ_{Mi}, θ_i^ε := θ_i 1_{|s|>ε}, and
  B^ε(f,f') := Σ_{i=1}^k [∫ c_i f' (θ_i^ε * f) + ∫ c_i f (θ_i^ε * f')]   (B := B^0).
This is the bilinear form ∫∫ f'(t)f(u)K₁(t,u)1_{|t−u|>ε}, K₁(t,u) := Σ_i 2^{Mi}[c_i(t)+c_i(u)]g(2^{Mi}|t−u|).

**Lemma 4.2 (main term).** B(χ_G, χ_G) ≥ √k/(2√2 π) − k(8π+256)2^{−M} and B(1_I, χ_G) ≥ (√2/π)√k − k(8π+144)2^{−M}, I := [−1/2,1/2).


**Lemma 4.3 (neutral intervals, size, adjacency).** For every ε ≥ 0:
(a) |B^ε(1_J,1_J)| ≤ 37|J| for every interval J;
(b) |B^ε(f,f')| ≤ 4·n(ℓ)·min(‖f‖₁,‖f'‖₁) if 0 ≤ f,f' ≤ 1 are supported in an interval of length ℓ, n(ℓ) := #{i ≤ k : 2^{−Mi} < 2ℓ};
(c) |B^ε(1_E,1_F)| ≤ 66ℓ if F is an interval, E is a union of at most two intervals, E ∩ F = ∅, and E ∪ F ⊂ an interval of length ℓ.

*The kernel.* Let M_k be the least integer ≥ 6 with 2^{M_k} ≥ 1200k, η_k := 2^{−2M_kk}, Y_k := 10k², for odd k ≥ 3. Fix
ζ ∈ C_c^∞((−1/4,1/4)) with 0 ≤ ζ ≤ 1 and ζ = 1 on [−1/8,1/8]. Let G_k, c_{k,i}, B_k^ε denote the objects above with (M,k) = (M_k,k),
and
  K(x,y) := Σ_{k odd ≥3} Σ_{i=1}^{k} 2^{M_ki}[φ_{k,i}(x)+φ_{k,i}(y)] Θ(2^{M_ki}(x−y)),  φ_{k,i}(x) := ζ(x₂−Y_k)cos(2π2^{M_ki}x₁).
The (k,i) term vanishes unless 2^{−M_ki}/2 < |x−y| < 2^{1−M_ki} (≤ 1/32) and min(|x₂−Y_k|,|y₂−Y_k|) < 1/4; the annuli for
different i are disjoint (2^{M_k} > 4), and the horizontal strips for different k are disjoint. So at each (x,y) at most one term
is non-zero, K is C^∞ off the diagonal, symmetric, |K(x,y)| ≤ 2·2^{M_ki}·‖g‖_∞ ≤ 4/|x−y|, and
|∇_xK| + |∇_yK| ≤ 2·2^{2M_ki}(‖ζ'‖_∞ + 2π + 2‖g'‖_∞) ≤ C₁/|x−y|²; hence the Hölder (here Lipschitz) CZ condition. [proved]

### 4.2 The measure
Block k: inner layer L_k^− := G_k × {Y_k−η_k}, outer layer L_k^+ := (I\G_k) × {Y_k+η_k}, spine V_k := {0} × [Y_k−k−1, Y_k−1]. Put
μ₀ := Σ_k H¹|_{L_k^−∪L_k^+∪V_k}, U_k := L_k^−∪L_k^+∪V_k. Consecutive blocks are at distance ≥ 39k > 2. Growth: a disc of radius
r ≤ 1 meets one block, with μ₀-mass ≤ 2r+2r+2r; a disc of radius r > 1 meets the line {x₁ = 0} (all spines) in length ≤ 2r and the
layers (mass 1 per block) of at most 1+r blocks; so μ₀(B(x,r)) ≤ 6r and μ := μ₀/6 has μ(B(x,r)) ≤ r. [proved]

*Where K lives.* If (x,y) ∈ supp μ₀ × supp μ₀ and K(x,y) ≠ 0, then both points are within vertical distance 1/4+1/32 of some
Y_k, hence both lie in L_k^−∪L_k^+. So the spines are invisible to K and different blocks do not interact. On a horizontal line
at height Y_k ± η_k, K(x,y) = K₁(x₁,y₁) (ζ = 1 there). [proved]

**Lemma 4.4 (offset).** Let E^−, E^+ ⊂ I be Borel and write x = (t, Y_k−η_k), y = (u, Y_k+η_k). Then
  |∫_{E^−}∫_{E^+} 1_{|x−y|>ε}K(x,y) du dt − ∫_{E^−}∫_{E^+} 1_{|t−u|>ε}K₁(t,u) du dt| ≤ (‖g'‖_∞+1)·min(|E^−|,|E^+|),
i.e. the interaction of the two layers equals the 1D form B_k^ε evaluated on the projected densities, up to this error.

Consequently, for a Borel set E, writing f_E^− := projection density of E ∩ L_k^− (i.e. χ_{G_k ∩ {t : (t,Y_k−η_k) ∈ E}}),
f_E^+ likewise, and f_E := f_E^− + f_E^+:
  Φ_ε(E ∩ (L_k^−∪L_k^+)) = B_k^ε(f_E, f_E) + O(2(‖g'‖+1)μ₀(E∩U_k)),  P_ε(F, E)|_{block k} = B_k^ε(f_F, f_E) + O(2(‖g'‖+1)μ₀((E∪F)∩U_k)).   (4.1)

### 4.3 Verification

## B. Lemma Q, Example R (§6; proofs withheld)
## 6. The pairs (W2)⇒(W1) and (W4)⇒(W3): a dyadic lemma and Example R

### 6.1 Reduction and Lemma Q

In §4 the failure of (W1) came together with the failure of (W2), because with complementary layers the (W2) quantity is
B(1_I, θ) (θ := inner density) and the (W1) quantity is B(θ,θ). With the digit calculus of Lemma 4.2, a density θ that is a
function of the block signs, and kernel amplitudes λ_i(x) (functions of the coarser block signs, smoothed at scale
2^{3−Mi}, so |∇λ_i| ≲ 2^{Mi}) inserted into φ_{k,i}, one gets on every dyadic "node" interval J at level l (an atom of the
first l block signs), with θ_i := E[θ | s_1..s_i], θ_i − θ_{i−1} = d_is_i:
  B(1_J, θ1_J) = (4/π)|J|·E_J[Σ_{i>l} λ_i d_i] + small,  B(θ1_J, θ1_J) = (8/π)|J|·E_J[Σ_{i>l} λ_i θ_{i−1} d_i] + small.
For cubes and flat complementary layers (no spine needed), (W2) reduces to the first quantity being O(|J|) uniformly over node
intervals (general intervals: Lemma R2 below), and ¬(W1) to the second being unbounded. This leads to:

**Lemma Q (dyadic model).** For every n ≥ 2^{10} there are a martingale θ_i = E[θ|F_i] (F_i := σ(s_1..s_i), s_l i.i.d. fair
signs) with θ ∈ [0,1], θ_i − θ_{i−1} = d_is_i, and F_{i−1}-measurable λ_i ∈ [−1,1], such that
  (a) |E[Σ_{i>l}λ_id_i | F_l]| ≤ 1 for all l and all atoms of F_l,  (b) E[Σ_{i=1}^n λ_iθ_{i−1}d_i] ≥ 7·10^{−4}·n^{1/4}.


### 6.2 Example R (N = 2, d = 1, symmetric kernel): (W2)_a ∧ ¬(W1)

*Data.* For each integer n ≥ 2^{10} take (θ, λ_i, d_i) from Lemma Q (on n signs). Let M_n be the least integer ≥ 12 with
2^{M_n} ≥ 2^{14}n, η_n := 2^{−2M_nn}, Y_n := 10n². With M = M_n and the digit signs s_i(t) of §4.1 (i ≤ n), put
θ(t) := θ(s_1(t),…,s_n(t)) ∈ [0,1] and λ_i(t) := λ_i(s_1(t),…,s_{i−1}(t)). A *level-l node* is a dyadic interval of length
2^{−(Ml+2)} (l ≥ 1), or a unit interval (l = 0); λ_i is constant on level-(i−1) nodes. Let Λ_i := λ_i * ρ_{w_i}, w_i := 2^{3−Mi},
ρ_w := w^{−1}ρ(·/w), ρ ∈ C_c^∞((−1,1)), ρ ≥ 0, ∫ρ = 1. Then |Λ_i| ≤ 1, |Λ_i'| ≤ 2‖ρ‖_∞/w_i ≤ ‖ρ‖_∞2^{Mi}, and Λ_i = λ_i outside
the w_i-neighbourhood of the level-(i−1) node endpoints.
*Kernel.* K(x,y) := Σ_nΣ_{i=1}^{n} 2^{M_ni}[φ_{n,i}(x)+φ_{n,i}(y)]Θ(2^{M_ni}(x−y)), φ_{n,i}(x) := ζ(x₂−Y_n)Λ_i(x₁)cos(2π2^{M_ni}x₁).
The verification of §4.1 applies (|∇φ_{n,i}| ≤ (‖ζ'‖_∞+‖ρ‖_∞+2π)2^{M_ni}): K is a smooth symmetric CZ kernel, d = 1. [proved]
*Measure.* μ₀ := Σ_n [θ(t)dt ⊗ δ_{Y_n−η_n} + (1−θ(t))dt ⊗ δ_{Y_n+η_n}], t ∈ I (no spine). Each layer has density ≤ 1 and each
block mass 1, so μ₀(B(x,r)) ≤ 4r. [proved]
*1D calculus.* B^ε(f,f') := Σ_i[∫Λ_ic_if'(θ_i^ε*f) + ∫Λ_ic_if(θ_i^ε*f')]. Lemma 4.3 holds verbatim, with f' = θ1_F allowed in
(c), since its proof only uses |Λ_ic_i| ≤ 1 and 0 ≤ θ ≤ 1. Lemma 4.4 and (4.1) hold with f_E^− := θ·1{t : (t,Y_n−η_n) ∈ E},
f_E^+ := (1−θ)·1{t : (t,Y_n+η_n) ∈ E}. [proved]

**Lemma R1 (main terms).** Let J be a level-l node in I. For ε < 2^{−M n}/2,
  B(1_J, θ1_J) = (4/π)|J|E_J[Σ_{i>l}λ_id_i] + e₁,  B(θ1_J, θ1_J) = (8/π)|J|E_J[Σ_{i>l}λ_iθ_{i−1}d_i] + e₂,  |e₁|,|e₂| ≤ n2^{12−M}|J|,
where E_J is the average over J (on J the block signs of levels > l are i.i.d. fair). For general ε the first identity holds
with Σ_{i>l} replaced by the sum over untruncated scales (2^{−Mi}/2 > ε) and an extra error ≤ 4|J| from the (at most one)
partially truncated scale (Lemma 4.3(b)).

**Lemma R2 (all intervals).** For every interval J ⊂ I and every ε > 0: |B^ε(1_J,θ1_J)| ≤ 33|J| and |B^ε(1_J,1_J)| ≤ 44|J|.

**Verification (claims only).** (i) ¬(W1): for the squares Q_n := I × [Y_n−1, Y_n] (which contain exactly the inner layer of block n),
Φ_ε(Q_n) ≥ (8/π)·7·10^{−4}n^{1/4} − 1/4 for small ε, while μ₀(AQ_n) ≤ 1 for fixed A and large n. (ii) (W2)_a holds (with A = a; see the
corrections in §D): |P_ε(aQ,Q)| = |P_ε(Q,aQ)| ≤ C_a μ₀(aQ) for every square Q and every ε > 0.

**Conclusion R.** (W2)_a ⇏ (W1) for every a > 1 (N = 2, d = 1, symmetric smooth kernel). [proved]
With diagonal layers in place of horizontal ones, the same construction gives (W4)_a ∧ ¬(W3) (Example R′, §5.1). [proved]
The growth is only ≈ (log(1/η))^{1/4}; by the upper bound below this is the best this mechanism can give.

## C. Example R′ (§5.1): data and claims (proofs withheld)
Diagonal block coordinates (from §5 of the claimed proof): e := (1,1)/√2, e^⊥ := (−1,1)/√2, t_n(x) := ⟨x − p_n, e⟩, s_n(x) := ⟨x − p_n, e^⊥⟩;
the kernel is that of §A with φ_{n,i} as below; the layers are segments in the direction e at distance η_n on either side of the line p_n + ℝe.
*Data.* For n ≥ 2^{10} take M_n, η_n, θ, λ_i, Λ_i as in §6.2, p_n := (0, Y'_n) with Y'_{2^{10}} := 0, Y'_{n+1} := Y'_n + n/η_{n+1},
block coordinates t_n, s_n as above, φ_{n,i}(x) := ζ(s_n(x))Λ_i(t_n(x))cos(2π2^{M_ni}t_n(x)), and block n consisting of
L_n^− := {p_n + te − η_ne^⊥ : t ∈ I} with density θ(t)dt and L_n^+ := {p_n + te + η_ne^⊥ : t ∈ I} with density (1−θ(t))dt. As
above, K is a smooth symmetric CZ kernel, μ₀(B(x,r)) ≤ 4r, and the 1D calculus of §6.2 (Lemmas 4.3, 4.4, (4.1), R1, R2) holds
verbatim in the coordinate t_n. Write θ_− := θ, θ_+ := 1−θ. [proved]

**Claim ¬(W3).** The discs B_n := B̄(p_n − R_ne^⊥, R_n), R_n := 1/(4η_n), contain L_n^− and miss L_n^+, AB_n meets no other block for n large, and
Φ_ε(B_n) ≥ (8/π)·7·10^{−4}n^{1/4} − 1/4 for ε < 2^{−M_nn}/2, while μ₀(AB_n) ≤ 1.

**Claim (W4)_a with A = 3a.** For every disc B and every ε > 0, |P_ε(aB,B)| and |P_ε(B,aB)| are ≤ C_a μ₀(3aB).

**Conclusion R′.** For every a > 1 there are μ on ℝ² with μ(B(x,r)) ≤ r and a smooth symmetric CZ kernel (d = 1) with (W4)_a but not (W3).

## D. Corrections from the hostile audit (apply them)
- R-1: (W2)_a holds with A = a (not A = 1).
- R-2: case (γ) of the (W2)_a verification also needs, for the finitely many blocks n < n₀(a) with ℓ < 4η_n/(a−1), the bound
  |P_ε(aQ,Q)|_n| ≤ 4n₀(a)μ₀(Q∩U_n) + 2(‖g′‖+1)μ₀(aQ∩U_n) (Lemma 4.3(b) and (4.1)).
- R-3: "Lemma 4.3 holds verbatim" should read: Lemma 4.3(b),(c) hold verbatim (also with a [0,1]-weight on F in (c)); Lemma 4.3(a) is replaced
  by Lemma R2(iii).
- R-4: in Lemma R2(ii) the constant 33 may need to be 37 (or the scale count tightened).
- Cosmetic: in the diagonal versions, distinct lines are 3/(√2η₅) apart; cubes are axis-parallel.
