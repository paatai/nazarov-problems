STATUS (2026-12-08 01:35 UTC): pass 1 complete (§0–§7, numerics §6.1–6.3). Main claims are complete proofs by the
constructor, UNAUDITED: Theorem 3.1 / Cor. 3.8 (H^∞ large), Cor. 3.10 (non-uniform version), and Theorem 4.4 (disc algebra
large). They need a hostile audit and a blind reconstruction before they count as proved (ROLES.md).

# Constructor A — Is H^∞(𝔻) large in H²(𝔻)? (P014-Q2 / N140)

Mechanism: Nazarov's smooth-functional argument (source Part 2, the case p = ∞, Φ'' = (1+x²)^{−1}) applied not to the
functional itself but to its **inf-projection onto H²**: minimize over the anti-analytic part first. The gradient of the
inf-projection is automatically analytic and bounded. The second-order (Bregman) term is then bounded below by testing against
**bounded analytic** functions, built from a norming function and an **outer function** that cuts off large values.

Notation as in `NOTE.md` §2: ⟨u,v⟩ = ∫_𝕋 u\bar v dm; K := \overline{H²_0} = L² ⊖ H²; P_± are the orthogonal projections onto H²
and K; ‖ψ‖_* = sup{|⟨f,ψ⟩| : f ∈ H^∞, ‖f‖_∞ ≤ 1}. (B_ℝ) = Bessel inequality with real coefficients; (N_β) = ‖ψ_j‖_* ≥ β.

---------------------------------------------------------------------------------------------------------------------

## §0. Results of this pass (all UNAUDITED)

| Claim | Tag | Where |
|---|---|---|
| Dual-norm facts: ‖ψ‖_* = dist_{L¹}(\barψ, H¹_0), attained norming function, same over the disc algebra | [proved] (standard) | Lemma 1.1 |
| Complex L^∞ is large under ‖ψ_j‖_1 ≥ β, ‖G‖_∞ ≤ 3πβ^{−2}; hence BMOA and H^p (‖F‖_p ≤ (3π/2)pβ^{−2}) weak conclusions | [proved] (from cited theorems; known in substance) | Prop. 1.3 |
| **Theorem 3.1: H^∞ is large in H² for every (B_ℝ)-Bessel system with (N_β), ‖F‖_∞ ≤ (π/2)K₀β^{−4} < 143β^{−4}** | [proved] — UNAUDITED | §3 |
| Corollary 3.8: countable systems (Nazarov's definition verbatim) | [proved] — UNAUDITED | §3 |
| Special classes (kernels: C = 1/β; bounded systems; z^j) | [proved] | §4.1 |
| Lower bound C(β) ≥ 1/β; the real β^{−2} example does not transfer (F = 1 + iz) | [proved] | §4.2 |
| Exponent 2 under a uniform L² bound on the optimal anti-analytic correction | [conditional on Hyp. 4.3]; [numerical] weak evidence for Hyp. 4.3 | §4.3, §6.3 |
| Corollary 3.10: non-uniform version, ‖F‖_∞ ≤ π/2 and \|⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*⁴/K₀ (no lower bound on ‖ψ_j‖_* needed) | [proved] — UNAUDITED | §3 |
| **Theorem 4.4: the disc algebra A is large in H² (countable systems), any uniform C > (π/2)K₀β^{−4}** | [proved] — UNAUDITED | §4.4 |
| Hard truncation (Bang functional of sB_{H^∞}) | [failed] as a route to a uniform C(β) | §5 |
| Numerical checks of the identity, analyticity, and constants | [numerical] | §6 |

Constants: c₁ := π/4 − ½log 2 ≈ 0.438825, c₂ := 1/(2c₁) ≈ 1.139417, K₀ := 4(1 + 32√2·c₂²/e) ≈ 90.456,
(π/2)K₀ ≈ 142.09.

---------------------------------------------------------------------------------------------------------------------

## §1. Preliminaries

**Lemma 1.1 (dual norm).** [proved] Let ψ ∈ L²(𝕋).
(a) ‖ψ‖_* = dist_{L¹}(\bar ψ, H¹_0), where H¹_0 = {h ∈ H¹ : h(0) = 0}.
(b) There is φ_ψ ∈ H^∞ with ‖φ_ψ‖_∞ ≤ 1 and ⟨φ_ψ, ψ⟩ = ‖ψ‖_* (a real number).
(c) The supremum defining ‖ψ‖_* does not change if f ranges over the unit ball of the disc algebra A.
(d) ‖ψ‖_* = ‖P_+ψ‖_*, and ‖ψ‖_* ≤ ‖ψ‖_1 ≤ ‖ψ‖_2.

*Proof.* (a), (b). Let E = L¹(m) and Y = H¹_0, a closed subspace. By Hahn–Banach, for x ∈ E,
dist(x, Y) = max{|ℓ(x)| : ℓ ∈ Y^⊥, ‖ℓ‖ ≤ 1}, and the maximum is attained. Identify (L¹)* = L^∞ through ℓ_f(h) = ∫fh dm.
If f ∈ Y^⊥, then testing with h = z^n, n ≥ 1, gives f̂(−n) = 0, so f ∈ H^∞. Conversely, if f ∈ H^∞ and h ∈ H¹_0, then
fh ∈ H¹ and ∫fh dm = (fh)(0) = 0. So Y^⊥ = H^∞ isometrically, and dist_{L¹}(\barψ, H¹_0) = max_{‖f‖_∞≤1} |∫ f\barψ dm|
= ‖ψ‖_*. Multiplying the maximizing f by a unimodular constant makes ⟨f,ψ⟩ = ∫f\barψ real and positive.
(c) For f ∈ H^∞ and 0 < r < 1, f_r(z) := f(rz) lies in A and ‖f_r‖_∞ ≤ ‖f‖_∞. Also
⟨f_r,ψ⟩ = Σ_{n≥0} r^n f̂(n)\overline{ψ̂(n)} → ⟨f,ψ⟩ as r → 1, by dominated convergence, since
Σ|f̂(n)ψ̂(n)| ≤ ‖f‖_2‖ψ‖_2.
(d) For f ∈ H^∞ ⊂ H² we have ⟨f,ψ⟩ = ⟨f, P_+ψ⟩. Moreover |⟨f,ψ⟩| ≤ ‖f‖_∞‖ψ‖_1, and ‖ψ‖_1 ≤ ‖ψ‖_2 because m is a
probability measure. ∎

**Lemma 1.2 (reduction to ψ_j ∈ H²).** [proved] If ψ_j ∈ L² satisfy (B_ℝ) and (N_β), so do P_+ψ_j, and
⟨F,ψ_j⟩ = ⟨F,P_+ψ_j⟩ for F ∈ H².
*Proof.* ‖Σc_jP_+ψ_j‖_2 = ‖P_+Σc_jψ_j‖_2 ≤ ‖Σc_jψ_j‖_2. The rest is Lemma 1.1(d). ∎

**Proposition 1.3 (complex L^∞; weak conclusions).** [proved, from the cited theorems; known in substance] Let ψ_j ∈ L²(𝕋)
satisfy (B_ℝ) and ‖ψ_j‖_1 ≥ β > 0 (which follows from (N_β) by Lemma 1.1(d)). Let a_j > 0 with Σa_j² = 1.
(a) There is G ∈ L^∞(𝕋) with ‖G‖_∞ ≤ 3πβ^{−2} and |⟨G,ψ_j⟩| ≥ a_j for all j.
(b) If ψ_j ∈ H², then F := P_+G satisfies ⟨F,ψ_j⟩ = ⟨G,ψ_j⟩. Moreover F ∈ BMOA with ‖F‖_{BMO} ≤ C_abs·3πβ^{−2}, and
‖F‖_p ≤ (1/sin(π/p))·3πβ^{−2} ≤ (3π/2)·p·β^{−2} for 2 ≤ p < ∞.

*Cited theorems.*
- (T1) Nazarov's Theorem (src L325–333), case p = ∞. Hypotheses: a probability space (T,μ), real ψ_j with real-coefficient
  Bessel constant 1, and ∫|ψ_j|dμ ≥ β'. Conclusion: a real F with ‖F‖_∞ ≤ (3π/2)β'^{−2} and |∫Fψ_jdμ| ≥ a_j.
- (T2) Riesz projection with best constant (Hollenbeck–Verbitsky, J. Funct. Anal. 175 (2000)):
  ‖P_+‖_{L^p→L^p} = 1/sin(π/p) for 1 < p < ∞.
- (T3) P_+ maps L^∞ boundedly into BMO (Fefferman–Stein; see Garnett, *Bounded Analytic Functions*, Ch. VI).

*Proof.* (a) Let T' = 𝕋×{1,2} with μ = m⊗(½δ₁+½δ₂), and ψ̃_j(x,1) = √2 Re ψ_j(x), ψ̃_j(x,2) = √2 Im ψ_j(x).
- For real c: ‖Σc_jψ̃_j‖²_{L²(μ)} = ∫|Σc_jψ_j|²dm ≤ Σc_j².
- ∫|ψ̃_j|dμ = (1/√2)∫(|Re ψ_j| + |Im ψ_j|)dm ≥ ‖ψ_j‖_1/√2 ≥ β/√2.

By (T1) there is a real G̃ with ‖G̃‖_∞ ≤ (3π/2)·2β^{−2} = 3πβ^{−2} and |∫G̃ψ̃_jdμ| ≥ a_j. Put
G := (G̃(·,1) + iG̃(·,2))/√2. Then |G| ≤ ‖G̃‖_∞, and ∫G̃ψ̃_jdμ = Re⟨G,ψ_j⟩, so |⟨G,ψ_j⟩| ≥ a_j.
(b) ⟨P_+G,ψ_j⟩ = ⟨G,P_+ψ_j⟩ = ⟨G,ψ_j⟩. Apply (T3), and (T2) with sin(π/p) ≥ 2/p for p ≥ 2. ∎

Proposition 1.3 is the "weak conclusion" level (NOTE §4, C2(a),(b)). Theorem 3.1 supersedes it, except that Proposition 1.3
has the exponent 2.

---------------------------------------------------------------------------------------------------------------------

## §2. The convex function φ

**Lemma 2.1.** [proved] Let Φ₀(r) := r·arctan r − ½log(1+r²) for r ≥ 0, and φ(z) := Φ₀(|z|) for z ∈ ℂ ≅ ℝ². Use the real
inner product ⟨z,w⟩_ℝ = Re(z\bar w).
(i) Φ₀(0) = Φ₀'(0) = 0, Φ₀' = arctan, and Φ₀'' = (1+r²)^{−1}. φ is real-analytic on ℝ²: φ(z) = h(|z|²) with
   h(s) = s·(arctan√s/√s) − ½log(1+s), and both terms are real-analytic on (−1,∞).
(ii) ∇φ(z) = arctan(|z|)·z/|z| for z ≠ 0, and ∇φ(0) = 0. Hence |∇φ(z)| = arctan|z| < π/2 and |∇φ(z)| ≤ |z|.
(iii) For z ≠ 0 the Hessian has eigenvalues (1+|z|²)^{−1} (radial) and arctan(|z|)/|z| (tangential); at 0 it is the identity.
   Hence (1+|z|²)^{−1}I ≤ ∇²φ(z) ≤ I.
(iv) 0 ≤ φ(z) ≤ |z|²/2, |φ(z) − φ(w)| ≤ (π/2)|z−w|, and |∇φ(z) − ∇φ(w)| ≤ |z−w|.
(v) The Bregman divergence D_φ(z',z) := φ(z') − φ(z) − Re(∇φ(z)\overline{(z'−z)}) satisfies
   |z'−z|²/(2(1+|z|²+|z'|²)) ≤ D_φ(z',z) ≤ |z'−z|²/2.
(vi) Φ₀(r) ≥ c₁r² for 0 ≤ r ≤ 1, and Φ₀(r) ≥ c₁r for r ≥ 1, where c₁ = Φ₀(1) = π/4 − ½log 2.

*Proof.*
- (i) Direct differentiation.
- (ii) The gradient of a radial function is Φ₀'(|z|)z/|z|, and arctan r ≤ r.
- (iii) For a radial function, ∇²φ = Φ₀''(r)e_re_r^T + (Φ₀'(r)/r)(I − e_re_r^T). We have arctan r = ∫_0^r ds/(1+s²) ≥ r/(1+r²)
  and arctan r ≤ r. At z = 0 use continuity: both eigenvalues tend to 1.
- (iv) By Taylor's formula at 0, φ(z) = ∫_0^1(1−s)⟨∇²φ(sz)z,z⟩ds ∈ [0, |z|²/2]. The Lipschitz bound follows from
  |∇φ| ≤ π/2. The gradient bound follows from ∇φ(z) − ∇φ(w) = ∫_0^1∇²φ(w+s(z−w))(z−w)ds with ‖∇²φ‖_op ≤ 1.
- (v) D_φ(z',z) = ∫_0^1(1−s)⟨∇²φ(z_s)(z'−z), z'−z⟩ds, where z_s = (1−s)z + sz'. By convexity of the square,
  |z_s|² ≤ ((1−s)|z| + s|z'|)² ≤ (1−s)|z|² + s|z'|² ≤ |z|² + |z'|². Then use (iii) and ∫_0^1(1−s)ds = ½.
- (vi) (Φ₀(r)/r²)' = (log(1+r²) − r·arctan r)/r³ ≤ 0, because u(r) := log(1+r²) − r·arctan r has u(0) = 0 and
  u'(r) = r/(1+r²) − arctan r ≤ 0. So Φ₀(r)/r² ≥ Φ₀(1) on (0,1]. Also (Φ₀(r)/r)' = log(1+r²)/(2r²) > 0, so Φ₀(r)/r ≥ Φ₀(1)
  on [1,∞). ∎

**Lemma 2.2 (the integral functional).** [proved] For g ∈ L²(𝕋) put I(g) := ∫φ(g)dm. Then:
- 0 ≤ I(g) ≤ ½‖g‖²_2;
- I is convex;
- |I(g) − I(h)| ≤ (π/2)‖g−h‖_1 ≤ (π/2)‖g−h‖_2;
- I is Gâteaux differentiable on L², with I'(g)h = Re⟨∇φ(g),h⟩ (here ∇φ(g) means the function x ↦ ∇φ(g(x)), and
  |∇φ(g)| ≤ π/2).

For g, g' ∈ L²,
  D_I(g',g) := I(g') − I(g) − Re⟨∇φ(g), g'−g⟩ = ∫D_φ(g',g)dm ≥ ½∫|g'−g|²/(1+|g|²+|g'|²)dm.
Finally, if I(g) ≤ ½, then A(|g|) := ∫_{|g|<1}|g|²dm + ∫_{|g|≥1}|g|dm ≤ c₂ = 1/(2c₁).

*Proof.* The first three items and the identity for D_I are Lemma 2.1 applied pointwise and integrated. For
differentiability: (φ(g+th) − φ(g))/t → Re(∇φ(g)\bar h) pointwise as t → 0, and the quotients are dominated by
(π/2)|h| ∈ L¹, so dominated convergence applies. For the last claim, by Lemma 2.1(vi), I(g) ≥ c₁A(|g|). ∎

---------------------------------------------------------------------------------------------------------------------

## §3. Main theorem

**Theorem 3.1.** [proved — UNAUDITED] Let n ∈ ℕ, ψ_1,…,ψ_n ∈ H² satisfy (B_ℝ) and (N_β), and let a_1,…,a_n > 0 with
Σa_j² ≤ 1. Then there is F ∈ H^∞ with
  ‖F‖_∞ ≤ (π/2)K₀β^{−4} < 143β^{−4} and |⟨F,ψ_j⟩| ≥ a_j for 1 ≤ j ≤ n.

The proof uses only:
- (H1) ‖Σ_jε_ja_jψ_j‖_2 ≤ 1 for every ε ∈ {±1}^n;
- (H2) ‖ψ_j‖_2 ≤ 1;
- (H3) ‖ψ_j‖_* ≥ β.

(B_ℝ) implies (H1) and (H2).

*Setup.* For ε ∈ {±1}^n let f_ε := Σ_jε_ja_jψ_j ∈ H². By (H1), ‖f_ε‖_2 ≤ 1. Fix λ > 0.

**Lemma 3.2 (regularized partial minimization).** For f ∈ L², the functional J(k) := I(f+k) + (λ/2)‖k‖²_2 on K has a unique
minimizer k = k_λ(f). Put g := f + k, G := ∇φ(g), and Φ_λ(f) := J(k). Then:
(a) G + λk ⊥ K, i.e. F_λ := G + λk ∈ H². Equivalently, P_−G = −λk and F_λ = P_+G.
(b) I(g) + (λ/2)‖k‖² = Φ_λ(f) ≤ I(f) ≤ ½‖f‖²_2.

*Proof.* J is continuous on K (Lemma 2.2) and bounded below by 0. By convexity of I and the parallelogram identity,
  J((k₁+k₂)/2) ≤ ½J(k₁) + ½J(k₂) − (λ/8)‖k₁−k₂‖².
Hence, for a minimizing sequence, (λ/8)‖k_p−k_q‖² ≤ ½J(k_p) + ½J(k_q) − inf J → 0. So the sequence is Cauchy, and its limit
is a minimizer by continuity. Uniqueness follows from the same inequality.
(a) For κ ∈ K, the function t ↦ J(k+tκ) (t real) is minimal at t = 0. By Lemma 2.2 its derivative there is
Re⟨G+λk, κ⟩, which must vanish. Since K is a complex subspace, replacing κ by iκ gives Im⟨G+λk, κ⟩ = 0. So G+λk ∈ K^⊥ = H².
Applying P_− gives P_−G = −λk (as P_−k = k), and F_λ = P_+F_λ = P_+G.
(b) Φ_λ(f) ≤ J(0) = I(f) ≤ ½‖f‖² by Lemma 2.2. ∎

**Lemma 3.3 (exact splitting identity).** For f, f' ∈ H², let k, g, F_λ belong to f and k', g' to f' (Lemma 3.2). Then
  Φ_λ(f) − Φ_λ(f') = Re⟨F_λ, f−f'⟩ − D_I(g',g) − (λ/2)‖k'−k‖².

*Proof.* By the definition of D_I, I(g') = I(g) + Re⟨G, g'−g⟩ + D_I(g',g). Also
(λ/2)‖k'‖² = (λ/2)‖k‖² + λRe⟨k, k'−k⟩ + (λ/2)‖k'−k‖². Since g' − g = (f'−f) + (k'−k), adding these gives
  Φ_λ(f') = Φ_λ(f) + Re⟨G, f'−f⟩ + Re⟨G+λk, k'−k⟩ + D_I(g',g) + (λ/2)‖k'−k‖².
The term Re⟨G+λk, k'−k⟩ vanishes by Lemma 3.2(a), because k'−k ∈ K. Finally,
Re⟨G, f'−f⟩ = Re⟨F_λ, f'−f⟩ − λRe⟨k, f'−f⟩ = Re⟨F_λ, f'−f⟩, because k ∈ K ⊥ H² ∋ f'−f. ∎

**Lemma 3.4 (sign maximization).** Choose ε̄ maximizing Φ_λ(f_ε) over the finite set {±1}^n, and let f := f_ε̄. For each j
let f'_j := f − 2ε̄_ja_jψ_j, which is f_ε with the j-th sign flipped. Let k, g, F_λ belong to f and k'_j, g'_j to f'_j. Then
for every j:
  2a_j|⟨F_λ,ψ_j⟩| ≥ D_I(g'_j, g), I(g) ≤ ½, and I(g'_j) ≤ ½.

*Proof.* By maximality and Lemma 3.3,
  0 ≤ Φ_λ(f) − Φ_λ(f'_j) = 2ε̄_ja_jRe⟨F_λ,ψ_j⟩ − D_I(g'_j,g) − (λ/2)‖k'_j−k‖² ≤ 2a_j|⟨F_λ,ψ_j⟩| − D_I(g'_j,g).
By Lemma 3.2(b) and (H1), I(g) ≤ Φ_λ(f) ≤ ½‖f‖² ≤ ½. The same holds for g'_j, since f'_j is again some f_ε. ∎

**Lemma 3.5 (Bregman term tested on H^∞).** Fix j, let t := 2ε̄_ja_j, and let V := (|g|² + |g'_j|²)^{1/2}. For every τ ∈ H^∞,
τ ≠ 0,
  D_I(g'_j, g) ≥ (t²/2)·|⟨τ,ψ_j⟩|² / ∫|τ|²(1+V²)dm.

*Proof.* g'_j − g = −tψ_j + κ with κ := k'_j − k ∈ K. Since τ ∈ H² ⊥ K, ⟨g'_j−g, τ⟩ = −t⟨ψ_j,τ⟩. Let w := (1+V²)^{−1}.
By Lemma 2.2, D_I ≥ ½∫|g'_j−g|²w. By Cauchy–Schwarz,
  t²|⟨ψ_j,τ⟩|² = |∫(g'_j−g)\barτ|² ≤ ∫|g'_j−g|²w · ∫|τ|²w^{−1}.
The last factor satisfies 0 < ∫|τ|²w^{−1} ≤ ‖τ‖²_∞(1+‖g‖²+‖g'_j‖²) < ∞. ∎

This is the only place where the unknown anti-analytic difference k'_j − k must be removed. A pointwise lower bound, which is
what Nazarov uses for L^∞, is impossible here (NOTE F2). Testing against bounded *analytic* τ removes the difference exactly.

**Lemma 3.6 (outer test function).** Let ψ ∈ H² with ‖ψ‖_2 ≤ 1 and ‖ψ‖_* ≥ β. Let V ≥ 0 be measurable with V ∈ L¹, and
R > 0. Let O be the outer function with |O| = min(1, R/V) a.e. on 𝕋 (where R/0 := ∞), and let τ := φ_ψO, with φ_ψ from
Lemma 1.1(b). Then τ ∈ H^∞, and:
(a) |τ|²(1+V²) ≤ 1 + min(V², R²) a.e.;
(b) |⟨τ,ψ⟩| ≥ β − ‖O−1‖_2, and ‖O−1‖²_2 ≤ 2∫log⁺(V/R)dm.

*Proof.* log|O| = −log⁺(V/R) ∈ L¹, since 0 ≤ log⁺(V/R) ≤ V/R. So the outer function
O(z) = exp∫((ζ+z)/(ζ−z))log|O|(ζ)dm(ζ) is well defined. It lies in H^∞ with ‖O‖_∞ ≤ 1, its boundary modulus is
min(1, R/V) a.e., and O(0) = e^{−L} with L := ∫log⁺(V/R) (Garnett, *Bounded Analytic Functions*, Ch. II, §4).
(a) If V ≤ R, then |τ|² ≤ 1 and |τ|²(1+V²) ≤ 1+V². If V > R, then |τ|² ≤ R²/V² and |τ|²(1+V²) ≤ R²/V² + R² ≤ 1 + R².
(b) ⟨τ,ψ⟩ = ⟨φ_ψ,ψ⟩ + ⟨φ_ψ(O−1),ψ⟩, and |⟨φ_ψ(O−1),ψ⟩| ≤ ‖φ_ψ‖_∞‖O−1‖_2‖ψ‖_2 ≤ ‖O−1‖_2. Since ⟨O,1⟩ = O(0) > 0 and
‖O‖_2 ≤ 1, we get ‖O−1‖²_2 = ‖O‖²_2 − 2O(0) + 1 ≤ 2(1 − e^{−L}) ≤ 2L. ∎

**Lemma 3.7 (integral bounds).** Let u₁, u₂ ≥ 0 be measurable with A(u_i) ≤ c₂, let V := (u₁²+u₂²)^{1/2}, and let R ≥ √2.
Then:
(a) ∫min(V²,R²)dm ≤ 2c₂R;
(b) ∫log⁺(V/R)dm ≤ 2√2·c₂/(eR).

*Proof.* (a) min(u₁²+u₂², R²) ≤ min(u₁²,R²) + min(u₂²,R²). For u ≥ 0 and R ≥ 1:
- if u < 1, then min(u²,R²) = u²;
- if u ≥ 1, then min(u²,R²) ≤ Ru.

So ∫min(u²,R²) ≤ ∫_{u<1}u² + R∫_{u≥1}u ≤ R·A(u) ≤ Rc₂.
(b) V ≤ √2·max(u₁,u₂), so log⁺(V/R) ≤ Σ_i log⁺(√2u_i/R). The term log⁺(√2u/R) vanishes unless u > R/√2 ≥ 1, and then
log(√2u/R) ≤ √2u/(eR), because log x ≤ x/e for x > 0. Hence ∫log⁺(√2u_i/R) ≤ (√2/(eR))∫_{u_i≥1}u_i ≤ √2c₂/(eR). ∎

**Proof of Theorem 3.1.**

*Step 1 (fixed λ > 0).* Take ε̄, f, g, g'_j, F_λ as in Lemma 3.4. Fix j. Apply Lemma 3.5 with τ := φ_{ψ_j}O from Lemma 3.6,
where:
- V = (|g|²+|g'_j|²)^{1/2} ∈ L² ⊂ L¹;
- u₁ = |g| and u₂ = |g'_j|, which satisfy A(u_i) ≤ c₂ by Lemma 3.4 and Lemma 2.2;
- R := 16√2·c₂/(eβ²). Since β ≤ 1 (NOTE A7), R ≥ 16√2c₂/e ≈ 9.48 ≥ √2.

By Lemma 3.7(b) and Lemma 3.6(b), ‖O−1‖²_2 ≤ 4√2c₂/(eR) = β²/4. Using (H2) and (H3), this gives |⟨τ,ψ_j⟩| ≥ β/2.

By Lemma 3.6(a) and Lemma 3.7(a),
  ∫|τ|²(1+V²) ≤ 1 + 2c₂R = 1 + 32√2c₂²/(eβ²) ≤ (1 + 32√2c₂²/e)β^{−2} = (K₀/4)β^{−2}.

So Lemma 3.5 gives D_I(g'_j,g) ≥ (t²/2)(β²/4)(4β²/K₀) = t²β⁴/(2K₀) = 2a_j²β⁴/K₀. Lemma 3.4 then gives
  |⟨F_λ,ψ_j⟩| ≥ a_jβ⁴/K₀ for every j.

*Step 2 (λ → 0).* For λ = 1/m let G_m := ∇φ(g) and k_m := k, the objects of Step 1. These satisfy:
- |G_m| ≤ π/2;
- ⟨G_m,ψ_j⟩ = ⟨F_λ,ψ_j⟩, because k_m ⊥ ψ_j;
- ‖P_−G_m‖_2 = λ‖k_m‖_2 ≤ √λ, because (λ/2)‖k_m‖² ≤ ½ by Lemma 3.2(b) and (H1).

Pass to a subsequence with G_m ⇀ F* weakly in L².
- P_− is weakly continuous and P_−G_m → 0 in norm, so P_−F* = 0, i.e. F* ∈ H².
- The set {G : |G| ≤ π/2 a.e.} is convex and norm-closed, hence weakly closed, so |F*| ≤ π/2 a.e.

Thus F* ∈ H^∞ with ‖F*‖_∞ ≤ π/2 (the Poisson integral of F* reproduces it in 𝔻). Also |⟨F*,ψ_j⟩| = lim|⟨G_m,ψ_j⟩|
≥ a_jβ⁴/K₀.

*Step 3.* F := K₀β^{−4}F* has ‖F‖_∞ ≤ (π/2)K₀β^{−4} and |⟨F,ψ_j⟩| ≥ a_j. ∎

**Corollary 3.8 (countable systems; Nazarov's definition).** [proved — UNAUDITED] Let (ψ_j)_{j∈ℕ} ⊂ L²(𝕋) satisfy (B_ℝ) and
(N_β). Then for every positive (a_j) with Σa_j² = 1 there is F ∈ H^∞ with ‖F‖_∞ ≤ (π/2)K₀β^{−4} and |(F,ψ_j)_{H²}| ≥ a_j for
all j. In particular, H^∞(𝔻) is large in H²(𝔻) with respect to every such system, with the uniform constant
C(β) < 143β^{−4}. The same holds under the complex-coefficient Bessel condition, which is stronger.

*Proof.* By Lemma 1.2 we may assume ψ_j ∈ H². Let C = (π/2)K₀β^{−4}. For each N, Theorem 3.1 applied to ψ_1..ψ_N and
a_1..a_N gives F_N ∈ C·B_{H^∞} with |⟨F_N,ψ_j⟩| ≥ a_j for j ≤ N. Since ‖F_N‖_2 ≤ C, a subsequence converges weakly in L² to
some F. The set C·B_{H^∞} = H² ∩ {|G| ≤ C} is convex and L²-closed, hence weakly closed, so F ∈ C·B_{H^∞}. For each fixed j,
|⟨F,ψ_j⟩| = lim_N|⟨F_N,ψ_j⟩| ≥ a_j. This is the argument of large-spaces Lemma 3.2. ∎

**Corollary 3.10 (non-uniform version).** [proved — UNAUDITED] Let (ψ_j)_{j∈ℕ} ⊂ H² satisfy (B_ℝ), and let a_j ≥ 0 with
Σa_j² ≤ 1. Then there is F* ∈ H^∞ with ‖F*‖_∞ ≤ π/2 and |⟨F*,ψ_j⟩| ≥ a_j‖ψ_j‖_*⁴/K₀ for every j.

*Proof.* In Step 1 of the proof of Theorem 3.1 the cutoff R and the test function τ are chosen separately for each j. Take
β_j := ‖ψ_j‖_* ≤ 1 and R_j := 16√2c₂/(eβ_j²) for the indices with β_j > 0 (the others are trivial). Then
|⟨F_λ,ψ_j⟩| ≥ a_jβ_j⁴/K₀, while the bound |G_m| ≤ π/2 does not involve β. Steps 2 and 3 of Theorem 3.1 and the weak-limit
argument of Corollary 3.8 preserve each of these lower bounds. Positivity of the a_j is not used. ∎

**Remark 3.9 (anatomy, and where β^{−4} comes from).**
- The inf-projection Φ_0(f) = inf_{k∈K}I(f+k) is a convex function on H² ≅ L²/K. Its gradient at f is ∇φ(f + k_opt), which
  is automatically analytic (Lemma 3.2(a) with λ = 0) and bounded by π/2.
- The regularization λ only guarantees that minimizers exist in L².
- In Nazarov's real proof the second-order term is ∫Φ''(g)ψ_j², bounded below by Hölder with weight 1+g², where ∫g² ≤ 3.
  Here the Bregman term must be tested against H^∞ (Lemma 3.5), and the optimal g = f + k is controlled only through
  I(g) ≤ ½, i.e. A(|g|) ≤ c₂: L² on the set where |g| is small, L¹ on the set where it is large. The outer cutoff at height
  R ≍ β^{−2} keeps |⟨τ,ψ⟩| ≥ β/2 but costs ∫|τ|²(1+V²) ≍ R ≍ β^{−2}. This gives β⁴ instead of β².
- Novelty: no H^∞ result exists in the literature checked (NOTE §3.7). The mechanism (inf-projection over the anti-analytic
  part plus outer-function test functions) is NEW AS FAR AS WE CAN TELL; this needs the literature role.

---------------------------------------------------------------------------------------------------------------------

## §4. Remarks: special classes, lower bounds, exponent, disc algebra

**4.1 Special classes.** [proved]
(a) *Normalized reproducing kernels*, ψ_j = (1−|λ_j|²)^{1/2}k_{λ_j} with k_λ(z) = (1−\barλz)^{−1}. Then
⟨F,ψ_j⟩ = (1−|λ_j|²)^{1/2}F(λ_j), and ‖ψ_j‖_* = (1−|λ_j|²)^{1/2} (the maximum of |f(λ)| over the ball is 1, at f ≡ 1). Under
(N_β), F ≡ 1/β gives |⟨F,ψ_j⟩| ≥ 1 ≥ a_j. Constant 1/β, optimal by 4.2(a). Bessel and Carleson conditions play no role.
(b) *Bounded systems*, ψ_j ∈ H^∞ with ‖ψ_j‖_∞ ≤ M and ‖ψ_j‖_2 ≥ b. Then ‖ψ_j‖_* ≥ ⟨ψ_j/M,ψ_j⟩ ≥ b²/M, and Theorem 3.1 gives
C ≤ 143M⁴b^{−8}. Bounded orthonormal systems in H² give C ≤ 143M⁴.
(c) *The standard system* z^j, j ≥ 0: ‖z^j‖_* = 1, so C ≤ 143 by Theorem 3.1. Kislyakov's disc-algebra theorem (cited from
memory, NOTE §3.5) is stronger, since it gives continuity.

**4.2 Lower bounds; the exponent.** [proved]
(a) C(β) ≥ 1/β: take the single function ψ₁ ≡ β (so ‖ψ₁‖_2 = β ≤ 1 and ‖ψ₁‖_* = β) and a₁ = 1. Then |⟨F,ψ₁⟩| = β|F(0)| ≥ 1
forces ‖F‖_∞ ≥ 1/β.
(b) The real extremal example (src L336–370) does not transfer. In H² take ψ_j = n^{−1/2}(cos θ_j + sin θ_j·z) with
θ_j = πj/n, and a_j = n^{−1/2}, for j = 1..n.
- (B_ℝ) holds, since ‖Σc_jψ_j‖ ≤ n^{−1/2}Σ|c_j| ≤ ‖c‖.
- (N_β) holds with β = (2n)^{−1/2}, testing with f = 1 or f = z.
- In the real setting this configuration forces ‖F‖ ≥ π^{−1}β^{−2}. Here F = 1 + iz has ‖F‖_∞ = 2 and
  |⟨F,ψ_j⟩| = n^{−1/2}|cos θ_j + i sin θ_j| = a_j.

So for H^∞ the sharp exponent κ in C(β) ≍ β^{−κ} is unknown; we only know 1 ≤ κ ≤ 4.

**4.3 Conditional exponent 2.** [conditional on Hypothesis 4.3]
*Hypothesis 4.3:* there is an absolute S such that the objects of Lemma 3.4 satisfy ‖g‖²_2 + ‖g'_j‖²_2 ≤ S, for all
λ ∈ (0,1] and all systems.
Under it, take τ = φ_{ψ_j} with no outer factor. Then ∫|τ|²(1+V²) ≤ 1+S and |⟨τ,ψ_j⟩| ≥ β, so Lemma 3.5 gives
|⟨F_λ,ψ_j⟩| ≥ a_jβ²/(1+S), and hence C(β) ≤ (π/2)(1+S)β^{−2}.
Evidence is mixed.
- *Against:* φ grows only linearly at infinity, so a spike of height H on a set of measure δ costs ≈ (π/2)Hδ for any aspect
  ratio, and concentrating mass is cheap.
- *Reformulation:* inverting ∇φ, which is the gradient of the conjugate φ*(w) = −log cos|w| for |w| < π/2, gives
  g = tan(|G|)G/|G| with G = ∇φ(g) (analytic when λ = 0). So Hypothesis 4.3 says ∫tan²|G| ≤ S.
- *For:* in the spike family of §6.3 the optimizer does not concentrate (‖g‖_2 ≤ 0.83).

We have no proof either way.

Two further remarks.
- (Heuristic.) With *only* the control A(u_i) ≤ c₂, the cutoff argument as written cannot do better than ≍ β^{−2} in the
  denominator, because V may carry a spike of height ≍ R on a set of measure ≍ 1/R. Any improvement must use more information
  on the optimizers than I(g) ≤ ½.
- The weaker statement that would suffice is Q(ψ_j, V) ≥ cβ² for the *actual* optimizers, with Q as in §6.2.

**4.4 Disc algebra.** [proved — UNAUDITED]
The ball of A is not L²-closed, so the weak-limit argument of Corollary 3.8 does not apply (the Q4 issue of
`targets/large-spaces/`). Instead we adapt Nazarov's continuity argument for C(T) (src L638–709): a single sign pattern
maximizes a weighted sum of functionals at different scales, and the weights are tuned to the target sequence. The scales
here are dilations.

**Theorem 4.4 (the disc algebra is large).** Let (ψ_j)_{j∈ℕ} ⊂ H² satisfy (B_ℝ) and (N_β), and let θ ∈ (0,½), η ∈ (0,1).
For every b_j > 0 with Σb_j² = 1 there is F ∈ A with
  ‖F‖_∞ ≤ (π/2)K₀(1−2θ)^{−1/2}(1−η)^{−4}β^{−4} and |⟨F,ψ_j⟩| ≥ b_j for all j.
In particular A is large in H² with respect to every such system, with any uniform constant C > (π/2)K₀β^{−4}
(≈ 142.1β^{−4}). By Lemma 1.1(c), (N_β) means the same thing for A as for H^∞.

*Proof.*

*Step 0 (dilations).* For 0 < r < 1 let (D_rF)(z) := F(rz). On H², D_r is the diagonal operator z^n ↦ r^nz^n: a
self-adjoint contraction, with ⟨D_rF,ψ⟩ = ⟨F,D_rψ⟩. It maps B_{H^∞} into B_A, since F(rz) is analytic on |z| < 1/r.

For each j, ‖D_rψ_j‖_* ≥ |⟨φ_{ψ_j}, D_rψ_j⟩| = |Σ_n r^n φ̂_{ψ_j}(n)\overline{ψ̂_j(n)}|, which tends to ‖ψ_j‖_* ≥ β as r → 1.
Fix r_m := 1 − 1/(m+1) for m ≥ 1, and let
  m(j) := min{m : ‖D_{r_{m'}}ψ_j‖_* ≥ (1−η)β for all m' ≥ m} < ∞.

*Step 1 (weights; Nazarov's trick, src L703–709).* Let B_m := Σ_{j: m(j)=m} b_j², S_m := Σ_{m'≥m}B_{m'} (so S_1 = 1 and
S_m ↓ 0), T_m := S_m^θ, and w_m := T_m − T_{m+1} ≥ 0. Then Σ_{m'≥m}w_{m'} = T_m and Σ_m w_m = 1. For j with m(j) = m we
have T_m ≥ B_m^θ > 0. Put a_j := (1−2θ)^{1/2}b_j/T_{m(j)}. Since s^{−2θ} ≥ S_m^{−2θ} on (S_{m+1}, S_m],
  Σ_j a_j² = (1−2θ)Σ_m (S_m − S_{m+1})S_m^{−2θ} ≤ (1−2θ)∫_0^1 s^{−2θ}ds = 1.

*Step 2 (one sign pattern for all scales; fixed λ > 0).* For ε ∈ {±1}^ℕ let f_ε := Σ_jε_ja_jψ_j. The series converges in L²
and ‖f_ε‖_2 ≤ 1 by (B_ℝ). If ε and ε' agree on {1..N}, then ‖f_ε − f_{ε'}‖_2 ≤ 2(Σ_{j>N}a_j²)^{1/2}, so ε ↦ f_ε is
continuous from the product topology into L².

Φ_λ is (π/2)-Lipschitz for the L¹ norm, because I is (Lemma 2.2). Hence Ψ(ε) := Σ_m w_mΦ_λ(D_{r_m}f_ε) is continuous on
the compact space {±1}^ℕ and attains its maximum at some ε̄.

Let f := f_ε̄ and f'_j := f − 2ε̄_ja_jψ_j, the pattern with the j-th sign flipped. For each m, apply Lemma 3.2 to D_{r_m}f
and to D_{r_m}f'_j. This gives g^{(m)}, G^{(m)} := ∇φ(g^{(m)}), F^{(m)}_λ, and g'^{(m)}_j. Lemma 3.3 applies since
D_{r_m}f, D_{r_m}f'_j ∈ H², and D_{r_m}(f − f'_j) = 2ε̄_ja_jD_{r_m}ψ_j. Also ⟨F^{(m)}_λ, D_{r_m}ψ_j⟩ = ⟨G^{(m)},D_{r_m}ψ_j⟩,
whose modulus is at most π/2. Summing Lemma 3.3 with weights w_m and using maximality gives
  0 ≤ Ψ(ε̄) − Ψ(ε̄^{(j)}) ≤ 2ε̄_ja_jRe c_j − Σ_m w_mD_I(g'^{(m)}_j, g^{(m)}), where c_j := Σ_m w_m⟨G^{(m)}, D_{r_m}ψ_j⟩
(an absolutely convergent series).

Every D_I term is ≥ 0. For m ≥ m(j), Step 1 of the proof of Theorem 3.1 applies with the following data:
- ψ := D_{r_m}ψ_j, with ‖ψ‖_2 ≤ 1 and ‖ψ‖_* ≥ (1−η)β, and R := 16√2c₂/(e(1−η)²β²);
- the pair D_{r_m}f, D_{r_m}f'_j, of L²-norm ≤ 1, so that I(g^{(m)}) ≤ ½ and I(g'^{(m)}_j) ≤ ½.

It gives D_I(g'^{(m)}_j, g^{(m)}) ≥ 2a_j²(1−η)⁴β⁴/K₀. Therefore
  |c_j| ≥ a_j(1−η)⁴β⁴T_{m(j)}/K₀ = (1−2θ)^{1/2}(1−η)⁴β⁴b_j/K₀.

*Step 3 (λ → 0).* For each m, |G^{(m)}| ≤ π/2 and ‖P_−G^{(m)}‖_2 ≤ √λ, as in Step 2 of Theorem 3.1. Along λ_i → 0, a
diagonal subsequence gives G^{(m)} ⇀ F^{(m)} weakly in L² for every m. Here F^{(m)} ∈ H^∞ with ‖F^{(m)}‖_∞ ≤ π/2. Each term
of c_j is bounded by π/2 and Σw_m = 1, so dominated convergence in m gives c_j → Σ_m w_m⟨F^{(m)}, D_{r_m}ψ_j⟩. This limit
obeys the same lower bound.

*Step 4.* F̂ := Σ_m w_mD_{r_m}F^{(m)} converges in sup norm, each term lies in A with norm ≤ π/2, and A is closed. So
F̂ ∈ A, ‖F̂‖_∞ ≤ π/2, and ⟨F̂,ψ_j⟩ = Σ_m w_m⟨F^{(m)}, D_{r_m}ψ_j⟩. Put
F := K₀(1−2θ)^{−1/2}(1−η)^{−4}β^{−4}F̂. ∎

Remarks.
- With all w on a single scale and D = identity, Steps 2–3 also give Theorem 3.1 directly for countable systems.
- The only change from Nazarov's C(T) argument is that the scales are dilations rather than finite-dimensional
  approximations of the projection ball, and the functional is the inf-projection of §3.

**4.5 U(𝕋) (N139).** Not addressed. The mechanism needs a convex functional whose (inf-projected) gradient lands in the
target ball. For H^∞ this is "bounded and orthogonal to K"; no analogous structure for the U(𝕋) norm is known to us.

---------------------------------------------------------------------------------------------------------------------

## §5. The hard-truncation route — [failed] as a route to a uniform C(β); heuristic only, NOT claimed

This was the first attempt, following Part 3 of the source with B = sB_{H^∞} ⊂ H². Bang's Observation (src L540–573) gives
|⟨P_Bf,ψ_j⟩| ≥ ‖P_Bf − P_Bf'_j‖²/(4a_j), so one needs ‖P_Bf − P_Bf'_j‖ ≳ a_jβ.

The metric projection G = P_Bf has only a variational description. Formally, f − G = P_+(rG/s), with a multiplier r ≥ 0
supported on {|G| = s}. By minimax, Bang's functional for sB_{H^∞} is the infimum over anti-analytic corrections of the L^∞
Bang functional; that observation led to §3.

Comparing G and G' requires controlling the multiplier r ∈ L¹ against bounded analytic test functions. Our attempt gave only
a separation of order a_j(β − C√(log(1/η))/s) − O(η/s), hence bounds with an extra factor √(log(1/min_j a_j)). We did not
write this out rigorously, and it is superseded by §3, where the hard constraint and its multiplier are replaced by the smooth
φ.

The catalogue's suggested angle, "analytic truncation f·O_f inside Bang's functional", fails for a structural reason: the
map f ↦ fO_f is not the metric projection and not a gradient (its derivative is not self-adjoint), so the Bang Property is
lost. The outer function is used in §3 only inside the test function τ (NOTE F4, F5).

---------------------------------------------------------------------------------------------------------------------

## §6. Numerics — [numerical], evidence only

All code is in `code_A/` (single-threaded, run with `taskset -c 0`).

**Discrete model.**
- M-point grid on 𝕋 with normalized counting measure.
- "Analytic" means frequencies 0..M/2−1; "anti-analytic" means frequencies −M/2..−1 (a partition of ℤ_M).
- β_j is the discrete dual norm: the maximum of Re⟨τ,ψ_j⟩ over analytic grid polynomials τ with |τ| ≤ 1 on the grid, computed
  as a convex program (CLARABEL). The solver sometimes reports "solution may be inaccurate"; values are plausible but carry
  solver tolerance. The discrete β_j is not the continuous ‖·‖_*.

**6.1 `check_main.py`** (λ = 0: in finite dimensions the minimizer exists, by L¹-coercivity). The setup:
- n = 8 random ψ_j with frequencies 0..9, M = 256, normalized to synthesis norm 1 (so Bessel constant 1);
- random a_j with Σa_j² = 1;
- all 256 sign patterns; the partial minimization over the anti-analytic part is done by L-BFGS;
- F = ∇φ(g) at the maximizing pattern.

Runs: seeds 0–3, each with a "generic" and a "spiky" system (three nearly parallel functions), 8 cases in total. Output is in
`code_A/check_main_out.txt`.

| Check | Observed | Proved |
|---|---|---|
| Splitting identity (Lemma 3.3), absolute error | ≤ 9.4·10^{−12} | identity |
| Relative anti-analytic part of F | ≤ 1.7·10^{−8} (optimizer tolerance) | F analytic |
| max\|F\| | 0.85–1.06 | < π/2 ≈ 1.571 |
| min over j and cases of \|⟨F,ψ_j⟩\|/(a_jβ_j⁴) | 2.67 | ≥ 1/K₀ ≈ 0.0111 |
| min over j and cases of D_I(g'_j,g)/(t²β_j⁴) | 1.08 | ≥ 1/(2K₀) ≈ 0.0055 |

**6.2 `stress_lemma.py`.** Tests the weighted quantity behind Lemmas 3.5–3.7,
  Q(ψ,V) := min_{κ∈K}∫|ψ+κ|²/(1+V²) = sup_{τ∈H²}|⟨ψ,τ⟩|²/∫|τ|²(1+V²)
(weighted least-squares duality). The setup:
- V is a single spike of height G on an arc of length δ, with mean Φ₀(V) ≈ 0.59–0.67, so slightly above the ½ allowed in the
  proof: a stress test;
- ψ is random in the span of 14 functions concentrated near the spike (the constant, 9 reproducing kernels at radii
  0.9–0.99, and 4 modulated kernels), normalized in L²;
- M = 512, 60 trials per width.

| δ | G | min Q/β² | Q/β⁴ at the minimizer | β at the minimizer |
|---|---|---|---|---|
| 0.0078 | 57.6 | 0.471 | 8.86 | 0.231 |
| 0.0156 | 28.8 | 0.401 | 4.36 | 0.303 |
| 0.0312 | 14.4 | 0.281 | 2.58 | 0.331 |

The proof gives Q ≥ β⁴/K₀-type bounds, about 0.01β⁴. The observed values are consistent with Q ≳ β², i.e. with exponent 2
being the truth for this step. This is evidence only: the search is over a small dictionary, and V is not an actual optimizer.

**6.3 `hyp43.py`** (evidence on Hypothesis 4.3). The setup:
- a single-function system ψ₁ = f, a₁ = 1, with f = P_+u for a real spike u = H·1_arc of width w on M = 2048 points and
  mean u² = 1;
- the optimal g = f + k (anti-analytic k, λ = 0), computed from two starting points (g = u and k = 0), keeping the better one.

Running time is under 1 s.

| w | H = max u | ‖f‖_2 | ‖g‖_2 | I(f) | I(u) | I(g) | max\|g\| |
|---|---|---|---|---|---|---|---|
| 2 | 32.0 | 0.707 | 0.825 | 0.054 | 0.045 | 0.041 | 26.0 |
| 4 | 22.6 | 0.708 | 0.809 | 0.068 | 0.061 | 0.054 | 20.7 |
| 8 | 16.0 | 0.708 | 0.790 | 0.086 | 0.083 | 0.071 | 16.3 |
| 16 | 11.3 | 0.710 | 0.774 | 0.106 | 0.112 | 0.092 | 12.8 |
| 32 | 8.0 | 0.713 | 0.759 | 0.129 | 0.148 | 0.117 | 10.0 |
| 64 | 5.7 | 0.718 | 0.750 | 0.155 | 0.192 | 0.145 | 7.8 |

The optimizer is spikier than f but not spikier than u. ‖g‖_2 stays below 0.83, and the relative anti-analytic part of ∇φ(g)
is at most 3.3·10^{−8}. This is weak evidence for Hypothesis 4.3, on one family only.

---------------------------------------------------------------------------------------------------------------------

## §7. Open ends and smallest missing lemmas

1. **Audit Theorem 3.1** (hostile audit and blind reconstruction). The points to attack:
   - Lemma 3.2: existence of the minimizer, and the complex-subspace step;
   - Lemma 3.3: the exact identity, which uses f, f' ∈ H²;
   - Lemma 3.5: orthogonality of τ ∈ H^∞ to K;
   - Lemma 3.6: properties of the outer function and the bound ‖O−1‖² ≤ 2L;
   - Lemma 3.7: the constants;
   - Step 2: weak limits.
2. **Exponent.** Is C(β) ≲ β^{−2} for H^∞? The smallest missing lemma within this mechanism: Q(ψ_j, V) ≥ cβ² for
   V = (|g|²+|g'_j|²)^{1/2} built from the actual optimizers, or Hypothesis 4.3. The lower bound side is only C(β) ≥ 1/β.
3. **Disc algebra:** Theorem 4.4 must be audited together with Theorem 3.1. It adds two things to attack: the compactness
   argument on {±1}^ℕ, and the weights of Step 1.
4. **U(𝕋)** (N139): the mechanism does not apply as is.
