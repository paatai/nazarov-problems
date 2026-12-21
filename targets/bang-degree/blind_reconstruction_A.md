# Blind reconstruction A — target `bang-degree` (N143, N144, N145)

Curated by Paata Ivanisvili.

**Level 1** (statements only). Files read: `targets/bang-degree/blind_statements_A.md`, `targets/ROLES.md`,
`problems/N143-*/problem.tex`, `problems/N144-*/problem.tex`, `problems/N145-*/problem.tex`, and the literature
(NSV arXiv:math/0208233v2; Rainer arXiv:2606.08183, arXiv:2610.21725, arXiv:2208.04006; Rainer–Schindl arXiv:1210.5102).
No other file of `targets/bang-degree/` was opened (the folder listing was seen, not the contents). Third-party PDFs were
kept in `/tmp`, not in the repository.

Timeline (America/Los_Angeles): started Sun Dec 20 11:58 PM; file created Mon Dec 21 12:10 AM; proofs written
12:25–12:30 AM; numerics run 12:31–12:38 AM (Section 10); checks of quoted sources and final verdicts 12:38–12:41 AM
(Section 11).

## Verdicts at a glance (details and weakest points in Section 11)

| claim | verdict |
|---|---|
| B1 | VALID |
| B2 | VALID |
| B3 | VALID |
| B4 | VALID (with R_L = c^{-1/L} L/(e q M_L^{1/L}) for L ≥ 1) |
| B5 | VALID (from B3 + B4) |
| B6 | VALID (from B1 + B5) |
| B7 | VALID (from B2 + B5 and the j log j asymptotics) |
| B8 | VALID |
| B9 | VALID |
| B10(a) | NOT RECONSTRUCTED as stated (normalization gap inherited from [NSV, Theorem B]); VALID after replacing 𝔫 by the "ceiling" Bang degree, and VALID as stated in the Cauchy class |
| B10(b) | VALID |

---

## 0. Conventions and elementary facts

‖·‖ is the sup norm on [0,1]; for f ∈ C_A put L_f := log(1/‖f‖) ∈ [0, ∞]. For real L ≥ 0 write m := ⌊L⌋. All sums
Σ_{L<j≤N} run over integers.

- **(F1)** S_A(L,N) = S_A(m,N), so N_A^{(θ)}(e^{-L}) depends on L only through m. Since S_A(L,m) = 0 (empty sum),
  N_A^{(θ)}(e^{-L}) ≥ m. It is non-decreasing in L and in θ. It is finite for every L iff Σ 1/A(j) = ∞. In particular
  𝔫_f ≥ ⌊L_f⌋ > L_f − 1. (This is the "floor" normalization of [NSV, (1.6)]; it matters in Section 8.)
- **(F2)** Scaling: S_{qA} = S_A/q, hence N_{qA}^{(θ)} = N_A^{(qθ)} for q > 0.
- **(F3)** φ maps [0,1] onto [0,1], so ‖f∘φ‖ = ‖f‖; and every constant f ≡ ε ∈ (0,1] lies in C_A. Hence, for an
  admissible A′, 𝔫_{f∘φ} (computed in C_{A′}) = N_{A′}(‖f‖), and the N145 inequality "𝔫_{f∘φ} ≤ C𝔫_f + C′ for all
  f ∈ C_A∖{0}" is equivalent to N_{A′}(ε) ≤ C N_A(ε) + C′ for all ε ∈ (0,1].
- **(F4)** Let W_j := sup_{f∈C_A} ‖(f∘φ)^{(j)}‖ (W_0 = 1). A non-decreasing A′ with values in (0,∞] is admissible iff
  M′_j ≥ W_j for all j ≥ 1. Each W_j is finite (Faà di Bruno, (F7)) and positive: for f = cos(λy)/T(λ) (see (F6)),
  f∘φ is not a polynomial of degree < j once λ > π(j+1), because cos(λφ) has more than j zeros on [0,1].
- **(F5)** κ ≥ 1, with equality iff φ ∈ {x, 1−x}: 1 = |φ(1) − φ(0)| = ∫_0^1 |φ′| ≤ κ, with equality iff |φ′| ≡ 1.
- **(F6)** Associated function T(λ) := sup_{k≥0} λ^k/M_k (λ > 0). T is non-decreasing, T ≥ 1, and
  T(λ) = λ^j/M_j for λ ∈ [A(j), A(j+1)] (the ratio of consecutive terms is λ/A(k+1), which is ≥ 1 iff A(k+1) ≤ λ).
  For real y_0, θ_0 and λ > 0 the real function f(y) = cos(λ(y − y_0) + θ_0)/T(λ) satisfies
  |f^{(k)}| ≤ λ^k/T(λ) ≤ M_k for all k ≥ 0, so f ∈ C_A.
- **(F7)** Faà di Bruno (valid for f, φ ∈ C^j): for j ≥ 1,
  (f∘φ)^{(j)}(x) = Σ_{k=1}^{j} f^{(k)}(φ(x)) B_{j,k}(φ′(x), …, φ^{(j−k+1)}(x)), where the partial Bell polynomial B_{j,k}
  has non-negative coefficients and Σ_{j} B_{j,k}(x_1, x_2, …) t^j/j! = (Σ_{m≥1} x_m t^m/m!)^k / k! as formal series.
- **(F8)** φ extends holomorphically to an open complex neighbourhood V of [0,1]. Fix ρ ∈ (0,1] with the closed
  ρ-neighbourhood G_ρ of [0,1] inside V, and put C_φ := max_{G_ρ}|φ|, K_φ := max_{G_ρ}|φ′| (≥ κ). Cauchy's
  estimates give |φ^{(m)}(x)| ≤ C_φ m! ρ^{−m} for x ∈ [0,1], m ≥ 1.

## 1. Reading of N145; why admissible classes must be log-convex

1. N145 (sheet, precise restatement) fixes one class C_{A′} depending only on (A, φ) and then asks for the inequality for
   all f ∈ C_A. By (F3) this is purely a comparison of the counting functions ε ↦ N_{A′}(ε) and ε ↦ N_A(ε) on (0,1].
2. There is no smallest admissible class: the pointwise minimum of two log-convex majorants of (W_j) need not be
   log-convex (in log scale, the convex sequences (0,0,2,4) and (0,1,2,3) both majorize (0,0,2,3), and their pointwise
   minimum is (0,0,2,3) itself, which is not convex). So the
   correct quantifiers are "some admissible class" for upper bounds (B1, B2) and "every admissible class" for lower
   bounds (B4, B5), as in the brief.
3. **Without log-convexity the question is trivially "yes".** Put M′_0 = 1, M′_j := W_j for odd j and
   M′_j := max(W_j, e·W_{j+1}) for even j ≥ 2. Then f∘φ ∈ C_{M′} for all f ∈ C_A, and M′_{j−1}/M′_j ≥ e for every odd
   j ≥ 3. The sum in (1.6) therefore reaches e as soon as the window (L, N] contains an odd j ≥ 3, so
   𝔫_{f∘φ} ≤ max(⌊L_f⌋ + 1, 2) ≤ 𝔫_f + 2 for every f and every φ: the inequality of N145 would hold with C = 1,
   C′ = 2 and say nothing. Moreover the "Bang degree" of a non-log-convex sequence carries no information: Bang's lemma
   [NSV, Lemma 2.1], hence Theorems A and B, use (1.3) essentially.
4. With log-convexity, 1/A′(j) is non-increasing and cannot be front-loaded; the window lemma B4 quantifies exactly this.
   Allowing A′ = +∞ (finite smoothness, as in [NSV, p. 4]) only enlarges the family of admissible classes; it is harmless
   for the lower bounds and is not used in the upper bounds.

## 2. B1 (analytic type) — VALID

*Hypothesis:* M_k ≤ α^k k! for all k (implied by sup_j A(j)/j ≤ α).

**Step 1 (holomorphic extension of f).** Let f ∈ C_A and y ∈ [0,1]. Taylor's theorem with Lagrange remainder gives
|f(x) − Σ_{k≤n} f^{(k)}(y)(x−y)^k/k!| ≤ M_{n+1}|x−y|^{n+1}/(n+1)! ≤ (α|x−y|)^{n+1} → 0 for x ∈ [0,1], |x−y| < 1/α.
So the Taylor series at y converges on the disc D(y, 1/α), and there |F_y(z)| ≤ Σ (α|z−y|)^k; in particular |F_y| ≤ 2 on
the closed disc of radius 1/(2α). If z ∈ D(y_1,1/α) ∩ D(y_2,1/α), this intersection is convex, symmetric about ℝ and
contains a non-empty real interval inside [min y_i, max y_i] ⊂ [0,1], on which F_{y_1} = f = F_{y_2}; by the identity
theorem F_{y_1} = F_{y_2} on the intersection. So f extends to a holomorphic F on ⋃_y D(y,1/α), with |F| ≤ 2 on the
closed (1/(2α))-neighbourhood G_{1/(2α)} of [0,1].

**Step 2 (Cauchy estimate for f∘φ).** Let δ := min(ρ, 1/(2αK_φ)) and x ∈ [0,1]. For |z − x| ≤ δ the segment [x,z]
lies in G_ρ, so |φ(z) − φ(x)| ≤ K_φ δ ≤ 1/(2α), i.e. φ(z) ∈ G_{1/(2α)}. Thus F∘φ is holomorphic near the closed disc
D̄(x,δ), equals f∘φ on [0,1] near x, and |F∘φ| ≤ 2 there. Cauchy: |(f∘φ)^{(j)}(x)| ≤ 2 j! δ^{−j} ≤ j!(δ/2)^{−j} for
j ≥ 1 (one-sided derivatives at the endpoints coincide with those of F∘φ). With r := δ/2 (depends only on α and φ)
and ‖f∘φ‖ = ‖f‖ ≤ 1, A′(j) = j/r is admissible.

**Step 3 (the bound).** S_{A′}(L,N) = r Σ_{m<j≤N} 1/j ≥ r log((N+1)/(m+1)). If S_{A′}(L,N) < e then
N + 1 < e^{e/r}(m+1). Hence N_{A′}(e^{−L}) < e^{e/r}(m+1) ≤ e^{e/r}(N_A(e^{−L}) + 1) by (F1). This is even slightly
better than the claimed e^{e/r}(N_A(ε) + 2). By (F3) the linear bound of N145 holds. □

## 3. B2 (upper threshold) — VALID

**Lemma U.** If A(j)/j → ∞, then for every η > 0 there is C_η < ∞ with W_j ≤ C_η (κ+η)^j M_j for all j ≥ 0.

*Proof.* Put X_1 := κ and X_m := C_φ m! ρ^{−m} (m ≥ 2). By (F7), (F8) and monotonicity of Bell polynomials in each
variable, |B_{j,k}(φ′(x), φ″(x), …)| ≤ B_{j,k}(X) = (j!/k!) [t^j] g(t)^k, where
g(t) := κt + C_φ Σ_{m≥2}(t/ρ)^m = κt + C_φ (t/ρ)²/(1 − t/ρ). Since g has non-negative coefficients,
[t^j] g^k ≤ g(s)^k s^{−j} for every s ∈ (0,ρ). Write g(s) = κs(1+β(s)) with β(s) := C_φ s/(κρ²(1 − s/ρ)) → 0 as s ↓ 0.
Then for every x ∈ [0,1] and f ∈ C_A,
|(f∘φ)^{(j)}(x)| ≤ Σ_{k=1}^{j} M_k (j!/k!) g(s)^k s^{−j} = M_j (κ(1+β))^j Σ_{k=1}^{j} τ_k,
τ_k := (j!/k!)(M_k/M_j)(sκ(1+β))^{k−j} = Π_{i=k+1}^{j} i/(A(i) s κ (1+β)) ≤ Π_{i=k+1}^{j} i/(A(i) s κ).
Choose i_0 with i/A(i) ≤ sκ/2 for i > i_0. Then τ_k ≤ 2^{−(j−k)} for k ≥ i_0, and for k < i_0,
τ_k ≤ Γ_0 := max_{k<i_0} Π_{i=k+1}^{i_0} max(1, i/(A(i)sκ)). So Σ_k τ_k ≤ 2 + i_0Γ_0 =: C(s), and
W_j ≤ C(s)(κ(1+β(s)))^j M_j. Choose s with κ(1+β(s)) ≤ κ + η. □

*Proof of B2.* Given δ > 0, Lemma U with η = δ/2 gives W_j ≤ C (κ+δ/2)^j M_j. Choose j_1 with
((κ+δ)/(κ+δ/2))^{j_1} ≥ C and K ≥ max(1, max_{1≤j<j_1} W_j^{1/j}), and put A′(j) := max(K, (κ+δ)A(j)). A′ is
non-decreasing and finite; M′_j ≥ (κ+δ)^j M_j ≥ W_j for j ≥ j_1, and M′_j ≥ K^j ≥ W_j for 1 ≤ j < j_1; so A′ is
admissible. Since A(j) → ∞, A′(j) = (κ+δ)A(j) for j ≥ j_2. For L ≥ j_2 − 1 only indices j > L ≥ j_2 − 1 enter, so
S_{A′}(L,N) = S_A(L,N)/(κ+δ) and N_{A′}(e^{−L}) = N_A^{((κ+δ)e)}(e^{−L}) by (F2), i.e. for all ε ≤ e^{1−j_2}. □

(Neither quasianalyticity nor κ > 1 is used.)

## 4. B3 (lower bound for compositions) — VALID

Fix x_0 ∈ [0,1] with |φ′(x_0)| = κ and put a := φ′(x_0). Then Δ(u) := (φ(x_0+u) − φ(x_0))/a is holomorphic in
|u| < ρ, Δ(0) = 0, Δ′(0) = 1. Fix ρ_0 ∈ (0, ρ/2] and C ≥ 1 with |Δ(u) − u| ≤ C|u|² for |u| ≤ ρ_0.

For j ≥ 1 let Q_j(μ) := j! [u^j] e^{μΔ(u)} = Σ_{n=0}^{j} μ^n (j!/n!) [u^j] Δ(u)^n. Since Δ^n = u^n + O(u^{n+1}), Q_j is a
polynomial of degree j in μ with leading coefficient 1. For λ > 0 the Taylor coefficients at x_0 of
x ↦ e^{iλ(φ(x)−φ(x_0))} are those of u ↦ e^{iλaΔ(u)}, so

  P_j(λ) := (d/dx)^j e^{iλ(φ(x)−φ(x_0))} |_{x=x_0} = Q_j(iλa).   (4.1)

The difficulty: P_j(λ) = (iλa)^j + lower order terms, and for A(j) ≪ j² the "lower order" terms are not small
individually (e.g. the term with φ″ is of relative size j²/λ). The proof avoids any term-by-term estimate: it uses that
Q_j is a monic polynomial in the frequency with few large zeros, and the freedom to choose λ in a window.

**Lemma 4.1 (few large zeros).** For j ≥ 1 and 0 < r ≤ ρ_0/(e j), Q_j has at most 1 + ½ log j + C e j² r zeros
(with multiplicity) in {|μ| ≥ 1/r}.

*Proof.* p(z) := z^j Q_j(1/z) is a polynomial with p(0) = 1 whose zeros are the reciprocals of the non-zero zeros of
Q_j. For 0 < |z| ≤ ρ_0/j, Cauchy's estimate on the circle |u| = j|z| ≤ ρ_0 and |Δ(u)| ≤ |u| + C|u|² give
|p(z)| = |z|^j j! |[u^j] e^{Δ(u)/z}| ≤ |z|^j j! (j|z|)^{−j} e^{j + C j²|z|} ≤ e√j · e^{C j² |z|}
(using j! ≤ e j^{j+1/2} e^{−j}). Jensen's formula on |z| ≤ R := e r ≤ ρ_0/j: the number of zeros of p in |z| ≤ r is at
most log max_{|z|=R}|p| − log|p(0)| ≤ 1 + ½ log j + C e j² r. □

**Lemma 4.2 (Chebyshev on a segment).** For m ≥ 0, ζ_1, …, ζ_m ∈ ℂ and a segment S ⊂ ℂ of length ℓ,
max_{μ∈S} Π_k |μ − ζ_k| ≥ (ℓ/4)^m (and ≥ 2(ℓ/4)^m if m ≥ 1).

*Proof.* Trivial for m = 0. For m ≥ 1 parametrize S affinely by s ∈ [−1,1]: Π(μ − ζ_k) = (ℓ/2)^m e^{imα} Π(s − s_k).
Since |s − s_k| ≥ |s − Re s_k| and the real monic polynomial Π(s − Re s_k) of degree m ≥ 1 has sup norm ≥ 2^{1−m} on
[−1,1] (Chebyshev), the claim follows. □

**Lemma 4.3.** Let η ∈ (0,1), j ≥ 1, λ_0 > 0, K := (λ_0/j)^{1/2} > 1, and assume (1−η)κ(λ_0 j)^{1/2} ≥ e j/ρ_0.
Put m_j := 1 + ½ log j + C e j^{3/2}/((1−η)κ λ_0^{1/2}). Then
max_{(1−η)λ_0 ≤ λ ≤ λ_0} |P_j(λ)| ≥ (κλ_0)^j (1−η)^j (1 − 1/K)^j (η/4)^{m_j}.

*Proof.* As λ runs over [(1−η)λ_0, λ_0], μ = iλa runs over a segment S of length ηκλ_0 with
(1−η)κλ_0 ≤ |μ| ≤ κλ_0. Let ρ_1 := (1−η)κλ_0/K = (1−η)κ(λ_0 j)^{1/2}. A zero ζ of Q_j with |ζ| < ρ_1 ("small")
satisfies |μ − ζ| ≥ |μ|(1 − 1/K) ≥ (1−η)κλ_0(1 − 1/K) on S. By Lemma 4.1 with r = 1/ρ_1 (allowed since
ρ_1 ≥ ej/ρ_0) the number m of "large" zeros is at most 1 + ½ log j + Cej²/ρ_1 = m_j. By Lemma 4.2 some μ* ∈ S has
Π_{large}|μ* − ζ| ≥ (ηκλ_0/4)^m. Hence (as η/4 < 1 and m ≤ m_j)
|Q_j(μ*)| ≥ ((1−η)κλ_0(1−1/K))^{j−m} · (ηκλ_0/4)^m ≥ (κλ_0)^j (1−η)^j (1−1/K)^j (η/4)^{m_j}. □

**Proof of B3.** Let 0 < q < κ and choose η ∈ (0,1) with q < (1−η)κ. For j ≥ 1 put λ_0 := A(j). Because
A(j)/j → ∞, the hypotheses of Lemma 4.3 hold for j ≥ j_1, and
m_j = O(log j) + O(j (j/A(j))^{1/2}) = o(j), j/K = j (j/A(j))^{1/2} = o(j).
So for j ≥ j_1 there is λ_j ∈ [(1−η)A(j), A(j)] with |P_j(λ_j)| ≥ (κA(j))^j (1−η)^j e^{−ε_j j}, ε_j → 0.
Choose θ_j ∈ {0, −π/2} with |Re(e^{iθ_j} P_j(λ_j))| ≥ |P_j(λ_j)|/√2 and let
f_j(y) := cos(λ_j(y − φ(x_0)) + θ_j)/T(λ_j) ∈ C_A (F6). Then f_j∘φ = Re(e^{iθ_j} e^{iλ_j(φ(x)−φ(x_0))})/T(λ_j), and by
(4.1) (f_j∘φ)^{(j)}(x_0) = Re(e^{iθ_j}P_j(λ_j))/T(λ_j). As T is non-decreasing and T(A(j)) = A(j)^j/M_j (F6),

  W_j ≥ |(f_j∘φ)^{(j)}(x_0)| ≥ |P_j(λ_j)| / (√2 T(A(j))) ≥ ((1−η)κ)^j e^{−ε_j j} M_j/√2 ≥ q^j M_j  (j ≥ j_2).

For 0 ≤ j < j_2, W_j > 0 by (F4); take c := min(1, min_{j<j_2} W_j/(q^j M_j)). □

Remarks. (i) A(j)/j → ∞ enters only through j/A(j) → 0; no regularity of A and no quasianalyticity is used. (ii) x_0 may
be an endpoint of [0,1]: f_j∘φ is real-analytic on a neighbourhood of [0,1], so its derivative at an endpoint is a limit
of values at interior points and is bounded by ‖(f_j∘φ)^{(j)}‖_{[0,1]}. (iii) Lemmas U and B3 together say
W_j = κ^{j+o(j)} M_j whenever A(j)/j → ∞.

## 5. B4 (window lemma) — VALID

Write a_i := qA(i), b_i := A′(i) ∈ (0,∞] (non-decreasing). Claim: for all integers N > L ≥ 0,
S_{A′}(L,N) − q^{−1}S_A(L,N) = Σ_{L<i≤N}(1/b_i − 1/a_i) ≤ R_L, where
R_L := c^{−1/L} L /(e q M_L^{1/L}) for L ≥ 1 and R_0 := log(1/c)/(c q A(1)); and R_L → 0.

*Proof.* If b_{L+1} = ∞ the left side is ≤ 0. If b_i = ∞ exactly for i ≥ i_1 with L+1 < i_1 ≤ N, the terms with
i ≥ i_1 equal −1/a_i < 0, so it suffices to treat N := i_1 − 1; thus assume all b_i (i ≤ N) finite. Put
β_i := log b_i, α_i := log a_i. The hypothesis M′_j ≥ c q^j M_j reads Σ_{i≤j} β_i ≥ log c + Σ_{i≤j} α_i (j ≥ 1).
By convexity, e^{−β} − e^{−α} ≤ e^{−β}(α − β); hence, with w_i := e^{−β_i} (non-increasing, ≥ 0),
Δ := Σ_{L<i≤N}(e^{−β_i} − e^{−α_i}) ≤ Σ_{L<i≤N} w_i (α_i − β_i).
Let D_j := Σ_{L<i≤j}(α_i − β_i) (D_L = 0). The hypothesis gives D_j ≤ B := Σ_{i≤L}(β_i − α_i) − log c for all j > L.
Abel summation:
Σ_{L<i≤N} w_i (D_i − D_{i−1}) = w_N D_N + Σ_{L<i<N}(w_i − w_{i+1}) D_i ≤ B (w_N + Σ_{L<i<N}(w_i − w_{i+1})) = B w_{L+1},
because all coefficients are ≥ 0. Since β_i ≤ β_{L+1} for i ≤ L, B ≤ Lβ_{L+1} − L log q − log M_L − log c. So for
L ≥ 1, with G := q M_L^{1/L},
Δ ≤ [L log(b_{L+1}/G) + log(1/c)] / b_{L+1} ≤ sup_{x>0} [L log(x/G) + log(1/c)]/x = (L/(eG)) c^{−1/L} = R_L.
For L = 0: B = −log c and b_1 = M′_1 ≥ cqA(1), so Δ ≤ log(1/c)/(cqA(1)).
Finally, h(i) := inf_{k≥i} A(k)/k is positive, non-decreasing and → ∞, and M_L ≥ L! Π_{i≤L} h(i) with
(L!)^{1/L} ≥ L/e, so L/M_L^{1/L} ≤ e (Π_{i≤L} h(i))^{−1/L} → 0 (Cesàro). Hence R_L → 0. □

(Sharpness: take q = c = 1, A(i) = V/e for i ≤ L and A(i) = V for L < i ≤ N := ⌊L/log(1/(1−η))⌋ (A arbitrary after N),
so R_L = L/V, and b_i = V(1−η) for i ≤ N, b_i = ∞ after. The constraint (1−η)^j ≥ e^{−min(j,L)} holds for j ≤ N, and the
excess is (N − L)η/((1−η)V) = (1 − O(η)) L/V = (1 − O(η)) R_L. So R_L cannot be improved by more than a factor 1 + o(1).)

## 6. B5, B6, B7 — VALID

**B5.** Let θ < κe (θ > 0). Choose q ∈ (θ/e, κ). By B3, W_j ≥ c q^j M_j for all j, with c = c(A,φ,q). Every
admissible A′ has M′_j ≥ W_j (F4), so B4 applies with these (q, c) and gives R_L = R_L(A,q,c) → 0. Let L_θ be such that
R_m ≤ e − θ/q for m ≥ L_θ, and ε_θ := e^{−L_θ}. For ε = e^{−L} ≤ ε_θ (m = ⌊L⌋ ≥ L_θ) let N* := N_A^{(θ)}(ε). If N* > m,
B4 gives S_{A′}(L,N*) ≤ q^{−1}S_A(L,N*) + R_m < θ/q + (e − θ/q) = e; if N* ≤ m the sum is empty. Hence
N_{A′}(ε) ≥ N* = N_A^{(θ)}(ε), with ε_θ depending only on (A, φ, θ).
*Hence:* κ > 1 allows θ ∈ (e, κe). Let N_1 := N_A(ε), N_2 := N_A^{(θ)}(ε) (finite: A quasianalytic). Then
S_A(N_1, N_2 + 1) = S_A(L,N_2+1) − S_A(L,N_1) > θ − e, while 1/A(j) ≤ 1/(j h(j)) with h as in Section 5, so
θ − e < log((N_2+1)/N_1)/h(N_1+1) (for N_1 ≥ 1), i.e. (N_2+1)/N_1 ≥ exp((θ−e)h(N_1+1)) → ∞ as ε → 0 (N_1 ≥ ⌊L⌋).
Since the lower bound N_{A′} ≥ N_2 does not depend on A′, inf_{A′} N_{A′}(ε)/N_A(ε) → ∞, and by (F3) no admissible class
satisfies the linear bound of N145. □

**B6.** If sup A(j)/j = α < ∞ then M_k ≤ α^k k!, and B1 gives the linear bound. If A(j)/j → ∞ (and A is quasianalytic,
φ ∉ {x, 1−x}, so κ > 1 by (F5)), B5 rules it out. □

**B7.** For A(j) = j log(j+e): for integers N > m ≥ 3, Σ_{m<j≤N} 1/(j log j) lies between
log log(N+1) − log log(m+1) and log log N − log log m, and 0 ≤ 1/(j log j) − 1/(j log(j+e)) ≤ e/(j² log² j) has tail
sum → 0. Hence S_A(L,N) = log log N − log log L + o(1) uniformly in N > L as L → ∞. Consequently, if
N = N_A^{(θ)}(e^{−L}) > L then log N ≤ e^{θ+o(1)} log L, and conversely N′ := ⌊L^{e^θ−η}⌋ has
S_A(L,N′) ≤ log(e^θ − η) + o(1) < θ. So N_A^{(θ)}(e^{−L}) = L^{e^θ+o(1)} and
log N_A^{(θ)}/log N_A → e^{θ−e}.
- A is quasianalytic and A(j)/j → ∞, so B5 (whose first part does not need κ > 1) gives, for every θ < κe,
  liminf log N_{A′}/log N_A ≥ e^{θ−e}; letting θ ↑ κe gives ≥ exp(e(κ−1)) = γ.
- B2 gives, for every δ > 0, an admissible A′ with N_{A′} = N_A^{((κ+δ)e)} for small ε, hence
  lim log N_{A′}/log N_A = exp(e(κ+δ−1)). □

## 7. B8, B9 (N143) — VALID

**B8.** *External theorem (V. A. Markov, 1892; see Borwein–Erdélyi, Polynomials and Polynomial Inequalities, §5.1, and
Rahman–Schmeisser, Analytic Theory of Polynomials, Ch. 15):* for every real polynomial P of degree ≤ d and 1 ≤ k ≤ d,
‖P^{(k)}‖_{[−1,1]} ≤ T_d^{(k)}(1)‖P‖_{[−1,1]}, with equality for P = T_d. Hypotheses: P real, deg P ≤ d — satisfied.
By the affine change x = (t+1)/2: ‖P^{(k)}‖_{[0,1]} ≤ 2^k T_d^{(k)}(1)‖P‖_{[0,1]}, equality for T_d(2x−1).
Hence sup_{deg P ≤ d} ‖P‖_{C_A}/‖P‖ = max_{0≤j≤d} 2^j T_d^{(j)}(1)/M_j = e^{Λ_A(d)} (derivatives of order > d vanish), and
the supremum is attained by T_d(2x−1) for all j simultaneously; note Λ_A(d) ≥ 0 (j = 0 term). So the constraint
‖P‖_{C_A} = 1 forces ‖P‖ ≥ e^{−Λ_A(d)}, with equality for P = e^{−Λ_A(d)} T_d(2x−1) (which has ‖P‖_{C_A} = 1 and lies in
C_A). Since ε ↦ N_A(ε) is non-increasing (F1), max 𝔫_P = N_A(e^{−Λ_A(d)}), attained by that multiple of T_d(2x−1).

*Asymptotics.* Differentiating (1−x²)T_d″ − xT_d′ + d²T_d = 0 k times and putting x = 1 gives
(2k+1)T_d^{(k+1)}(1) = (d² − k²)T_d^{(k)}(1), so T_d^{(j)}(1) = Π_{k<j}(d² − k²)/(2k+1). With Π_{k<j}(d−k) = d!/(d−j)!,
Π_{k<j}(d+k) = (d+j−1)!/(d−1)! and Π_{k<j}(2k+1) = (2j)!/(2^j j!), this gives
2^j T_d^{(j)}(1)/j! = 4^j (d/(d+j)) C(d+j, 2j) (also verified exactly for d ≤ 40, Section 10).
- A(j) = j/r: Λ(d) = max_j log[(4r)^j (d/(d+j)) C(d+j,2j)]. The entropy bound C(n,k) ≤ e^{nH(k/n)} gives exactly
  log[(4r)^j C(d+j,2j)] ≤ d F(j/d), F(t) := t log(4r) + (1+t)log(1+t) − 2t log(2t) − (1−t)log(1−t);
  F′(t) = log(r(1−t²)/t²) vanishes at t* = (r/(1+r))^{1/2} < 1, and F(t*) = log((1+t*)/(1−t*)) = 2 artanh(t*)
  = 2 arcsinh(√r). The lower bound C(n,k) ≥ e^{nH(k/n)}/(n+1) at j = round(t*d) gives Λ(d) = 2 arcsinh(√r) d + O(log d).
  By B9's computation, N_A(e^{−L}) = e^{e/r}(L + O(1)). Hence the maximum is e^{e/r}(2 arcsinh(√r) d + O(log d)).
- A(j) = j log(j+e): Λ(d) ≤ log max_j 4^j C(d+j,2j) ≤ d log 16, and j = ⌊d/log d⌋ gives
  Λ(d) ≥ j log log d − O(1) (using C(n,k) ≥ (n/k)^k and Π_{i≤j} log(i+e) ≤ log(j+e)^j). So log Λ(d) = (1+o(1)) log d and,
  by B7 with θ = e, the maximum is Λ(d)^{e^e+o(1)} = d^{e^e+o(1)}. □

**B9.** Cauchy's estimate on D̄(x,r) ⊂ G_r gives |f^{(j)}(x)| ≤ j! r^{−j}‖f‖_{G_r} = j! r^{−j}, so f ∈ C_{j/r} (f real on
[0,1] is implicit in C_A; the computation below does not use it). With ‖f‖_{G_r} = 1, L_f = 𝔅_f; let m := ⌊𝔅_f⌋. Then
𝔫_f = max{N : H_N − H_m < e/r} (H_n harmonic numbers).
- Upper: H_N − H_m ≥ ∫_{m+1}^{N+1} dx/x = log((N+1)/(m+1)); so N + 1 < e^{e/r}(m+1), and 𝔫_f < e^{e/r}(m+1).
- Lower (m ≥ 1): H_N − H_m ≤ ∫_m^N dx/x = log(N/m) < e/r whenever N < e^{e/r} m; the largest such integer is
  ≥ e^{e/r}m − 1. For m = 0 the lower bound −1 is trivial. □

## 8. B10 (N144) — (a) NOT RECONSTRUCTED as stated, VALID in corrected forms; (b) VALID

### 8.1 Check of [NSV, Theorem B] (needed for (a))

[NSV, (1.7)–(1.8)]: for A a C¹ (or piecewise linear, left derivative) non-decreasing function on [1,∞),
γ(n) := sup_{1≤s≤n} sA′(s)/A(s), Γ(n) := 4e^{4+γ(n)}, and for f ∈ C_A, intervals I ⊂ [0,1], measurable E ⊂ I:
‖f‖_I ≤ (Γ(2𝔫_f)|I|/|E|)^{2𝔫_f} ‖f‖_E; for regular classes Γ = 4e^{4+γ} works. (The sheet of N143 writes "Γ(2𝔫_f)",
which is this Γ evaluated at 2𝔫_f, not the Gamma function.) Quasianalyticity is not needed if 𝔫_f < ∞.

Two problems with the statement as printed, both relevant to (a):

1. **𝔫_f = 0.** Then (1.8) asserts ‖f‖_I ≤ ‖f‖_E for all E, which is false: A ≡ 1/e (regular, γ = 0, quasianalytic),
   f = 0.8 + 0.1x ∈ C_A, L_f = log(1/0.9) < 1 and 1/A(1) = e, so 𝔫_f = 0; but ‖f‖_{[0,1]} = 0.9 > 0.85 = ‖f‖_{[0,1/2]}.
   The proof uses n = 2𝔫_f − 1 ∈ ℕ, i.e. needs 𝔫_f ≥ 1. Rainer handles this explicitly (arXiv:2606.08183, Remark 2.11
   and Theorem B.1 assume M_0 > b_0 so that the degree is ≥ 1; arXiv:2208.04006, Remark 5.2 sets C^0 := ∞).
2. **Floor versus ceiling.** In the proof of Claim 4.10 NSV use min B_f > e^{−𝔫_f−1}, derived from Corollary 2.3. That
   corollary needs max B_f ≥ e^{−L} for an *integer* L, and only max B_f ≥ ‖f‖ = e^{−L_f} is available; so it yields
   min B_f > e^{−N−1} for N = N_A(e^{−⌈L_f⌉}) (sum starting at ⌈L_f⌉ + 1), not for 𝔫_f = N_A(e^{−L_f}) (sum starting at
   ⌊L_f⌋ + 1). The two differ when L_f ∉ ℤ, and the intermediate claim does fail: A ≡ 1/e, f = 0.99e^{−2}(1 + x + x²/2)
   lies in C_A (|f′| ≤ 0.27 ≤ e^{−1}, |f″| = 0.99e^{−2}), L_f = 2 − log 2.475 ≈ 1.094, so 𝔫_f = 1, yet
   B_f(0) = 0.99e^{−2} < e^{−2} = e^{−𝔫_f−1}. (Theorem B itself is not violated by this f.) Rainer's Bang degree
   D_µ(b) uses j_0(b) = ⌈log(1/b)⌉, i.e. the ceiling normalization, and his Theorem B.1 is proved in that normalization.

So, with the brief's (floor) 𝔫, Theorem B is proved in print only when log(1/‖f‖) ∈ ℤ, and fails for 𝔫_f = 0. Define the
**ceiling degree** 𝔫^⌈⌉_f := N_A(e^{−⌈L_f⌉}) (= 𝔫_f if L_f ∈ ℤ; = Rainer's D_µ(‖f‖)); then 𝔫_f ≤ 𝔫^⌈⌉_f, and for
𝔫^⌈⌉_f ≥ 1 the inequality ‖f‖_I ≤ (Γ|I|/|E|)^{2𝔫^⌈⌉_f}‖f‖_E holds: apply NSV's proof (valid for integer L) to
f̃ := e^{L_f−⌈L_f⌉} f ∈ C_A, which has integer L_{f̃} = ⌈L_f⌉ and 𝔫_{f̃} = 𝔫^⌈⌉_f, and use homogeneity; or cite Rainer's
Theorem B.1 directly.

### 8.2 B10(a)

*fg ∈ C_{2A}:* log-convexity with M_0 = 1 gives M_k M_{j−k} ≤ M_j, so |(fg)^{(j)}| ≤ Σ C(j,k) M_k M_{j−k} ≤ 2^j M_j. And
𝔫^{(2A)}_{fg} = N_{2A}(‖fg‖) = N_A^{(2e)}(‖fg‖) by (F2); by monotonicity everything reduces to a lower bound for ‖fg‖.

**Sublevel sets.** E_τ(f) := {|f| ≤ τ‖f‖}.
- If 𝔫^⌈⌉_f ≥ 1: Theorem B (8.1) with I = [0,1], E = E_τ(f) gives |E_τ(f)| ≤ Γ τ^{1/(2𝔫^⌈⌉_f)}.
- If 𝔫^⌈⌉_f = 0 (then L_f = 0 and A(1) ≤ 1/e) — and likewise whenever 𝔫_f = 0 (then L_f < 1, A(1) ≤ 1/e): |f′| ≤ 1/e and
  ‖f‖ > 1/e, so |f(x)| ≥ ‖f‖ − |x − x*|/e (x* a maximum point); |f(x)| ≤ τ‖f‖ forces |x − x*| > 1 − τ, a set of measure ≤ τ.

**Corrected statement (a′), proved.** For nonzero f, g ∈ C_A (regular, constant γ), with
τ := (4Γ)^{−2 max(𝔫^⌈⌉_f, 𝔫^⌈⌉_g, 1)}, both sublevel sets have measure ≤ 1/4, so some x has |f(x)| > τ‖f‖ and
|g(x)| > τ‖g‖, and ‖fg‖ ≥ τ²‖f‖‖g‖. Since L_f ≤ ⌈L_f⌉ ≤ 𝔫^⌈⌉_f,
log(1/‖fg‖) ≤ C_γ(𝔫^⌈⌉_f + 𝔫^⌈⌉_g + 1), C_γ := 1 + 4 log(16 e^{4+γ}), and therefore
𝔫^{(2A)}_{fg} ≤ N_A^{(2e)}(e^{−C_γ(𝔫^⌈⌉_f + 𝔫^⌈⌉_g + 1)}).

**Cauchy class, as stated (floor 𝔫), proved.** For A = j/r (regular, γ = 1) the bounds of B9 give
𝔫^⌈⌉_f ≤ N_A(e^{−(⌊L_f⌋+1)}) < e^{e/r}(⌊L_f⌋+2) and 𝔫_f ≥ e^{e/r}⌊L_f⌋ − 1; for ⌊L_f⌋ ≥ 1 this gives
𝔫^⌈⌉_f ≤ 3(𝔫_f + 1), and for ⌊L_f⌋ = 0, 𝔫_f ≥ e^{e/r−1} − 1 (since H_N ≤ 1 + log N) gives 𝔫^⌈⌉_f < 2e(𝔫_f + 1). So
𝔫^⌈⌉ ≤ 6(𝔫 + 1) uniformly in r, (a′) implies the stated inequality with C = 13C_1 (since 6(𝔫_f+1) + 6(𝔫_g+1) + 1 ≤
13(𝔫_f + 𝔫_g + 1)), and
N_A^{(2e)}(e^{−L}) < e^{2e/r}(L + 1) makes the bound linear in 𝔫_f + 𝔫_g.

**General regular class, as stated: NOT RECONSTRUCTED.** The step "𝔫^⌈⌉_f ≤ C_γ(𝔫_f + 1)" is false in general for
regular classes. Example: A(1) = A(2) = 0.3, A(j) = 0.3(j/2)³ for 2 ≤ j ≤ J, A(j) = A(J) j/J for j ≥ J (quasianalytic;
sA′/A ≤ 3 for the continuous extension and ≤ 4.75 for the piecewise linear one, uniformly in J), and f ≡ e^{−3/2}. Then
1/A(2) = 3.33 ≥ e gives 𝔫_f = 1, while Σ_{3≤j≤J} 1/A(j) < (8/0.3)(ζ(3) − 9/8) ≈ 2.06 < e gives 𝔫^⌈⌉_f ≥ J → ∞. So the stated inequality, with the floor 𝔫 and C depending only on γ, needs [NSV, Theorem B]
in the floor normalization for 𝔫_f ≥ 1, which the printed proof does not establish (8.1, item 2). I could neither prove
nor refute that floor form; I found no counterexample to the stated B10(a). The smallest missing lemma: *for regular C_A
and f ∈ C_A with 𝔫_f ≥ 1, |{|f| ≤ τ‖f‖}| ≤ Γ′ τ^{1/(C_γ(𝔫_f+1))}*.

### 8.3 B10(b) — VALID

(f′/A(1))^{(j)} = f^{(j+1)}/A(1) is bounded by M_{j+1}/A(1) = Π_{i=1}^{j} A(i+1), the sequence of the non-decreasing
weight A(·+1); so f′/A(1) ∈ C_{A(·+1)}. Its Bang degree: with L̃ := log(A(1)/‖f′‖) ≥ 0 (as ‖f′‖ ≤ M_1 = A(1)),
Σ_{L̃<j≤N} 1/A(j+1) = S_A(L̃+1, N+1), so the degree equals N_A(e^{−(L̃+1)}) − 1 (≥ 0 because L̃ + 1 ≥ 1; this is
Rainer's shift rule, arXiv:2606.08183, Lemma 2.8). Since f vanishes at some x_1, ‖f‖ = |f(x_2) − f(x_1)| ≤ ‖f′‖, so
L̃ + 1 ≤ log A(1) + L_f + 1 < 𝔫_f + 2 + log⁺A(1) (F1), and monotonicity gives the claim. □

## 9. Literature check

Searches: arXiv listing/abstract pages and web searches for "Bang degree" together with diffeomorphism / composition /
change of variable / polynomial / Chebyshev / Bernstein degree / product; the full texts of NSV, Rainer's three papers and
Rainer–Schindl grepped for "diffeomorph", "composit", "change of var", "invarian", "Bernstein degree", "Chebyshev",
"product", "Faà di Bruno", "analytic", "lower bound". (MathSciNet and non-arXiv sources were not accessible.)

- [NSV] poses the three questions; nothing beyond the expectation. Theorem B has the two normalization issues in 8.1.
- Rainer, arXiv:2606.08183: ceiling-normalized Bang degree D_µ(b) (Def. 2.5), shift rule Lemma 2.8 (the bookkeeping in
  B10(b)), Theorem B.1 (vector-valued Theorem B with degree ≥ 1), **Proposition 5.2**: for µ_j ≥ j, the composition of a
  (µ, M_0)-smooth f with a polynomial curve of degree ≤ d is (aµ, M_0)-smooth with an explicit a (quadratic in d) — a
  B2-type upper bound with a non-sharp factor, for polynomial maps; Appendix A: (j_0+1)e^{ae−1} − 1 ≤ D ≤ (j_0+1)e^{ae+1} − 1
  for the analytic weight (same nature as B9, weaker constants), and the Denjoy weights j(log ej)^s.
- Rainer, arXiv:2610.21725 and arXiv:2208.04006: no change-of-variable results for the Bang degree; 2208.04006 Theorem 5.1
  and Remark 5.2 treat the degree-0 case by convention.
- Rainer–Schindl, *Composition in ultradifferentiable classes*, Studia Math. 224 (2014), arXiv:1210.5102: stability of
  Denjoy–Carleman classes E^{[M]} (derivatives bounded by C ρ^k k! M_k) under composition is classical when M_k is
  log-convex (in their normalization, i.e. A(j)/j non-decreasing in ours) and is characterized through the (FdB) property.
  These statements are qualitative (the constant ρ changes by an unspecified amount): there is no sharp constant like κ and
  no lower bound.
- I found no printed lower bound for the Bang degree (or for sup_f ‖(f∘φ)^{(j)}‖) under a change of variables, and none of
  B1–B10 in print. B1, B8, B9, B10(b) are short consequences of classical facts (Cauchy estimates, V. A. Markov, harmonic
  sums, Rainer's shift rule). B3/B5 (the κe threshold and the failure of a linear bound for all A(j)/j → ∞) appear new as
  far as these searches go.

## 10. Numerics (evidence only; `code_blind_A/`, single core, `nice -n 10`; run Mon Dec 21 12:33–12:37 AM)

Scripts and their outputs (all outputs < 12 kB): `b3_zeros_window.py` → `b3_output.txt`,
`b4_window_adversarial.py` → `b4_output.txt`, `b8_b9_checks.py` → `b8_b9_output.txt`, `b10_examples.py` → `b10_output.txt`.

- **B3** (mpmath, 160 digits). Interior maxima of φ′: φ = x − (0.5/2π) sin 2πx (κ = 1.5 at x_0 = 1/2, Δ odd) and
  φ = x − (0.5/2π) sin 2πx − (0.2/4π) sin 4πx (κ = 1.35625 at x_0 ≈ 0.3575, Δ of both parities); λ_0 = j log(j+e),
  η = 0.1. Columns: number of zeros of Q_j of modulus ≥ ρ_1 (by an adaptive winding number), the scale j^{3/2}/√λ_0 of
  Lemma 4.1, and max over the window of (|P_j(λ)|/(κλ)^j)^{1/j}:

  | j | zeros ≥ ρ_1 (sin / two sines) | j^{3/2}/√λ_0 | window max (sin / two sines) | same at λ = j (analytic scale) |
  |---|---|---|---|---|
  | 10 | 2 / 4 | 6.3 | 1.105 / 1.155 | 1.350 / 1.559 |
  | 40 | 8 / 12 | 20.6 | 1.066 / 1.096 | 1.396 / 1.638 |
  | 120 | 22 / 35 | 54.7 | 1.045 / 1.063 | 1.406 / 1.655 |
  | 240 | 40 / 63 | 102.4 | 1.036 / 1.050 | 1.409 / 1.659 |

  The large-zero count stays below the Jensen scale, and the window maximum tends to 1 (slowly, roughly like 1 + 0.2 j/λ_0),
  i.e. W_j = κ^{j+o(j)} M_j as Lemma U + B3 predict. At the analytic scale λ = j the ratio tends to a constant > 1, which is
  why the κ-threshold of B2 needs A(j)/j → ∞. (For endpoint maxima, e.g. φ = (e^{sx}−1)/(e^s−1), Q_j(μ) = s^j B_j(μ/s) with
  B_j the Touchard polynomial, whose zeros are real and ≤ 0; then |P_j(λ)| ≥ (κλ)^j exactly, so those examples are trivial.)
- **B4.** Adversarial search (plateau-then-greedy families plus random hill climbing) over 5 weights
  (j log(j+e), j^{1.3}, j log²(j+e), dyadic plateaus, random), q ∈ {0.5, 1, 2}, c ∈ {1, 0.1, 0.01}, L ∈ {0,1,3,10,30,100}:
  the largest excess/R_L found is 0.798 (no violation); in the cases R_0 = 0 (L = 0, c = 1) the largest excess is 2·10^{−15}
  (rounding).
- **B8.** The identity 2^j T_d^{(j)}(1)/j! = 4^j (d/(d+j)) C(d+j,2j) holds exactly for d ≤ 40. V. A. Markov on [0,1] for
  400 random polynomials: largest ratio 0.975. For A = j/r (r ∈ {1/4, 1, 4}, d ≤ 10^5): (2 arcsinh(√r) d − Λ(d))/log d
  ≈ 0.53–0.85, decreasing towards ≈ 0.5, and N_A(e^{−Λ}) / (e^{e/r} 2 arcsinh(√r) d) = 0.99993–0.99998 at d = 10^5. For
  A = j log(j+e): Λ(d) ≤ 0.43 d log 16 and log Λ/log d = 0.961 at d = 10^6 (the o(1) in d^{e^e+o(1)} converges very slowly).
- **B9.** The two inequalities hold for r ∈ {0.1, 0.3, 1, 3, 10} and m ∈ {0,…,300, 500, 10³, 5·10³, 10⁵, 10⁷}.
- **B10.** The examples of 8.1 and 8.2 were checked: f = 0.8 + 0.1x has 𝔫_f = 0 and 0.90 > 0.85;
  f = 0.99e^{−2}(1 + x + x²/2) has floor degree 1, ceiling degree 2 and B_f(0) = 0.13398 < e^{−2} = 0.13534; the regular
  class of 8.2 has floor degree 1 and ceiling degree 198 (J = 10) and > 10⁷ (J ≥ 50), with γ = 4.75 for the piecewise
  linear extension; in the Cauchy class the largest ceiling/(floor + 1) on a grid of (r, L) is 3.0 (bound used: 2e).

## 11. Final verdicts, weakest points

Finished Mon Dec 21 12:41 AM PST 2026 (`TZ=America/Los_Angeles date`).

| claim | verdict | proof in this file |
|---|---|---|
| B1 | **VALID** (even with e^{e/r}(N_A(ε) + 1)) | §2: holomorphic extension + Cauchy + harmonic sums |
| B2 | **VALID** | §3: Lemma U (Faà di Bruno + saddle-point bound for Bell polynomials) |
| B3 | **VALID** | §4: Q_j monic in the frequency; Jensen (few large zeros) + Chebyshev on a window |
| B4 | **VALID**, R_L = c^{−1/L} L/(e q M_L^{1/L}) (L ≥ 1), R_0 = log(1/c)/(c q A(1)) | §5: convexity + Abel summation |
| B5 | **VALID** | §6: B3 + B4; ratio blow-up from h(j) = inf_{k≥j} A(k)/k → ∞ |
| B6 | **VALID** | §6: B1 + B5 |
| B7 | **VALID** | §6: loglog asymptotics + B2 + B5 |
| B8 | **VALID** | §7: V. A. Markov (hypotheses: real polynomial, deg ≤ d — satisfied); entropy bounds |
| B9 | **VALID** | §7: Cauchy + harmonic sums |
| B10(a) | **NOT RECONSTRUCTED** as stated (floor 𝔫, general regular class). **VALID** with the ceiling degree 𝔫^⌈⌉_f = N_A(e^{−⌈L_f⌉}) in place of 𝔫_f (C_γ = 1 + 4 log(16e^{4+γ})), and **VALID** as stated in the Cauchy class (C = 13C_1, linear) | §8.1–8.2 |
| B10(b) | **VALID** | §8.3 |

Missing for B10(a) as stated: [NSV, Theorem B] in the floor normalization for 𝔫_f ≥ 1, equivalently
|{|f| ≤ τ‖f‖}| ≤ Γ′ τ^{1/(C_γ(𝔫_f+1))} for regular classes. The printed statement of Theorem B is false at 𝔫_f = 0 and its
printed proof covers only integer log(1/‖f‖) (ceiling normalization, as in Rainer's Theorem B.1). No counterexample to the
stated B10(a) was found.

On N145 (Section 1): log-convexity of admissible classes is what makes the question non-trivial; without it the bound holds
with C = 1, C′ = 2 for every φ. The answer under the brief's reading: the linear bound holds iff A has analytic type
(sup A(j)/j < ∞) in the dichotomy of B6, and for A(j) = j log(j+e) the optimal exponent of the power-law relation is
exp(e(κ−1)) (B7).

Weakest points of my own proofs, most fragile first:
1. **B3 (new argument).** Everything in B3, B5, B6 (the "only if" part) and the first bullet of B7 rests on Lemma 4.1 (Jensen
   applied to p(z) = z^j Q_j(1/z), p(0) = 1, |p(z)| ≤ e√j e^{Cj²|z|} for |z| ≤ ρ_0/j) and on Lemma 4.3. I re-checked
   the Cauchy estimate, the Stirling bound and the m = 0 case of Lemma 4.2, but the argument is mine and has not been
   seen by anyone else. The o(j) loss is only O(j (j/A(j))^{1/2}), so for A(j) = j log j the constant c in B3 is
   astronomically small and convergence is very slow (numerics: about j/6 to j/4 large zeros at j = 240). This is fine
   for the qualitative claims.
2. **B10(a), corrected form.** It uses [NSV, Theorem B] (for integer log(1/‖f‖)) as a black box. I checked its hypotheses
   (regularity with γ(2𝔫) ≤ γ, 𝔫 ≥ 1, finiteness of 𝔫) and located the normalization gap, but did not re-derive Bang's
   lemma line by line. Rainer's Theorem B.1 is an independent proof in the ceiling normalization.
3. **B4.** The proof is short and R_L is sharp up to a factor 1 + o(1) (plateau example in §5; the numerical search reached
   0.8 R_L). Only R_L → 0 is used downstream. This is the least fragile of the new steps.
4. **B7 / B8 asymptotics.** The o(1) terms are uniform by the elementary integral comparison in §6; the O(log d) in B8 comes
   from entropy bounds on binomial coefficients (numerically ≈ ½ log d). For j log(j+e) the exponent e^e + o(1) is
   approached extremely slowly.
5. **Reading of the statements.** I took S_A(L,N) with the floor convention exactly as defined in the brief. In B9 I read
   "f ∈ C_{j/r}" as also assuming f real on [0,1]; the inequality itself does not use this.
