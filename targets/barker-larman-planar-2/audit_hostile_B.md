Curated by Paata Ivanisvili

# N116, planar Barker–Larman problem: hostile audit B

**Object:** `constructor_A.md`, md5 b2d8467c4b6ea5c035b554d7821a1a6d (checked before and after reading). Not opened: every `blind_*` file, `audit_hostile_A.md`, `code_audit_A/`.
**Time:** started 21 December 2026, 22:47 PT. **Code:** `code_audit_B/` (own code, ball arithmetic rounded to midpoints, one process at low priority).

STATUS: FINISHED, 22 December 2026, 00:57 PT.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 2 (exact reduction to an invariant graph of F_f) | VALID |
| Section 2 (standard form, types, time reversal) and Lemma 4, (3.6)–(3.9) | VALID |
| (G1)–(G7), Lemmas 5 and 6 | VALID |
| **Lemma 7 (stage lemma)** | **VALID**; re-derived below with explicit powers, p = 7 is enough |
| **Lemma 8 (closing one loop)** | **VALID**; all inequalities hold for every j |
| Lemmas 9, 10, 11 | VALID |
| Independence of the two loops, 9.1–9.2 | VALID |
| Smoothness of R at the two fixed points, 9.3 | VALID; a shorter argument is given in Section 5 |
| **Theorem 1 (uniqueness fails in the plane)** | **VALID** |
| Novelty | NEW AS FAR AS WE CAN TELL (Section 8) |

No mathematical fix is required. Two editorial corrections are listed in Section 9. I tried to break the theorem in the ways of Section 6 and did not succeed.

---

## 1. Task (a): the first-order effect of one correction, from scratch

**1.1. Set-up in my notation.** Work on one side of the fixed point P, y > 0 is the distance to P on the u-axis. Let K be the kinetic function of the arriving branch, K(t) = t + ½ςt² + O(t³), and K*(t) = −K(−t) = t − ½ςt² + O(t³). An *incoming map* for a kinetic function H is an increasing map T with 0 < T(y) < y and

H(T(y) − y) − H(y − T^{-1}(y)) = φ(y). (1)

The arriving orbits are y_{n+1} = A(y_n), where A solves (1) with H = K. The departing orbits, read backwards in time, are y_{n+1} = B(y_n), where B solves (1) with H = K* *for the same φ*: reversing a sequence turns K(t) into −K(−t). So one function φ determines two maps A, B, and A = B if K is odd.
Put p_T(y) = H(y − T^{-1}(y)); then H(T(y) − y) = p_T(T(y)) and (1) says φ = p_T∘T − p_T. With primitives P_T' = p_T, Φ' = φ, 𝖧' = H,

Φ = P_T∘T − P_T − 𝖧(T − id) + const, (2)

because the derivative of the right side is p_T(T)T' − p_T − H(T−id)(T'−1) and H(T−id) = p_T(T).

**1.2. Change of the departing branch.** Replace p_B by p_B + b' with b' of compact support in (0,∞). This prescribes B^{-1}(y) = y − (K*)^{-1}(p_B(y) + b'(y)), hence the new map B_b, hence the new φ_b. Subtracting (2) for the two maps gives exactly

Φ₁ := Φ_b − Φ = b∘B_b − b + ∫_{B(y)}^{B_b(y)} [p_B(z) − K*(z − y)] dz. (3)

The integrand vanishes at z = B(y), so the integral is quadratic in b (envelope effect), and Φ₁ = b∘B − b + O(b²). Φ₁ = 0 outside a compact set, because b∘B_b − b = 0 when y and B_b(y) are on the same side of supp b'. This holds even if b has different constants on the two sides, because only b' and differences b∘B − b occur.

**1.3. Change of the arriving branch.** Let the arriving curve be p_A + R'. The same subtraction gives exactly

R∘A_R − R + ∫_{A}^{A_R} [p_A(z) − K(z − y)] dz = Φ₁ + flux, (4)

where "flux" is a constant. To first order R∘A − R = b∘B − b, so along an orbit that crosses the support of b'

R(A^n y) − R(y) = Σ_i (b∘B − b)(A^i y) = Σ_i (b∘B − b∘A)(A^i y) + [b at the end − b at the start]. (5)

**So the arriving curve feels only the difference of the maps B and A.** For odd K nothing can be corrected.

**1.4. Size.** Comparing second Taylor coefficients in (1): A(y) = λy − ςαy² + …, B(y) = λy + ςαy² + …, with

α = ½(1−λ)²λ(1+λ)/(1+λ+λ²) = κ²/3·(1 + O(κ)). (6)

(Here λ = e^{−κ} is the multiplier.) In time coordinates y = Ỹ(s), B: s ↦ s+1, y = Y(x), A: x ↦ x+1, s = ψ(x) = x + θ(x), (6) becomes

a₁(x) = ψ(x+1) − ψ(x) − 1 = (B−A)(y)/(κλy)·(1+O(y)) = ς·(2/3)κe^{−κx}(1 + O(κ + e^{−κx})), θ(x) = −ς(2/3)e^{−κx}(1 + …). (7)

This agrees with (3.8). *a₁ does not vanish*: its leading coefficient is 2c_ς/κ → 2ς/3, the error is uniform in δ by the difference estimate in Lemma 4 (which I checked: it gives |𝒴₊ − 𝒴₋| ≤ Cκ|ζ|², i.e. exactly the factor κ that is needed for |θ| ≤ Cζ and not Cζ/κ). My own power series confirm it: a₁/((1−λ)ζ) at ζ = 0.03 is 0.6536, 0.6642, 0.6663, 0.6664 for δ = 0.2, 0.1, 0.05, 0.02 (ς = +), and −0.6452, …, −0.6654 (ς = −).

With b̂(s) = b(Ỹ(s)), (5) reads

R_after − R_before = Σ_n [b̂(ψ(x+n)+1) − b̂(ψ(x+n+1))] = −Σ_n a₁(x+n)b̂'(x+n+1) − 𝖫, (8)
|𝖫| ≤ Σ_n |a₁|(|θ| + |a₁|) sup|b̂''|. (9)

This is the claim of the audited text, with the right sign. The relative error is O(e^{−κx}) and costs one derivative of b̂'. If b̂' ~ E/a₁, then 𝖫 = O(ζ)·(E, E'): **one derivative, one factor ζ, and no negative power of κ**. To leading order 𝖫 ≈ θE' with θ taken at the place of the correction (the correction removes E up to an infinitesimal shift by θ), so for E = cos 2πkx the factor should be (2/3)·2πk·ζ_b = 4.19kζ_b, where ζ_b is e^{−κx} at that place. Measured with `one_stage.py A` for δ = 0.2, 0.1, 0.05, 0.025, ζ = 10⁻², 10⁻³, 10⁻⁴, k = 1, 2, 4, 8 and both signs: sup|𝖫|/(kζ_b) lies between 3.7 and 4.9 in all 96 cases, and tends to about 4.2.

**1.5. Which deviations can be removed; where a constant or a zero mode could be lost.** Let E be the potential of the deviation, E' = rY'.

* *Periodic E.* The main term T[b̂'](x) = Σ_n a₁(x+n)b̂'(x+n+1) is 1-periodic. For every 1-periodic E and **every** constant c the choice b̂'(s+1) = χ(s)(E(s)+c)/a₁(s), χ a partition of unity, gives T[b̂'] = E + c. So every periodic E is removed up to a constant, at all frequencies formally, and with a small error for frequencies k ≪ 1/ζ.
* *The constant.* E is defined only up to a constant; only E' has a meaning. The audited text fixes c = c_E so that b̂ itself has compact support. By 1.2 this is not even necessary: with another c the change φ₁ is still compactly supported with ∫φ₁ = 0, and (5) only gets another additive constant. Nothing is lost here.
* *The zero Fourier mode of E' (flux).* It cannot be removed by any compactly supported change with single-valued potential: by (4) the number R(x_1) − R(x) + (quadratic integral) is the same constant before and after the stage. So it must be zero from the start. It is: the constant in (4) for the incoming curve is Φ₀(π/2) − Φ₀(0) = ∫₀^{π/2}φ₀ = 0 (Lemma 10(d), checked), and it stays *exactly* zero at all later stages because every V₁ has compact support. This is what 𝖶(ii) says, and 𝖶(ii) is an exact relation, not an approximate one.
* *Non-periodic part.* 𝖶(ii) gives E(x+1) − E(x) = O(e²/(κζ)²), quadratic. This is used in (6.11).

So an *arbitrary* function E with non-zero mean of E' cannot be removed, but such an E never occurs; every deviation of a curve that comes from the other copy of P can be removed, if it is small and regular enough for (10). The text states this correctly. Numerically (δ = 0.08, after one stage, sup|rY'| = 2.9·10⁻²⁵) the zero mode of rY' is 7.5·10⁻³⁵ with 128 nodes and 1.8·10⁻³⁹ with 256 nodes: it is an aliasing error, not a flux.

---

## 2. Task (b): the quadratic remainder and the bookkeeping

**2.1. Lemma 7 with all powers.** Write μ = κζ. Hypotheses that I use: ‖E'‖ ≤ e, ζ ≤ cΔ, and

e ≤ cμ³Δ³. (10)

All norms are those of (4.1), the radius drops by Δ/16 where a composition or a derivative occurs; a composition with id + s + ξ needs ‖ξ‖ ≤ cΔ, a derivative costs CΔ^{−2}.

| quantity | bound | reason |
|---|---|---|
| E, c_E | 4e | (G6), χ/a₁ has constant sign |
| b̂', b̂ | Ce/μ | \|1/a₁\| ≤ C/μ |
| β = b'∘Ỹ | Ce/μ² | \|1/Ỹ'\| ≤ C/μ |
| ν, ν̃ (shift of B) | Ce/μ³ | Lemma 5 type argument; ≤ cΔ by (10) |
| integral in (6.4) | C(μ‖ν̃‖)² ≤ Ce²/μ⁴ | integrand vanishes at the lower end |
| b̂(·+1+ν̃) − b̂(·+1) | ‖ν̃‖‖b̂'‖ ≤ Ce²/μ⁴ | (G3') |
| v₁ = V₁∘Ỹ | Ce/μ | |
| φ₁∘Y | CΔ^{−2}e/μ² | one derivative; ψ = id + θ needs ζ ≤ cΔ |
| r_n, s_n (n ≤ 13) | CΔ^{−2}e/μ² | Lemma 5; ≤ cμ by (10) |
| η_n, ξ_n | CΔ^{−2}e/μ³ | Lemma 5; ≤ cΔ by (10), here all three powers of Δ are used |
| J_n | CΔ^{−4}e²/μ⁴ | Lemma 5 |
| V₁(Y(x_i)) − V₁(Y(x+i)) | ‖ξ_i‖‖φ₁Y'‖ ≤ CΔ^{−4}e²/μ⁴ | (V₁∘Y)' = (φ₁∘Y)Y' has norm CΔ^{−2}e/μ |
| E(x±1) − E(x) | Ce²/μ² | 𝖶(ii) |
| 𝖫 | C·μ·ζ·Δ^{−2}·e/μ = CζΔ^{−2}e | the powers of μ cancel exactly |

Hence 𝖤_n = −c_E − 𝖫 + Q with ‖Q‖ ≤ CΔ^{−4}μ^{−4}e², and after one more derivative

**e' ≤ C(ζΔ^{−4} + Δ^{−6}μ^{−4}e)e.** (11)

This is (6.1) with p = 7 (one power of Λ is spent on the constant). There is no hidden negative power of κ in the linear term. *Numerical check of the quadratic term* (`one_stage.py B`, full nonlinear orbits, amplitudes e and e/1000, δ = 0.2, 0.1, 0.05, ζ from 2·10⁻² to 3·10⁻⁴): sup|Q|/e² is the same for both amplitudes, it behaves like μ^{−3.0}, and μ⁴·sup|Q|/e² ≤ 9.5·10². So the bound μ^{−4} is right and even not sharp.

The budget of radii is respected: b̂' in ϱ₀, ν̃ in ϱ₁, v₁ in ϱ₂, v₁' in ϱ₃, φ₁∘Y in ϱ₄, orbits and 𝖫 in ϱ₅, the inverse positions in ϱ₆, the composition in ϱ₇, the last derivative in ϱ₈ = ϱ − Δ/2. I also checked the logic of Steps 1–6 line by line: supports ([X+5.8, X+7.2] for b̂', [X+4.8, X+6.2] for ν̃, [X+4.8, X+7.2] for φ₁); 2 ≤ i ≤ 7 in (6.8); only m = −1, 0, 1 in (6.11); 𝖶(ii) is applied at x and at x−1 with all points in [X, X+3]; the two descriptions n = 9 and n = 11 of the new window overlap near X+11.5; the definition of Ē and r̄ does not depend on n, by the *exact* invariance of the initial curve (here l ∈ {1,2}); 𝖶(ii) for the new window is exact because φ₁ = 0 at positions ≥ X+10. All correct.

**2.2. Lemma 8 for every j.** Put t = κj. For (7.1): κζ_j ≥ ½δ⁷e^{−10t}, Δ_j ≥ cδe^{−2t}, ΣΔ_j ≤ (ϱ_*/8)(κ+1) ≤ ϱ_*/4.

* ζ_j/Δ_j ≤ Cδ⁵(1+t)²e^{−10t} ≤ Cδ⁵.
* *Is ζ_jΔ_j^{−4} small for all j?* Yes: ζ_jΔ_j^{−4} ≤ (8/ϱ_*)⁴δ⁶κ^{−4}(1+t)⁸e^{−10t} ≤ (8/ϱ_*)⁴δ²e^{−2t}, since κ ≥ δ and 1+t ≤ e^t. The factor δ⁶ in ζ₀ is used here, against κ^{−4} from Δ₀^{−4}.
* *Hypothesis (10) and the quadratic term:* Δ_j^{−6}(κζ_j)^{−4}e_j ≤ Cδ^{−34}e^{52t}·δ^{N₀}δ^je^{−κj(j−1)} ≤ Cδ^{N₀−34}(δe^{52κ})^j. With N₀ = 66 this is ≤ δe^{−2t} for all j. So e_{j+1} ≤ δe^{−2κj}e_j, which is the recursion e_j = e₀δ^je^{−κj(j−1)}.
* *Does e_j beat every amplification Λ_j^q?* log(e_jΛ_j^q) ≤ log e₀ + 8q log(1/δ) + C_q − j log(1/δ) − κj(j−1) + 12qκj. For fixed q the term j log(1/δ) wins against 12qκj when δ is small, and for fixed δ the term κj² wins for every q. So all derivatives of all corrections tend to 0 at P faster than every power of y.

`bookkeeping.py` evaluates all these quantities in logarithms for all j up to κj = 60, with constants C = 10³ and 10⁶ put in on purpose; for δ small enough (δ ≤ 10⁻¹¹ and 10⁻¹³) every maximum over j is below 1; the bounds decrease in κj, so the first stages are the critical ones.

**2.3. Do the losses of derivatives add up?** This was my main suspicion, since each stage loses two derivatives and there are infinitely many stages. In a fixed C^k scale the scheme would not close; in the Gevrey-2 scale the j-th stage costs a factor of size about j², while ζ_j decreases geometrically. I tested this directly: `linear_chain.py` iterates the exact linear stage operator (E ↦ −𝖫) in high precision with up to 2048 nodes.

| stage j (δ = 0.1) | 0 | 1 | 2 | 3 | 5 | 7 | 9 | 11 |
|---|---|---|---|---|---|---|---|---|
| ζ at the correction | 5.6·10⁻³ | 7.6·10⁻⁴ | 1.0·10⁻⁴ | 1.4·10⁻⁵ | 2.6·10⁻⁷ | 4.7·10⁻⁹ | 8.7·10⁻¹¹ | 1.6·10⁻¹² |
| factor of sup\|E'\| divided by ζ | 4.4 | 10 | 23 | 57 | 151 | 245 | 393 | 552 |
| mean frequency of E afterwards | 1.3 | 2.3 | 5.9 | 13 | 32 | 56 | 86 | 122 |

The mean frequency grows like j² and the factor like a power of j, exactly as the Gevrey-2 bookkeeping predicts, and the product of the twelve factors is 10^{−60.2}. The same happens for δ = 0.05, ς = −. In the norm of the proof, with the radii (7.1) and ϱ_* = 0.2, the constant C_j = ‖E_{j+1}'‖Δ_j⁴/(ζ_j‖E_j'‖) stays below 2·10⁻⁹ and decreases, so (6.1) holds with a very large margin.

---

## 3. Task (c): the four local branches

| side of P | branch that arrives | branch that departs | f there | which loop is closed by it |
|---|---|---|---|---|
| right, u > 0 (ς = −; y = u, q = 1−S) | upper loop U (S > 1), W^s | lower loop L (S < 1), W^u | f = −φ₋ | U |
| left, u < 0 (ς = +; y = −u, q = S−1) | lower loop L (S < 1), W^s | upper loop U (S > 1), W^u | f(−y) = φ₊(y) | L |

1. *Data.* The deviation r₀ of U on the right depends on f only through the part of U outside {|u| < 2δ⁶} modulo π/2. That part is the unperturbed unstable curve: U departs on the left side along w̃⁰ + b' with b supported in y ≤ 2δ⁶, so as a *set* it is unchanged for y ≥ 2δ⁶. (The dynamics on it gets a phase shift when it crosses the correction, but r₀ is a function of the position, so the phase does not matter. This is the only point where the two loops could have interacted.) The same with left and right exchanged. So the two schemes are independent, and no iteration between them is needed.
2. *Not overdetermined.* On each side there is one free function φ_ς. The departing branch is a function of φ_ς. Only the arriving branch has to be equal to something prescribed. One function, one condition. f is corrected on (0, 2δ⁶) only for U and on (−2δ⁶, 0) only for L.
3. *Accumulation.* On each side φ₁ = Σφ₁^{(j)} with disjoint supports, and stage j changes the arriving curve only at positions beyond X_j + 4.7, so earlier stages are not disturbed.
4. *Signs.* I re-derived (2.3), (2.5), (2.7), (9.2), (9.3) by hand. In (9.3) the departing curve on the side −ς has type −(−ς) = ς, as stated.

*Test with everything switched on together* (`two_loops.py`): f = f₀ + corrections on both sides, only the map F_f in the coordinates (u,S) is iterated, and both departing branches start deep below all corrections. sup|rY'| at the windows (10 units of time apart, as in the proof):

| | start | stage 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| δ = 0.08, loop L (left side) | 4.9·10⁻²⁴ | 2.9·10⁻²⁵ | 4.7·10⁻²⁷ | 4.5·10⁻²⁹ | 2.2·10⁻³¹ | 4.7·10⁻³⁴ |
| δ = 0.08, loop U (right side) | 3.6·10⁻²⁷ | 2.1·10⁻²⁸ | 3.6·10⁻³⁰ | 3.1·10⁻³² | 1.5·10⁻³⁴ | 2.8·10⁻³⁷ |
| δ = 0.06, loop L | 7.9·10⁻³³ | 3.3·10⁻³⁴ | 7.6·10⁻³⁶ | 1.1·10⁻³⁷ | | |
| δ = 0.06, loop U | 3.1·10⁻³⁶ | 1.3·10⁻³⁷ | 3.0·10⁻³⁹ | 4.7·10⁻⁴¹ | | |

(256 and 96 nodes; the last entries are values on the grid, harmonics beyond the grid are not corrected.) The factors for δ = 0.08 are 0.060, 0.016, 0.0095, 0.0049, 0.0021 for L and 0.059, 0.017, 0.0088, 0.0048, 0.0018 for U: both loops improve at the same time, faster and faster. Above the corrections the departing branches agree with the unperturbed unstable curves to a relative error 2·10⁻⁹⁷, although they are changed by a relative amount of 10⁻¹⁶ to 10⁻¹⁹ inside.

*The same test in the parameter range of the proof itself:* δ = 0.015, ζ₀ = 1.14·10⁻¹¹ ≈ δ⁶, windows 10 units apart, 900 bits, 512 nodes at stage 1. Here e₀ = 2.4·10⁻¹³⁹ < δ⁶⁶ = 4·10⁻¹²¹, as Lemma 8 with p = 7 requires. L: 2.4·10⁻¹³⁹ → 9.7·10⁻¹⁵⁰ → 3.2·10⁻¹⁶⁰; U: 5.3·10⁻¹⁴⁴ → 2.1·10⁻¹⁵⁴ → 6.7·10⁻¹⁶⁵. The first factor is 4.0·10⁻¹¹ = 4.1ζ_b, as (9) predicts, and the quadratic terms are invisible, as (11) predicts. The zero mode is 10⁻¹⁶⁹ after stage 1.

---

## 4. Task (d): Lemmas 9–11

* **Lemma 9.** Correct. The point is that 𝔽̂*(P dy) − P dy is exact on the cylinder ℝ/(π/2)ℤ × (−2,2): the first factor changes it by d(−δcos(4y)/4), which is single-valued, the second by d(function of P). Hence the error field at each order has a *single-valued* Hamiltonian, and H_N is π/2-periodic. The orders are right: 𝔽̂ − Φ_i = O(δ^{i+2}) and H_N∘𝔽̂ − H_N = O(δ^{N+2}).
* **Lemma 10.** Step 1 (the departing curve of (π/2,0) is given by the same series 𝒴_ς): checked by hand, φ₀(π/2−v) = −φ₀(v) is what makes it work. Step 2: Σλ^n ≤ 2/κ costs one power of δ; correct. Step 3: τ = −½log tan y is the time of the limit flow, dτ/dy = −1/sin 2y; the energy bound |h₀ − ¼| ≤ Cδ + nCδ² ≤ Cδ for n ≤ C/δ gives a constant C₁ that does not depend on n; the induction closes, because |P + sin 2y| ≤ C₁δ is re-derived from the energy at each step and is not propagated. The strip |Im x'| ≤ c₃/δ is respected with an error Cδ. Step 4: |τ̃'/δ − 1| ≤ ¼ follows from ℰ' = O(δ) by Cauchy in discs of radius c/δ, over C/δ steps; the disc argument for the image is correct for c₃ ≤ 0.1; both ends τ₄, τ₅ are inside with the stated margins (½log(3/4) = −0.144 > −0.25, and ½log 4 = 0.69 < ½log 10⁴ − 1.7 = 2.9). Step 5: H_N(0,0) = H_N(π/2,0) by periodicity, and ∂_PH_N = P + O(δ) ≠ 0, so |P_in − P^♭| ≤ C_Nδ^{N+1} in a complex neighbourhood of fixed size. Step 6: constant 0 because V₀(π/2) = V₀(0).
* **Lemma 11.** The exact relation (8.8) is Lemma 10(d) minus the same relation for the stable curve. In the propagation the deviation is *not* multiplied up step by step; it is recovered from the exact potential (Lemma 6), so only the factor 1/Y' appears. The powers in (8.9) are right (I recomputed: J_i ≤ Cē²δ^{−14}, η_i ≤ Cēδ^{−14}, 2δ^{−2} terms, t ≥ δ²/3 ≥ δ³). In the last step x^♯ = x₁(x) is within a small error in [X_*+1, X_*+3], hence in the interval where (8.8) holds.
* *Numerics* (`splitting.py`): sup|rY'| at ζ ≈ 0.04 divided by e^{−π²/(2δ)} is 1.0·10³ … 3.8·10³ (ς = +) and 4.9 … 1.6 (ς = −) for δ = 0.2 … 0.06; so the splitting is exponentially small, log sup/log δ grows from 11 to 26 and from 14 to 29. For complex x with |Im x| = 1, 2 the deviation grows by e^{2π|Im x|}/2, as for a single harmonic, when δ ≤ 0.12. This is the complex bound that the Gevrey norm at the start needs. (For δ = 0.2, ς = +, the line Im x = 2 already leaves the strip of width c/δ; no contradiction, δ has to be small.)

---

## 5. Task (e): the gluing

* (3.6) follows from 𝒴₋(ζ) = −𝒴₊(−ζ): m₋^{-1}(y) = −m₊^{-1}(−y), so w⁰₋(y) = K₋(y − m₋^{-1}(y)) = −K₊(−y − m₊^{-1}(−y)) = −w⁰₊(−y). My series give 0 difference to 90 digits.
* The two computations in 9.3 are correct: at u = 0 both sides are arriving branches (U from the right, L from the left), at u = π/2 both are departing branches.
* *Shorter argument, independent of (3.6).* f ∈ C^∞ by (9.1), so F_f is a C^∞ diffeomorphism and P is a hyperbolic fixed point with multipliers λ^{±1} (the corrections are flat at P). Near u = 0 (mod π) the graph of R consists of orbits that converge to P in the future, so it lies in the local stable manifold of P. Near u = π/2 it consists of orbits that converge to (π/2,1) in the past, so it lies in the local unstable manifold. Both are C^∞ curves, and they are graphs over the u-axis. So R is C^∞. I recommend to add this remark, because it shows that the smoothness at the fixed points cannot fail once f is C^∞ and both loops are closed.
* Slopes, computed twice (from w⁰₊ and from the eigenvectors of DF_f(P) = [[1+4δ², −1], [−4δ², 1]]): R'(0) = λ^{-1} − 1 > 0 and R'(π/2) = λ − 1 < 0. The two computations agree.

---

## 6. Task (f): attempts to disprove the theorem

1. *Flux.* If R(0) = R(π/2), then ∫₀^{π/2}D[R]du = ∫ S g'(S)dS over a closed path = 0. So f must have mean zero. The constructed f has: ∫φ₁ = 0 on each side, exactly.
2. *Area.* ∫r_K dθ = ½∫ℓ_K dθ (substitute v = θ + 2arctan R(θ) in (1.2)); K and Rot K agree trivially. The four lenses between ∂K and ∂Rot K have equal dθdr-area by symmetry, as the chord map requires.
3. *Action and Calabi invariant.* The lens between U and L is an F_f-invariant disc. The primitive h of F_f*(S du) − S du takes the same value at the two corners, again because ∫f = 0. The Calabi number of F_f on the disc is then just a number; no value is excluded.
4. *Rotation number and Barker–Larman's Lemma 2.* Rotation number 1/4 for both bodies, N = 4, even. K and Rot K have exactly four common boundary points, the vertices √2e^{i(π/4+kπ/2)} of the square circumscribed about the unit circle, and the sign of R − R* alternates. This is the minimal configuration allowed.
5. *Multipliers at the common Poncelet square.* The chord map T of ℓ has two transversal invariant curves ∂K, ∂Rot K through a 4-cycle; along ∂K the multiplier of T⁴ is λ^{-1}·λ·λ^{-1}·λ = 1, and the same along ∂Rot K. So DT⁴ must be the identity, which forces ℓ'(kπ/2) = 0. I checked that this holds: ℓ'(π/2) = R'(0) + R'(π/2) + f'(0) = (λ^{-1} − 1) + (λ − 1) − 4δ² = 0. This was the most promising way to a contradiction, and it is satisfied exactly.
6. *Barker–Larman's uniqueness for all lines at distance in (1−ε, 1), Yaskin–Zhang's theorem for two discs, and their Corollary 3.5 for origin-symmetric bodies.* No conflict: we control one centred disc only; the corollary needs D and −D to be different discs neither of which contains the other.
7. *Does the method prove too much?* For discs sec(πp/q)B with q odd a counterexample of this simple type cannot exist (N must be even). The chord map (v,S) ↦ (…, ℓ(v) − S) reverses orientation. For N = 4 the symmetry R(u+π) = R(u) replaces it by the orientation-preserving map F_f with S ↦ S + f(u). For odd N the N-th iterate of the chord map reverses orientation and exchanges the two sides of ∂K, and there is no such reduction. For odd kinetic functions K the stage is impossible by (5). So the argument does not prove a false statement in the neighbouring cases that I know.
8. *Direct construction of the body* (`body_check.py`): R is computed from the orbits of F_f with the corrections of five stages on both sides, δ = 0.08, and the chords of {(1+iR(u))e^{iu}} are found by intersecting tangent lines with the curve, without using Theorem 2. For three random v and for ten v inside the corrections (each stage, each side) |ℓ_K(v+π/2) − ℓ_K(v)| ≤ 5·10⁻⁸¹ (working precision and stopping rule), while R(v) − R(v+π/2) is up to 0.15. The only remaining defect is where the last window is glued to the stable curve: at most 1.2·10⁻³¹ on the right side and 1.5·10⁻²⁸ on the left side at the points tested. This is the size of |r| = |rY'|/|Y'| at the last window, which by the table in Section 3 falls in five stages from 1.0·10⁻²¹ to 2.8·10⁻²⁸ for L and from 7.2·10⁻²⁵ to 1.7·10⁻³¹ for U. So no obstruction shows up down to this size, far below the splitting that one starts with.
9. *The splitting scale.* The certified near-counterexample of the sheet with c₂ = 0.08 has R − 1 of size about 0.11, so its natural splitting scale is e^{−π²/0.23} ≈ 10⁻¹⁹; its defect 2.4·10⁻⁹⁰ is far below this. This also speaks for exact solutions near it.
10. *Aubry–Mather theory.* F_f is an exact twist map of the cylinder, and the graphs of R and R* are two essential invariant curves with the same rational rotation number. All orbits on such curves are action-minimising (for the sign of the action adapted to the twist), so every common periodic point must be minimising. Here the common points are exactly the copies of the hyperbolic fixed point P, which is the minimising one; the elliptic point (π/4, 1) lies between the curves. No conflict.

I found no invariant that forbids two different bodies with equal chord functions near √2B.

---

## 7. Other points checked line by line

* *Theorem 2.* Re-derived: |x(θ)| and arg give R₁ = R(θ), θ + 2arctan R(θ) = v; (1.3); D[R*](u) = D[R](u − π/2); period π is used in R(u − π/2) = R(u + π/2). ω' and the bounds (|ω'| ≤ 0.22/1.62 < ½) are right, so the curve is simple, closed and strictly convex. The direction that is needed is even shorter: (1.3) says ℓ_K(u + π/2) = [R(u) + R(u + π/2)] + f(u), and both terms have period π/2.
* *Lemma 4.* d_k = (1−λ^{k−1})(1−λ^{k+1}); μ_k/d_k ≤ 1/(1−λ) ≤ 2/κ; ν(𝒴) ≤ ρ + ν(h); the map contracts in {ν(h) ≤ C'ρ²} with ρ₀ independent of δ. Correct. c_ς re-derived.
* *(G1)–(G7).* Correct. In (G3) the inequality m!Πi!^{m_i} ≤ k! is the only non-routine step, and the word-counting proof is right (equality for k = m). A derivative costs (ϱ−ϱ')^{−2}.
* *Lemma 6.* Re-derived from q'dy' − q dy = d[V(y) + 𝒦(y'−y)]; agrees.
* *9.4.* The powers of δ are generous but right; f and R do not depend on N or on the numbers e_j, ϱ_j (b̂_j is defined by E_j only), so the same R satisfies the bounds for every k once δ ≤ δ(k).
* *Theorem 1.* (1)–(4) follow. R(π/4) > 1 > R(3π/4) gives K ≠ Rot K.

---

## 8. Novelty and wording

*Searches of this audit (21–22 December 2026).* arXiv: "Barker" and "Larman" (8 hits, all seen; the newest is arXiv:2612.32525, dimension 4), "non-central sections" (3), "tangent chords" (1), chords/tangent lines/convex (2), "equichordal" (13), "chord lengths" and "convex body" (7); 32 works citing [BL01] in a citation index; three web searches for a planar counterexample or for two bodies with equal tangent chords. Nothing on two different planar bodies. The October 2026 preprint arXiv:2610.10229 calls the plane open. A public list of open problems records only claims in dimensions 3 and 4. A second citation index was not available (daily limit). Bibliographic data of the four DOIs in the report agree with the registry.

**Novelty verdict:** Theorem 1 is NEW AS FAR AS WE CAN TELL. Theorem 2 is an elementary reformulation. The method (closing two separatrices of a twist map in the restricted class F_f by corrections that accumulate at the hyperbolic point) is new as far as I can tell; small splitting and Gevrey composition estimates are classical, as stated.

**Does it answer the sheet?** Yes: Problem 5 asks whether two different convex bodies K₁, K₂ ⊂ ℝ² with the unit disc in their interiors can have equal chords on all tangent lines of the unit circle. K and Rot K are such bodies.

**Wording that I accept:** the theorem and the text of Section 14 of the report as they stand, with two additions to "Still open": *pairs in small neighbourhoods of the unit disc itself* (the last sentence of the quotation of Problem 5), and *an exact pair near the certified bodies of item (4) of the sheet*. The words "C^∞" and "near the disc of radius √2" must stay in the statement. Not to be claimed: analytic bodies, explicit bodies, other discs, dimension ≥ 3.

*Consistency of the sheet.* When the new theorem is inserted, these passages of `problem.tex` become false or outdated and have to be changed: the header line "STILL OPEN"; in the header and in the quoted answer "An exact counterexample is not proved … the question itself remains open"; the beginning of the last paragraph, "Still open: the question itself … The smallest missing step is a tame right inverse". One part of that paragraph stays true and should be kept: whether the minimum of sup|ℓ_K − ℓ_{Rot K}| over the class with ρ_K(0) − ρ_K(π/2) ≥ 0.1599 is 0. Theorem 1 does not decide this, because its bodies have ρ_K − √2 of size δ with an unspecified small δ. The earlier paper in `paper/barker-larman-planar/` says in its list of open points that the question "remains open, also in a small neighbourhood of the disc"; it needs a note or a new version.

---

## 9. Required fixes

None for the proof. Editorial:

* **E1.** Remark after Lemma 7: "the factor Δ^{−4} from four derivatives" should read "from two derivatives (each costs Δ^{−2} in the norm (4.1), see (G2))". The introduction has it right ("a loss of two derivatives").
* **E2.** Section 14 and Section 11, "Still open": add pairs close to the unit disc itself, see Section 8.

The numerical correction in `constructor_A2.md` (item 1) is right.

Optional: add the stable-manifold argument of Section 5; mention that c_E in (6.2) is a normalisation and that p = 7 is enough, see (10), (11).
