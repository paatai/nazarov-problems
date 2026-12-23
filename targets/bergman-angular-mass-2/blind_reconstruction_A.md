Curated by Paata Ivanisvili

# Blind reconstruction A — target `bergman-angular-mass-2` (problem N062)

Level 1: written from `blind_statements_A.md` and published literature only; no other file of the repository was opened.
Started 21:45 PT, finished 22:30 PT, 21 December 2026.

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID** (complete proof) | §3, case p = 1, β = 0 |
| Theorem 2(a) | **VALID** (complete proof) | §3 |
| Theorem 2(b) | **VALID** (complete proof, explicit functions) | §4 |
| Corollary 3 | **VALID** (complete proof) | §5 |
| Does Theorem 1 answer the question on the sheet? | **Yes**, affirmatively, for all holomorphic f with f(0) = 0 (Remark 1) | §3, §7 |
| Found in print? | **No** (Theorem 1, Theorem 2 for non-univalent f, the exact threshold, Corollary 3) | §7 |

No correction of the statements is needed; small comments are in §8.

## 0. Idea

Compare the mass of f near the circle with the mass t^{-1} times farther from the circle, where t is a small fixed number.
Suppose f omits Σ_ε on a large hyperbolic disc about a. Then there −f = F^α with Re F ≥ 0 and α = 2 − 2ε/π, and the classical bound for
integral means of functions with positive real part shows that the mass of f "below a at relative depth t" is at most C t^{2+β−pα} times the mass at a,
with C independent of t. This is a contraction for small t exactly when pα < 2+β, the condition of Theorem 2(a). By compactness the same holds, up to a
small multiple of the mass of the whole hyperbolic disc, if f *nearly* omits Σ_ε on the disc; and if it does not, then the mass of the disc is controlled by its part
in f^{-1}(Σ_ε). Integration over a gives (mass near the circle) ≤ M/2 + C M_Σ for *every* f. The normalization f(0) = 0 is used only on the
remaining fixed compact disc, again by compactness.

## 1. Notation and elementary facts

Fix p > 0, β > −1, 0 < ε < π. Put α := 2 − 2ε/π = 2(π−ε)/π ∈ (0,2) and q := pα. For 0 < x ≤ 1 let

ω(x) := x^{1−q} if q > 1,  ω(x) := log(e/x) if q = 1,  ω(x) := 1 if q < 1.

ω is non-increasing and ≥ 1. For f ∈ A^p_β write m(f;E) = m_{p,β}(f;E), M := m(f;𝔻), M_Σ := m(f; f^{-1}(Σ_ε)). C, C_1, C_2, … denote positive
constants depending only on p, β, ε unless more dependence is displayed. For a, z ∈ 𝔻 let φ_a(z) := (z+a)/(1+āz); then φ_a^{-1} = φ_{−a} and

(1.1) 1−|φ_a(z)|² = (1−|a|²)(1−|z|²)/|1+āz|²,  |φ_a'(z)| = (1−|a|²)/|1+āz|² = (1−|φ_a(z)|²)/(1−|z|²);

(1.2) |φ_{−a}(w)| = |w−a|/|1−āw| = |φ_{−w}(a)|;

(1.3) if |φ_{−a}(w)| < ρ < 1, then K^{-1} ≤ (1−|w|²)/(1−|a|²) ≤ K with K := (1+ρ)/(1−ρ).

(For (1.3) put z = φ_{−a}(w); by (1.1) the quotient is (1−|z|²)/|1+āz|², which lies between (1−|z|)/(1+|z|) and (1+|z|)/(1−|z|).)

For 0 < t ≤ 1/4 let

A_t := {z : t/18 ≤ 1−|z|² ≤ 4t},  ρ_t := (1 − t/36)^{1/2},  D_t := {z : |z| < ρ_t}.

A_t is a compact subset of the open disc D_t.

## 2. Four lemmas

**Lemma 1 (averages over hyperbolic discs).** For 0 < t ≤ 1/4 there is C(t) = C(t,β) such that for every Borel function h : 𝔻 → [0,∞]

∫_𝔻 (1−|a|²)^β [∫_{D_t} h(φ_a(z)) dA(z)] dA(a) ≤ C(t) ∫_𝔻 h(w)(1−|w|²)^β dA(w).

*Proof.* Let ρ = ρ_t, K = (1+ρ)/(1−ρ). Substitute w = φ_a(z), z = φ_{−a}(w). By (1.1) |φ_{−a}'(w)| = (1−|φ_{−a}(w)|²)/(1−|w|²) ≤ 1/(1−|w|²).
By Tonelli's theorem and (1.2) the left side is at most

∫_𝔻 h(w)(1−|w|²)^{−2} [∫_{|φ_{−w}(a)|<ρ} (1−|a|²)^β dA(a)] dA(w).

In the inner integral (1−|a|²)^β ≤ K^{|β|}(1−|w|²)^β by (1.3), and the area of {a : |φ_{−w}(a)| < ρ} = φ_w({|z|<ρ}) is
∫_{|z|<ρ} |φ_w'|² dA ≤ π (K(1−|w|²)/(1−ρ²))² by (1.1) and (1.3). So C(t) = π K^{|β|+2}(1−ρ²)^{−2} works. ∎

**Lemma 2 (going down by the factor t).** There is C_1 = C_1(β) such that for 0 < t ≤ 1/4 and every Borel function h : 𝔻 → [0,∞]

∫_{1−t/4<|w|<1} h(w)(1−|w|²)^β dA(w) ≤ C_1 t^β ∫_𝔻 (1−|a|²)^β [∫_{A_t} h(φ_a(z)) dA(z)] dA(a).

*Proof.* For 1/2 < |a| < 1 put T_a := {w ∈ 𝔻 : (t/2)(1−|a|) < 1−|w| < t(1−|a|), |arg(w/a)| < 1−|a|}.

(i) Let s := 1−|w| ∈ (0,t/4). For 1/2 < |a| < 1 we have w ∈ T_a if and only if s/t < 1−|a| < 2s/t and |arg(a/w)| < 1−|a|. Since 2s/t < 1/2, the
first condition already implies |a| > 1/2. In polar coordinates with x = 1−|a|,

∫_{1/2<|a|<1, w∈T_a} (1−|a|)^{−2} dA(a) = ∫_{s/t}^{2s/t} x^{−2}·2x·(1−x) dx ≥ ∫_{s/t}^{2s/t} dx/x = log 2.

(ii) For w ∈ T_a we have (t/4)(1−|a|²) ≤ 1−|w|² ≤ 2t(1−|a|²), because 1−|·| ≤ 1−|·|² ≤ 2(1−|·|). Hence (1−|w|²)^β ≤ 4^{|β|} t^β (1−|a|²)^β.

(iii) Let w ∈ T_a, z := φ_{−a}(w), ψ := arg(w/a). Then |1−āw| ≥ 1−|a| and
|1−āw| ≤ (1−|a||w|) + |a||w||1−e^{iψ}| ≤ (1−|a|) + (1−|w|) + |ψ| ≤ 3(1−|a|). By (1.1), 1−|z|² = (1−|a|²)(1−|w|²)/|1−āw|² lies between
(1−|a|)(t/2)(1−|a|)/(9(1−|a|)²) = t/18 and 2(1−|a|)·2t(1−|a|)/(1−|a|)² = 4t. So φ_{−a}(T_a) ⊂ A_t. Moreover
|φ_a'(z)| = 1/|φ_{−a}'(w)| = |1−āw|²/(1−|a|²) ≤ 9(1−|a|). Hence ∫_{T_a} h dA ≤ 81(1−|a|)² ∫_{A_t} h(φ_a(z)) dA(z).

By (i), Tonelli, (ii) and (iii),
log 2 · ∫_{1−|w|<t/4} h(w)(1−|w|²)^β dA(w) ≤ ∫_{1/2<|a|<1} (1−|a|)^{−2} ∫_{T_a} h(w)(1−|w|²)^β dA(w) dA(a)
≤ 81·4^{|β|} t^β ∫_{1/2<|a|<1} (1−|a|²)^β ∫_{A_t} h(φ_a(z)) dA(z) dA(a). ∎

**Lemma 3 (integral means; classical).** There is C_2 = C_2(q) such that, if 0 < ρ ≤ 1, F is holomorphic in {|z| < ρ}, Re F ≥ 0 and 0 ≤ r < ρ, then

∫_0^{2π} |F(re^{iθ})|^q dθ ≤ C_2 |F(0)|^q ω(1−r/ρ).

*Proof.* Replacing F(z) by F(ρz) we may take ρ = 1. If Re F(0) = 0, the harmonic function Re F ≥ 0 has an interior minimum, so Re F ≡ 0, F is constant and
the claim holds as soon as C_2 ≥ 2π. Let now x := Re F(0) > 0, y := Im F(0) and G(z) := x(1+z)/(1−z) + iy, a conformal map of 𝔻 onto the right half-plane with
G(0) = F(0). Then Re F > 0, σ := G^{−1}∘F maps 𝔻 into 𝔻, σ(0) = 0, so |σ(z)| ≤ |z|. Let U be continuous on {|z| ≤ r}, harmonic in {|z| < r}, with U = |G|^q
on {|z| = r}. Since |G|^q is subharmonic, |G|^q ≤ U in {|z| ≤ r}; and U∘σ is continuous on {|z| ≤ r} and harmonic inside. Hence (this is Littlewood's subordination principle)

∫_0^{2π} |F(re^{iθ})|^q dθ = ∫_0^{2π} |G(σ(re^{iθ}))|^q dθ ≤ ∫_0^{2π} U(σ(re^{iθ})) dθ = 2πU(0) = ∫_0^{2π} |G(re^{iθ})|^q dθ.

Now |G(z)| ≤ 2x/|1−z| + |y| ≤ 4|F(0)|/|1−z| because |1−z| ≤ 2. Finally |1−re^{iθ}| ≥ c(1−r+|θ|) for |θ| ≤ π with c = 1/(2(1+π)) (for r ≤ 1/2 because |1−re^{iθ}| ≥ 1/2; for
r ≥ 1/2 because |1−re^{iθ}|² = (1−r)² + 4r sin²(θ/2) ≥ (1−r)² + 2θ²/π²). So ∫_0^{2π}|1−re^{iθ}|^{−q}dθ ≤ 2c^{−q}∫_0^π(1−r+θ)^{−q}dθ ≤ C(q) ω(1−r). ∎

**Lemma 4 (local estimate; the only place where the sector enters).** There is C_3 = C_3(p,ε) with the following property. For every t ∈ (0,1/4] and
every γ > 0 there is η = η(t,γ,p,ε) > 0 such that every holomorphic g on D_t with ∫_{D_t}|g|^p dA < ∞ satisfies

(2.1) ∫_{A_t} |g|^p dA ≤ C_3 t ω(t) |g(0)|^p + γ ∫_{D_t} |g|^p dA + η^{−1} ∫_{D_t ∩ g^{−1}(Σ_ε)} |g|^p dA.

The point is that C_3 does not depend on t.

*Proof.* Let C_3 := 2C_2C_4 with C_2 from Lemma 3 and C_4 := sup_{0<t≤1/4} ω(t/72)/ω(t) (≤ 72^{q−1}, 1+log 72, 1 in the three cases of ω). Suppose that for some t and γ no η exists. Then for every k ∈ ℕ
there is g_k for which (2.1) with η = 1/k fails; g_k ≢ 0. Both sides are homogeneous of degree p under multiplication of g by positive numbers, so we may assume
∫_{D_t}|g_k|^p dA = 1. Then

(2.2) 1 ≥ ∫_{A_t}|g_k|^p dA > C_3 t ω(t)|g_k(0)|^p + γ + k ∫_{D_t∩g_k^{−1}(Σ_ε)}|g_k|^p dA.

|g_k|^p is subharmonic, so |g_k(z)|^p ≤ 1/(π(ρ_t−|z|)²). Hence the g_k form a normal family, and a subsequence converges locally uniformly in D_t to a
holomorphic g. As A_t ⊂ D_t is compact, (2.2) gives

(2.3) ∫_{A_t}|g|^p dA ≥ C_3 t ω(t)|g(0)|^p + γ.

In particular g ≢ 0.

*g omits Σ_ε.* If g(z_0) ∈ Σ_ε, then, Σ_ε being open and not containing 0, there are a closed disc Δ ⊂ D_t about z_0 of positive radius and c > 0 with
g_k(Δ) ⊂ Σ_ε and |g_k| ≥ c on Δ for all large k of the subsequence. Then ∫_{g_k^{−1}(Σ_ε)}|g_k|^p dA ≥ c^p|Δ|, while this integral is < 1/k by (2.2): contradiction.

*g has no zeros.* If g(z_0) = 0, then g is not constant (g ≢ 0), so g(D_t) is an open set containing 0 and meets Σ_ε, a contradiction.

Hence ε ≤ |arg g| ≤ π, i.e. −g takes its values in {w ≠ 0 : |arg w| ≤ π−ε}, a set that does not meet (−∞,0]. So F := exp(α^{−1} Log(−g)) (principal branch) is
holomorphic in D_t, |arg F| ≤ (π−ε)/α = π/2, i.e. Re F ≥ 0, and |g|^p = |F|^{pα} = |F|^q. If z = re^{iθ} ∈ A_t, then ρ_t² − r² ≥ t/18 − t/36 = t/36, so
1−r/ρ_t = (ρ_t²−r²)/(ρ_t(ρ_t+r)) ≥ t/72. By Lemma 3 with ρ = ρ_t, and since ω is non-increasing,

∫_{A_t}|g|^p dA ≤ ∫_{1−4t ≤ r² ≤ 1−t/18} C_2|F(0)|^q ω(t/72) r dr ≤ 2t C_2C_4 ω(t)|g(0)|^p = C_3 t ω(t)|g(0)|^p.

This contradicts (2.3), because γ > 0. ∎

## 3. Proof of Theorem 2(a) and of Theorem 1

Assume q = p(2−2ε/π) < 2+β.

**Step 1 (near the circle; no normalization of f).** Let f ∈ A^p_β. For a ∈ 𝔻 the function g = f∘φ_a is holomorphic in 𝔻 and bounded on D_t, g(0) = f(a), and
g^{−1}(Σ_ε) = φ_a^{−1}(f^{−1}(Σ_ε)). Use Lemma 2 with h = |f|^p, then (2.1) for g = f∘φ_a for every a (η does not depend on a), then Lemma 1 with h = |f|^p and with h = |f|^p·1_{f^{−1}(Σ_ε)}:

m(f; {|w| > 1−t/4}) ≤ C_1 t^β [ C_3 t ω(t) M + γ C(t) M + η^{−1} C(t) M_Σ ].

The number t^{1+β}ω(t) equals t^{2+β−q} if q > 1, t^{1+β}log(e/t) if q = 1, and t^{1+β} if q < 1. Since β > −1 and q < 2+β, it tends to 0 as t → 0. (This is the only use of the hypothesis.)
Fix first t ∈ (0,1/4] with C_1C_3 t^{1+β}ω(t) ≤ 1/4, then γ > 0 with C_1 t^β C(t) γ ≤ 1/4; then η is fixed too, and all of them depend only on p, β, ε. With C_5 := C_1 t^β C(t)/η,

(3.1) m(f; {|w| > 1−t/4}) ≤ M/2 + C_5 M_Σ for every f ∈ A^p_β.

**Step 2 (a compact disc; here f(0) = 0 is used).** Let r_0 := 1−t/4. There is C_6 such that

(3.2) m(f; {|w| ≤ r_0}) ≤ M/4 + C_6 M_Σ for every f ∈ A^p_β with f(0) = 0.

Otherwise for every k there is f_k ∈ A^p_β with f_k(0) = 0, m(f_k;𝔻) = 1 and m(f_k;{|w| ≤ r_0}) > 1/4 + k·m(f_k;f_k^{−1}(Σ_ε)). By the subharmonicity of |f_k|^p, and since (1−|w|²)^β is
bounded below by a positive constant on every compact subset of 𝔻, the f_k are locally uniformly bounded in 𝔻; pass to a locally uniform limit f of a subsequence. Then f(0) = 0 and
m(f;{|w| ≤ r_0}) ≥ 1/4, so f is not constant and f(𝔻) is an open set containing 0. Hence f(z_0) ∈ Σ_ε for some z_0, and as in Lemma 4 there are a closed disc Δ and c > 0 with
f_k(Δ) ⊂ Σ_ε, |f_k| ≥ c on Δ for large k. So m(f_k;f_k^{−1}(Σ_ε)) is bounded below by a positive constant, but it is < 1/k. Contradiction.

**Step 3.** Adding (3.1) and (3.2) gives M ≤ (3/4)M + (C_5+C_6)M_Σ. As M < ∞, M ≤ 4(C_5+C_6)M_Σ. This is (a) with δ = 1/(4(C_5+C_6)). ∎

**Theorem 1** is the case p = 1, β = 0: then q = 2−2ε/π < 2 = 2+β for every ε ∈ (0,π). ∎ For the rotated sector e^{iτ}Σ_ε apply the inequality to e^{−iτ}f.

**Remark 1 (integrability is not needed; relevant for the question on the sheet).** Let β ≥ 0, q < 2+β, and let f be *any* holomorphic function in 𝔻 with f(0) = 0. Apply (a) to the bounded function z ↦ f(rz), 0 < r < 1,
substitute w = rz and cancel r^{−2}: ∫_{|w|<r, f(w)∈Σ_ε}|f|^p(1−|w|²/r²)^β dA ≥ δ∫_{|w|<r}|f|^p(1−|w|²/r²)^β dA. Both sides increase as r ↑ 1; monotone convergence gives the inequality of (a), in [0,∞], for every
holomorphic f with f(0) = 0. In particular, for p = 1, β = 0: if ∫_{f^{-1}(S)}|f|dA < ∞ for one open sector S with vertex 0, then f ∈ L¹_a.

**Remark 2 (critical angle).** For given p, β the inequality holds for all admissible f if and only if ε > ε_c, where ε_c := π(1 − (2+β)/(2p)) if 2p > 2+β; if 2p ≤ 2+β it holds for every ε ∈ (0,π). By (b) the threshold is the same in the class of univalent functions.

**Remark 3 (dyadic form of the argument).** For a dyadic Whitney square Q let S_n(Q) be the mass of f in the n-th generation descendants of Q and B(Q) a large hyperbolic disc about Q. Lemma 4 says (for q > 1)
S_n(Q) ≤ C 2^{−n(2+β−q)} m(f;Q) + γ m(f;B(Q)) + η^{−1} m(f;B(Q)∩f^{−1}(Σ_ε)), with C independent of n. Every square of generation ≥ n has exactly one n-th ancestor and the discs B(Q) have bounded overlap, so summation over Q gives (3.1) for n large, then γ small. Lemmas 1 and 2 are the continuous version of this summation.

## 4. Proof of Theorem 2(b)

Assume q = pα ≥ 2+β. For 0 < r < 1 put

w_r(z) := (1+rz)/(1−rz),  f_r(z) := 1 − w_r(z)^α (principal power).

w_r maps {|z| < 1/r} conformally onto {Re w > 0}, and w ↦ w^α is injective there because arg(w^α) = α arg w ∈ (−απ/2, απ/2) and α < 2. So f_r is univalent and holomorphic in {|z| < 1/r}, a neighbourhood of the closed unit disc; f_r(0) = 0; and f_r is bounded on 𝔻,
hence f_r ∈ A^p_β.

**Step 1.** *If z ∈ 𝔻 and f_r(z) ∈ Σ_ε, then with w = w_r(z)*

(4.1) π/2 − |arg w| < (π/2)|w|^{−α}, *and* (4.2) 1−r²|z|² ≤ (π/2)|1−rz|^{1+α}|1+rz|^{1−α}.

Let ζ := w^α and u := f_r(z) = 1−ζ ∈ Σ_ε. Since |arg w| < π/2, |arg ζ| < απ/2 = π−ε. By symmetry (complex conjugation) we may assume ψ := arg ζ ∈ [0,π−ε). Then Im u = −Im ζ ≤ 0, so
u = |u|e^{−iχ} with 0 ≤ χ < ε, and −u = |u|e^{i(π−χ)}. Let ℓ be the real-linear functional ℓ(ξ) := Im(e^{i(π−ε)}ξ̄), i.e. ℓ(se^{iτ}) = s·sin(π−ε−τ) for s ≥ 0. From ζ = 1+(−u) and ℓ(−u) = |u|sin(χ−ε) < 0 we get
|ζ|sin(π−ε−ψ) = ℓ(ζ) < ℓ(1) = sin ε. For x := π−ε−ψ ∈ (0,π−ε], concavity of the sine on [0,π] gives sin x ≥ x·sin(π−ε)/(π−ε) = x·sin ε/(π−ε). So x < (π−ε)/|ζ|.
Since x = α(π/2−arg w) and π−ε = απ/2, this is (4.1). Next, cos(arg w) = Re w/|w| = (1−r²|z|²)/(|1−rz||1+rz|), while cos(arg w) = sin(π/2−|arg w|) ≤ (π/2)|w|^{−α} = (π/2)|1−rz|^α/|1+rz|^α by (4.1). This is (4.2).

**Step 2 (coordinates).** Let c_0 := 8^{−1/α} < 1/2, Δ_r := {z ∈ 𝔻 : |1−rz| < c_0}, z = (1−x)e^{iθ} with |θ| ≤ π, and λ := 1−r+|θ|. Then

(4.3) |1−rz| ≤ (1−r|z|)+|θ| ≤ λ+x for all z ∈ 𝔻;  (4.4) |1−rz| ≥ λ/3 for z ∈ Δ_r.

For (4.4): |1−rz| ≥ 1−r, and Re(rz) > 1/2 gives |θ| < π/2 and |1−rz| ≥ dist(1,{se^{iθ} : s ≥ 0}) = |sin θ| ≥ 2|θ|/π; so λ ≤ (1+π/2)|1−rz|.
On Δ_r we have 3/2 ≤ |1+rz| ≤ 5/2 and |w_r|^α ≥ (3/(2c_0))^α ≥ 8, so c|1−rz|^{−α} ≤ |f_r| ≤ C|1−rz|^{−α} there. On 𝔻∖Δ_r we have |f_r| ≤ 1+(2/c_0)^α ≤ C.

**Step 3 (upper bound for the sector).** On Δ_r∩f_r^{−1}(Σ_ε), (4.2) gives x ≤ 1−r²|z|² ≤ 4|1−rz|^{1+α} (because (π/2)(5/2) < 4) ≤ 4c_0^α|1−rz| = |1−rz|/2. So |1−rz| ≤ 2λ by (4.3), hence
x ≤ 4(2λ)^{1+α} ≤ 32λ^{1+α}. Also λ ≤ 3|1−rz| < 3c_0 < 2, |f_r|^p ≤ C|1−rz|^{−q} ≤ Cλ^{−q}, (1−|z|²)^β ≤ 2^{|β|}x^β, dA ≤ dx dθ. With ν := q−1−β ≥ 1 and κ := α(1+β) > 0:

m(f_r; Δ_r∩f_r^{−1}(Σ_ε)) ≤ C∫_{λ<2} λ^{−q} ∫_0^{32λ^{1+α}} x^β dx dθ ≤ C∫_{1−r}^2 λ^{−ν+κ} dλ,  and m(f_r; 𝔻∖Δ_r) ≤ C∫_𝔻(1−|z|²)^β dA ≤ C.

**Step 4 (lower bound for the total mass).** Let 1−r < c_0/2. By (4.3) the set {0 < x < λ, λ < c_0/2} is contained in Δ_r, and on it |f_r|^p ≥ c|1−rz|^{−q} ≥ c(2λ)^{−q}, (1−|z|²)^β ≥ 2^{−|β|}x^β, dA ≥ dx dθ/2. Hence

m(f_r;𝔻) ≥ c∫_{λ<c_0/2} λ^{−q} ∫_0^λ x^β dx dθ ≥ c I(r),  I(r) := ∫_{1−r}^{c_0/2} λ^{−ν} dλ → ∞ as r → 1, since ν ≥ 1.

**Step 5.** For 0 < s < c_0/2 and 1−r < s we have ∫_{1−r}^2 λ^{−ν+κ} dλ ≤ s^κ I(r) + C(s). So
m(f_r;f_r^{−1}(Σ_ε))/m(f_r;𝔻) ≤ C(1 + s^κ I(r) + C(s))/I(r), and the upper limit as r → 1 is ≤ C s^κ for every small s > 0. Hence the quotient tends to 0. ∎

(For q > 2+β the quotient decays like a power of 1−r, at the threshold q = 2+β only like 1/log(1/(1−r)); see §6.)

## 5. Proof of Corollary 3

Choose φ_n ∈ L¹_a, ‖φ_n‖₁ = 1, with |∫κφ_n dA| → k. Multiplying φ_n by unimodular constants we may assume ∫κφ_n dA ≥ 0. Passing to a subsequence, φ_n → φ locally uniformly (|φ_n(z)| ≤ 1/(π(1−|z|)²)); by Fatou φ ∈ L¹_a.

**Case 1: φ ≢ 0.** The functions k|φ_n| − Re(κφ_n) are ≥ 0 a.e. and their integrals k − ∫κφ_n dA tend to 0. By Fatou ∫(k|φ| − Re(κφ))dA ≤ 0, so Re(κφ) = k|φ| ≥ |κφ| a.e.; hence κφ = k|φ| a.e., and κ = k|φ|/φ a.e. because φ ≠ 0 a.e. This is (i).

**Case 2: φ ≡ 0.** Suppose (ii) fails for an arc I. Shrinking I we may assume I = {e^{iτ} : |τ−τ_0| < 2ε} with 0 < ε < π/4, and for a.e. z either κ(z) = 0 or κ(z)/|κ(z)| ∉ I. Let f_n := φ_n − φ_n(0). Then f_n ∈ L¹_a, f_n(0) = 0,
‖f_n−φ_n‖₁ = π|φ_n(0)| → 0, so ‖f_n‖₁ → 1 and ∫κf_n dA → k. Let Σ' := e^{−iτ_0}Σ_ε. For a.e. z ∈ f_n^{−1}(Σ') we have Re(κf_n) ≤ k|f_n|cos ε: this is trivial if κ(z) = 0; otherwise the argument of κ(z) has distance ≥ 2ε from τ_0 (mod 2π)
and the argument of f_n(z) has distance < ε from −τ_0, so the argument of κ(z)f_n(z) has distance > ε from 0 (mod 2π). Everywhere Re(κf_n) ≤ k|f_n| a.e. By Theorem 1 for the sector Σ'

k‖f_n‖₁ − Re∫κf_n dA ≥ k(1−cos ε)∫_{f_n^{−1}(Σ')}|f_n|dA ≥ k(1−cos ε)δ(ε)‖f_n‖₁.

As n → ∞ the left side tends to 0 and the right side to k(1−cos ε)δ(ε) > 0. Contradiction; so (ii) holds. ∎

*The last sentence of the corollary.* Quoted theorem: a measurable κ on 𝔻 with ‖κ‖_∞ < 1 is the dilatation of a quasiconformal self-map that is extremal for its boundary values (least maximal dilatation among all quasiconformal maps with the same boundary values)
if and only if sup{|∫κφ dA| : φ ∈ L¹_a, ‖φ‖₁ = 1} = ‖κ‖_∞. I checked this wording in M. Ortel, Indiana Univ. Math. J. 31 (1982), 435–447, (1.1) and the theorem after it, where it is attributed to Hamilton and to Reich–Strebel, and the equivalent version with two alternatives in Ortel–Smith (1988) and
Marshall–Smith (1999, Theorem 1.2); the three original papers were not read. With it the sentence follows from (i)/(ii). The exception (i) is needed: κ ≡ k > 0 is extremal (φ ≡ const) and its argument is constant.

## 6. Attempts at refutation and numerical tests

**Why the natural candidates fail.** *Mass at the boundary:* (3.1) has no normalization, so concentration at the circle does not help. *Avoiding the sector on most of the disc:* where f avoids Σ_ε on a large hyperbolic disc, |f| can still grow, but only like F^α in the mean, so the mass carried down by a factor t
is at most C t ω(t) times the mass above, and C t ω(t) → 0 because α < 2. *Many scales:* to keep the mass alive over many scales f must regain this factor again and again, and each time a fixed share of the local mass lies in f^{−1}(Σ_ε).
*Not trivially true:* the same inequality is false for p > 1, β = 0 and small ε, so a proof has to use the exact exponent α < 2. *Exact case:* f = z^n gives the share ε/π for every radial weight.

**Threshold** (`threshold_test.py`; exact coordinates log w_r, quadrature checked against the weighted area and by Monte Carlo). Share m(f_r;f_r^{−1}(Σ_ε))/m(f_r;𝔻) for the functions of §4 (for q < 2+β as well):

| p, β, ε/π | q vs 2+β | 1−r = 10^{−2} | 10^{−4} | 10^{−8} | 10^{−12} |
|---|---|---|---|---|---|
| 1, 0, 1/4 | 1.5 < 2 | 0.190 | 0.170 | 0.168 | 0.168 |
| 1, 0, 1/8 | 1.75 < 2 | 0.0792 | 0.0580 | 0.0510 | 0.0504 |
| 2, 0, 2/3 | 1.33 < 2 | 0.433 | 0.409 | 0.407 | 0.407 |
| 2, 0, 1/2 | 2 = 2 | 0.120 | 0.0578 | 0.0265 | 0.0171 |
| 2, 0, 1/3 | 2.67 > 2 | 1.4e−2 | 7.5e−4 | 1.7e−6 | 3.8e−9 |
| 1, −1/2, 1/3 | 1.33 < 1.5 | 0.255 | 0.206 | 0.175 | 0.169 |
| 1, −1/2, 1/4 | 1.5 = 1.5 | 0.156 | 0.0960 | 0.0506 | 0.0338 |
| 1, −1/2, 1/6 | 1.67 > 1.5 | 8.3e−2 | 3.4e−2 | 6.5e−3 | 1.4e−3 |
| 4, 0, 3/4 | 2 = 2 | 0.159 | 0.0784 | 0.0340 | 0.0209 |
| 3, 4, 1/16 | 5.63 < 6 | 1.5e−4 | 5.4e−5 | 4.5e−5 | 4.5e−5 |

Below the threshold the share converges to a positive number, at the threshold (share)·log(1/(1−r)) is nearly constant, above it the decay is a power.

**Minimization** (`extremal_search.py`): smallest share found over polynomials of degree ≤ N with f(0) = 0 (L-BFGS, several starts, sharp indicator on a finer grid; local minima only, so these are upper bounds for the best δ).

| p, β, ε/π | N = 1 | 4 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| 1, 0, 1/2 | 0.500 | 0.447 | 0.391 | 0.380 | 0.373 | 0.369 |
| 1, 0, 1/4 | 0.250 | 0.170 | 0.106 | 0.0917 | 0.0830 | 0.0775 |
| 1, 0, 1/8 | 0.125 | 0.0705 | 0.0331 | 0.0259 | 0.0217 | 0.0190 |
| 2, 0, 1/3 (above threshold) | 0.333 | 0.156 | 0.0552 | 0.0325 | 0.0193 | 0.0115 |

For p = 1, β = 0 the values level off for ε = π/2 and ε = π/4 (for ε = π/8 the expected approach to the limit, of order N^{−2ε/π} = N^{−1/4}, is too slow for a conclusion from these degrees alone); above the threshold they decay like a power of N.

**Many scales** (`multiscale_test.py`, p = 1, β = 0): f_r(z^m) for m ≤ 4096; z·exp(bΣ_{k<K}z^{2^k}) with K ≤ 10 and |b| ≤ 3, where the mass sits at depth up to 1−|z| ≈ 2^{−12}; F(0)^α − F^α with F the Herglotz transform of Cantor-type measures. The share, minimized over all rotations of the sector,
stayed ≥ 0.16 for ε = π/4 and ≥ 0.056 for ε = π/8 (equidistribution would give 0.25 and 0.125). No sign of a counterexample.

**Inequalities** (`lemma_checks.py`): random tests of (1.1), (1.3), of (i)–(iii) and the statement of Lemma 2, of the lower bound in Lemma 3 and of (4.1)–(4.4) and Step 3 of §4: no violation. These tests are only a check of the algebra; the proofs do not depend on them.

## 7. Literature

* M. Ortel, W. Smith, *The argument of an extremal dilatation*, Proc. AMS 104 (1988), 498–502 (read). Theorem 1: if κ/|κ| lies in a sector of half-opening θ < π/2 + arctan(1/(2C(B))) a.e., then κ is extremal only if κ = k|f|/f. They write that it is "easy to conjecture" that the bound may be
 replaced by π, "but a proof of this is not known to us". **This conjecture is Corollary 3** (the converse, that κ = k|f|/f is extremal, is trivial from the criterion). X. Huang (Adv. in Math. (China) 22 (1993), 435–440; seen only as quoted) replaced arctan(1/(2C)) by arcsin(1/(2C−1)).
* D. E. Marshall, W. Smith, Rev. Mat. Iberoam. 15 (1999), 93–116 (read). Univalent case of Theorem 1; "it is an open problem to prove (1.1) without the restriction that f be univalent"; the inequality for all f ∈ L¹_a, f(0) = 0, is known there only for some half-opening slightly below π/2; the full
 inequality is said to be *equivalent* to the Ortel–Smith conjecture (argument sketched there; the direction used here is Case 2 of §5); the inequality fails for p > 1, β = 0 and small ε (Example 4.3, consistent with (b)).
* F. Nazarov, M. Sodin, Mat. Fiz. Anal. Geom. 11 (2004), 492–506, arXiv:math/0410341 (read). Section 1: "It remains an open question whether (1.6) persists for arbitrary analytic functions f in 𝔻 vanishing at the origin." **Theorem 1 with 2ε = α, for all rotations, together with Remark 1 answers this question affirmatively**, with κ(α) = δ(α/2) depending only on α.
* J. C. Ramos Fernández, F. Pérez-González, Divulg. Mat. 12 (2004), 65–86 (introduction and Section 4 read): univalent f, p = 1, β ≥ 0, all ε; failure for −1 < β < 0 and small ε. F. Pérez-González, J. C. Ramos, Contemp. Math. 404 (2006), 175–186 (seen only as quoted): univalent f, p ≥ 1, β > 2p−1; failure for β < 2p−2; for all f ∈ A¹_β with f(0) = 0
 only some angle ε_0 < π/2. The same authors, J. Aust. Math. Soc. 86 (2009), 233–247 (introduction read), and the survey R. E. Castillo, J. C. Ramos Fernández, *Sampling-type sets and composition operators on Bloch-type spaces*, Bol. Mat. (2011) (relevant part read) state as open: (1) the range 2p−2 ≤ β ≤ 2p−1 for univalent f, (2) whether univalence can be dropped.
 **Theorem 2 settles both**: the inequality holds for every ε exactly when β ≥ 2p−2, and for a single ε exactly when p(2−2ε/π) < 2+β, for univalent and for arbitrary f with f(0) = 0 alike.
* Searches: papers citing Marshall–Smith (13 items) and Ortel–Smith (6 items) in a citation index, arXiv and web searches for the key terms up to December 2026. The question is repeated as open in the papers listed above, last in 2009 and 2011; the only later citing paper (C. Karafyllia, N. Karamanlis, arXiv:2109.10752; text searched) does not discuss it. Not seen: the handbook surveys of E. Reich (2002) and S. L. Krushkal (2005) (only their reference lists), and three short papers of J. C. Ramos Fernández (2005, 2008); all of them are older than the last statements of the question as open. I found no source containing Theorem 1, Theorem 2 for non-univalent
 functions, the exact threshold, or Corollary 3. Luecking's dominating-set theorem (a set G ⊂ 𝔻 satisfies ∫_G|f|² ≥ c∫_𝔻|f|² for all f ∈ A² if and only if |G∩S| ≥ c'|S| for all Carleson boxes S; quoted from E. Fricain, A. Hartmann, W. T. Ross, arXiv:1601.00226, Theorem 3.2) does not give Theorem 1: G = f^{−1}(Σ_ε) need not have this density.
 For f = 1−((1+z)/(1−z))^α its relative area in the Carleson box of size s at the point 1 is O(s^α), by (4.2), which holds for r = 1 with the same proof.

**Literature verdict:** Theorem 1 answers the question on the sheet (yes) and, with Corollary 3, proves the Ortel–Smith conjecture; as far as I could find, neither is in print. The tools (normal families, subordination, hyperbolic averaging) are all standard.

## 8. Comments on the statements

1. All claims are correct as stated. In Corollary 3(i) the unimodular constant can be absorbed into φ (replace φ by c̄φ).
2. Nazarov–Sodin quote the univalent theorem without the hypothesis f(0) = 0; it is needed there too (1 + z/10), as the statements file says for constants.
3. The proof gives δ only by compactness. For small ε necessarily δ(ε) → 0, since δ(ε) ≤ ε/π by f = z.
4. The hypothesis f(0) = 0 is used only in Step 2 of §3; (3.1) holds for every f ∈ A^p_β.
5. About Σ_ε the proof of (a) uses only this: it is an open cone (so 0 is in its closure), and a zero-free function omitting it is, up to a unimodular factor, a power F^α with Re F ≥ 0.

## 9. Files

`code_blind_A/`: `threshold_test.py`, `extremal_search.py`, `multiscale_test.py`, `lemma_checks.py` and their outputs `output_*.txt`. One process at low priority, about 15 minutes in total.
