# exp-sum-zeros — Constructor A

Mechanism: Jensen / argument principle / Turán-type lemmas / extremal examples, plus (new) a random-matrix
representation of the zero condition (HCIZ integral). Statement attacked: (P′) of NOTE.md §2,
N_p(D(z_0,r)) ≤ (n−1) + r/δ for p ∈ 𝓔_n (|λ_k| ≤ 1). Status: IN PROGRESS (save 14). No claim here has been
audited or blindly reconstructed yet; "[proved]" means "proof written in full below, awaiting audit".

Notation: Λ = {λ_1,…,λ_n} distinct, c_k ≠ 0 (WLOG), Λ also denotes diag(λ_1,…,λ_n), λ̄ = (1/n)Σλ_k.
N_f(D) = zeros of f in the open disc D with multiplicity. Δ(x) = ∏_{i<j}(x_j − x_i). U is a Haar-distributed
n×n unitary, d = d(U) = diag(UΛU*) ∈ ℂ^n, d_j = Σ_k |U_{jk}|² λ_k (a convex combination of the λ_k, so |d_j| ≤ 1).
For a multiset x = (x_1,…,x_n): x̄ = mean, s(x) = ((1/n)Σ|x_j − x̄|²)^{1/2} (RMS spread).

## Summary of claims (details below)

| id | statement | tag |
|----|-----------|-----|
| A1 | n = 2: N ≤ ⌈2r/π⌉; (P) holds for n = 2 iff δ ≤ π/2 | [proved] (elementary) |
| A2 | collinear Λ: N ≤ (n−1) + 2r/π | [proved] (Langer's lemma = P005 Lemma 1.3, plus a rotation) |
| A3 | N ≤ (n−1) + (2r/π) ℓ(Λ), ℓ(Λ) = length of a shortest polygonal path through Λ ≤ 6√n + 8; so (P′) holds with δ = π/(2L) for all spectra lying on a curve of length L (δ = 1/4 for Λ ⊂ unit circle) | [proved modulo the cited Khovanskii–Yakovenko Rolle lemma for the Voorhoeve index; known result] |
| A4 | N ≤ [(n−1) log(2e(K+1)) + (K+1) r]/log((K²+1)/(2K)) for every K > 1; hence (1+ε)(n−1) + C(ε) r; hence (P) holds for all l ≥ εn with δ = δ(ε) | [proved] (re-optimisation of P005 Lemma 4.2's proof) |
| A5 | HCIZ criterion: a multiset x_1..x_n lies in the zero multiset of some p ∈ 𝓔_n(Λ), p ≢ 0, iff Φ_Λ(x) := E exp(i Σ_j x_j d_j) = 0 | [proved] (HCIZ formula + analytic continuation; formula checked by Monte Carlo) |
| A6 | RMS-Hayman: if s(x) ≤ ε_* = 0.26 then |e^{−inx̄λ̄}Φ_Λ(x)| ≥ 0.12, so no p ≢ 0 vanishes on x; so every disc of radius 0.26 contains ≤ n−1 zeros (Hayman's Theorem 7 has 0.025; later literature not checked systematically) | [proved, using the cited concentration inequality (C_12) on U(n), checked in the source] |
| A6′ | (n−1)-fold zero at a: N_p(D(a,R)) ≤ (n−1) + eR for every R > 0 (so no other zero in D(a, 1/e)); for n ≥ 64 no other zero in D(a, 0.29√n) | [proved] (elementary: Hermite–Genocchi, Jensen, Gamma representation of the Dirichlet law) |
| A6s | (n−1)-fold zero at a, n ≥ 120: no other zero in D(a, n/40) (conjectured sharp radius j_{(n−1)/2,1} ≈ n/2, attained by the two-point spectrum; adversarial numerics for n ≤ 5 agree) | [proved] (saddle point on the Bromwich line with explicit error bounds; constants in code_A/saddle_constants.py) |
| A6u | ℓ¹-Hayman (n ≥ 64): if Σ_j|x_j − x̄| ≤ 0.29√n then no p ≢ 0 vanishes on x (for discs this is only the analogue of Hayman's 0.15 n^{−1/2} branch; new for spread sets); if n−1 zeros a_j satisfy Σ|a_j − ā| ≤ 0.2√n then N_p(D(ā,R)) ≤ (n−1) + eR + 0.74 for all R | [proved] (unconditional; Dirichlet rows of a unistochastic matrix + convexity) |
| A7 | Repulsion near a tight cluster: if n−1 of the zeros have RMS spread s_a ≤ 0.1 about their centroid ā, then N_p(D(ā,R)) ≤ (n−1) + eR + 0.28 for all R, and no other zero in D(ā, √n·(0.26² − s_a²)^{1/2}); (P′) with δ = 0.15 for all discs D(z_0,r) with |z_0 − ā| ≤ r | [proved, using (C_12)] |
| A8 | Numerics: (i) convex winding certificates (no counterexample found, weak test); (ii) after an (n−1)-fold zero the next zero is at distance ≈ 0.6n–1.4n (all tested spectra), exactly j_{(n−1)/2,1} ≈ n/2 for the two-point spectrum {±1}; (iii) HCIZ formula checked; (iv) a direct optimisation search for large excess failed as a tool (no conclusion); (v) random or structured prescribed zero sets (n ≤ 36, r ≤ 8) produce no extra zeros in the disc; (vi) smallest disc with n zeros: π/2 (n = 2), ≤ 1.850 (n = 3), ≤ π/√2 = 2.221 (n = 4), ≤ 2.568 (n = 5), nothing below π/2 found (Conjecture H: radius π/2 always allows ≤ n−1 zeros); n-gon examples P_n = Σ e^{iω^k z} (P_4 = 2cos z + 2cosh z, 4 zeros on |z| = π/√2) | [numerical] |
| A9 | Smallest missing lemma: uniform excess at unit scale, sup_{n,p} [N_p(D(0,1)) − (n−1)] < ∞ (necessary for (P)); HCIZ form: a lower bound for the normalised |e^{−inx̄λ̄}Φ_Λ(x)| at some n-subset x of a spread zero set | open |

---

## A1. n = 2 [proved]

p = c_1e^{iλ_1z} + c_2e^{iλ_2z}, c_1c_2 ≠ 0. Zeros: e^{i(λ_1−λ_2)z} = −c_2/c_1, i.e. z ∈ z_* + hℤ·u with
h = 2π/|λ_1−λ_2| ≥ π (since |λ_1 − λ_2| ≤ 2) and u a unit vector; all zeros simple. A line meets the open disc
D(z_0,r) in an open segment of length ≤ 2r, which contains at most ⌈2r/h⌉ ≤ ⌈2r/π⌉ points of a progression with
step h. For (P): radius δl gives N ≤ ⌈2δl/π⌉ ≤ l iff δ ≤ π/2. Sharpness: p = sin z (λ = ±1) has zeros 0 and π in
D(π/2, δ) whenever δ > π/2, violating l = 1. ∎

## A2. Collinear spectra [proved; classical]

Langer's lemma (P005 = Nazarov 1993, Lemma 1.3, proof read in the draft): if 0 = μ_1 < … < μ_n = μ are real and
q(w) = Σ c_k e^{iμ_k w} ≢ 0, then q has at most (n−1) + μh/(2π) zeros in any open vertical strip of width h.
(Proof: argument principle on a tall rectangle; the horizontal edges contribute → 0 and → μh; on a vertical
segment Im(ξ̄ q) is a real exponential sum in t with n terms, hence has ≤ n−1 real zeros, so the argument
increment is ≤ π(n−1) on each lateral edge.)
If Λ ⊂ {μ_0 + e^{iα}t : t ∈ [0, μ]} (μ ≤ 2), then e^{−iμ_0 z}p(z) = q(e^{iα}z) with q as above; the disc D(z_0, r)
is mapped to a disc of radius r, which lies in an open vertical strip of width 2r. Hence
N_p(D(z_0,r)) ≤ (n−1) + 2rμ/(2π) ≤ (n−1) + 2r/π. So (P′), hence (P), holds with δ = π/2 for collinear
spectra; sharp by A1. ∎

## A3. Path-length bound (Khovanskii–Yakovenko) [proved modulo one cited lemma; known]

Voorhoeve index: for a circle Γ and f holomorphic near Γ without zeros on Γ, V_Γ(f) = (1/2π)∫_Γ |d arg f|.
- (V1) N_f(interior) ≤ V_Γ(f) (argument principle).
- (V2) V_Γ(fg) ≤ V_Γ(f) + V_Γ(g).
- (V3) V_Γ(e^{iμz}) = 2r|μ|/π for a circle of radius r (arg e^{iμz} = Re(μz) + const, and
  ∫_0^{2π} r|μ||sin(θ+β)| dθ = 4r|μ|).
- (V4) [cited: Khovanskii–Yakovenko, "Generalized Rolle theorem in ℝ^n and ℂ", J. Dynam. Control Systems 1996,
  Rolle lemma for the Voorhoeve index; hypothesis: Γ the boundary of a convex domain, f, f′ zero-free on Γ]
  V_Γ(f) ≤ V_Γ(f′) + 1. **Audit item: hypotheses and the exact constant 1 to be checked against the source.**

Proof of A3. Order Λ as λ_1,…,λ_n. Put g_1 = e^{−iλ_1z}p = Σ_k c_k e^{i(λ_k−λ_1)z} and inductively
g_{j+1} = e^{−i(λ_{j+1}−λ_j)z} g_j′, so g_j = Σ_{k≥j} c_k^{(j)} e^{i(λ_k−λ_j)z} with c_k^{(j)} = c_k ∏_{m<j} i(λ_k−λ_m) ≠ 0,
and g_n is a non-zero constant. Choosing a radius r′ ↑ r avoiding the (countably many) zeros of all g_j and g_j′ on
the circle, (V1)–(V4) give
N_p(D(z_0,r′)) = N_{g_1} ≤ V(g_1) ≤ V(g_1′) + 1 ≤ V(g_2) + 2r′|λ_2−λ_1|/π + 1 ≤ … ≤ (n−1) + (2r′/π) Σ_{j<n} |λ_{j+1} − λ_j|,
and letting r′ ↑ r gives the bound for the open disc.
Path length: put Λ ⊂ [−1,1]², cut into m = ⌈√(n/2)⌉ horizontal strips of height h = 2/m and visit strip by strip,
alternating the x-direction; within strip j the cost is ≤ 2 + h(n_j − 1), each transition ≤ 2 + 2h, so
ℓ(Λ) ≤ 4m + hn + 2 ≤ 2√2·√n + 4 + 2√2·√n + 2 ≤ 6√n + 8. Spectra on a curve of length L: ℓ(Λ) ≤ L. ∎
Remark (why this route stops at √n): every elimination scheme of this type removes one exponential per
differentiation and pays the frequency shift; the total shift is a path through Λ, which is ≳ √n for spectra
spread over the disc. See NOTE.md §5.

## A4. (1+ε)(n−1) [proved]

Nazarov's proof of P005 Lemma 4.2 (draft lines 4642–4677) gives, for any disc D_r ⊂ D_R with the same centre and
λ = max|λ_k| ≤ 1, from the interval Turán lemma on the segments z_0 + t ζ, t ∈ [−r, R], and the Blaschke factors
of the zeros in D_r:
N ≤ [(n−1) log(4e(R+r)/(2r)) + (R+r)] / log((R²+r²)/(2rR)).
With R = Kr this is the displayed bound. Since log(2e(K+1))/log((K²+1)/(2K)) → 1 as K → ∞, for every ε > 0
there is K(ε) with N ≤ (1+ε)(n−1) + C(ε) r, C(ε) = (K+1)/log((K²+1)/(2K)) (e.g. ε = 1: K = 25,
N ≤ 2(n−1) + 10.3 r). Consequence for (P′): N ≤ (n−1) + r/δ as soon as ε(n−1) ≤ r(1/δ − C(ε)); taking
δ ≤ 1/(2C(ε)) this holds whenever r ≥ 2εδ(n−1), i.e. l = r/δ ≥ 2ε(n−1). Together with Hayman (l = 1) the open range
is 2 ≤ l ≤ εn for every fixed ε (with δ depending on ε). Choosing K ≍ n/r instead gives
N − (n−1) = O((n + r)/log(2 + n/r)). ∎

## A5. HCIZ criterion [proved]

HCIZ: for Hermitian A, B with eigenvalues a, b, ∫_{U(n)} e^{tr(AUBU*)} dU = (∏_{p=1}^{n−1} p!) det[e^{a_ib_j}]/(Δ(a)Δ(b)).
For diagonal A, B both sides are entire in (a,b) ∈ ℂ^{2n} after removing the removable singularities on the right
(the left side is E exp(Σ_{ij} a_i b_j |U_{ij}|²)), so the identity holds for complex a, b. With a = ix, b = λ:
  det[e^{iλ_k x_j}]_{j,k} = Δ(ix) Δ(λ) Φ_Λ(x) / ∏_{p<n} p!,   Φ_Λ(x) = E exp(i Σ_j x_j d_j).
(Monte Carlo check, code_A/hciz_check.py, n = 4, 5, complex x and λ: agreement to 1e−3 with 2·10^5 samples.)
For distinct x_j and distinct λ_k, Δ(ix)Δ(λ) ≠ 0, so p ∈ 𝓔_n∖{0} vanishing at x_1..x_n exists iff the matrix is
singular iff Φ_Λ(x) = 0. For a multiset x with multiplicities, det[e^{iλ_k x_j}]/Δ(x) extends continuously to a
non-zero multiple of the confluent determinant (rows (d/dz)^q e^{iλ_k z}/q! at each point, q < multiplicity), while
Φ_Λ is entire and symmetric; hence the same criterion holds with multiplicities. ∎
Remarks. (a) Φ_Λ(x) = e^{i n x̄ λ̄} E e^{iY}, Y = tr(W U Λ U*) with W = diag(x − x̄) (tr W = 0), and Y = tr(W U (Λ−μ) U*)
for every μ ∈ ℂ. (b) EY = 0 and E|Y|² = ‖x − x̄‖² ‖λ − λ̄‖²/(n²−1) (Weingarten: E|U_11|⁴ = 2/(n(n+1)),
E|U_11U_12|² = 1/(n(n+1)), E|U_11U_22|² = 1/(n²−1); all terms but the last cancel because Σ(x_j−x̄) = Σ(λ_k−λ̄) = 0).
So E|Y|² ≤ n² s(x)²/(n²−1). (c) |Y(U) − Y(V)| ≤ 2‖W‖_HS ‖Λ‖_op ‖U − V‖_HS ≤ 2√n s(x) ‖U − V‖_HS.

## A6′. An (n−1)-fold zero [proved]

Statement. Let p ∈ 𝓔_n(Λ), p ≢ 0, have a zero of order ≥ n−1 at a. Then
(i) p(a + u) = C u^{n−1} φ(u) with C ≠ 0 and φ(u) = E e^{iu⟨t,λ⟩}, t uniform on the simplex {t_k ≥ 0, Σt_k = 1};
(ii) N_p(D(a,R)) ≤ (n−1) + eR for every R > 0; in particular p has no zero in D(a, 1/e) other than a;
(iii) for n ≥ 64, p has no zero in D(a, 0.29√n) other than a.

Proof. (i) Translating z (which multiplies c_k by e^{iλ_k a}) we may take a = 0. The conditions
p^{(m)}(0) = 0, m ≤ n−2, read Σ_k c_k λ_k^m = 0 (an (n−1)×n Vandermonde system of rank n−1), so p is unique up to a
constant, and p_0(z) := Σ_k e^{iλ_k z}/Q′(λ_k) = [λ_1,…,λ_n](e^{iz·}) (Q = ∏(x−λ_k)) is a solution. Hermite–Genocchi:
[λ_1,…,λ_n]f = ∫_Σ f^{(n−1)}(⟨t,λ⟩) dt over the standard simplex (volume 1/(n−1)!), so
p_0(z) = (iz)^{n−1} φ(z)/(n−1)!.
(ii) φ(0) = 1 and |φ(u)| ≤ E e^{|u||⟨t,λ⟩|} ≤ e^{|u|} because |⟨t,λ⟩| ≤ 1. Jensen in D(0, KR):
N_φ(D(0,R)) log K ≤ log max_{|u|=KR}|φ| − log|φ(0)| ≤ KR; K = e gives N_φ(D(0,R)) ≤ eR, and
N_p(D(0,R)) = (n−1) + N_φ(D(0,R)). For R < 1/e this forces N_φ = 0.
(iii) Write λ′_k = λ_k − λ̄ (Σλ′_k = 0, |λ′_k| ≤ 2, Σ|λ′_k|² ≤ Σ|λ_k|² ≤ n) and Z = ⟨t,λ′⟩, so φ(u) = e^{iuλ̄} E e^{iuZ}
and EZ = 0. With ψ(x) = e^x − 1 − x we have |e^{iX} − 1 − iX| ≤ ψ(|X|) for complex X, hence
|E e^{iuZ}| ≥ 1 − E ψ(|u||Z|).
Gamma representation: t = E/T with E_1,…,E_n iid Exp(1) and T = ΣE_k; T is independent of t (Lukacs), so for
S := Σ_k E_k λ′_k = T·Z we get E|Z|^k = E|S|^k/E T^k ≤ E|S|^k/n^k (E T^k = n(n+1)…(n+k−1)). Expanding ψ,
E ψ(|u||Z|) ≤ E ψ(v|S|), v = |u|/n.
Since Σλ′_k = 0, S = Σ_k ξ_k λ′_k with ξ_k = E_k − 1 iid centred. Let A = Re S, B = Im S; |S| ≤ |A| + |B| and ψ is
convex increasing, so E ψ(v|S|) ≤ ½E ψ(2v|A|) + ½E ψ(2v|B|). For G = Σ ξ_k b_k (b_k real, |b_k| ≤ 2,
Σb_k² ≤ n; this covers A and B): E e^{τG} = ∏ e^{−τb_k}/(1−τb_k) ≤ exp(τ²Σb_k²) ≤ e^{nτ²} for |τ| ≤ 1/4 (because
−x − log(1−x) ≤ x²/(2(1−|x|)) ≤ x² for |x| ≤ ½), so E e^{τ|G|} ≤ 2e^{nτ²}; and
E G⁴ = 6Σb_k⁴ + 3(Σb_k²)² ≤ 24n + 3n² (central moments of Exp(1): 1, 2, 9).
With θ = 2v ≤ 1/8 and ψ(x) ≤ (x²/2)e^x, Cauchy–Schwarz gives
E ψ(θ|G|) ≤ (θ²/2)(E G⁴)^{1/2}(E e^{2θ|G|})^{1/2} ≤ (θ²/2)(3n² + 24n)^{1/2} √2 e^{2nθ²}.
For |u| = c√n: θ = 2c/√n (≤ 1/8 iff √n ≥ 16c) and the bound equals 2√2 c² (3 + 24/n)^{1/2} e^{8c²}. For c = 0.29 and
n ≥ 64 this is ≤ 0.857 < 1 (code_A/constants.py), and it is increasing in |u|; hence φ ≠ 0 on |u| ≤ 0.29√n. ∎
Numerics (A8(ii)): the true distance to the next zero is ≈ 0.6n–1.4n; for the two-point (confluent) spectrum {+1, −1}
with multiplicities n/2, φ(u) = Γ(n/2 + 1/2)(u/2)^{(1−n)/2} J_{(n−1)/2}(u) (Kummer's formula for ₁F₁(a;2a;2iu)), so the
next zero is exactly j_{(n−1)/2,1} = n/2 + O(n^{1/3}).

Conjecture A6″ (sharp form) [numerical]. If p ∈ 𝓔_n has a zero of order n−1 at a, every other zero z satisfies
|z − a| ≥ j_{(n−1)/2,1} (> (n−1)/2), with equality in the limit of the confluent two-point spectrum {e^{iβ} (×n/2),
−e^{iβ} (×n/2)} for even n. Equivalent forms: [ζ_1,…,ζ_n] exp ≠ 0 whenever all nodes lie in a disc of radius
< j_{(n−1)/2,1}; for every polynomial P of degree ≤ n−2, e^ζ − P(ζ) has ≤ n−1 zeros in such a disc (n = 2: radius π,
which is sharp and true).
Evidence: code_A/min_first_zero.py minimises the smallest zero of φ over spectra in the closed unit disc (12 random
starts, Nelder–Mead): n = 2: 3.14159 = j_{1/2,1}; n = 3: 3.87418 (spectrum {1,1,−1}) vs j_{1,1} = 3.83171;
n = 4: 4.49341 = j_{3/2,1} (spectrum {β,β,−β,−β}, |β| = 1); n = 5: 5.15118 ({1,1,1,−1,−1}) vs j_{2,1} = 5.13562.
So the minimiser is always a two-point spectrum on a diameter with multiplicities ⌈n/2⌉, ⌊n/2⌋; for odd n the
minimum is slightly above j_{(n−1)/2,1}. Together with A8(ii) (n ≤ 64, all ≥ 0.6n) this supports the conjecture.
The n-scale (with a worse constant) is proved in A6s below.

## A6s. Linear-scale repulsion from an (n−1)-fold zero [proved]

Statement. Let n ≥ 120, Λ ⊂ D̄(0,1), and let p ∈ 𝓔_n(Λ) have a zero of order n−1 at a. Then p has no other zero in
D(a, n/40). (Same proof: n ≥ 140 gives D(a, n/50); n ≥ 371 gives D(a, n/100). Conjectured sharp radius:
j_{(n−1)/2,1} ≈ n/2, see A6″.)
Proof. By A6′(i) and Hermite–Genocchi, φ(u) = (n−1)!·I(ζ) with ζ_k = iuλ_k and I(ζ) := [ζ_1,…,ζ_n] exp
= Σ_k e^{ζ_k}/∏_{l≠k}(ζ_k − ζ_l) (confluent nodes by continuity). Fix u with |u| ≤ cn, c = 1/40; then |ζ_k| ≤ cn.
Put η_k = ζ_k/n, μ = (1/n)Σδ_{η_k}, |η_k| ≤ c.
Step 1 (saddle). F(τ) := ∫ dμ(η)/(1 + τ − η) − 1 = −τ + ∫η dμ + ∫ (τ−η)²/(1+τ−η) dμ. On |τ| = 2c the last two terms
have modulus ≤ c + 9c²/(1−3c) < 2c (as c < 1/12), so by Rouché F has a zero τ* with |τ*| < 2c. Put σ* = 1 + τ*,
s* = nσ*, r_k = s* − ζ_k = n(1 + ε_k), ε_k = τ* − η_k, |ε_k| ≤ 3c. Then Σ_k 1/r_k = 1 and
n(1−3c) ≤ |r_k| ≤ n(1+3c), |Im r_k| ≤ 3cn.
Step 2 (contour). Since Re s* ≥ n(1−2c) > cn ≥ max Re ζ_k and n ≥ 2, the inverse Laplace formula gives
I = (2πi)^{−1}∫_{Re s = Re s*} e^s ∏_k (s − ζ_k)^{−1} ds (close the contour to the left). With s = s* + iy:
I = e^{s*} ∏_k r_k^{−1} · J,   J = (1/2π)∫_ℝ e^{L(y)} dy,   e^{L(y)} = e^{iy} ∏_k (1 + iy/r_k)^{−1},
and, with log(1+x) = x − x²/2 + R(x), |R(x)| ≤ |x|³/(3(1−|x|)), and Σ1/r_k = 1:
L(y) = −(y²/2) V − Σ_k R(iy/r_k),  V = Σ_k r_k^{−2},  n Re V ≥ v_lo := 1 − (6c + 9c²)/(1−3c)², n|V| ≤ v_hi := (1−3c)^{−2}.
Step 3 (estimates). Let Y_2 = 12cn. (a) For |y| ≤ Y_2: |iy/r_k| ≤ x_0 := 12c/(1−3c), so |ΣR| ≤ β|y|³ with
β = n^{−2}/(3(1−x_0)(1−3c)³), and β|y|³ ≤ y² Re V/4 there (12c ≤ v_lo/(4n²β)); hence
|e^{L} − e^{−y²V/2}| ≤ β|y|³ e^{−y² Re V/4}, whose integral over ℝ is ≤ 16 n²β/v_lo² (independent of n).
(b) For |y| ≥ Y_2 ≥ 4 max|Im r_k|: |r_k + iy|² ≥ |r_k|² + y²/2, so |e^{L(y)}| ≤ (1 + y²/(2n²(1+3c)²))^{−n/2}, which is
≤ e^{−y²/(8n(1+3c)²)} for |y| ≤ √2(1+3c)n and ≤ 2^{−(n−2)/2}(1 + y²/(2n²(1+3c)²))^{−1} beyond.
(c) J_0 := (1/2π)∫ e^{−y²V/2} dy = (2πV)^{−1/2}, |J_0| ≥ (n/(2π v_hi))^{1/2}; its part over |y| > Y_2 is
≤ e^{−Y_2² Re V/2}/(π Y_2 Re V).
Summing, |J − J_0| ≤ 8n²β/(π v_lo²) + e^{−(12c)² n v_lo/2}/(12π c v_lo)
+ (1/π)[(8(1+3c)²/(24c)) e^{−(12c)² n/(8(1+3c)²)} + 2^{−(n−2)/2}(π/√2)(1+3c) n].
code_A/saddle_constants.py evaluates these bounds: for c = 1/40 the margin |J_0| − (bound) is positive for all
n ≥ 117 (0.13 at n = 120, increasing like 0.37√n). Hence J ≠ 0, I ≠ 0, φ(u) ≠ 0 for |u| ≤ n/40. ∎
Remark. This is a strong form of Hayman's theorem in the extremal (fully clustered) configuration: Hayman excludes the
n-th zero only from a disc of radius 0.025 (Theorem 7), A6′/A6u from radius ~√n, A6s from radius n/40.

Relevance for (P′): for p with an (n−1)-fold zero at a, A6′(ii) gives (P′) with δ = 1/(2e) for every disc D(z_0,r)
with |z_0 − a| ≤ r (then N ≤ (n−1) + e(|z_0 − a| + r)), and with δ = 1/e for discs with a ∉ D(z_0,r) and
|z_0 − a| ≤ (n−1)/e (then N ≤ e(|z_0 − a| + r)); by A6s every disc inside D(a, n/40) has ≤ n−1 zeros (n ≥ 120).
Discs far from a are not covered (only A3/A4 there).

## A6u. ℓ¹-Hayman criterion and cluster repulsion [proved, unconditional]

Statement. Let n ≥ 64 and B(c) := 2√2 c² (3 + 24/n)^{1/2} e^{8c²} (B(0.29) ≤ 0.857, B(0.2) ≤ 0.287).
(a) If a multiset x of n points satisfies Σ_j |x_j − x̄| ≤ 0.29√n, then Φ_Λ(x) ≠ 0 for every admissible Λ, i.e. no
    p ∈ 𝓔_n∖{0} vanishes on x. Corollaries: every disc of radius 0.145/√n contains ≤ n−1 zeros (the analogue of the
    0.15 n^{−1/2} branch of Hayman's Theorem 7; for n ≥ 64 it is weaker than Hayman's constant branch 0.025, so it is not
    new for discs); the point of (a) is that it applies to non-concentrated sets, e.g. if p has n−1 zeros at one point a
    there is no further zero in D(a, 0.145√n), and more generally to any set with small ℓ¹ deviation.
(b) If p ≢ 0 vanishes on a multiset a = (a_1,…,a_{n−1}) with centroid ā and Σ_j |a_j − ā| ≤ c√n, c ≤ 0.29, then
    N_p(D(ā,R)) ≤ (n−1) + eR + log((1 + c + B(c))/(1 − B(c))) for all R > 0; for c = 0.2 the constant is ≤ 0.74.
Proof. Let B = (|U_{jk}|²) (unistochastic); each row B_j is uniform on the simplex. With w = x − x̄ (Σw_j = 0) and
λ′ = λ − λ̄, Y = tr(WUΛU*) = Σ_j w_j ⟨B_j, λ′⟩ =: Σ_j w_j Z_j, and each Z_j has the law of Z in A6′(iii). By convexity
of ψ (increasing on [0,∞)) with weights |w_j|/‖w‖_1,
  E ψ(|Y|) ≤ E ψ(Σ_j |w_j||Z_j|) ≤ max_j E ψ(‖w‖_1 |Z_j|) = E ψ(‖w‖_1 |Z_1|),
and A6′(iii) (Gamma representation, θ = 2‖w‖_1/n ≤ 1/8) bounds the right side by B(c) when ‖w‖_1 = c√n.
(a) Φ_Λ(x) = e^{inx̄λ̄} E e^{iY} with EY = 0, so |E e^{iY}| ≥ 1 − B(0.29) > 0 and Φ_Λ(x) ≠ 0. For n points in a disc of radius ρ,
|x_j − x̄| ≤ 2ρ; for x = (a,…,a,a+u), ‖w‖_1 = 2(n−1)|u|/n ≤ 2|u|.
(b) As in A7 below (same reduction p = const·∏(w − a_j)·G(w), G(w) = Φ_Λ(a,w)), with W_a = diag(a − ā, 0), and up to
the common factor |e^{iā trΛ}|: |G(ā)| ≥ 1 − B(c) and |G(ā+u)| ≤ e^{|u|} E e^{|Y_a|} ≤ e^{|u|} E e^{‖w_a‖_1|Z_1|}
≤ e^{|u|}(1 + ‖w_a‖_1 (E|Z_1|²)^{1/2} + B(c)) ≤ e^{|u|}(1 + c + B(c)), using E|Z_1|² = Σ|λ′_k|²/(n(n+1)) ≤ 1/(n+1).
Jensen in D(ā, eR). ∎
This gives, without any citation, cluster statements of the type A6/A7 at the cost of the ℓ¹ (√n-scale) hypothesis.

## A6. RMS-Hayman [proved, using the cited inequality (C_12), checked in the source]

Cited input (C_12): if F: U(n) → ℝ is L-Lipschitz for the Hilbert–Schmidt (Frobenius) distance ‖U − V‖_HS, then
P[F ≥ EF + t] ≤ exp(−n t²/(12 L²)). Source checked (save 8): E. Meckes, M. Meckes, "Spectral measures of powers of
random matrices", Electron. Commun. Probab. 18 (2013), arXiv:1210.2681, Appendix, Corollary 17 (case k = 1); it follows
from their Theorem 15 (log-Sobolev constant 6/N on U(N) with the HS metric) by the Herbst argument. The numbers for
the conservative κ = 24 are kept only as a robustness margin.

Statement. Let n ≥ 2 and let x be a multiset of n points with RMS spread s(x) ≤ ε_* := 0.26. Then
|e^{−inx̄λ̄} Φ_Λ(x)| ≥ 0.12 for every admissible Λ; in particular no p ∈ 𝓔_n∖{0} vanishes on x.
Corollaries. (a) Every disc of radius 0.26 contains ≤ n−1 zeros (n points in a disc of radius ρ have s ≤ ρ); this is
Hayman's Theorem 7 with 0.025 replaced by 0.26. (b) If p has n−1 zeros (with multiplicity) whose RMS spread about their
centroid ā is s_a < ε_*, then p has no further zero in D(ā, √n·(ε_*² − s_a²)^{1/2}) (for x = (a, ā+u):
s(x)² = ((n−1)/n)(s_a² + |u|²/n)).
Proof. By A5(a) Φ_Λ(x) = e^{inx̄λ̄} E e^{iY}, Y = tr(WUΛU*), W = diag(x − x̄), with EY = 0 and
E|Y|² ≤ v := (4/3)s² (A5(b), n ≥ 2). |Y| is L-Lipschitz with L ≤ 2‖W‖_HS‖Λ‖_op ≤ 2√n s (A5(c)) and
E|Y| ≤ √v =: m_1, so (C_12) applied to F = |Y| gives P(|Y| > m_1 + t) ≤ exp(−t²/(4κs²)), κ = 12; Chebyshev gives
P(|Y| > t) ≤ v/t². Put T(t) := min{1, v/t², e^{−(t−m_1)_+²/(4κs²)}} ≥ P(|Y| > t). Since
|e^{iX} − 1 − iX + X²/2| ≤ ψ_3(|X|) := e^{|X|} − 1 − |X| − |X|²/2 and |E Y²| ≤ E|Y|²,
|E e^{iY}| ≥ 1 − v/2 − Eψ_3(|Y|) ≥ 1 − v/2 − ∫_0^∞ (e^t − 1 − t) T(t) dt =: β(s).
β is decreasing in s; β(0.26) = 0.127 (code_A/constants.py, bounds2; β > 0 up to s = 0.267). ∎
(The first version, with |E e^{iY}| ≥ 1 − Eψ(|Y|) and no Chebyshev term, gave 0.135; κ = 24 would give 0.099 there.)

## A7. Repulsion near a tight cluster [proved, using (C_12)]

Statement. Let p ≢ 0 vanish on a multiset a = (a_1,…,a_{n−1}) with centroid ā and RMS spread s_a ≤ 0.1. Then for every
R > 0: N_p(D(ā,R)) ≤ (n−1) + eR + C_1, with C_1 = 0.28 (C_1 = 0.13 if s_a ≤ 0.05).
Proof. Put G(w) = Φ_Λ(a_1,…,a_{n−1}, w). By A5 (with the confluent extension) the function
w ↦ det[rows of a; (e^{iλ_k w})_k]/Δ(a) equals a non-zero constant times ∏_j (w − a_j)·G(w). If G ≢ 0 the matrix of
rows of a has rank n−1, so p is a multiple of this determinant and N_p(D) ≤ #{j : a_j ∈ D} + N_G(D) ≤ (n−1) + N_G(D).
Now G(ā + u) = e^{iā trΛ} E exp(iY_a + iu d_n) with Y_a = tr(W_a UΛU*), W_a = diag(a_1 − ā, …, a_{n−1} − ā, 0)
(trace 0, ‖W_a‖_HS² = (n−1)s_a², so E|Y_a|² ≤ s_a² and L ≤ 2√n s_a: all bounds of A6 apply with s = s_a). Hence, up to
the common factor |e^{iā trΛ}|, |G(ā+u)| ≤ e^{|u|} E e^{|Y_a|} ≤ e^{|u|} B_2(s_a) with B_2(s) = 1 + ∫_0^∞ e^t T(t) dt, and
|G(ā)| = |E e^{iY_a}| ≥ β(s_a) > 0 (so G ≢ 0). Jensen in D(ā, eR): N_G(D(ā,R)) ≤ eR + log(B_2/β). Numerically (code_A/constants.py, bounds2):
s = 0.1: β = 0.9755, B_2 = 1.2855, log(B_2/β) = 0.276; s = 0.05: β = 0.9965, B_2 = 1.1247, log = 0.121. ∎
So N_p(D(z_0,r)) ≤ (n−1) + 2e r + 0.28 for all discs with |z_0 − ā| ≤ r whenever n−1 of the zeros form a cluster of
RMS spread ≤ 0.1; with A6(a) for r ≤ 0.26 this is (P′) for these discs with δ = 1/(2e + 0.28/0.26) ≈ 0.15.
Without (C_12) the same holds under the ℓ¹ hypothesis of A6u(b).

## A8. Numerics [numerical]

(i) code_A/winding_lp2.py: for spectra Λ (square grid in the unit disc, n = 9…64; real; unit circle; random) and
r ∈ {0.5,1,2,3,5}, a linear program searches for p whose Taylor tail on |z| = r is dominated by a single monomial z^N
(a Rouché/winding certificate of exactly N zeros). No certificate with N ≥ n was found in any tested case. Since N ≥ n
is attainable once r ≥ π/2 (e.g. ±1 ∈ Λ and sin z-type configurations), this shows the weakness of one-monomial
certificates (they miss spread zeros), not evidence for (P).
(ii) code_A/first_zero.py: distance from an (n−1)-fold zero to the next zero, n = 4…64:
random spectra 7.0, 12.1, 15.9, 30.0, 36.5, 54.2, 63.8 (n = 4, 9, 16, 25, 36, 49, 64); grid 5.6 … 88.8; circle 5.6 … 52.5;
two points ±0.99: 4.5, 7.7, 11.8, 16.9, 22.9, 30.0, 38.1 (≈ j_{(n−1)/2,1}/0.99). Always ≫ 0.29√n.
(iii) code_A/hciz_check.py: Monte Carlo check of the HCIZ identity of A5 (n = 4, 5).
(iv) code_A/search_excess.py [failed as a search tool]: Nelder–Mead on a soft zero count over (Λ, a) for n ≤ 3 did not even
recover the known n = 2 optimum (K = 1 at r = 2); no conclusion drawn from it.
(v) code_A/forced_zeros.py ("forced zeros"): prescribe n−1 zeros (pivots) in D(0, 0.9r), take the unique p, and count
N_p(D(0,r)) − (n−1) by the argument principle (mpmath, 70–130 digits). n ∈ {9, 16}; spectra grid / random / circle;
pivots uniform in the disc / equispaced on a random diameter / on a circle; r ∈ {1, 2, 4}; 10 samples each (540 runs);
and n ∈ {25, 36}, grid / random spectra, uniform pivots, r ∈ {2, 4, 8}, 4 samples each (48 runs, 130 digits):
the count was 0 in every run. Sanity checks are detected correctly: sin z gives 2 extra zeros at r = 4 and 0 at r = 3;
the real spectrum with real equispaced pivots gives 2 extra zeros at n = 5, r = 8. So typical configurations carry no
extra zeros at all at these scales; this says nothing about the worst case, which needs special structure.
(vi) code_A/min_disc_n.py (l = 1 of (P)): ρ_n := inf radius of a disc containing n zeros of some p ∈ 𝓔_n. For a
spectrum Λ (minimal enclosing radius 1) and a shape s ∈ ℂ^n, the smallest zero t_0 of t ↦ Φ_Λ(ts) (Taylor series by
Cauchy–Binet, two truncation orders must agree) gives n zeros t_0 s of one p; Nelder–Mead over (Λ, s), 10 (n = 3) and
6 (n = 4) random starts, near-coincident points excluded. Best found: ρ_2 = π/2 = 1.5708 (exact, A1); ρ_3 ≤ 1.8498,
attained by Λ = cube roots of unity and the zeros at the vertices of an equilateral triangle of circumradius 1.849813
(root re-verified with a 30-digit determinant); ρ_4 ≤ 2.2257 (spread configuration, local search).
The optimiser's n = 3 configuration is the first member of the family P_n(z) = Σ_{k<n} e^{iω^k z} = n Σ_j (iz)^{nj}/(nj)!
(ω = e^{2πi/n}), whose zeros near 0 form a regular n-gon of circumradius R_n = |u_0|^{1/n}, u_0 = first negative zero of
Σ_j u^j/(nj)!: R_2 = π/2, R_3 = 1.849813, R_4 = π/√2 = 2.221441 (P_4 = 2cos z + 2cosh z, zeros (π/2)(±1 ± i)),
R_5 = 2.607251, R_6 = 2.994336, R_8 = 3.764387 (u_0 ≈ −n!, so R_n ≈ n/e). So ρ_4 ≤ π/√2 < 2.2257. The cluster
configuration of A6″ gives j_{(n−1)/2,1}/2 = 1.9159, 2.2467, 2.5678, 2.8817 for n = 3, 4, 5, 6; it beats P_n for n ≥ 5.
Hence ρ_n ≤ min(R_n, j_{(n−1)/2,1}/2) ≈ n/4 for large n. No configuration below π/2 was found.
Conjecture H [numerical, weak evidence]: every open disc of radius π/2 contains at most n − 1 zeros of any p ∈ 𝓔_n
(ρ_n ≥ π/2, sharp for n = 2); i.e. Hayman's constant 0.025 (0.26 by A6) could be raised to π/2. The best values found
increase with n (1.571, 1.850, 2.221, 2.568); growth ρ_n ≍ n would be consistent with A6s and with (v), but nothing is
proved, and the search covered n ≤ 4 only.

## A9. The smallest missing lemma [open]

By A6 (r ≤ 0.26; Hayman: r < 0.025) and A4 (r ≥ εn, any fixed ε), (P′) is equivalent, up to the value of δ, to:
(L) there is C with N_p(D(z_0,r)) ≤ (n−1) + C r for all n, all p ∈ 𝓔_n and all 1 ≤ r ≤ εn.
Its unit-scale case (L_1): sup_{n,p} [N_p(D(0,1)) − (n−1)] < ∞ is already open (known: (n−1) + O(√n) by A3, and
(1+ε)(n−1) + C(ε) by A4). Both known routes have a structural loss: Jensen-type arguments lose a factor
log(2eK)/log(K/2) > 1 on the (n−1) term (the centre value is compared with a maximum), and Voorhoeve-type arguments
lose the path length ℓ(Λ) ≍ √n.
HCIZ form of the gap: by A5, N zeros z_1..z_N of one p force Φ_Λ(z_S) = 0 for every n-subset S. This is impossible for
subsets with ℓ¹ deviation ≤ 0.29√n (A6u, no citation), for subsets of RMS spread ≤ 0.26 (A6, via (C_12)), and for
S = (a,…,a,w) with |w − a| < n/40 (A6s); A6u/A7 give (P′) near a tight cluster. Missing: a lower bound of the form
|e^{−in x̄_S λ̄} Φ_Λ(x_S)| ≥ e^{−C(1 + r²)} for SOME n-subset S of any N ≥ (n−1) + Cr points of D(0,r) (spread configurations), which
would give (L) with an extra r² (i.e. (n−1) + C(r + r²), uniformly in n) via the Jensen step of A7 (the upper bound
E e^{|Y_a|} ≤ e^{C(r + r²)} for a pivot set of RMS spread ≤ r follows from (C_12)).
The numerics A8(v)–(vi) point the same way as (L) and suggest the stronger Conjecture H for l = 1; they test typical and
small-n configurations only.

## Audit checklist (external inputs, by claim)

- A1: none. A2: P005 Lemma 1.3 (Langer; real frequencies, open vertical strip), applied after rotation z ↦ e^{iα}z.
- A3: Khovanskii–Yakovenko Rolle lemma for the Voorhoeve index (V4): exact hypotheses (convexity of the contour,
  zero-freeness of f and f′ on it) and the additive constant 1 to be checked against the source.
- A4: the displayed inequality from the proof of P005 Lemma 4.2 (draft lines 4642–4677: Turán's lemma on the segments
  z_0 + tζ, t ∈ [−r, R], and Blaschke factors of the zeros in D_r); only K = R/r is re-optimised.
- A5: the HCIZ formula for Hermitian matrices (Harish-Chandra; Itzykson–Zuber) and the analytic-continuation argument in A5.
- A6′, A6u: Hermite–Genocchi; t = E/T with T independent of t for iid Exp(1) variables; moments of Exp(1); rows of a
  unistochastic matrix |U_{jk}|² are uniform on the simplex (row of a Haar unitary = uniform unit vector of ℂ^n).
- A6s: inverse Laplace transform of a rational function with n ≥ 2 simple poles (contour closed to the left); Rouché;
  the numerical evaluation of six explicit elementary bounds (code_A/saddle_constants.py; margin increasing in n).
- A6, A7: the concentration inequality (C_12) on U(n) (Meckes–Meckes 2013, Corollary 17 with k = 1, checked in
  arXiv:1210.2681: P[F ≥ EF + t] ≤ e^{−Nt²/(12L²)} for F L-Lipschitz w.r.t. the HS metric); the Lipschitz bound A5(c).
