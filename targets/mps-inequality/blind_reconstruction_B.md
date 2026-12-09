# Blind reconstruction B — target mps-inequality (problem N138), second pass

## Verdict

| Claim | Label | Constant obtained here |
|---|---|---|
| R1 (Theorem A, two-block sets) | **[proved]** | c = 1/1008 (direct argument, §5); c = 1/1916 also follows from R2 |
| R2 (Theorem D, a protected run) | **[proved]** | C = 958 |
| R3 (Corollary E) | **[proved]** | ρ(Λ, a) ≥ 1/(958·k) |

**Level reached: 2.** All three claims are true. None is refuted. My constants are worse than the constructor's (958 against 260.1, and 1/1008
against 1/313.5). I make no claim about the constructor's values.

The only result used without proof is Ingham's L¹ bound at the critical length (Theorem I below; published in 1950). Everything else is proved
here: the Bessel bound, the McGehee–Pigno–Smith (MPS) type dual function (re-derived from scratch in the form of the survey arXiv:2311.17714,
§3.3, with corrected constants), the one-sided tail formula, and the endpoint-killing factor.

Scratch code: `code_blind_B/` (§7). The numerics are evidence only; no step of a proof depends on them.

---

## 0. Notation and conventions

- I = [−½, ½], 𝕋 = ℝ/ℤ (identified with I), e(x) = e^{2πix}. For φ ∈ L¹(𝕋) and s ∈ ℤ, φ̂(s) = ∫_𝕋 φ(t) e(−st) dt. spec φ = {s : φ̂(s) ≠ 0}.
  ‖·‖_p is the norm on 𝕋, which is the same as on I.
- f = f_{Λ,a} = Σ_{λ∈Λ} a_λ e(λt), with Λ finite and 1-separated (consecutive elements differ by at least 1). R(λ) is the rank of λ in Λ
  (the smallest element has rank 1). W(a) = Σ_λ |a_λ|/R(λ), and ρ(Λ, a) = ∫_I|f| / W(a).
- H^∞ is the set of bounded functions V on 𝕋 with spec V ⊂ ℕ₀ = {0, 1, 2, …}. Such a V has the bounded analytic extension
  𝒱(z) = Σ_{s≥0} V̂(s) z^s to the unit disc 𝔻, with sup_𝔻 |𝒱| = ‖V‖_∞, and V is the radial limit of 𝒱 almost everywhere. H^∞ is an algebra, and
  boundary values of products are products of boundary values. P[φ] is the Poisson integral of φ ∈ L¹(𝕋).
- For a bounded T on 𝕋 and y ∈ ℝ, τ_T(y) := ∫_I T(t) e(yt) dt. For y = n ∈ ℤ this is τ_T(n) = T̂(−n).
- **Translation.** Replacing f by e(−βt)f translates Λ by −β. This preserves 1-separation, ranks, the moduli |a_λ| and ∫_I|f|. It also maps
  lattice runs to lattice runs.

## 1. The cited result

**Theorem I (Ingham, 1950).** For every finite 1-separated Λ and all coefficients a, max_λ |a_λ| ≤ 2 ∫_I |f_{Λ,a}|.

Sources: A. E. Ingham's 1950 note, as restated in Jaming–Kellay–Saba–Wang (arXiv:2409.07093, J. Fourier Anal. Appl. 2025), §1, Theorem 1.3.
That source states (1/T)∫_{−T/2}^{T/2}|Σ a_k e(λ_k t)| ≥ A₁ max|a_k| for gaps ≥ γ and T ≥ 1/γ, and the remark after it says Ingham reached
T = 1/γ with A₁ = ½. It is also equation (1.2) of the paper. Here γ = T = 1.

This is the only black box. A numerical check is in §7(c).

## 2. Lemmas

**Lemma 1 (Bessel bound at length 1).** Let g ∈ L²(I), and let y₁ < … < y_n be real with y_{i+1} − y_i ≥ 1. Then
Σ_i |∫_I g(t) e(y_i t) dt|² ≤ B ‖g‖₂², with B = 1 + π.

*Proof.* Let G(y) = ∫_I g(t)e(yt)dt. G is entire. By Plancherel, ‖G‖_{L²(ℝ)} = ‖g‖₂. Also G′(y) = ∫_I 2πit g(t)e(yt)dt, so
‖G′‖_{L²(ℝ)} = 2π‖tg‖₂ ≤ π‖g‖₂.

Let Φ be C¹ and J_y = [y − ½, y + ½]. Then Φ(y) = ∫_{J_y}Φ + ∫_{J_y}(Φ(y) − Φ(x))dx. For w ∈ J_y, the set of x ∈ J_y such that w lies between
x and y has measure at most ½. Hence |∫_{J_y}(Φ(y) − Φ(x))dx| ≤ ½∫_{J_y}|Φ′|.

With Φ = G², this gives |G(y)|² ≤ ∫_{J_y}|G|² + ∫_{J_y}|G||G′|. The intervals J_{y_i} have disjoint interiors, so summing and applying
Cauchy–Schwarz gives Σ|G(y_i)|² ≤ ‖G‖₂² + ‖G‖₂‖G′‖₂ ≤ (1 + π)‖g‖₂². ∎

(The sharp large-sieve value B = 2 would improve the constants slightly; see §8. It is not used.)

**Lemma 2 (analytic completion).** Let ψ ∈ L²(𝕋) be real with ψ ≥ 0. Define h := ψ̂(0) + 2Σ_{s≥1} ψ̂(s) e(s·), an L²-sum.
(i) Re h = ψ a.e., spec h ⊂ ℕ₀, and ‖h‖₂ ≤ √2 ‖ψ‖₂.
(ii) For κ ≥ 0, G := exp(−κh) belongs to H^∞, and |G| = e^{−κψ} ≤ 1 a.e. Its extension satisfies |𝒢(z)| = exp(−κ P[ψ](z)).

*Proof.* (i) Since ψ̂(−s) is the conjugate of ψ̂(s), h − ψ = Σ_{s≥1}(ψ̂(s)e(s·) − ψ̂(−s)e(−s·)) is purely imaginary. Moreover
‖h‖₂² = ψ̂(0)² + 4Σ_{s≥1}|ψ̂(s)|² ≤ 2‖ψ‖₂².

(ii) 𝔥(z) := ψ̂(0) + 2Σ_{s≥1}ψ̂(s)z^s = ∫_𝕋 (e(t)+z)/(e(t)−z) ψ(t)dt is in H², with Re 𝔥 = P[ψ] ≥ 0 and radial limits h a.e. So
𝒢 := exp(−κ𝔥) is analytic with |𝒢| = e^{−κP[ψ]} ≤ 1, and its radial limits are exp(−κh) a.e. ∎

**Lemma 3.** If Re w ≥ 0, then |e^{−w} − 1| ≤ |w|. *Proof:* e^{−w} − 1 = −w∫₀¹e^{−σw}dσ and |e^{−σw}| ≤ 1. ∎

**Lemma 4 (one-sided tail formula).** Let V ∈ H^∞ and d > 0. Then

  ∫_I V(t) e(dt) dt = (sin πd / π) ∫₀^∞ e^{−du} 𝒱(−e^{−u}) du.

Consequently |∫_I V e(d·)| ≤ (1/π)∫₀^∞ e^{−du}|𝒱(−e^{−u})|du ≤ ‖V‖_∞/(πd).

If T is bounded with spec T ⊂ [−L, ∞) for some L ∈ ℤ, then for y > L we have τ_T(y) = ∫_I V e((y−L)·), where V = e(L·)T ∈ H^∞.

*Proof.* Write v_s = V̂(s). Then V = Σ_{s≥0} v_s e(s·) in L²(I), and ∫_I e((s+d)t)dt = sin(π(s+d))/(π(s+d)) = (−1)^s sin(πd)/(π(s+d)).
Hence ∫_I V e(d·) = (sin πd/π) Σ_s (−1)^s v_s/(s+d). This series converges absolutely by Cauchy–Schwarz.

Next, 1/(s+d) = ∫₀^∞ e^{−(s+d)u}du, and Σ_s|v_s|∫₀^∞e^{−(s+d)u}du = Σ_s|v_s|/(s+d) < ∞. Fubini therefore gives
Σ_s(−1)^s v_s/(s+d) = ∫₀^∞ e^{−du} Σ_s v_s(−e^{−u})^s du = ∫₀^∞ e^{−du} 𝒱(−e^{−u}) du. The bounds follow from |sin| ≤ 1 and |𝒱| ≤ ‖V‖_∞. ∎

(A 30-digit check of the identity is in `code_blind_B/check_tail.py`.)

**Lemma 5 (endpoint-killing factor).** For A, M > 0, let ψ_{A,M}(t) := A log⁺(1/(M|1 + e(t)|)), let h_* be its completion (Lemma 2), and let
E_* := exp(−κh_*) with κ ≥ 0.
(i) ‖ψ_{A,M}‖₂² ≤ A²/M, so ‖h_*‖₂ ≤ √2·A/√M.
(ii) |E_*| ≤ 1, and for 0 ≤ q < 1, |ℰ_*(−q)| ≤ min{1, (M(1−q))^{κA}}.

*Proof.* (i) For t = ½ + x with |x| ≤ ½, |1 + e(t)| = 2|sin πx| ≥ 4|x|. Hence

  ‖ψ_{A,M}‖₂² ≤ A²∫_ℝ (log⁺(1/(4M|x|)))² dx = A²·2·(1/(4M))·∫₀¹ log²(1/v) dv = A²/M.

(ii) Pointwise, ψ_{A,M} ≥ A(−log M − log|1 + e(·)|). Since P is positive, P[ψ_{A,M}](z) ≥ A(−log M − P[log|1+e(·)|](z)).

We claim P[log|1+e(·)|](z) = log|1+z|. For ½ ≤ ϱ < 1, log|1+ϱz| is harmonic near the closed disc, so P[log|1+ϱe(·)|](z) = log|1+ϱz|. Also
½|1+e(t)| ≤ |1+ϱe(t)| ≤ 2, because 4|1+ϱe(t)|² − |1+e(t)|² = 2 + 4ϱ² + (8ϱ−2)cos 2πt ≥ 4(1−ϱ)². So |log|1+ϱe(t)|| ≤ |log|1+e(t)|| + log 2,
which is integrable, and dominated convergence as ϱ → 1 proves the claim.

At z = −q this gives P[ψ_{A,M}](−q) ≥ A log(1/(M(1−q))). By Lemma 2, |ℰ_*(−q)| = e^{−κP[ψ](−q)} ≤ (M(1−q))^{κA}, and also ≤ 1. ∎

## 3. The dual function of a lattice run

**Setting (S).** Λ is finite and 1-separated, and Γ ⊂ Λ is a lattice run. After a translation, Γ = {n₁ < … < n_m} ⊂ ℤ with n₁ = 0; put
L := n_m.

- r := #{λ ∈ Λ : λ < 0}, so R(n_k) = r + k. Put N := r + m.
- Since Γ consists of consecutive elements of Λ, Λ = Λ₋ ∪ Γ ∪ Λ₊, where Λ₋ ⊂ (−∞, −1] has r points and Λ₊ ⊂ [L+1, ∞).
- Parameters: η ∈ (0, 1], κ ≥ 0, A > 0. Signs: u_1, …, u_m with |u_k| = 1.
- Constants: c₁ := 2 + √2 = 1/(1 − 2^{−1/2}) and E_η := 1/(1 − e^{−η}).

**Construction.**

- Blocks: I_j := {k : 2^j ≤ r+k < 2^{j+1}}, for j₀ := ⌊log₂(r+1)⌋ ≤ j ≤ J := ⌊log₂ N⌋. Each block has at most 2^j indices with
  1/(r+k) ≤ 2^{−j}. The blocks partition {1, …, m} and increase: a smaller block index means smaller k.
- f_j(t) := Σ_{k∈I_j} (u_k/(r+k)) e(−n_k t). Then ‖f_j‖_∞ ≤ 1 and ‖f_j‖₂² ≤ 2^{−j}.
- h_j := the completion of |f_j| (Lemma 2), and h_* := the completion of ψ_{A,A²N} (Lemma 5). Put E_* := exp(−κh_*).
- Recursion: F_{j₀} := f_{j₀}, and F_j := F_{j−1} e^{−ηh_j} + f_j for j₀ < j ≤ J.
- The dual function is T := F_J · E_*.

When κ = 0 we have E_* = 1, and this is the survey's construction transplanted to ranks r+1, …, r+m.

**Proposition 6.** In setting (S), with L_j := n_{max I_j} and ε := c₁(4η + 2√2 κ):

- (a) ‖F_j‖_∞ ≤ E_η for every j, so ‖T‖_∞ ≤ E_η.
- (b) spec F_j ⊂ [−L_j, ∞), and spec T ⊂ [−L, ∞).
- (c) |T̂(−n_k) − u_k/(r+k)| ≤ ε/(r+k) for every k.
- (d) ‖T‖₂ ≤ √2 c₁/√(r+1).
- (e) T = T_top + T_rest, where ‖T_top‖₂ ≤ c₁/√N. Either T_rest = 0, or ‖T_rest‖_∞ ≤ E_η and spec T_rest ⊂ [−L′, ∞) for an integer
  L′ ≤ L − N/2 − 1.
- (f) V := e(L·)T ∈ H^∞, and |𝒱(−q)| ≤ E_η·min{1, (A²N(1−q))^{κA}} for 0 ≤ q < 1.

*Proof.*

(a) |F_{j₀}| ≤ 1 ≤ E_η. Suppose |F_{j−1}| ≤ E_η a.e. Since Re h_j = |f_j|, we get |F_j| ≤ E_η e^{−η|f_j|} + |f_j| ≤ E_η. This uses
x ≤ E_η(1 − e^{−ηx}) for 0 ≤ x ≤ 1, which holds because (1 − e^{−ηx})/x decreases. Finally |E_*| ≤ 1.

(b) By induction, F_j = Σ_{i=j₀}^{j} f_i g_i^{(j)}, where g_i^{(j)} := exp(−η(h_{i+1} + … + h_j)) ∈ H^∞ (Lemma 2; the empty sum gives 1). For a
trigonometric polynomial p and G ∈ H^∞, (pG)^(s) = Σ_{s′} p̂(s′) Ĝ(s − s′), so spec(pG) ⊂ spec p + ℕ₀. Since spec f_i ⊂ [−L_i, ∞) and L_i
increases with i, this gives spec F_j ⊂ [−L_j, ∞). The same argument applied to T = Σ_i f_i (g_i^{(J)} E_*) gives spec T ⊂ [−L, ∞).

(c) Fix k, and let ℓ be the block with k ∈ I_ℓ. Write T = Σ_i f_i G_i, where G_i := g_i^{(J)} E_* = e^{−w_i} and
w_i := η(h_{i+1} + … + h_J) + κh_*, so that Re w_i = η(|f_{i+1}| + … + |f_J|) + κψ_{A,A²N} ≥ 0.

- For i < ℓ: spec(f_i G_i) ⊂ [−L_i, ∞), and −n_k < −L_i, so (f_i G_i)^(−n_k) = 0.
- For i ≥ ℓ: (f_i G_i)^(−n_k) = f̂_i(−n_k) + (f_i(G_i − 1))^(−n_k), and Σ_{i≥ℓ} f̂_i(−n_k) = u_k/(r+k).

By Cauchy–Schwarz, Lemma 3, Lemma 2(i) and Lemma 5(i) with M = A²N:

  |(f_i(G_i−1))^(−n_k)| ≤ ‖f_i‖₂ ‖w_i‖₂ ≤ 2^{−i/2}(η√2 Σ_{p>i} 2^{−p/2} + κ√2/√N) = 2^{−i/2}(ηc₁2^{−i/2} + κ√(2/N)).

Summing over i ≥ ℓ, the error is at most 2ηc₁2^{−ℓ} + κc₁√(2/N)·2^{−ℓ/2}. Multiplying by r+k < 2^{ℓ+1}, and using 2^ℓ ≤ N, gives at most
4c₁η + 2√2c₁κ·(2^ℓ/N)^{1/2} ≤ ε.

(d) ‖T‖₂ ≤ ‖F_J‖₂ ≤ Σ_{i≥j₀} ‖f_i‖₂ ≤ c₁2^{−j₀/2} ≤ √2c₁/√(r+1), because 2^{j₀+1} > r+1.

(e) Case J − 2 ≥ j₀: put T_rest := F_{J−2} e^{−η(h_{J−1}+h_J)} E_* and T_top := (f_{J−1}e^{−ηh_J} + f_J)E_*. The recursion gives
T = T_top + T_rest. Otherwise put T_rest := 0 and T_top := T, in which case F_J is f_J or f_{J−1}e^{−ηh_J} + f_J.

In both cases ‖T_top‖₂ ≤ ‖f_{J−1}‖₂ + ‖f_J‖₂ ≤ (√2 + 1)2^{−J/2} < (√2+1)√(2/N) = c₁/√N, because 2^J > N/2.

If T_rest ≠ 0, then ‖T_rest‖_∞ ≤ ‖F_{J−2}‖_∞ ≤ E_η, and by (b), spec T_rest ⊂ [−L′, ∞) with L′ := L_{J−2}. Now count the indices k with
r+k ≥ 2^{J−1}. Since r+1 < 2^{j₀+1} ≤ 2^{J−1}, there are N − 2^{J−1} + 1 of them. They lie above max I_{J−2}, so their frequencies are distinct
integers in (L′, L]. Hence L − L′ ≥ N − 2^{J−1} + 1 ≥ N/2 + 1.

(f) V = [e(L·)F_J]·E_* is a product of two H^∞ functions, by (b) and Lemma 2. So 𝒱 = 𝒱_F·ℰ_* with |𝒱_F| ≤ ‖F_J‖_∞ ≤ E_η, and Lemma 5(ii)
with M = A²N bounds the second factor. ∎

## 4. Theorem 2 = R2 (a protected run)

**Theorem 2.** Let Λ be finite and 1-separated, Γ ⊂ Λ a lattice run, and a any coefficients. Then

  Σ_{λ∈Γ} |a_λ|/R(λ) ≤ C ∫_I |f_{Λ,a}|,  with C = 958.

More precisely, for any η ∈ (0,1], κ > 0 and A > 0 with ε = c₁(4η + 2√2κ) < 1, the inequality holds with C(η, κ, A) = (E_η + 2𝓛)/(1 − ε),
where θ := κA and

  𝓛 := √(2B)·c₁ + A·c₁·√B + (E_η/π)·log(1 + 2A²) + (E_η Γ(1+θ)/π)·(A^{−2} + θ^{−1}),  B = 1 + π.

At (η, κ, A) = (0.025, 0.018, 8.4):

| Quantity | Value |
|---|---|
| E_η | 40.5021 |
| ε | 0.5152 |
| Left leakage term | 9.8263 |
| Near-right leakage, top blocks | 58.3652 |
| Near-right leakage, lower blocks | 63.9025 |
| Far-right leakage | 79.6933 |
| C | 957.342 < 958 |

These values are computed in `code_blind_B/constants.py`. The unconstrained optimum is 957.31.

*Proof.* Translate to setting (S), and write a_k := a_{n_k} and W_Γ := Σ_k |a_k|/(r+k). Choose u_k := ā_k/|a_k| (or 1 if a_k = 0), and let T
be the dual function of §3.

*Step 1 (pairing).* We have ∫_I f T = Σ_{λ∈Λ} a_λ τ_T(λ), and τ_T(n_k) = T̂(−n_k). By Proposition 6(c),
Re Σ_k a_k T̂(−n_k) ≥ (1 − ε)W_Γ. Proposition 6(a) bounds |∫_I fT| ≤ E_η∫_I|f|, and Theorem I bounds |a_λ| ≤ 2∫_I|f| for λ ∉ Γ. Therefore

  (1 − ε) W_Γ ≤ (E_η + 2𝓛′) ∫_I |f|,  where 𝓛′ := Σ_{λ ∈ Λ₋ ∪ Λ₊} |τ_T(λ)|.

It remains to show 𝓛′ ≤ 𝓛.

*Step 2 (left side).* Λ₋ has r points and is 1-separated. By Cauchy–Schwarz, Lemma 1 and Proposition 6(d),

  Σ_{Λ₋} |τ_T| ≤ √r · √B · ‖T‖₂ ≤ √(2B)·c₁.

*Step 3 (right side, near part).* Put M := A²N. List Λ₊ as y₁ < y₂ < …; then y_i − L ≥ i. The near part is {y_i : y_i − L < M}, and it has
fewer than M points.

- With T_top from Proposition 6(e), Lemma 1 gives Σ_near |τ_{T_top}| ≤ √M·√B·c₁/√N = A·c₁·√B.
- If T_rest ≠ 0, apply Lemma 4 to e(L′·)T_rest. Since y − L′ ≥ y − L + N/2, we get |τ_{T_rest}(y)| ≤ E_η/(π(y − L + N/2)). Hence
  Σ_near |τ_{T_rest}| ≤ (E_η/π) Σ_{1≤i<M} 1/(i + N/2) ≤ (E_η/π)∫₀^M dx/(x + N/2) = (E_η/π) log(1 + 2A²).

*Step 4 (right side, far part).* Let y ∈ Λ₊ with d := y − L ≥ M. By Lemma 4 with V = e(L·)T, Proposition 6(f) and 1 − e^{−u} ≤ u,

  |τ_T(y)| ≤ (E_η/π)∫₀^∞ e^{−du} (Mu)^θ du = (E_η Γ(1+θ)/π) M^θ d^{−1−θ}.

The far values d satisfy d_i ≥ M + i − 1. So

  Σ_far |τ_T| ≤ (E_η Γ(1+θ)/π) M^θ (M^{−1−θ} + ∫_M^∞ x^{−1−θ}dx) = (E_η Γ(1+θ)/π)(1/M + 1/θ),

and 1/M ≤ A^{−2} because N ≥ 1.

Adding Steps 2–4 gives 𝓛′ ≤ 𝓛. ∎

**Why the extra factor E_* is needed, and why it is cheap.** Without E_*, Lemma 4 only gives |τ_T(L+d)| ≤ E_η/(πd). Summed over a 1-separated
tail, this diverges logarithmically. This is the critical-length degeneracy: the analytic extension of e(L·)F_J need not be small near z = −1,
the image of t = ½.

The factor E_* forces 𝒱 to vanish at z = −1 to order κA, but only on the scale 1/(A²N). Then the leakage at distance d, which samples 𝒱 at
depth u ≈ 1/d, is summable beyond d ≈ A²N. The fewer than A²N nearer points are handled in L², using the block structure.

The price in the coefficients is at most κc₁√(2/N)·2^{−ℓ/2}, measured against 2^{−ℓ−1}. Since ‖h_*‖₂ ≈ N^{−1/2}, only the top blocks are
affected, and only at relative order κ.

The construction depends only on Γ, the signs u and r. It does not depend on the other frequencies. It is not a bounded "window" dual, so it
is compatible with the failure of window duality on two-block sets (Theorem 4.3 and Remarks 4.4–4.5 of the paper). Here the leakage only has
to be summable against max|a_λ|, which Theorem I controls, not against weights.

## 5. Theorem 1 = R1 (two-block sets)

**Theorem 1.** Let Λ = Λ₁ ∪ Λ₂ be finite and 1-separated with Λ₁ < Λ₂, Λ₁ ⊂ α + ℤ and Λ₂ ⊂ β + ℤ. Then for every a,
∫_I |f_{Λ,a}| ≥ W(a)/1008.

*Proof.* Each Λ_i is a lattice run of Λ: it consists of consecutive elements lying in one coset, with arbitrary integer gaps. Ranks are ranks
in Λ, so W(a) = W_{Λ₁} + W_{Λ₂}. Put m₁ := |Λ₁|.

*Top block, Γ = Λ₂.* Here r = m₁ and Λ₊ = ∅. Use the dual of §3 with κ = 0 (so E_* = 1, Lemma 5 is not needed, and ε = 4c₁η). Only
Steps 1 and 2 of the proof of Theorem 2 are needed, so W_{Λ₂} ≤ C_top ∫_I|f| with C_top = (E_η + 2√(2B)c₁)/(1 − 4c₁η). At η = 0.028,
C_top = 90.461.

*Bottom block, Γ = Λ₁.* Here r = 0, Λ₋ = ∅ and Λ₊ = Λ₂, and Steps 1, 3 and 4 apply verbatim. So W_{Λ₁} ≤ C_bot ∫_I|f| with
C_bot = (E_η + 2[A c₁√B + (E_η/π)log(1 + 2A²) + (E_ηΓ(1+κA)/π)(A^{−2} + (κA)^{−1})])/(1 − ε).
At (0.025, 0.018, 8.4), C_bot = 916.801.

Adding the two bounds, W(a) ≤ 1007.27 ∫_I|f|. ∎

This is uniform in α, β, the block sizes and the sparsity of the blocks inside their cosets. Theorem 2 alone gives c = 1/(2·958) = 1/1916.

## 6. Corollary 3 = R3

**Corollary 3.** If Λ is the union of k maximal lattice runs Γ₁, …, Γ_k, then for every a ≠ 0, ρ(Λ, a) ≥ 1/(958k). Hence:

- ρ(Λ_n, a_n) → 0 forces k_n → ∞.
- If ρ(Λ, a) = ρ, then Λ has at least 1/(958ρ) − 1 non-integer gaps.

*Proof.* Ranks are ranks in Λ, so W(a) = Σ_i W_{Γ_i}(a) ≤ k·958·∫_I|f| by Theorem 2. For the gap count: two consecutive elements of Λ lie in a
common maximal run exactly when their gap is an integer, so the number of non-integer gaps is k − 1 ≥ 1/(958ρ) − 1. ∎

## 7. Numerical evidence (not used in any proof)

All runs used `nice -n 10`, `timeout 600` and at most 2 threads.

- (a) **`code_blind_B/constants.py`** evaluates and optimises C(η, κ, A), C_bot and C_top (§§4–5). It reproduces 957.342, 916.801 and 90.461. With
  the sharp large-sieve value B = 2 the optimised values would be C ≈ 865.6 and c ≈ 1/917.4.
- (b) **`code_blind_B/check_dual.py`** builds T on a 2²⁰-point grid for a sparse run with r = 37 and m = 300 (L = 897), plus 4000 non-integer
  points above it (offset 0.37), using (η, κ, A) = (0.025, 0.018, 8.4). The observed values and their proven bounds are:

| Quantity | Observed | Proven bound |
|---|---|---|
| sup\|T\| | 0.400 | E_η = 40.5 |
| N‖ψ‖₂² | 0.507 | 1 |
| Maximum relative coefficient error | 0.0047 | ε = 0.515 |
| Coefficients below −L | 2·10⁻⁹ (that is, 0) | — |
| Left leakage | 0.038 | 9.83 |
| Near-right leakage | 0.045 | 122.3 |
| Far-right leakage | about 0 | 79.5 |

  The bounds are very lossy, as expected.
- (c) **`code_blind_B/check_ratios.py`** uses convex optimisation (CLARABEL; Gauss–Legendre quadrature with at least 8× the bandwidth).
  - Theorem I on two-block sets {0, …, M−1} ∪ {M+θ, …, 2M−1+θ}, for M ≤ 32 and θ ∈ {0.5, 0.05}: min ∫_I|f| subject to a_{λ₀} = 1 is at least
    0.7756. The smallest values occur at the two junction coefficients, so the cited bound of ½ holds there with margin.
  - The protected-run ratio ∫_I|f|/W_Γ (upper bounds for its infimum, by phase alternation), for M up to 48:
    - with M points on each side of the run, about 1.65–1.73;
    - for the run at the bottom, under a shifted block, 0.62 decreasing to 0.50.

  This is far above 1/958, and consistent with a bounded ratio.

## 8. Remarks

1. **Dependency audit.** Theorem I is cited (Ingham 1950, constant ½). Everything else is proved above. The MPS ingredients (the sup-norm
   recursion, the spectral support, and the coefficient error through |e^{−w} − 1| ≤ |w|) follow the survey's §3.3 but are re-proved, so the
   constants are my own.
2. **The survey's constant.** In its final estimate the survey bounds η·2^{−j/2}·√2·2^{−(j+1)/2}/(1 − 2^{−1/2}) by 3η·2^{−j}. The correct
   factor is 2 + √2 ≈ 3.414, so its "12η" should read 4(2+√2)η ≈ 13.66η. This is harmless there (η = 1/24 still gives a relative error below 1)
   and irrelevant here.
3. **Improvements.** B = 2 gives C ≈ 866. Further gains are possible from sharper MPS bookkeeping and from a better far-tail profile. None of
   this matters for Level 2.
4. **No claim is believed false.** R1–R3 hold with the constants above. The constructor's sharper constants were not examined, since those
   files are forbidden reading.
