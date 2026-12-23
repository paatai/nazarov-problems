Curated by Paata Ivanisvili

# Cross-check of `exact_order_B.md` (problem N064, exact order of the tail of ℓ_z)

Second hostile reading, by the author of the other proof (`constructor_A_sharp.md`, frozen 00:12 PT, before I opened B). Tuesday 22 December 2026, 00:18–00:31 PT.
Read completely: `exact_order_B.md` (md5 451f73d581b0ae6a60275b39f67a4652) and, because B uses its lemmas, `blind_reconstruction_A.md` (md5 1324b93fd9fab9d062e2cfe7db307999; "part A"). Every inequality was recomputed. In this file ‖·‖ is also written for the absolute value.

## 1. Verdict

**Theorem E, P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}) for R ≥ R_0: VALID. No mathematical fix.** The five remarks of Section 4 concern wording only.
With Theorem D of `paper/gradient-curve-tail` this is a second proof of the exact order; from Lemma B1 on it shares no step with mine except the union bound over connected sets of cells.
   10|
| Statement | Verdict |
|---|---|
| Part A, Lemma 1 (length ≤ 252ϱ per dyadic size of ∇U) | VALID (wording W1) |
| Part A, (2.1), Lemma 3, (4.1), (4.2) | VALID; Lemma 2 is not needed, see 3.1 |
| Part A, Proposition 4; Proposition B10 | VALID; B10 alone is enough, see 3.2 |
| Section 1, (1.1), (1.2), large j | VALID (W2) |
| Lemma B1 (covering, Caccioppoli) | VALID |
| Lemma B2 (‖F‖ ≈ 1 at good points) | VALID |
| Lemmas B3–B6 (rational model, energy, slow radius, rough discs) | VALID |
| Section 6: long projection, fine points, perturbation, maxima | VALID (W3, W4) |
| Lemma B7 (Fatou; Khavinson–Neumann, Proposition 1) | VALID, source checked |
| Lemma B8, Proposition B9 (packing), Section 9 | VALID |
   20|| Corollary F | VALID (W5) |

## 2. What I recomputed

**Part A, Lemma 1.** Eigenvalues −1±‖F‖ of D²U; ∂₂₂U ≤ −¾a, ‖D²U‖ ≤ (5/4)a; two points of {‖∇U‖ ≤ δ} over an interval of length δ/a have distance ≤ 5.4δ/a, values within 5.4·7.75δ²/a = 41.9δ²/a ≤ 42δ²/a; 3ϱa/δ intervals; factor 2/δ. Total 252ϱ. Injectivity of U on the curve makes the number of visits irrelevant. Correct.

**Good points.** Weak type (1,1) with constant 3: each of the two exceptional sets has measure ≤ ℓ_j/64. δ ≤ 768L⁶(1+j)²R^{−1/2}L^{−1/4} ≤ R^{−2/5}, δ ≥ R^{−1}, δ/a ≤ C2^j(1+j)⁴. Correct.

**Lemma B1.** ψ = log(1+‖F‖) is subharmonic off the zeros and ≤ C(L+k) at distance ≥ 2^{−k} from them; ∫(χφ)²‖∇ψ‖² ≤ 4∫ψ²‖∇(χφ)‖², and ∫‖∇(χφ)‖² ≤ C(1+n) because each zero contributes π(2s)²/s². D(z_Q,4s) ⊂ D(0,1.83). Schwarz–Pick: distance (2/3+1/3)/(1+2/9) = 9/11, so the deviation is ≤ 2ε_1A_0(9/11)/(2/11) = 9ε_1A_0. Correct.

**Lemma B2.** 1/10−1/200 = 0.095 > 1/11; diameter of W ≤ 22δ'/A; 22·(1+1.01·22) = 511 ≤ 520; Σ1040·8δ2^{−i} = 16640δ; l = 3·10⁴δ against l/4+1.7·10⁴δ: contradiction. Correct.
   30|
**Lemma B3.** 2^{−100L} = R^{−69.3}, times CR². The number of zeros and poles of F̃ is ≤ 4N+100L, also with multiple zeros of f and with T' ≡ 0. **Lemma B4.** ψ is locally constant near all zeros and poles, so the integration by parts is legitimate; bound 28π(4N+100L). **Lemma B5.** On a good circle the oscillation is ≤ η_1; neither truncation level can be reached because ‖u(p)‖ ≤ 1; Borel–Carathéodory gives 2η_1 on the quarter disc. **Lemma B6.** The enlarged discs of one dyadic size have multiplicity ≤ 289C_B; each contains one of ≤ 4N+100L points or the energy η_0. No logarithm is lost. Correct.

**Section 6.** (6.1): F̃(p) ∈ (0.818, 1.223), relative error 1/50. Projection: 84(‖I_p‖+δ') per dyadic value, C(1+j) values, at least l_1/2 to be covered. A point of I_p that is not fine is the projection of a point with ‖∇U‖ > M_1δ. Vertical sides: ≤ Ũ(p)+δϱ+2M_1²δ²−ε/2+δR^{1/20}+R^{−50}; at (x_b,g(x_b)): ≥ Ũ(p)−δϱ+ε−R^{−50}. As ε = δ^{1/2} and δ ≤ R^{−2/5}, the terms δϱ, M_1²δ², δR^{1/20} are ≤ R^{−1/7}ε. Horizontal sides: ‖∂₂Ũ‖ ≥ cL^{−1/2} against εR^{1/40}. So every pair of neighbouring troughs with fine points gives an interior maximum, and disjoint pairs give different ones. Order of the constants: c_1, then C_2, then C_1; no circle.

**Degree.** kr = L/100, 2ekr/m_θ < 3·10^{−4}, so a Taylor polynomial of degree ≤ 201L suffices; m_θ is even, so its leading coefficient is not 0; the pole of S_θ at ∞ has order m_θ−1 > deg T. deg S_θ ≤ N+201L, ≥ 2. **Lemma B7.** Q = σ∘σ is holomorphic of degree d² with multiplier ‖S'(z_*)‖² at z_*; σ maps the immediate basin of z_* into itself; a critical point c of Q gives the critical point c or σ(c) of S. J. Milnor, 3rd ed., Theorem 8.6, and L. Carleson, T. Gamelin, *Complex Dynamics*, Theorem III.2.2, contain Fatou's theorem as used. D. Khavinson, G. Neumann, Proposition 1, is quoted correctly.

**Section 8.** (5.1): cap E' ≥ ϱ/2, potential ≤ log 15, ≥ 0.57, harmonic measure > 1/5; 19ϱ² ≤ 0.0475K̂. (5.2): covariances ≤ e^{−‖d‖²/4}, row sums ≤ ¼. Case (a) with ϱ = w: 400w² ≤ K̂ and ‖V⁺‖ > CL exclude E ⊂ D(λ,3w). Case (b), type 2: if ϱ_i' = w, then S ≤ CL, impossible; else ϱ_i² ≥ c min(K̂,S). Correct.
   40|
**Section 9.** 2^j(1+j)^{−4} is bounded from below; K_jS_j ≥ cR^{3/2}L^{1/4}; S_j ≥ K_j as 2^j ≤ L⁶. Correct.

**Cases tried in order to break it.** N ≫ L (then the bound C(N+L)/√L is weak, but N is paid for in Proposition B10); a zero of multiplicity n with the critical circle ‖z‖ = √n; zeros at tiny distances (B1 and B4 count each once); F̃ constant (f = e^{αz²+βz}: ψ constant, ϱ(p) = r/4, everything is smooth); a crest parallel to the direction in which cos(kz) grows (excluded by the choice of θ); a curve that turns back inside D(p,ϱ/16) (only its projection is used); curves with U ≤ −R³. No failure.

**Numerics** (`code_cross_check_B/check_B.py`, evidence only). Lemma 1: ratio ≤ 0.012 in 300 random cases. A straight crest perturbed by a small multiple of a polynomial of degree 6–16, and the circular crests of z^n perturbed by a small multiple of cos(kz): the number of maxima found equals the predicted one in all 12 cases and is below 2d−2. Energy in Lemma B4: far below the bound.

## 3. Simplifications (recommended for the paper)
1. Lemma B1 gives Σ_Qs_Q ≤ C(1+n_λ)L² and ‖∇U‖ ≤ CR²/s_Q as well. So it replaces Lemma 2 of part A in Lemma 3 and in (4.2).
2. V ⊂ V⁺, and in the two crude cases (2^j > L⁶; many tiny squares) K̂ and S are ≥ C_0L². So Proposition B10 replaces Proposition 4.
3. E is always a closed arc of the curve; the statement about general continua is not needed.

   50|## 4. Wording
- **W1** (part A, Lemma 1). The corner (x',y) of the path may lie outside the disc D_0. One of the corners (x',y), (x,y') always lies in D_0 (take the smaller of ‖x‖, ‖x'‖ measured from the centre), and either path gives the same bound.
- **W2** (Section 2, end). S = R^{1/10}ℓ_j is random; use S = R^{11/10}/(4(1+j)²).
- **W3** (Section 6). Say that one β serves all smooth i at once: the estimates are uniform in i, and Sard's theorem is applied once for each θ.
- **W4** (Section 6). Say that P has no zero in X×Y (no pole of F̃ in D(p,ϱ)), so U_θ is smooth there.
- **W5** (Corollary F). P{ℓ_z > 2} < 1 because by stationarity P{ℓ_0 ≤ 2} is the mean area of {z ∈ [0,1]² : ℓ_z ≤ 2}, which is positive.

## 5. Comparison of the two proofs
| | `constructor_A_sharp.md` | `exact_order_B.md` |
   60||---|---|---|
| object counted in a disc of radius ≤ √(log R) | all solutions of z̄ = r(z) (Khavinson–Neumann, ≤ 5n−5) | attracting fixed points only (Fatou, ≤ 2n−2) |
| perturbation | ((z−z*)/2s)^q, two values of q and of z* | cos(kz) in two directions |
| regularity of f'/f near the curve | Beurling's projection theorem, zero-free discs | energy of truncated log‖F‖; rough discs are counted |
| repeated passes through one crest | flux argument, at most one pass | not needed: values of U near a crest form a short interval |
| cost of depth | smoothed potential and Poisson–Jensen, integrated along the curve | Taylor coefficients at the centres of clusters |
| length | about 200 lines, 12 scales | about 130 lines, one scale |

B is shorter and uses weaker tools. I recommend it for the paper, with the simplifications of Section 3, and a remark on the other route.
