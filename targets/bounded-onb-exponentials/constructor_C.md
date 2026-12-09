# Constructor C (third pass) — N187, Problem `prob:two`, separated regime D ≥ C·n (missing lemma M1)

Version 1 (version 0 was §0–§1 only). Nothing here is audited.
Notation as in the paper `paper/bounded-onb-exponentials/main.tex` and `constructor_B.md`: I = [0,1], 3I = [−1,2],
L = 3, t = (2x−1)/3 (so I ↔ |t| ≤ 1/3), W = W_3 = semicircle weight, ⟨f,g⟩ = ∫ f ḡ W, Λ = 3D/2, E = e^{iΛt},
U_k Chebyshev-U (orthonormal for W, |U_k| ≤ b_3 = (9/8)^{1/2} on I), c_m = i^m J_m(Λ), Π = orthogonal projection
onto P_{n−1}, X_{kl} = ⟨EU_l, U_k⟩ = c_{k−l} − c_{k+l+2} (Lemma `lem:cheb`(b)), r_l = (I−Π)(EU_l), R = span{r_l}.
Code: `code_C/` (each script `X.py` writes `X*.txt`). Labels: [proved] / [sketch] / [conjecture] / [numerical] / [failed].

## Status in one paragraph

No new proof of M1. Proved here, all elementary: (C1) degree-order Gram–Schmidt of the remainders factors as
g_m = E p_m − Π(E p_m), with p_m the orthonormal polynomials of the Schur-complement form; (C3) M1 is equivalent to
bounded increments of the reproducing kernels of the filtration P_{n−1} ⊕ E P_{j−1}; (C4) closed-form entries of the
remainder Gram matrix I − X^*X in terms of the discrete Bessel kernel. Numerically, for D ≥ 3n both factors are
bounded, uniformly in n: n = 32, 64 and 128 agree to 3 digits, with sup_I|p_m| ≤ 1.09 and sup_I|Π(Ep_m)| ≤ 0.27
(§3.5). They also look bounded at D = 2.5n (total ≤ 1.47) and D = 2n (total ≤ 1.90). So M1 for D ≥ 2n reduces to two
concrete conjectures, M1a and M1b (§5). The factorisation breaks down for D ≤ 1.56n: there p_m is up to 10^35 on I,
although g_m is not. The "isolate the near-null directions" route of
constructor B is refuted in its naive form: the near-null subspace is not small on I (§3.2).

## 0. Circle reformulation (used throughout) [proved, elementary]

With t = cos φ, f ↦ f(cos φ) sin φ is (up to the factor 2 of Lemma 1.1 of `blind_reconstruction_B.md`) an isometry
of L²(W_3) onto the odd functions in L²(𝕋, dφ/2π); P_{n−1} ↦ V := span{sin jφ : 1 ≤ j ≤ n} (odd part of the
trigonometric polynomials T_n of degree ≤ n), e^{iΛt}P_{n−1} ↦ E·V with E(φ) = e^{iΛ cos φ}, the projection onto
P_{n−1} ↦ the Fourier partial sum S_n, and I ↦ the two arcs A = {φ : |cos φ| ≤ 1/3}, on which sin φ ≥ 2√2/3.
Hence the remainder space of the second cluster is

  R := H ⊖ P_{n−1} ↦ (I − S_n)(E·V),  r_l ↦ (I − S_n)(E sin((l+1)φ)) = Σ_{m>n} (c_{m−l−1} − c_{m+l+1}) sin mφ,

and M1 asks for an orthonormal basis of (I − S_n)(E·V) bounded on A (after division by sin φ).

**Phase-space picture [heuristic].** V occupies the band |ξ| ≤ n, and E·V the band |ξ + Λ sin φ| ≤ n. The two
overlap only where Λ|sin φ| ≤ 2n, i.e. in two layers around φ = 0 and φ = π (t = ±1) of width 2n/Λ. The overlap has
area 8n²/Λ, so about 2n²/(πΛ) = 0.424·n/(D/n) odd near-null directions are expected. The layers miss A exactly when
Λ·2√2/3 > 2n, i.e. D > √2·n. This is the 1.414 threshold of `constructor_B.md` §4.3, and Proposition B2 uses
D ≥ 1.56n.

## 1. Plan (v0, kept)
Numerics on the spectrum and the near-null subspace of I − X^*X; then decide between the routes
(a) endpoint/bulk split, (c) modified weight, (d) reordered GS, (e) kernel bounds for GS; prove what is provable.

## 2. Exact structure [proved]

### Proposition C1 (GS of the remainders = Schur-complement orthogonal polynomials) [proved, elementary]
Define on P_{n−1} the Hermitian form

  ⟨p, q⟩_* := ⟨(I−Π)(Ep), (I−Π)(Eq)⟩ = ⟨p, q⟩ − ⟨Π(Ep), Π(Eq)⟩      (|E| = 1 on [−1,1]).

It is positive definite: ⟨p,p⟩_* = 0 forces Ep ∈ P_{n−1}, impossible for p ≠ 0 and Λ ≠ 0. In the basis U_0, …, U_{n−1},
its Gram matrix is G = I − X^*X, with G_{l'l} = ⟨U_l, U_{l'}⟩_* = ⟨r_l, r_{l'}⟩. Let p_0, …, p_{n−1} be its orthonormal
polynomials (Gram–Schmidt of U_0, U_1, … for ⟨·,·⟩_*, deg p_m = m, positive leading coefficient) and put

  g_m := (I−Π)(E p_m) = E p_m − Π(E p_m).

Then (g_0, …, g_{n−1}) is exactly the Gram–Schmidt orthonormalisation of (r_0, …, r_{n−1}). Consequently
(U_0, …, U_{n−1}, g_0, …, g_{n−1}) is the Gram–Schmidt orthonormalisation of H in block order
(1, …, x^{n−1}, e_D, …, e_D x^{n−1}), up to unimodular constants.

*Proof.* T: p ↦ (I−Π)(Ep) is a linear isometry from (P_{n−1}, ⟨·,·⟩_*) onto R ⊂ L²(W) that maps P_m onto
span{r_0, …, r_m}. Gram–Schmidt commutes with isometries that preserve the flags, so GS(r_0, …) = T(GS_*(U_0, …))
= (T p_m). The block statement holds because GS of 1, …, x^{n−1} gives U_0, …, U_{n−1}, and the second block is then
orthonormalised through its projections onto P_{n−1}^⊥, which are the r_l (e_D x^l = e^{iD/2} E·(polynomial of degree l
in t)). ∎

**Corollary C2 [proved].** sup_I|g_m| ≤ sup_I|p_m| + sup_I|Π(E p_m)|. Hence **M1 follows from M1a + M1b** (§5):
p_m bounded on I, and Π(E p_m) bounded on I. Here Π(E p_m) = Σ_{k<n} (X a_m)_k U_k, where a_m is the coefficient vector of
p_m in the U-basis, read off from the inverse Cholesky factor of G.

Remarks. (i) The *-form is not given by a measure or a moment functional. Its symbol is the microlocal cutoff
1{|ξ − Λ sin φ| > n}, its Gram matrix is a full matrix, and the p_m satisfy no short recurrence. Comparison of forms
(G ≥ cI on a subspace, etc.) does not transfer pointwise bounds to individual orthonormal polynomials; it only gives
Christoffel-type bounds ∝ √m. (ii) ‖p_m‖_{L²(W)} is huge: up to 7.6·10^{10} at n = 128, D = 3n. The mass sits at
|t| ≳ 0.9, where the *-form is small (§3.5). So the p_m behave like orthonormal polynomials of a weight supported
on |t| ≲ (1 − (2n/Λ)²)^{1/2} = 0.896 for D = 3n.

### Proposition C3 (reproducing-kernel form of M1) [proved, trivial]
Let H_j := P_{n−1} ⊕ E·P_{j−1} (0 ≤ j ≤ n) and K_j(t) := sup{|f(t)|² : f ∈ H_j, ‖f‖ = 1} (the diagonal of its reproducing
kernel). Then K_j = Σ_{k<n}|U_k|² + Σ_{m<j}|g_m|², so

  |g_m(t)|² = K_{m+1}(t) − K_m(t).

Hence M1 ⟺ the Christoffel functions of the flag H_0 ⊂ H_1 ⊂ … ⊂ H_n increase by O(1) per step on I. In particular, M1
follows from an asymptotic formula K_j(t) = A(t, j) + O(1) on I, uniformly in j ≤ n, with A(t, j+1) − A(t, j) = O(1).
Such a formula needs only O(1) *absolute* precision for an extremal problem, not pointwise control of a basis. This is
idea (e) made precise; it is not proved here.

### Proposition C4 (closed form of the remainder Gram matrix: discrete Bessel kernel) [proved; verified numerically]
For integers p ≠ q,

  S(p, q) := Σ_{a≥0} J_{p+a}(Λ) J_{q+a}(Λ) = (Λ/2)·(J_{p−1}(Λ)J_q(Λ) − J_p(Λ)J_{q−1}(Λ))/(p − q),

and for 0 ≤ l, l' < n,

  G_{l'l} = ⟨r_l, r_{l'}⟩ = i^{l'−l} S(n−l, n−l') − i^{−l−l'−2} S(n−l, n+l'+2) − i^{l+l'+2} S(n+l+2, n−l') + i^{l−l'} S(n+l+2, n+l'+2).

*Proof.* Recurrence: (2k/Λ)J_k = J_{k−1} + J_{k+1}. Multiply the recurrence at k = a+p by J_{a+q}, subtract the
version with p and q swapped, and put W_a := J_{a+p−1}J_{a+q} − J_{a+p}J_{a+q−1}. This gives
(2(p−q)/Λ)J_{a+p}J_{a+q} = W_a − W_{a+1}. Sum over a ≥ 0; W_a → 0 super-exponentially. For G: by Parseval,
G_{l'l} = Σ_{k≥n} X_{kl} conj(X_{kl'}), with X_{kl} = c_{k−l} − c_{k+l+2}. All four indices k−l, k−l', k+l+2, k+l'+2 are
positive for k ≥ n > l, l', and c_p conj(c_q) = i^{p−q} J_p J_q. ∎

Check (`code_C/check_bessel_kernel.py`, 50 digits, (n, D) ∈ {(5, 7.3), (8, 20), (12, 40), (16, 31.7), (24, 72)}):
the error is at most 1.5·10^{−51} for both the identity and G [numerical].

Remarks [sketch]. Up to an index shift by 1, S(p,q) is the discrete Bessel kernel with θ = Λ²/4: the correlation
kernel of the poissonized Plancherel measure (Borodin–Okounkov–Olshanski; Johansson). In the full trigonometric setting the same computation
gives G_full(j, j') = i^{j−j'} S(n+1−j, n+1−j') + i^{j'−j} S(n+1+j, n+1+j') for |j|, |j'| ≤ n. So the *-form on
frequencies |j| ≤ m is the compression of a projection kernel to the index window [n+1−m, n+1+m], used twice
(once flipped). For Λ ≫ n this window lies in the bulk of the discrete Bessel process (local density
(1/π)arccos(x/Λ) ≈ 1/2), and the near-null directions come from the two window ends. The kernel is integrable in the
Its–Izergin–Korepin–Slavnov sense (rank-2 numerator over p − q). This suggests a discrete Riemann–Hilbert route to
the asymptotics of the p_m, which are last columns of inverses of leading principal submatrices of G. Not attempted.

## 3. Numerics

All flint runs use ball arithmetic (1200–2400 bits) with ball radius 0 or below 10^{−190}. The double-precision runs
(numpy SVD) are reliable only when s_min ≫ 10^{−16}. That excludes n = 256 at D = 3n, where s_min hits the noise floor.

### 3.1 Number of near-null directions [numerical] (`bad_subspace_svd.py`)
#(singular values of X_bot below 0.5), against the phase-space prediction 0.424·n/(D/n):

| n \ D/n | 1.56 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| 32 | 9 (8.7) | 6 (6.8) | 4 (4.5) | 2 (3.4) | 2 (2.3) |
| 64 | 18 (17.4) | 14 (13.6) | 8 (9.0) | 6 (6.8) | 4 (4.5) |
| 128 | 36 (34.8) | 28 (27.1) | 18 (18.1) | 12 (13.6) | 8 (9.0) |

The small singular values come in pairs, one per endpoint layer, decaying geometrically. At n = 128, D = 3n:
1.0e−11, 1.4e−11, 9.7e−10, 1.4e−9, 4.8e−8, … (ratio ≈ 60–100 per pair). So s_min ≈ e^{−0.22n+O(1)} at D = 3n.

### 3.2 The near-null subspace is NOT small on I [numerical] — refutes the naive route (a)/(e)
R_b(τ) := span of the right singular directions with s < τ; K_b := its Christoffel function on I.

| n (D = 3n) | 32 | 64 | 128 | 256 (precision-limited) |
|---|---|---|---|---|
| sup_I K_b(τ=0.5) | 1.26 | 2.98 | 5.91 | 6.74 |
| sup_I of a unit bad direction | 0.89 | 1.01 | 1.09 | — |
| sup_I of the worst good principal direction | 2.26 | 3.78 | 4.94 | — |

At n = 128, D = 3n, τ = 0.5 (`bad_profile.py`):
- the concentration operator of R_b on I has eigenvalues 0.49, 0.45, 0.31, 0.29, 0.036, 0.027, …, and ∫_I K_b W = 1.62;
- K_b(t) = 3.3, 5.7, 10.5, 67.8, 33.8, 57.2, 598 at t = 0, 1/3, 0.6, 0.8, 0.9, 0.95, 0.99.

Lowering τ to 10^{−6} only reduces sup_I K_b to 3.0. So the restriction of R_b to I is effectively 4-dimensional,
with tails of total mass ~1.6. These are not exponentially small. Heuristically they are Cauchy-type tails
e^{±i(n+½)φ}/sin(φ/2) of the 2 layers × 2 band edges, plus a geometric multipole correction (ratio ≈ 0.36 at D = 3n).
The proposed split "bad part localised near t = ±1, bounded via a Christoffel estimate; good part via Löwdin" therefore
cannot work with the spectral splitting. Also, the good principal directions grow (2.3 → 4.9).

### 3.3 R_b is not close to the next Chebyshev polynomials [numerical] (`leverage.py`)
At n = 128, D = 3n, dist(U_{n+j}, H) for j = 0, 1, 2, … is 0.034, 0.062, 0.25, 0.31, 0.59, 0.59, 0.65, 0.75, …, then
0.8–0.89. The cosines of the principal angles between R_b and span{U_n, …, U_{n+M−1}} are ≈ 0 even for M = 4·#bad.
Only U_n and U_{n+1} are nearly in H.

### 3.4 Order of Gram–Schmidt [numerical] (`gs_orders.py`, n = 32)
Interleaved order (1, e_D, x, e_D x, …): sup_I = 1.57, 1.80, 1.90, 1.83, 1.28, 1.21 at D/n = 0.5, 1, 1.5, 2, 3, 4.
Block order: 1.73 at D/n = 1 and 1.25 at D/n = 3. No gain from interleaving (route (d) [failed] in this form).
In block order the bad mass |P_{R_b} g_m|² is spread out (n = 64, D = 3n, `gs_badmass.py`): it is 0 for m ≤ 12, ≈ 0.1
for m ≈ 35–41, 0.2–0.3 for m ≈ 50–58, and 0.93, 0.95 for the last two. Total 8 = #bad, and max sup_I|g_m| = 1.30.
GS does not "see" the spectral splitting.

### 3.5 The factorisation g_m = E p_m − Π(E p_m) (`gs_polys.py`) [numerical] — main evidence

| n | D/n | max_m sup_I|p_m| | max_m sup_I|Π(Ep_m)| | max_m sup_I|g_m| | max_m ‖p_m‖ |
|---|---|---|---|---|---|
| 64 | 1 | 1.6·10^{35} | 1.6·10^{35} | 1.97 | 5·10^{37} |
| 64 | 1.56 | 3.5·10^{8} | 3.5·10^{8} | 2.10 | 1·10^{16} |
| 32 | 2 | 1.256 | 0.610 | 1.829 | 4.6·10^{3} |
| 64 | 2 | 1.254 | 0.588 | 1.611 | 2.8·10^{8} |
| 128 | 2 | 1.260 | 0.644 | 1.706 | 2.6·10^{18} |
| 32 | 2.5 | 1.098 | 0.339 | 1.335 | 2.3·10^{2} |
| 64 | 2.5 | 1.100 | 0.356 | 1.378 | 1.1·10^{6} |
| 128 | 2.5 | 1.110 | 0.360 | 1.432 | 6.1·10^{13} |
| 32 | 3 | 1.085 | 0.270 | 1.246 | 47 |
| 64 | 3 | 1.082 | 0.269 | 1.281 | 4.9·10^{4} |
| 128 | 3 | 1.085 | 0.270 | 1.280 | 7.6·10^{10} |
| 64 | 4 | 1.072 | 0.191 | 1.225 | 1.2·10^{3} |
| 64 | 6 | 1.063 | 0.119 | 1.141 | 30 |
| 128 | 6 | 1.064 | 0.124 | 1.164 | 2.1·10^{4} |

Reading of the table:
- D ≥ 3n: sup_I|p_m| ≈ b_3·(1.00–1.02) and the projection term is ≤ 0.27, identical to 3 digits for n = 32, 64, 128.
- D = 2.5n: the bound sup_I|p_m| + sup_I|Π(Ep_m)| is 1.44, 1.46, 1.47 for n = 32, 64, 128. GS itself shows 1.34,
  1.38, 1.43, the same value as constructor B's 1.43 at n = 128.
- D = 2n: the same bound is 1.87, 1.84, 1.90, i.e. not monotone. M1a is flat (1.25–1.26); M1b oscillates (0.59–0.64).
  So constructor B's apparent growth of GS at D = 2n is not visible in the two factor bounds at n ≤ 128; it is
  undecided.

Where the p_m are bounded (sup over |t| ≤ 0.6 / 0.8 / 0.9 / 0.97, worst m):
- D = 3n, n = 128: ≤ 1.27 / 1.94 / 1.2·10^4 / 3.2·10^9. The effective support is |t| ≲ (1 − (2n/Λ)²)^{1/2} = 0.896.
- D = 2n, n = 64: at m = 62, 8.7 / 1.3·10^4 / 3.7·10^6 / 6·10^8. The boundedness region (|t| ≲ 0.5) is smaller than
  the naive effective support 0.745.
- D = 1.56n: the boundedness region no longer contains I (|t| ≤ 1/3). There p_m and Π(Ep_m) cancel to 9 digits, and
  |g_m| ≤ 2.1.

Heuristic: the *-form is a frequency-dependent cutoff, so its orthonormal polynomials behave like polynomials
orthogonal with respect to varying weights; their boundedness region is set by a constrained equilibrium problem, not
by the naive support. Not analysed.

## 4. Failed or refuted routes [failed]
- (a)/(e), naive form: "the near-null spectral subspace is exponentially small on I". False: K_b ≈ 3–7 on I and a unit bad
  direction is ≈ 1 on I (§3.2).
- "R_b ≈ span{U_n, U_{n+1}, …}". False beyond U_n and U_{n+1} (§3.3).
- Löwdin on the remainders. In the sinc-kernel model of X^*X (Gram matrix of sines on the two layers),
  ‖X^*X‖_{1→1} ≈ (4/π²) log(2n²/Λ). That is < 1 only for Λ ≳ n²/6 [heuristic]. Constructor B's numbers show the
  log n growth.
- (d) Interleaved order: no improvement (§3.4).
- Purely local arguments: boundedness of an ONB is not a local L² property (Nikolskii loses √n), so local positivity
  of the *-form on I does not bound p_m on I without global information.
- (c) Modified weights flat on I: weights of the form "semicircle × (1−t²)^m" with m ∝ n are inadmissible on I (not
  bounded above and below by absolute constants after normalisation). A weight vanishing to high order only near ±1
  has non-explicit orthogonal polynomials (non-analytic external field), so the proof of Proposition B2 does not
  carry over. Y = (1−t²)^m P_{n−1−2m} as a "bulk" subspace: its natural Gegenbauer ONB grows like m^{1/4} at t = 0.
  Not pursued further.

## 5. The smallest missing lemmas (precise statements)

**M1a [conjecture; numerical for D/n ∈ {2, 3, 4, 6}, n ≤ 128].** There are absolute C_0 and C_a such that for D ≥ C_0 n
the orthonormal polynomials p_m of ⟨p,q⟩_* = ⟨p,q⟩ − ⟨Π(e^{iΛt}p), Π(e^{iΛt}q)⟩ on P_{n−1} satisfy
sup_{|t|≤1/3}|p_m(t)| ≤ C_a for all m < n. Numerically (n = 32, 64, 128): C_0 = 3 works with C_a = 1.09, C_0 = 2.5
with C_a = 1.11, and C_0 = 2 with C_a = 1.26. It is false for C_0 = 1.56 at n = 64.

**M1b [conjecture; same evidence].** sup_{|t|≤1/3}|Π(e^{iΛt}p_m)(t)| ≤ C_b. Numerically, C_b = 0.27 for D = 3n, 0.36 for
D = 2.5n and 0.64 for D = 2n (n ≤ 128). By Corollary C2, M1a + M1b ⇒ M1 with constant C_a + C_b (1.36 for D ≥ 3n).
That gives prob:two for D ≥ C_0 n through the reduction in `constructor_B.md` §4.4, with the C-good pair from Lemma
`lem:rescale`.

Equivalent target (Proposition C3): K_j(t) = A(t, j) + O(1) on I, uniformly in j ≤ n, with A smooth in j.

Suggested route for M1a: discrete Riemann–Hilbert analysis of the integrable kernel of Proposition C4
(the leading principal submatrices G_{≤m} are compressions of the discrete Bessel kernel to symmetric windows around
n+1). A cheaper partial goal is M1a for D ≥ C_0 n with some large C_0, where the endpoint layers have width 2n/Λ → 0.

**The window √2 n < D < 2n.** The factorisation works at D = 2n and 2.5n (n ≤ 128) and fails at 1.56n (n = 64).
For √2 n < D < 2n, either a sharper argument than the triangle inequality of Corollary C2 or a different weight
(Conjecture B3) is needed.

**M2 (D ≤ n) [nothing proved].** Proposition C4 gives the size of the remainders: for n − l > Λ + O(Λ^{1/3}), all four
indices of S exceed the Bessel turning point, so ‖r_l‖² = G_{ll} is super-exponentially small ("absorption":
e^{iΛt}U_l is almost a polynomial of degree < n). Normalisation then needs the full ill-conditioned structure, and the
factorisation route is useless there (p_m ~ 10^{35} on I at D = n, n = 64). Constructor B's 2×2 matrix-OP idea with
L near 1 remains the most natural route [sketch].

## 6. Claims ledger

| id | claim | label | where |
|---|---|---|---|
| C0 | circle reformulation R ↦ (I − S_n)(E·V), r_l formula, I ↦ A | proved (elementary) | §0 |
| C1 | GS of the remainders = (I−Π)(E p_m), p_m the Schur-complement orthonormal polynomials | proved (elementary) | §2 |
| C2 | sup_I|g_m| ≤ sup_I|p_m| + sup_I|Π(Ep_m)|; M1a + M1b ⇒ M1 | proved (trivial) | §2 |
| C3 | |g_m|² = K_{m+1} − K_m (flag Christoffel functions) | proved (trivial) | §2 |
| C4 | closed form of I − X^*X via the discrete Bessel kernel S(p,q) | proved; checked to 1e−51 | §2 |
| C5 | phase-space layers miss I iff D > √2 n; near-null count ≈ 0.424 n/(D/n) | heuristic + numerical | §0, §3.1 |
| N1 | near-null counts match 0.424 n/(D/n) (n ≤ 128) | numerical | §3.1 |
| N2 | near-null subspace has K_b ≈ 1.3 → 5.9 on I (n = 32 → 128, D = 3n); ≈ 4 concentration eigenvalues | numerical | §3.2 |
| N3 | only U_n, U_{n+1} are nearly in H | numerical | §3.3 |
| N4 | interleaved GS no better than block GS (n = 32) | numerical | §3.4 |
| N5 | for D ≥ 3n: sup_I|p_m| ≤ 1.09, sup_I|Π(Ep_m)| ≤ 0.27, flat for n = 32, 64, 128 | numerical | §3.5 |
| N6 | D = 2.5n: totals 1.44 / 1.46 / 1.47; D = 2n: 1.87 / 1.84 / 1.90 (n = 32 / 64 / 128); D ≤ 1.56n: p_m exponentially large on I, g_m ≤ 2.1 (n = 64) | numerical | §3.5 |
| F1 | naive spectral bad/good split | failed | §3.2, §4 |
| F2 | Löwdin on the remainders (needs Λ ≳ n²/6) | failed (heuristic) | §4 |
| F3 | interleaved order; modified weights; local arguments | failed | §4 |
| K1 | M1a, M1b for D ≥ 2n (strongest evidence for D ≥ 3n) | conjecture | §5 |
| G1 | M1a/M1b unproved; window √2n < D < 2n and M2 open | gap | §5 |
