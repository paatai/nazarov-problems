Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of the statements in `blind_statements_A2.md` (problem N218, addition: lower bounds for every order of updates)

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 8 (constant boundary data, 1 < p < ∞, every order) | **VALID**, even for every ε ∈ (0,1) | §2 |
| Theorem 7 (1 < p < 2, every order, factor ε^{−(2−p)/(p−1)}) | **VALID**; for ε ≤ 1/8 one graph and one profile, not depending on ε, are enough | §3 |

No correction of the statements is needed. The proofs are self-contained and do not use the preprint named in the statements file.

**Route.** The graph is a clique K with a long path. On the clique the profile has a level s above h; the attachment vertex x lies below this level by an amount αs that is forced by the flux through the path. One lemma (§1) says: during m/6 consecutive updates, in any order, no vertex of the clique can fall more than (3/m)^{1/(p−1)}αs below the level s, because
most of its neighbours have not been touched yet. So each block of about m/6 updates lowers the level by at most this amount. For constant boundary data αs is proportional to s and the level decays exponentially; for 1 < p < 2 and a path that carries a p-harmonic flow, αs is proportional to s^{1/(p−1)}, and the level decays like a power.

## 1. Notation and the clique lemma

q := p − 1 > 0, φ(r) := |r|^{q−1}r, φ(0) = 0. 𝓜f(u) is the unique root y of Σ_{v~u}φ(y − f(v)) = 0; the left side is strictly increasing in y. Hence:
(M1) 𝓜 is monotone: f ≤ g on the neighbours of u ⇒ 𝓜f(u) ≤ 𝓜g(u). (M2) 𝓜f(u) ≥ y if Σ_{v~u}φ(y − f(v)) ≤ 0. (M3) If u has exactly two neighbours, 𝓜f(u) is the mean of the two values, for every p. (M4) max_V|f_t − h| does not increase with t (by (M1) and 𝓜(f+c) = 𝓜f + c).

**Lemma 1 (clique lemma).** Let K be a complete graph on m ≥ 6 vertices, x ∈ K, K′ := K∖{x}, and suppose that the vertices of K′ have no neighbours outside K in G. Let H ∈ ℝ, s > 0, a > 0, and suppose that at some time f ≥ H + s on K′. Consider a period of at most m/6 updates after this time, in any order, and suppose that f(x) ≥ H + s − a during the whole period. Then
f ≥ H + s − (3/m)^{1/q}a on K′ during the whole period.

*Proof.* We may assume H = 0. For z ∈ K′ let e(z) := (s − f(z))_+, and let U ⊂ K′ be the set of the vertices that have been updated since the start of the period; |U| ≤ m/6, and e = 0 on K′∖U. Let β := 3a^q/m. We show e(z)^q ≤ β for all z ∈ K′ during the period, by induction over the updates. Only an update at a vertex z ∈ K′ matters. By (M1) the new
value at z is ≥ s − e₀, where s − e₀ is the root that belongs to the values s − a at x and s − e(z′) at z′ ∈ K′∖{z}. All these values are ≤ s, so e₀ ≥ 0, and

  Σ_{z′∈K′∖{z}} φ(e₀ − e(z′)) = φ(a − e₀) ≤ a^q.

There are m − 2 terms on the left. A term with z′ ∉ U is e₀^q; a term with z′ ∈ U is ≥ −e(z′)^q ≥ −β. So (m − 2 − m/6)e₀^q ≤ a^q + (m/6)β. Since m ≥ 6, m − 2 − m/6 ≥ m/2. Hence e₀^q ≤ (2/m)a^q + β/3 = (2/3)β + β/3 = β. ∎

## 2. Theorem 8

Let n ≥ 12, m := ⌈n/2⌉ ≥ 6, ℓ := n − m + 1 ≥ 2. G₁: a complete graph K on m vertices, x ∈ K, and a path b = y_0, y_1, …, y_ℓ = x. B := {b}; |I| = m + ℓ − 1 = n. f₀ = 1 on I, f₀(b) = 0; so h = 0. Let

  α := 2/(ℓ(m−1)^{1/q}), P := ⌊m/6⌋ ≥ 1, ζ := (3/m)^{1/q}α ≤ C_p n^{−1−2/q}.

Let n_p be so large that for n ≥ n_p: α < 1, (3/m)^{1/q} ≤ ½, ζ ≤ ½. Let ĝ := 1 on K′, ĝ(y_j) := (1−α)j/ℓ for 0 ≤ j ≤ ℓ.

**Lemma 2.** Let n ≥ n_p, s > 0. If f ≥ sĝ on V (and f(b) = 0), then after at most P further updates, in any order, f ≥ s(1−ζ)ĝ.

*Proof.* We show by induction that during the period

  (2.1) f(y_j) ≥ s(1−α)j/ℓ for 0 ≤ j ≤ ℓ, and f ≥ s − ζs ≥ s − αs/2 on K′.

An update at y_j, 0 < j < ℓ, preserves (2.1) by (M3), since j ↦ j/ℓ is linear. An update at x: put y_* := s(1−α). By (2.1), y_* − f(y_{ℓ−1}) ≤ s(1−α)/ℓ ≤ s/ℓ and y_* − f(z) ≤ −αs/2 for z ∈ K′; so Σ_{v~x}φ(y_*−f(v)) ≤ (s/ℓ)^q − (m−1)(αs/2)^q = 0, and by (M2) the new value at x is ≥ y_*.
Therefore f(x) ≥ s − αs as long as (2.1) holds, and Lemma 1 (H = 0, a = αs) gives f ≥ s − (3/m)^{1/q}αs = s − ζs on K′ after an update in K′. By (2.1), f ≥ s(1−ζ)ĝ at the end. ∎

**Proof of Theorem 8.** f₀ ≥ ĝ. By Lemma 2, for every sequence of updates max_If_t ≥ (1−ζ)^{⌈t/P⌉} ≥ e^{−2ζ⌈t/P⌉}. Let ε ∈ (0,1), τ := τ_p(ε) < ∞, x₀ := log(1/ε)/(2ζ). Then ⌈τ/P⌉ ≥ x₀, so τ ≥ P(x₀ − 1). Moreover every vertex of I must be updated at least once, because its initial value is 1 > ε; so τ ≥ n.
If x₀ ≥ 2, then τ ≥ Px₀/2 ≥ nx₀/48 (P ≥ m/12 ≥ n/24). If x₀ < 2, then τ ≥ n ≥ nx₀/2. In both cases

  (2.2) τ_p(ε) ≥ (n/(96ζ))log(1/ε) ≥ c_p n^{2+2/q}log(1/ε) = c_p n^{2p/(p−1)}log(1/ε), 0 < ε < 1. ∎

## 3. Theorem 7

Let 1 < p < 2, 0 < q < 1, σ := 1/q − 1 = (2−p)/(p−1) > 0.

**3.1. ε ∈ (1/8, 1/2].** Take G₁ and f₀ of §2. By (2.2), τ_p(ε) ≥ c_p(log 2)n^{2p/(p−1)} ≥ c_p(log 2)8^{−σ}n^{2p/(p−1)}ε^{−σ}.

**3.2. ε ∈ (0, 1/8]: the graph.** Let n ≥ 12, let ℓ := ⌊n/4⌋ ≥ 3 and m := n − 2ℓ + 2, so that n/2 ≤ m ≤ n and m ≥ 6. G₂: a path b_0 = y_0, y_1, …, y_{2ℓ} = b_1 and a complete graph K on m vertices that has exactly the vertex x := y_ℓ in common with the path. B := {b_0,b_1}, |I| = (2ℓ−1) + (m−1) = n. K′ := K∖{x}.
Boundary values f₀(b_0) = 0, f₀(b_1) = 1. The p-harmonic extension is h(y_j) = j/(2ℓ), h = ½ on K: at y_j, 0 < j < 2ℓ, j ≠ ℓ, this is (M3), on K′ it is trivial, and at x the terms of the two path neighbours cancel. Let ω(j) := min(j, 2ℓ−j)/ℓ for 0 ≤ j ≤ 2ℓ (so ω(0) = ω(2ℓ) = 0, ω(ℓ) = 1). Initial profile

  f₀ := 3/4 on K′, f₀(y_j) := h(y_j) + ¼ω(j).

Its values are in [0,1], since h + ¼ω ≤ j/(2ℓ) + (2ℓ−j)/(4ℓ) ≤ 1.

For 0 < s ≤ ¼ let

  A(s) := (C₅ s/(m−1))^{1/q}·(2/ℓ), C₅ = C₅(p) := 2·4^{1−q} (to be used in (3.2)).

As 1/q > 1, A is increasing and convex, and for n ≥ n_p: A(s) ≤ s/2, A′(s) ≤ 1 on (0,¼], and (3/m)^{1/q} ≤ ½.

**Lemma 3.** Let n ≥ n_p, 0 < s ≤ ¼. Suppose that at some time

  (3.1) f ≥ ½ + s on K′, and f(y_j) ≥ h(y_j) + (s − A(s))ω(j) for 0 ≤ j ≤ 2ℓ.

Then after at most P := ⌊m/6⌋ further updates, in any order, (3.1) holds with s′ := s − (3/m)^{1/q}A(s) in place of s.

*Proof.* We show by induction that during the period the second part of (3.1) (with the original s) remains true and f ≥ ½ + s′ on K′, where s′ ≥ s − A(s)/2. An update at y_j with j ∉ {0,ℓ,2ℓ}: by (M3) the new value is the mean of the two neighbouring values; h(y_j) is linear in j, and ω is linear on [0,ℓ] and on [ℓ,2ℓ]; so the lower bound is preserved.
An update at x: let r := (s − A(s))/ℓ ≤ s/ℓ ≤ 1/(4ℓ), γ := 1/(2ℓ), y_* := ½ + s − A(s). By the induction hypothesis f(y_{ℓ−1}) ≥ ½ − γ + s − A(s) − r, f(y_{ℓ+1}) ≥ ½ + γ + s − A(s) − r, and f(z) ≥ ½ + s − A(s)/2 on K′. So

  (3.2) Σ_{v~x}φ(y_* − f(v)) ≤ φ(γ+r) − φ(γ−r) − (m−1)(A(s)/2)^q.

Since r ≤ γ/2 and φ′(ξ) = qξ^{q−1} ≤ q(γ/2)^{q−1} for ξ ≥ γ/2, φ(γ+r) − φ(γ−r) ≤ 2rq(γ/2)^{q−1} ≤ 2(s/ℓ)(4ℓ)^{1−q} = 2·4^{1−q}sℓ^{−q} = C₅sℓ^{−q} = (m−1)(A(s)/2)^q. So the right side of (3.2) is ≤ 0, and by (M2) the new value at x is ≥ y_*, i.e. the second part of (3.1) holds at j = ℓ.
Hence f(x) ≥ ½ + s − A(s) during the period, and Lemma 1 (H = ½, a = A(s)) gives f ≥ ½ + s − (3/m)^{1/q}A(s) = ½ + s′ on K′. Finally s ↦ s − A(s) is nondecreasing on (0,¼] because A′ ≤ 1; so s′ − A(s′) ≤ s − A(s), and (3.1) holds with s′. ∎

**3.3. End of the proof.** f₀ satisfies (3.1) with s_0 = ¼. Let s_{k+1} := s_k − (3/m)^{1/q}A(s_k). By Lemma 3, for every sequence of updates max_V|f_t − h| ≥ s_k for t ≤ kP (apply it to blocks of at most P updates; note that s_k is decreasing). Here

  s_k − s_{k+1} = C₅^{1/q}·3^{1/q}·2·s_k^{1/q}/(m^{1/q}(m−1)^{1/q}ℓ) ≤ ν s_k^{1/q}, ν := C₆n^{−1−2/q},

and s_{k+1} ≥ ½s_k > 0 for n ≥ n_p, because (3/m)^{1/q}A(s_k) ≤ A(s_k)/2 ≤ s_k/4. The function s ↦ s^{−σ} is convex and decreasing, so with σ + 1 = 1/q

  s_{k+1}^{−σ} − s_k^{−σ} ≤ σs_{k+1}^{−σ−1}(s_k − s_{k+1}) ≤ σ2^{1/q}s_k^{−1/q}·νs_k^{1/q} = C₇ν, C₇ := σ2^{1/q}.

Hence s_k^{−σ} ≤ 4^σ + C₇νk. Let ε ∈ (0,1/8], τ := τ_p(ε) < ∞, k := ⌈τ/P⌉. Then s_k ≤ max_V|f_τ − h| ≤ ε, so ε^{−σ} ≤ 4^σ + C₇νk. Since 4^σ = 2^{−σ}8^σ ≤ 2^{−σ}ε^{−σ}, we get C₇νk ≥ (1 − 2^{−σ})ε^{−σ}, that is k ≥ c n^{1+2/q}ε^{−σ}, c = c(p) > 0. For n ≥ n_p the right side is ≥ 2 (as ε^{−σ} ≥ 1), so
τ ≥ P(k−1) ≥ Pk/2 and P ≥ m/12 ≥ n/24. Therefore

  τ_p(ε) ≥ c_p n^{2+2/q}ε^{−σ} = c_p n^{2p/(p−1)}ε^{−(2−p)/(p−1)}

for every sequence of updates. Together with 3.1 this proves Theorem 7. All conditions on n (α < 1, A ≤ s/2, A′ ≤ 1 on (0,¼], …) are uniform in ε and s because 1/q > 1. ∎

## 4. Remarks

* n = |I| is attained exactly for every n ≥ n_p, |B| = 1 for G₁ and |B| = 2 for G₂; both graphs are simple and connected.
* For 0 < ε ≤ 1/8 the graph G₂ and f₀ do not depend on ε; the dependence on ε allowed in the statement is used only to switch to G₁ for ε > 1/8 (for G₂ one has |f₀ − h| ≤ ¼).
* Comparison with the upper bounds of the main file (random updates): for 2 ≤ p ≤ 3 Theorem 8 matches Theorem 1; for 1 < p < 2 it matches the bound C_p n^{2p/(p−1)}log(1/ε) that follows from Theorem 2 for constant boundary data by rescaling (h is constant, so each halving of max|f − h| costs the same). Theorem 7 matches Theorem 2 in n and ε simultaneously.
* The proof of Theorem 8 also gives the case p ≥ 2; this is §8.2 of `blind_reconstruction_A.md`.

## 5. Numerical check

`code_blind_A/test_A2.py`: the dynamics on G₁ and G₂ was run with four kinds of orders: random; cyclic from the boundary to the clique; the reversed cyclic order; and an adaptive order that sweeps the path from the boundary to x and then always updates the clique vertex that is farthest from h.
Values of τ_p(ε)/(n^{2p/(p−1)}log(1/ε)) for G₁, ε = 1/2 and 1/16 (minimum over the four orders):

| p | n = 12 | n = 16 | n = 24 |
|---|---|---|---|
| 1.7 | 0.022, 0.022 | 0.023, 0.023 | – |
| 2 | 0.073, 0.070 | 0.070, 0.067 | 0.067, 0.065 |
| 2.5 | 0.22, 0.20 | 0.21, 0.19 | 0.19, 0.17 |
| 3 | 0.41, 0.37 | 0.39, 0.35 | 0.37, 0.33 |

Values of τ_p(ε)/(n^{2p/(p−1)}ε^{−(2−p)/(p−1)}) for G₂, ε = 1/8, 1/32, 1/128 (minimum over the four orders):

| p | n = 12 | n = 16 |
|---|---|---|
| 1.7 | 0.0065, 0.0149, 0.0194 | 0.0058, 0.0133, 0.0174 |
| 1.85 | 0.0117, 0.0308, 0.0454 | 0.0103, 0.0271, 0.0401 |

The ratios stay bounded below, as claimed; the increase as ε decreases comes from the starting level s_0 = 1/4 (the term 4^σ in §3.3). For the random order the values are about twice as large. The numbers are not used in the proofs.
