Curated by Paata Ivanisvili

# Blind reconstruction A5, level 1 — the endpoint p = n/(n−2) for balls (N029)

22 December 2026, PT. Statements read at 05:52 (`blind_statements_A5.md`, md5 a0a30f85a8c95f56cdc641a9ac390b88). The proofs were complete at about 06:00; Sections 1–6 were then written and saved before 06:04 (first version, md5 7d935d764e909091e7c49ce496aa8b2a). The search of the literature (Section 8) began at 06:08. Changed in Sections 1–6 after that: the list of imported facts, the last sentence of Remark 6.1 and the name of a set in the proof of Lemma 3; no argument was changed. Read in the repository: only that file. Nothing else in the folder, no other target or paper on this topic, no sheet and no git history was opened.

## 1. Verdict

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 1 | **VALID** | complete own proof (Section 3). One may even take λ₀ = 1 (Remark 3.1) |
| Corollary 2 | **VALID** | complete own proof from Theorem 1 with λ = 0 (Section 4) |
| Theorem 3, lower bound 1+cλ | **VALID** | complete own proof (Section 6). Monotonicity is used only in the last step (Remark 6.1) |
| Theorem 3, upper bound (1+λ)ⁿ+η | **VALID** | complete own proof (Section 5) |

No correction of a statement is needed.

**Route.** In the variable t = log|y−x| the weight |y|^{−(n−2)} becomes 1, the norm of L^{p₀} becomes the norm of L^{p₀}(dt), and the mean over a ball B(y,ϱ|y|) becomes a convolution with a probability measure that has a *drift*. So f+g ≥ (means of f) says that u is almost superharmonic for a random walk with drift. Theorem 1 follows from one explicit test function (a truncated exponential). For λ > 0 the ball is a dilate of a centred one, which gives a gain e^{(n−2)ℓ}, ℓ ≈ λ, per step; this gain is turned into the exponent β by an exponential change of measure. For the lower bound in Theorem 3 the gain cλ‖f‖^p is compared with a loss from convolution. The loss is bounded by the part of the deviation g that already exists for λ = 0; this is an inequality for a second order differential operator in one variable (Lemma 3).

**Imported:** the Hardy–Littlewood maximal theorem (p > 1), Lebesgue's differentiation theorem, the mean value property of harmonic functions, the mean value inequality for superharmonic functions, and Young's inequality for convolutions.

**Notation.** γ = n−2 ≥ 1, p = p₀ = n/γ, q = p−1 = 2/γ. |S| is the measure of the unit sphere, |B| = |S|/n. ⨍ is a mean value. C, c > 0 depend only on n. ϱ = 1/5 throughout, and e₁ is a unit vector.

## 2. Logarithmic coordinates

**Lemma 1.** Let W = −log|ζ|, where ζ is distributed on B(e₁,ϱ) with the density (|B|ϱⁿ)^{−1}|ζ|^{−γ}, and write 𝔼 for the expectation.
(a) The density has integral 1, and −log(6/5) ≤ W ≤ log(5/4).
(b) Let Λ(β) = −log 𝔼e^{−βW}. Then Λ(0) = Λ(γ) = 0, and Λ is strictly concave on [0,γ]. The function χ(β) = Λ(β)/(γ−β) is continuous and strictly increasing on [0,γ), χ(0) = 0, and χ′(0) = 𝔼W/γ > 0.
(c) Let a ≥ 0 be measurable on ℝ and h(z) = |z|^{−γ}a(log|z|). For |y| = e^t, 0 ≤ λ ≤ 1 and ℓ = log(1+λϱ), the ball B_y = B(δy, δϱ|y|), δ = e^{−ℓ}, satisfies |y−δy| = λ·(δϱ|y|), and e^{γt}⨍_{B_y}h = e^{γℓ}𝔼a(t−ℓ−W).
(d) There is a finite positive measure N ≠ 0 on [−log(6/5), log(5/4)] with 𝔼a(t−W) − a(t) = ∫(a″−γa′)(t−w)N(dw) for all a ∈ C²(ℝ).

*Proof.* (a) |ζ|^{−γ} is harmonic near the closed ball, so its mean over B(e₁,ϱ) is |e₁|^{−γ} = 1. On the ball 4/5 < |ζ| < 6/5.
(b) 𝔼e^{−βW} = ⨍_{B(e₁,ϱ)}|ζ|^{−γ+β}dζ, which is 1 for β = 0 by (a) and trivially for β = γ. W is bounded and not constant, so log 𝔼e^{−βW} is strictly convex. Hence Λ is strictly concave; as Λ(0) = Λ(γ) = 0, Λ > 0 on (0,γ) and Λ′(0) = 𝔼W > 0. For 0 ≤ β < β′ < γ the chords of Λ from β to γ and from β′ to γ have the slopes −χ(β) and −χ(β′), and by strict concavity −χ(β) > −χ(β′). Finally χ′(0) = Λ′(0)/γ.
(c) |y−δy| = (1−δ)|y| = λϱδ|y|. By rotation let y = e^te₁. Then ⨍_{B_y}h = ⨍_{B(e₁,ϱ)}h(δe^tζ)dζ = ⨍_{B(e₁,ϱ)}δ^{−γ}e^{−γt}|ζ|^{−γ}a(t−ℓ+log|ζ|)dζ.
(d) For h ∈ C² near the closed ball B̄(y,R), integration of (d/dσ)⨍_{∂B(y,σ)}h = |S|^{−1}σ^{1−n}∫_{B(y,σ)}Δh gives ⨍_{B(y,R)}h − h(y) = ∫_{B(y,R)}Δh(z)k_R(|z−y|)dz with k_R(d) = |S|^{−1}∫_d^R nσ^{n−1}R^{−n}∫_d^σ s^{1−n}ds dσ > 0 for d < R. Also k_{ϱ|y|}(|y|d) = |y|^{2−n}k_ϱ(d) and k_ϱ(d) ≤ Cd^{2−n}. For h(z) = |z|^{−γ}a(log|z|) a direct computation gives Δh(z) = |z|^{−γ−2}(a″−γa′)(log|z|). With y = e^te₁ and z = e^tζ all powers of e^t cancel, and e^{γt}(⨍_{B(y,ϱ|y|)}h − h(y)) = ∫_{B(e₁,ϱ)}(a″−γa′)(t+log|ζ|)|ζ|^{−n}k_ϱ(|ζ−e₁|)dζ. So N is the image of the measure |ζ|^{−n}k_ϱ(|ζ−e₁|)dζ under −log|ζ|. Use (c) with λ = 0. ∎

**Lemma 2 (reduction to one variable).** Let 0 ≤ f ∈ L^p, 0 ≤ λ ≤ 1, x ∈ ℝⁿ. For t ∈ ℝ let u(t), U(t), v(t) be e^{γt} times the mean of f, F, g over the sphere |y−x| = e^t. Then u, v ≥ 0 and U = u+v almost everywhere, u, v ∈ L¹_loc(ℝ), and with ℓ = log(1+λϱ)

(2.1) U(t) ≥ e^{γℓ}𝔼u(t−ℓ−W) for all t.

For σ < τ and a measurable ω ≥ 0: |S|^{−1}∫_{e^σ<|y−x|<e^τ}f(y)|y−x|^{−2}ω(|y−x|)dy = ∫_σ^τu(t)ω(e^t)dt, and the same holds for g and v. In particular b(x,e^τ) = ∫_{τ−1}^τu.

*Proof.* Let x = 0. F ∈ L^p by the maximal theorem (M_λf ≤ (1+λ)ⁿM₀f, see Section 5), so F is finite a.e., and g ≥ 0 a.e. by Lebesgue's theorem. For a rotation Q and y ≠ 0 the ball QB_y is admissible for the point Qy by Lemma 1(c). So F(Qy) ≥ ⨍_{B_y}f(Qz)dz. We integrate over Q ∈ SO(n). By Tonelli's theorem the mean of F over |·| = |y| is at least ⨍_{B_y}m(|z|)dz, where m(s) is the mean of f over |·| = s. As m(|z|) = |z|^{−γ}u(log|z|), Lemma 1(c) gives (2.1). The formula for the integrals follows from polar coordinates: dy = s^{n−1}ds dσ, s = e^t, s^{−2}s^{n−1}ds = s^γdt. ∎

## 3. Proof of Theorem 1

**The exponent.** Let ℓ₀ = χ(γ/4) > 0 and λ₀ = min{1, (e^{ℓ₀}−1)/ϱ}. For 0 ≤ λ ≤ λ₀ we have ℓ = log(1+λϱ) ∈ [0,ℓ₀], and we define β = β(λ,n) ∈ [0,γ/4] by χ(β) = ℓ. The function χ(β)/β is continuous and positive on [0,γ/4] (its value at 0 is χ′(0)), and λϱ/2 ≤ ℓ ≤ λϱ. So cλ ≤ β ≤ Cλ.

**Change of measure.** Put 𝐓φ(t) = e^{(γ−β)ℓ}𝔼[e^{−βW}φ(t−ℓ−W)]. Then 𝐓1 = e^{(γ−β)ℓ−Λ(β)} = 1. With ũ = e^{−βt}u and ṽ = e^{−βt}v, (2.1) is equivalent to

(3.1) ũ+ṽ ≥ 𝐓ũ a.e.

The transposed operator is 𝐓*G(s) = e^{(γ−β)ℓ}𝔼[e^{−βW}G(s+ℓ+W)]; it is positive and 𝐓*1 = 1. The shift satisfies −½ < −log(6/5) ≤ ℓ+W ≤ log(6/5)+log(5/4) = log(3/2) < ½.

Let θ = γ/4. Then 𝐓*e^{−θ·}(s) = κ_βe^{−θs} with κ_β = e^{(γ−β−θ)ℓ−Λ(β+θ)} = exp{(γ−β−θ)(χ(β)−χ(β+θ))} < 1, because χ is strictly increasing and β+θ ≤ γ/2. By continuity κ := max{κ_β : 0 ≤ β ≤ γ/4} < 1, and κ depends only on n.

**Test function.** Let e^{t₀} = r and e^T = R, so T ≥ t₀+2. Let H(s) = 1−e^{−θ(s−t₀)}, H⁺ = max(H,0), and G(s) = H⁺(s) for s ≤ T−½, G(s) = 0 for s > T−½. So 0 ≤ G ≤ 1, and G = 0 outside [t₀,T−½]. We estimate 𝐓*G−G.
- *s < T−1.* Then s+ℓ+W < T−½, so 𝐓*G(s) = 𝐓*H⁺(s) ≥ max(0,𝐓*H(s)), and 𝐓*H(s) = 1−κ_βe^{−θ(s−t₀)} ≥ H(s). So 𝐓*G(s) ≥ G(s). For t₀ ≤ s ≤ t₀+1 (< T−1, up to the end point) we have more: 𝐓*G(s)−G(s) ≥ (1−κ_β)e^{−θ(s−t₀)} ≥ (1−κ)e^{−θ} =: c₁ > 0.
- *T−1 ≤ s ≤ T.* Then 𝐓*G(s)−G(s) ≥ −G(s) ≥ −1.
- *s > T.* Then s+ℓ+W > T−½, so 𝐓*G(s) = 0 = G(s).

We multiply (3.1) by G and integrate; all integrals are finite, since G is bounded with compact support and ũ, ṽ ∈ L¹_loc. By Tonelli's theorem ∫G𝐓ũ = ∫ũ𝐓*G, so ∫ũ(𝐓*G−G) ≤ ∫Gṽ, and hence

c₁∫_{t₀}^{t₀+1}ũ ≤ ∫_{T−1}^Tũ + ∫_{t₀}^Tṽ.

Multiply by e^{β(t₀+1)}. On the left ũ ≥ e^{−β(t₀+1)}u, on [T−1,T] ũ ≤ e^{−β(T−1)}u, and β ≤ γ/4. So

c₁∫_{t₀}^{t₀+1}u ≤ e^{γ/2}e^{−β(T−t₀)}∫_{T−1}^Tu + e^{γ/4}∫_{t₀}^Te^{−β(t−t₀)}v(t)dt.

By Lemma 2 this is b(x,er) ≤ C(r/R)^βb(x,R) + C∫_{r<|y−x|<R}g(y)|y−x|^{−2}(r/|y−x|)^βdy. ∎

*Remark 3.1.* For λ₀ < λ ≤ 1 the statement holds with β(λ) := β(λ₀), since M_λf ≥ M_{λ₀}f, so that g increases with λ; and cλ₀λ ≤ β(λ₀) ≤ Cλ. So λ₀ = 1 is possible in Theorem 1.

*Remark 3.2.* For λ = 0 and R → ∞ we get b(x,er) ≤ C∫_{|y−x|>r}g(y)|y−x|^{−2}dy (see (4.1)). In particular M₀f = f a.e. only for f = 0 in L^p, p = n/(n−2).

## 4. Proof of Corollary 2

Let f ≠ 0, F = M₀f, g = F−f, D = ‖F‖_p^p−‖f‖_p^p, and N = sup_{x,s}b(x,s).

*Reduction to b.* ∫_{B(x,r)}f = Σ_{j≥0}∫_{re^{−j−1}<|y−x|<re^{−j}}f ≤ Σ_j(re^{−j})²|S|b(x,re^{−j}) ≤ C r²N. So r^{n−2}|B(x,r)|^{−1}∫_{B(x,r)}f ≤ CN, and it suffices to show N^p ≤ CD. By Hölder's inequality (n(1−1/p) = 2)

(4.1) b(x,R) ≤ C(∫_{|y−x|>R/e}f^p)^{1/p} → 0 (R → ∞), and N ≤ C‖f‖_p < ∞.

*Choice of the radius.* Choose x and r with N₁ := b(x,er) ≥ N/2 > 0, and let I(R) = ∫_{r<|y−x|<R}g(y)|y−x|^{−2}dy. By Theorem 1 with λ = β = 0 there is C₀ = C₀(n) with N₁ ≤ C₀b(x,R)+C₀I(R) for all R ≥ e²r. I is continuous and non-decreasing, I(r) = 0, and by (4.1) I(∞) ≥ N₁/C₀. So there is R₀ ∈ (r,∞) with I(R₀) = N₁/(2C₀).

*Lower bound for F.* Let s = |y−x| ∈ (r,R₀). We claim F(y) ≥ cN₁s^{2−n}.
- If s ≥ e²r, then b(x,s) ≥ N₁/C₀−I(s) ≥ N₁/(2C₀). As B(y,2s) ⊃ B(x,s), F(y) ≥ cs^{−n}∫_{B(x,s)}f ≥ cs^{−n}(s/e)²|S|b(x,s) ≥ cN₁s^{2−n}.
- If s < e²r, then B(y,s+er) ⊃ B(x,er) and s+er ≤ 11r, so F(y) ≥ cr^{−n}∫_{r<|z−x|<er}f ≥ cr^{−n}r²|S|b(x,er) ≥ cN₁r^{2−n} ≥ cN₁s^{2−n}.

*Conclusion.* Since f ≤ F, F^p−f^p ≥ F^{p−1}(F−f) = F^qg. As (n−2)q = 2,

D ≥ ∫F^qg ≥ ∫_{r<|y−x|<R₀}(cN₁|y−x|^{2−n})^qg(y)dy = c^qN₁^qI(R₀) = cN₁^{q+1} = cN₁^p ≥ cN^p. ∎

## 5. Theorem 3, the upper bound

If |x−a| ≤ λr, then B(a,r) ⊂ B(x,(1+λ)r). So M_λf ≤ (1+λ)ⁿM₀f pointwise, and it is enough to find, for every η′ > 0, a function f ≠ 0 in the class with ‖M₀f‖_p ≤ (1+η′)‖f‖_p; the same f then serves for all λ ∈ [0,1].

Let h(x) = min(1,|x|^{2−n}). It is continuous and superharmonic, as a minimum of two superharmonic functions, so every mean of h over a ball centred at x is at most h(x), and M₀h = h. For R > 1 let f = h·1_{|x|<R}. This f is radial, non-increasing in |x| and in L^p, and ‖f‖_p^p = |B|+|S|log R, because (n−2)p = n. We have M₀f ≤ M₀h = h. If |x| > 2R, then a ball B(x,r) that meets {|z| < R} has r > |x|/2, so M₀f(x) ≤ C|x|^{−n}∫_{|z|<R}h ≤ C|x|^{−n}R². Hence

‖M₀f‖_p^p ≤ ‖f‖_p^p + ∫_{R≤|x|≤2R}|x|^{−n}dx + CR^{2p}∫_{|x|>2R}|x|^{−np}dx ≤ ‖f‖_p^p + C,

since 2p+n−np = n−(n−2)p = 0. As ‖f‖_p → ∞ for R → ∞, ‖M₀f‖_p/‖f‖_p → 1. ∎

## 6. Theorem 3, the lower bound

Let f ≠ 0 be radial, f(y) = m(|y|), u(t) = e^{γt}m(e^t), U(t) = e^{γt}F(e^te₁), v = U−u (Lemma 2 with x = 0). Since γp = n, ‖f‖_p^p = |S|∫_ℝu^pdt and ‖F‖_p^p = |S|∫_ℝU^pdt. Let

D_λ = ∫_ℝ(U^p−u^p)dt = |S|^{−1}(‖M_λf‖_p^p−‖f‖_p^p) ≥ ∫U^qv dt.

We show D_λ ≥ cλ∫u^p if m is non-increasing.

**Step 1 (U controls exponential averages of u).** For h ≥ 0 and |y| = e^t, B(y,2e^{t+h}) ⊃ B(0,e^{t+h}). As ∫_{|z|<e^τ}f = |S|∫_{−∞}^τu(s)e^{2s}ds, this gives U(t) ≥ ce^{−nh}∫_{−∞}^{t+h}u(s)e^{2(s−t)}ds for all h ≥ 0. We multiply by e^{−h} and integrate over h > 0:

U(t) ≥ c∫_ℝu(s)e^{2(s−t)−(n+1)(s−t)⁺}ds ≥ c∫_ℝu(s)e^{−n|s−t|}ds =: cω(t).

**Step 2 (smoothing).** Let E_K(w) = e^{−K|w|}, A = (q+1)n+1, φ = E_A∗E_A and w = φ∗u. Since |E_A′| ≤ AE_A, φ′ = E_A′∗E_A and φ″ = E_A′∗E_A′, w ∈ C² and

(6.1) |w′| ≤ Aw, |w″| ≤ A²w; hence w(t+h) ≤ e^{A|h|}w(t).

Also w > 0, w ∈ L^p(ℝ), and by (6.1) w → 0 at ±∞. We have φ ≤ CE_n, because A > n, so w ≤ Cω. Moreover ω(t+h) ≤ e^{n|h|}ω(t), hence φ∗ω^q ≤ ω^q∫φ(h)e^{qn|h|}dh ≤ Cω^q, because A > qn. As φ is even,

(6.2) ∫w^q(φ∗v)dt ≤ C∫ω^q(φ∗v)dt = C∫(φ∗ω^q)v dt ≤ C∫ω^qv dt ≤ C∫U^qv dt ≤ CD_λ.

**Step 3 (two lower bounds for φ∗v).** Let a = N∗w with the measure N of Lemma 1(d), and z = a″−γa′. By (6.1) cw ≤ a ≤ Cw, |a′| ≤ Aa and |a″| ≤ A²a. Lemma 1(d) for w says 𝔼w(t−W) = w(t)+z(t). Since M_λf ≥ M₀f, (2.1) with λ = 0 gives v(t) ≥ 𝔼u(t−W)−u(t); we convolve with φ and use v ≥ 0:

(6.3) φ∗v ≥ z⁺.

In the same way (2.1) for λ gives

(6.4) φ∗v(t) ≥ e^{γℓ}𝔼w(t−ℓ−W)−w(t) = e^{γℓ}w(t−ℓ)−w(t)+e^{γℓ}z(t−ℓ).

**Lemma 3.** Let a ∈ C²(ℝ) ∩ L^p(ℝ), a > 0, |a′|+|a″| ≤ Ka, and z = a″−γa′. Then ∫a^q|z|dt ≤ C(n,K)∫a^qz⁺dt.

*Proof.* C denotes constants that depend on n and K. As |a′| ≤ Ka and a ∈ L^p, a → 0 at ±∞; a and z are bounded and |z| ≤ Ca. All integrals below converge absolutely by Hölder's inequality. Let Z(t) = ∫_t^∞e^{−γ(s−t)}z⁺(s)ds.

(i) (e^{−γt}a′)′ = e^{−γt}z and e^{−γt}a′ → 0 for t → ∞, so −a′(t) = ∫_t^∞e^{−γ(s−t)}z(s)ds ≤ Z(t). Hence (a′)⁻ ≤ Z.

(ii) By Young's inequality ∫Z^p ≤ γ^{−p}∫(z⁺)^p ≤ C∫a^qz⁺, because (z⁺)^q ≤ Ca^q.

(iii) Z′ = γZ−z⁺. We multiply by a^q and integrate by parts; Z is bounded and a → 0, so there are no boundary terms:

∫a^qz⁺ = γ∫a^qZ−∫a^qZ′ = ∫a^{q−1}(γa+qa′)Z.

Let Y = {t : a′(t) < −γa(t)/(2q)}, the set where a drops fast. Outside Y, γa+qa′ ≥ γa/2. On Y, (i) gives a < (2q/γ)(a′)⁻ ≤ CZ, so there a^{q−1}|γa+qa′|Z ≤ Ca^qZ ≤ CZ^p. Hence (γ/2)∫_{ℝ∖Y}a^qZ ≤ ∫a^qz⁺+C∫Z^p, and ∫_Ya^qZ ≤ C∫Z^p. With (ii),

∫a^qZ ≤ C∫a^qz⁺.

(iv) ∫a^qa′ = 0, since a → 0. So ∫a^q|a′| = 2∫a^q(a′)⁻ ≤ 2∫a^qZ ≤ C∫a^qz⁺. Integration by parts gives ∫a^qz = −q∫a^{q−1}(a′)², and therefore

∫a^qz⁻ = ∫a^qz⁺+q∫a^{q−1}(a′)² ≤ ∫a^qz⁺+qK∫a^q|a′| ≤ C∫a^qz⁺. ∎

**Step 4 (conclusion).** We insert (6.4) into (6.2). For 0 ≤ ℓ ≤ 1, (6.1) and Taylor's formula give w(t−ℓ) ≥ w−ℓw′−Cℓ²w, and so e^{γℓ}w(t−ℓ)−w(t) ≥ (1+γℓ)w(t−ℓ)−w(t) ≥ (γℓ−Cℓ²)w−ℓw′. Since ∫w^qw′ = 0,

∫w^q(t)[e^{γℓ}w(t−ℓ)−w(t)]dt ≥ (γℓ−Cℓ²)∫w^p ≥ (γℓ/2)∫w^p if ℓ ≤ ℓ₁(n).

The last term of (6.4) contributes at least −C∫w(t+ℓ)^q|z(t)|dt ≥ −C∫a^q|z|dt ≥ −C∫a^qz⁺dt ≥ −C∫w^q(φ∗v)dt ≥ −CD_λ, by (6.1), Lemma 3, (6.3) and (6.2). Hence CD_λ ≥ (γℓ/2)∫w^p−CD_λ, that is,

(6.5) D_λ ≥ cℓ∫_ℝw^pdt ≥ cλ∫_ℝw^pdt for 0 ≤ λ ≤ λ₁(n).

*Here monotonicity enters.* If m is non-increasing, then for t−1 ≤ s ≤ t we have u(s) = e^{γs}m(e^s) ≥ e^{−γ}u(t). So w(t) ≥ ∫_{t−1}^tφ(t−s)u(s)ds ≥ cu(t), and (6.5) gives D_λ ≥ cλ∫u^p, that is, ‖M_λf‖_p^p ≥ (1+cλ)‖f‖_p^p for 0 ≤ λ ≤ λ₁. For λ₁ < λ ≤ 1 use M_λf ≥ M_{λ₁}f and cλ₁ ≥ cλ₁λ. ∎

*Remark 6.1.* (6.5) holds for every radial 0 ≤ f ∈ L^p, without monotonicity: ‖M_λf‖_p^p−‖f‖_p^p ≥ cλ‖φ∗u‖^p_{L^p(ℝ)} for 0 ≤ λ ≤ 1. The two parts of Theorem 3 together show that the order λ is right in the class of radial non-increasing functions: the best constant A(λ) in ‖M_λf‖_p ≥ A(λ)‖f‖_p in this class satisfies 1+cλ ≤ A(λ) ≤ (1+λ)ⁿ.

## 7. Tests and special cases

*By hand.*
- *Theorem 1, model case.* For f(y) = |y|^{−(n−2)}1_{ε<|y|<L} and x = 0, b(0,r) = 1 for eε < r < L, so for λ = 0 no decay of b(0,er)/b(0,R) can be expected, and β(0) = 0 is right. For f(y) = |y|^{−(n−2)+β′}, 0 < β′ < n−2 (cut off far away), b(0,er)/b(0,R) ≈ (er/R)^{β′}; the function satisfies M_λf ≤ f on the range in question only if λ ≤ Cβ′, which agrees with β ≈ λ.
- *R = e²r* is allowed: then [t₀,t₀+1] and [T−1,T] have one common point, and the proof works.
- *Corollary 2.* For f = 1_{B(0,1)} both sides are comparable to 1. For f = min(1,|x|^{2−n})1_{|x|<R} the left side stays between two positive constants and D ≤ C by Section 5, while ‖f‖_p^p → ∞. So Corollary 2 cannot be improved to D ≥ c‖f‖_p^p.
- *Theorem 3.* λ = 0: trivial. The values n = 3 (q = 2), n = 4 (q = 1) and n ≥ 5 (q < 1) are all covered; for q < 1 the power a^{q−1} is harmless, since a > 0.

*Numerical* (`code_blind_A5/`, evidence only; no proof uses it).
- `check_kernel.py`: Lemma 1 for n = 3, 4, 5, 8 (total mass, Λ(γ) = 0, Λ > 0, monotonicity of χ, formula (d)); errors below 10⁻¹⁴.
- `check_lemma3.py`: Lemma 3 for a = E_A∗E_A∗u with 400 random u for each of n = 3, 4, 5, 8; the largest ratio of the two integrals is 16.36, 5.31, 3.71, 2.57.
- `check_theorems.py`: radial f, n = 3, 4, 6. M_λf is replaced by the maximum over 90 radii with centres on the ray, which is at most M_λf up to discretisation errors and makes the tests harder. *Theorem 3:* the smallest value of (‖M_λf‖_p^p−‖f‖_p^p)/(λ‖f‖_p^p) over 120 non-increasing f (truncated extremal functions, powers near |x|^{−(n−2)}, step functions) and λ = 0.02, 0.05, 0.2, 1 is 0.47, 1.84, 5.75. *Corollary 2:* sup_r b(0,er)^p ≤ 35.1 D, 8.6 D, 3.5 D for 60 random f. The output also has ratios for Theorem 1 on a shorter range of R/r (up to 15.5); the next item covers the full range.
- `check_growth.py`: *Theorem 1* for n = 3, 4, 6, λ = 0, 0.001, 0.003 and log(R/r) up to 150. The ratio is the left side divided by the right side with C = 1.
  - λ = 0: the ratio changes little with R/r (for n = 3 the largest value rises from 4.96 for log(R/r) < 5 to 6.86 for log(R/r) ≥ 80); the largest values are 6.86, 4.31, 2.79.
  - λ > 0: the ratio **does grow** with R/r at first; for n = 3, λ = 0.003 the largest value is 6.7 for log(R/r) < 5 and 263 for log(R/r) ≥ 80. For λ = 0.003 it has levelled off at the end of the range (263, 161, 108). For λ = 0.001 it has not (126, 96, 76 in the last interval).
  - This is the expected behaviour. For u(t) = e^{εt}, 0 ≤ ε < β, the ratio tends for R/r → ∞ to a limit, which by Lemma 1 is at most (β−ε)(e^ε−1)/(ε(e^{(γ−ε)ℓ−Λ(ε)}−1)). The maximum over ε is 268, 158, 105 for λ = 0.001 and 315, 179, 119 for λ = 0.003, and the limit is reached only when (β−ε)log(R/r) is large. For λ > 0 all computed ratios are below these numbers, and for all λ they are below the constant that Section 3 gives for the same β (between 361 and 2860). So for this choice of β the constant C is probably large, of the order 1/𝔼W (248 for n = 3), but it is bounded by Section 3.
- Two errors in the test programs were found and removed; the proofs were not affected. (1) The first version of `check_lemma3.py` had a rounding error at the centre of the grid. It was found with the identity ∫a^qz = −q∫a^{q−1}(a′)², which now holds up to 10⁻⁶. (2) The first version of `check_growth.py` computed the integral of g as a difference of two cumulative sums, lost all digits for large t and printed infinite ratios for λ = 0.003, n = 4, 6. Now the integral is summed from its own starting point. `check_theorems.py` was changed in the same way and gave the same output as before.

## 8. Literature

Searched after the proofs were on file. No text from an older public copy of this repository appeared.

- *Source of the problem.* P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, Int. Math. Res. Not. IMRN 2017, no. 8, 2464–2479 (arXiv:1602.05895): ‖M_λf‖_p ≥ A(n,p,λ)‖f‖_p with A > 1 for λ ∈ (0,1] and all p ∈ (1,∞). They write that the dependence on λ in their argument is essentially qualitative (compactness).
- *λ = 0, fixed points.* S. Korry, Collect. Math. 52 (2001), 289–294: M₀ has a non-constant fixed point in L^p if and only if n ≥ 3 and p > n/(n−2). So at p = n/(n−2) there is none; this is contained in Remark 3.2 and in Corollary 2, which are quantitative. J. Martín and J. Soria (arXiv:math/0409017) treat rearrangement invariant spaces; at the endpoint weak L^{n/(n−2)} has fixed points. S. Zbarsky (arXiv:1908.08487; means over symmetric convex bodies) proves ‖M₀f‖_p ≥ (1+ε)‖f‖_p for all p < ∞ if n ≤ 2. For n ≥ 3 he shows that there are no fixed points for p ≤ n/(n−2). He notes that the lower bound holds for p close to 1 and that a lack of fixed points does not imply it, and he asks for the largest range of p. I found no quantitative statement at p = n/(n−2) there.
- *Theorem 1 for λ = 0 and g = 0* is a weak form of a classical fact: for a positive superharmonic function s^{n−2}·(mean over a sphere of radius s) is non-decreasing in s.
- *Radial decreasing functions.* Wu-yi Pan (arXiv:2210.09649): the best weak type (1,1) constant of M_λ in this class is (1+λ)ⁿ. The inequality M_λ ≤ (1+λ)ⁿM₀ behind the upper bound in Theorem 3 is elementary.

**Verdict.** Theorem 1, Corollary 2 and the lower bound in Theorem 3 (the order λ at the endpoint p = n/(n−2)): new as far as I can tell. The upper bound in Theorem 3 is elementary. The tools (logarithmic variable, a test function for a random walk with drift, exponential change of measure) are standard.
