Curated by Paata Ivanisvili

# Hostile audit A2 of `constructor_A2.md` (N134; flow for the cost, inequality (Z′), one atom)

Audited file: `targets/semi-one-sided-5/constructor_A2.md`, md5 `a0df0bdf77ca7076fa0b05fe0dec267e` (unchanged during the audit).
Rules: `/tmp/work/RULES_AUDIT2.md`. Started 10:49 PT, first version 11:16 PT, final version 11:29 PT, 22 December 2026. No `blind_*` file of part A2 was opened. Own code and outputs: `code_audit_A2/`. Notation as in the file; "audit A" is `audit_hostile_A.md`.

## 1. Verdicts

| claim | verdict |
|---|---|
| Proposition 5 (a), (b), (c) | **VALID** |
| Corollary 5.1 (one atom; conditional on Lemma P) | **VALID** |
| Proposition 6, ray version and path version, as implications | **VALID, but the ray version is EMPTY: its hypothesis (Z′) is FALSE**, for every mass M > 0 and already for one-element sets K (Section 2) |
| Section 7 (L2), "a weaker bound with constants is enough" | correct as an implication, but no bound of this form holds for all measures (Proposition B below) |
| Section 5, counterexamples 1–4 | confirmed (`checks_A2.py`, 40 digits) |
| Lemma P | open; not refuted; I can prove it for K = {1,…,n−1,k} (Section 6; mine, needs a second reader) |
| Conjecture X, N134 | open; not affected by Section 2 |

A correction to my own audit A (Proposition 4″) is in Section 5.

## 2. Inequality (Z′) is false

(Z′): ∫|v|²dμ̄ ≤ Λ(M,|K|)² for all probability measures μ̄, all M and K, where v = v_{Mμ̄,K}. For |K| = 1, Λ(M,1) = 1+2M.

**Counterexample** (`Zprime_is_false.py`; explicit rational data, ball arithmetic, everything computed from the definitions). K = {600}, M = 4; μ̄ has the mass 1/10 at 1 and 587 more atoms e^{it_j}, where 600t_j + 0.35·cot(t_j/2) = 2πj (rounded to 7 decimals of t_j/2π), with nearly equal masses. Then

    ∫|v|²dμ̄ = 90.0627960657…  >  81 = Λ(4,1)²,    cost² = 44.795… < 65 = D(4,1)².

A second one: K = {300}, M = 3.7, mass 0.0676 at 1: 71.2352… > 70.56. By local optimization I also found K = {200}, M = 8.58, 190 atoms, ratio e^{0.0298}; for k ≤ 150 I found none (short searches, no claim).

*Why the search in the file missed it.* It used at most 7 atoms and mostly small positions. The effect needs about k atoms close to the k-th roots of unity and one heavier atom.

**Mechanism.** Let K = {k}, d_i = δ̂(i), Γ² = Σ_{i<k}|d_i|². Then cost² = 1+|d_k|²/Γ², and by the first variation formula ∫|v|²dμ̄ = cost² + ½∂_M cost². Near the equality case (equal masses at the k-th roots of unity) there are measures with cost² not far below D² for which the numbers d_i with i slightly below k form a vector that is small in ℓ², but concentrated, as a function on the circle, at the heavy atom. The heavy atom damps this vector fast when M grows. So Γ² drops fast and the cost makes a steep step, still below D.

**Proposition B (mine).** *Let M > 0. Then sup ∫|v_{Mμ̄,{k}}|²dμ̄ over all k ≥ 1 and all probability measures μ̄ (even with smooth densities) is +∞.* So no inequality ∫|v|²dμ̄ ≤ Λ̃(M,|K|)² with a finite function Λ̃ holds for all measures.

*Proof. Step 1 (the limit k → ∞).* Let a > 0 and ψ be smooth on 𝕋, ∫a dm = 1, |ψ| = 1. Let μ̄_k have the density a·(1+Re(ζ^kψ)), divided by its integral 1+O(k^{−∞}). Its Fourier coefficients are c_q = â(q) + ½(aψ)^(q−k) + O(k^{−∞}), uniformly for 0 ≤ q ≤ k. Write δ_{Ma} for the function δ of the measure a·M dm and X = X_M = δ_{Ma}·aψ. As the coefficients of a, aψ and δ_{Ma} decrease faster than any power, expanding exp(−2MΣc_qz^q) gives, uniformly for i ≤ k and locally uniformly in M (also after differentiation in M),

    d_i = δ̂_{Ma}(i) − M·X̂(i−k) + O(k^{−∞}).

So d_k → −Mu with u = X̂(0), and Γ² → W := E+M²‖p‖² with E = ‖δ_{Ma}‖² = ∫e^{2M(1−a)}dm and p = P_−X (the part of X with negative frequencies). Hence ∫|v|²dμ̄_k → 1+R+½R′, where R(M) = M²|u|²/W and R′ is the derivative in M for fixed a and ψ.

*Step 2 (the derivative).* Let a = ½(1+P_r), P_r the Poisson kernel at r ∈ (0,1), and H = 2Σ_{q≥1}â(q)z^q = Σ_{q≥1}r^qz^q, so Re H = a−1 on 𝕋 and ∂_Mδ_{Ma} = −Hδ_{Ma}. Then ∂_MX = −HX, u′ = −∫HX dm = −S, S := Σ_{q≥1}r^qX̂(−q), and p′ = −P_−(Hp), because H(X−p) has no negative frequencies. With Q := ∫P_r|p|²dm this gives (‖p‖²)′ = −2∫(a−1)|p|²dm = −(Q−‖p‖²), and

    R′/(2R) = 1/M + Re(u′/u) + (M²(Q−‖p‖²) − 2M‖p‖² − E′)/(2W).

Since a ≥ ½, E and E′ are at most e^M; |X| = |δ_{Ma}|a = ae^{M(1−a)} is bounded by a constant C(M); and |S|² = |∫P_rp dm|² ≤ Q. So if |u| ≥ c > 0, then R ≥ c_1 > 0 and R′/(2R) ≥ c_2Q − C_2Q^{1/2} − C_2, with positive constants that depend only on M and c. It remains to make Q large.

*Step 3 (choice of ψ).* Let φ_0 be a smooth odd function of t ∈ (−π,π), with values in [0,π/2] for t > 0, equal to π/2 on [ε,1] and to 0 for t ≥ 2. For the given M let ψ = e^{iφ_0}·conj(δ_{Ma})/|δ_{Ma}|, so X = ρ_re^{iφ_0}, ρ_r = ae^{M(1−a)}, an even function of t. As r → 1, ρ_r → ½e^{M/2} a.e. and boundedly. So u → ½e^{M/2}∫cos φ_0dm ≥ c(M) > 0. Moreover S = ∫X·rζ/(1−rζ)dm and rζ/(1−rζ) = ½(P_r−1)+(i/2)P̃_r with the conjugate kernel P̃_r, |P̃_r(t)| ≤ |cot(t/2)|. By parity |S| ≥ ½|∫ρ_r sin φ_0·P̃_r dm| − C(M), and by dominated convergence the integral tends to ½e^{M/2}∫sin φ_0·cot(t/2)dm ≥ c(M)log(1/ε) − C(M). So Q ≥ |S|² is as large as we like if first ε is small and then r is close to 1. Finally choose k by Step 1. ∎

(The limit formula was compared with finite k: 1.2923 for both at k = 400, `unbounded.py`. The growth is only of the order log²(1/ε).)

**Consequences.** (i) Proposition 6 along rays has a false hypothesis, like Proposition 4 of the first report. (ii) The remark after (L2) cannot be used for all measures, for any Λ̃. (iii) (S) also fails for every M > 0, since ‖v‖ ≤ e^M for |K| = 1. (iv) For densities bounded by 1/β, in particular for the measures l·χ_E dm of Theorem 1, one has the trivial bound ∫|v|²dμ̄ ≤ ‖v‖²/β; it gives exactly the exponent A = (1−β)/β that is not enough. (v) The inequality (∗) of audit A for K = {k} is not touched: in the limit of Step 1 (with ½ replaced by any constant) its left side tends to ∫a e^{2M(1−a)}dm ≤ E, which is at most the right side. (vi) Conjecture X for K = {k} holds in this limit, because |u|² ≤ ∫a|δ_{Ma}|²dm·∫a dm ≤ E.

## 3. What can replace Proposition 6

**Proposition 6′ (only the maximizers).** *Let K be finite, n = |K| ≥ 1. If for every M > 0 at least one measure μ that maximizes cost_μ(K) among the measures of mass M satisfies max_𝕋|v_{μ,K}| ≤ Λ(M,n), then cost_μ(K) ≤ D(μ(𝕋),n) for all μ.*
*Proof.* Let c(M) be the maximum of cost² for mass M and d(M) = D(M,n)²; c is continuous and c(0) = d(0) = 1. Let Mμ̄ be a maximizer as in the hypothesis. By Proposition 3(c), (d), c(M)−c(M−h) ≤ 2h(max|v|²−c(M))+o(h) ≤ 2h(Λ²−c(M))+o(h), and d(M)−d(M−h) = 2h(Λ²−d(M))+o(h). So w = e^{2M}(c−d) has upper left derivative ≤ 0 at every M > 0; w is continuous and w(0) = 0, so w ≤ 0. ∎
(The remark that only maximizers matter is also in the working notes of the project.) If Conjecture X is true, the hypothesis is weaker than that of Proposition 4′ of audit A, and the proof is shorter. The measures of Section 2 are not maximizers, so they say nothing about it. With a function Λ̃ in place of Λ one gets c(M) ≤ e^{−2M}(1+2∫_0^Me^{2t}Λ̃(t,n)²dt); so for N134 it would be enough to have max_𝕋|v| ≤ c_0e^{Bn+AM} for maximizers, with any constants c_0, B, A (then cost ≤ √2c_0e^{Bn+AM}, and Theorem 1 applies with β < 1/(1+A)).

The path version of Proposition 6 is not refuted; no path is known for which its hypothesis can be checked.

## 4. The proofs, line by line (own derivations)

**Proposition 5(a).** ⟨φ,C_k⟩ = (φδ)^(k) = 1 if k = 0 and 0 otherwise; Σ_{i≤j}α_ie_i lies in the span of the constraint vectors C_0, C_{k_1},…,C_{k_j} and satisfies the constraints, so it is the minimizer. Correct.
**(b)** R*α = (1,0,…,0)ᵀ with X = QR; X′ = −AX; T = R′R^{−1} is upper triangular with real diagonal and Q*Q′ is skew-Hermitian; so T_{mi} = −W_{mi}−conj(W_{im}) for m < i, T_ii = −Re W_ii, and α′ = −T*α. conj(W_{mi})+W_{im} = 2∫(Re g)ē_ie_mdm = 2G_{im} for m ≠ i. Transpositions and signs are right. The passage to general measures is an identity between linear functions of μ̄^(q), |q| ≤ max K. Correct. A useful by-product: (log dist(C_{k_i}, span of the earlier ones)²)′ = 2(1−G_ii).
**(c)** |G_{im}| ≤ (G_iiG_mm)^{1/2} ≤ 1; the last zero of α_i exists because α_i(0) = 0; E_i′ = 2Σ_{m<i}E_m. Correct; α_i ≡ 0 is harmless.
**Corollary 5.1.** The rotation, δ̂(j) = L_j^{(−1)}(a), the addition formula L_k(a+u) = ΣL_{k−m}^{(−1)}(a)L_m(u), and f(1) = (Uf)(0) are correct; e_i(1) = q_i(a) up to a sign. If Lemma P holds, then also (Z′) holds for one atom, because |v(1)| ≤ Σ|α_i| ≤ Λ.
**Proposition 6.** (e^{2M}(c−d))′ ≤ 0; along a path w′ ≤ −2ν_s(𝕋)w and w(0) = 0 give w ≤ 0. Correct.

*Numerical checks* (`checks_A2.py`, 40 random cases each, 40 digits): 5(a) 10^{−37}, 5(b) 10^{−24}, e_i(1) = q_i(a) 10^{−36}, ∫|v|²dμ̄ = c+½c′ 10^{−26}. Section 5: 78.9335 > 72.7451; ∫|e_1|²dμ̄ = 1.12872; max|v|/Λ = 1.26733 (there ∫|v|²dμ̄/Λ² = 0.61).

## 5. Correction to audit A, Proposition 4″

Proposition 4″ says: if for one β there are B and η > 0 such that (W) ‖v‖ ≥ e^{B|K|} implies ∫_{𝕋∖E}|v|²dm ≥ η‖v‖² (for all μ = l·χ_E dm, |E| = β), then N134 has a positive answer. The implication is correct, but **(W) is false for every β, B, η**: it fails for K = {k} when the mass is large.

*Argument.* Let E_k = {kt+φ(t) ∈ [−πβa(t),πβa(t)] mod 2π} with a ≤ 1/β, ∫a dm = 1; then χ_{E_k}/β has the local mean a and the first harmonic γ(a) = sin(πβa)/(πβ). The limit k → ∞ is as in Step 1, with X = δ_{Ma}γ(a)ψ and 2M in place of M: cost² → 1+4M²|u|²/(E+4M²‖p‖²), and v is asymptotically 1 − (4M²u/W)·p̄ + (2Mu/W)z^k·conj(δ_{Ma}). Take an arc J with |J| < β and a = 1/β on J, so that E_k contains J. Choose X supported in 𝕋∖J with ‖p‖_{L²(𝕋∖J)}² ≤ τ‖p‖² and |u|² ≥ C‖p‖². This is possible for all τ > 0 and C: if S = χP_−χ, χ = χ_{𝕋∖J}, take X = h(S)χ with h supported in (0,τ]; the supremum of |u|²/‖p‖² over such X is ∫_{(0,τ]}t^{−1}dw(t), w the spectral measure of χ. It is infinite: otherwise X ↦ u would be bounded by ‖P_−X‖, so u = ⟨X,g⟩ with some g having only negative frequencies and g = 1 on 𝕋∖J; then 1−ḡ ∈ H² vanishes on a set of positive measure, but is 1 at the origin. For M → ∞ the density a on 𝕋∖J can be chosen with |X| = const·γ(a)e^{M(1−a)} and mean value condition ∫a dm = 1 (a tends to the constant (1−|J|/β)/(1−|J|) < 1), and then E/(M²‖p‖²) → 0. So cost² → 1+|u|²/‖p‖² ≥ 1+C, while the part of ‖v‖² outside E_k is at most 3(1+τ|u|²/‖p‖²+o(1)). For C large and τ small (W) fails. (The passage to X, a, ψ for which the limit k → ∞ is justified, by approximation with smooth functions, is standard and not written out.) *Numerically* (`W_limit.py`, limit functional, β = ½, |J| = 0.3): for M = 3000, ‖v‖ = 8.2 > e² and the part of ‖v‖² outside E is 0.45 %; for larger C it is 0.04 %.

**Corrected statement.** *Let 0 < β ≤ ½, B ≥ 0, η > 0 and 0 ≤ A′ < (1−β)/β. If for all μ = l·χ_E dm, |E| = β, and all K*

    (W′)  ‖v‖ ≥ e^{B|K|+A′μ(𝕋)}  ⟹  ∫_{𝕋∖E}|v|²dm ≥ η‖v‖²,

*then (1.1) of `constructor_A.md` holds with c_0 = 1, the same B and A = max(A′,(1−β−η)/β) < (1−β)/β, and N134 has a positive answer.* *Proof.* L(l) = log cost² satisfies L′ = 2(∫_E|v|²/‖v‖²−β) ≤ 2(1−β−η) ≤ 2Aβ whenever L ≥ 2B|K|+2A′βl. If L(l_1) > 2B|K|+2Aβl_1, let l_0 be the last point before l_1 with L ≤ 2B|K|+2Aβl; on (l_0,l_1] L′ ≤ 2Aβ, a contradiction. ∎ Conversely (1.1) implies (W′) with A′ = A and any constant larger than B+log c_0 in place of B, because then the premise never holds for K ≠ ∅. So (W′) is only a reformulation of (1.1). The numerical evidence of audit A for (W) (|K| ≤ 8, l ≤ 60) does not contradict this.

## 6. Lemma P (one atom)

*No counterexample:* 14 477 random sets with up to 8 elements ≤ 80, 0.01 ≤ a ≤ 1000 (60 digits), and 6000 more. For fixed K, |q_i(a)|² = 1−2(k_i−i)a+O(a²) as a → 0 and 1−2(k_i−i)/a+O(a^{−2}) as a → ∞, so the bound holds near both ends.

**A differential equation (mine).** Let J ⊂ {0,1,2,…} be finite, k > max J, V = span{ℓ_j : j ∈ J}, ℓ_j = L_je^{−t/2}; f_a = ℓ_k minus its projection on V in L²(a,∞); Θ(a) = ∫_a^∞f_a²dt, φ(a) = f_a(a), and h(a) = R_a(a,a), R_a the reproducing kernel of V in L²(a,∞). Then |q_k(a)|² = φ²/Θ, and h = Σ_{j∈J}|q_j(a)|². Put κ = k−h−2ah′ and Y = φ′+½φ. Then

    Θ′ = −φ²,   (aY)′ = ½aY − κφ,   and for H = Θ−φ²:   H′ = −2φY,   (aY²)′ = (a−1)Y² + κH′.      (6.1)

*Proof.* From ∫_a^∞f_aw = 0 for w ∈ V: ∂_af_a = φ(a)R_a(·,a). So Θ′ = −φ² and φ′ = f_a′(a)+hφ. In the same way ∂_aR_a(s,t) = R_a(s,a)R_a(a,t), so h′ = 2ρ+h² with ρ = ∂_sR_a(s,a)|_{s=a}. Let 𝒩f = −(tf′)′+(t/4−½)f, so 𝒩ℓ_j = jℓ_j and 𝒩f_a = kf_a+w, w ∈ V; Green's formula on (a,∞) gives w = a(f_a′(a)R_a(·,a)−φ(a)∂_sR_a(·,s)|_{s=a}). Inserting this in d/da(af_a′(a)) = (tf_a′)′(a)+aφρ gives (aφ′)′ = (h+2ah′+a/4−½−k)φ, which is the second equation; the others follow. ∎

**Proposition C (mine).** *Lemma P holds for K = {1,…,n−1,k}, k ≥ n ≥ 1. So Conjecture X holds for one atom of any mass and these K.*
*Proof.* The span of C_0,…,C_{n−1} is the space of the polynomials of degree < n. So e_i = z^i for i < n, and e_n = z^nC_m/‖C_m‖ with m = k−n (for every measure). For the atom at 1 of mass a/2 this gives |q_i(a)| = 1 for i < n and |q_n(a)|² = |C_m(1)|²/‖C_m‖² = L_m(a)²/(e^a∫_a^∞L_m(t)²e^{−t}dt). For m = 0 this is 1. For m ≥ 1 use (6.1) with J = ∅ and m in place of k: h = 0, κ = m, φ = ℓ_m, Y = L_m′(a)e^{−a/2}, Θ = ∫_a^∞ℓ_m²dt (here (6.1) is just Laguerre's equation). It gives (mH−aY²)′ = (1−a)Y². The function mH−aY² vanishes at a = 0, because Θ(0) = φ(0) = 1, and it tends to 0 as a → ∞; it increases on (0,1) and decreases on (1,∞). So mH ≥ aY² ≥ 0, that is, |q_n(a)|² = φ²/Θ ≤ 1. Corollary 5.1 gives the rest. ∎

In the same way, if {0,…,r−1} ⊂ J, then e_i for J∪{k} is z^r times the function for (J∖{0,…,r−1}) − r and k−r. So in Lemma P one may assume 0 ∉ J; the first open case is J = {m}, m ≥ 1. The condition k > max J is needed: for J = {2}, k = 1 the square of the corresponding value reaches 1.19.

*For the general case* (6.1) gives (H−aY²/κ)′ = −e^a(ae^{−a}κ)′Y²/κ². So Lemma P would follow for every J and k for which ae^{−a}κ(a) is positive and has only one turning point. In all my tests κ > 0 (except κ ≡ 0 for J∪{k} = {0,…,n}), but there can be three turning points (J = {2}, k = 3). (6.1), Proposition C and the two expansions above were checked in high precision: `lemmaP_identity.py`.

## 7. Novelty and literature

Proposition 5: a Gram–Schmidt flow; elementary; I found no source. Corollary 5.1: a reduction, new as far as I can tell. Proposition 6: a short remark. The bound of R. Zhang that the file quotes is **Lemma A.4** in the current version of arXiv:2607.10501 (13 October 2026; |q_m(1+r)| ≤ √α·L_{m−1}(−αr)); Lemma 3.3 there is a different statement.

## 8. Required fixes

- **G1.** (Z′) is false: correct the abstract, Section 1 (say that the hypothesis fails for every M > 0), the ledger, Section 6 (the searches used at most 7 atoms) and Section 7 (L2), including the remark with Λ̃. Use Proposition 6′ instead.
- **G2.** Section 8: Lemma A.4 instead of Lemma 3.3.
- **G3.** Section 5, item 4: for the measure of item 1 the ratio is 1.1287 (it equals item 2).
- **G4.** Audit A, Proposition 4″: replace (W) by (W′) (Section 5 above); it is not on the sheet.

None of them concerns Proposition 5 or Corollary 5.1.

## 9. Accepted wording for the sheet (addition to item (9))

```latex
(e) \emph{One atom.} Let $\mu$ be a point mass and $K=\{k_1<\dots<k_n\}$. For $a\ge0$ let $q_0,\dots,q_n$ be the orthonormalization of the Laguerre polynomials
$L_0,L_{k_1},\dots,L_{k_n}$ in $L^2([a,\infty),e^{-(s-a)}ds)$. If $|q_i(a)|\le1$ for all $i$ and all $a\ge0$, then the conjecture in (b) holds for $K$ and all point masses.
Numerically $|q_i(a)|\le1$ in all tested cases; a proof is missing.

(f) \emph{A limit of the method.} The derivative of $\mathrm{cost}_{M\bar\mu}(K)^2$ in the mass $M$ is not bounded by a function of $M$ and $|K|$: for every $M>0$ there are $k$
and probability measures $\bar\mu$ on $\mathbb T$ for which $\int|v_{M\bar\mu,\{k\}}|^2d\bar\mu$ is arbitrarily large. So an estimate of the cost by integration in the mass has to use special
measures, for example those with the largest cost.
```

(f) is Proposition B, mine, and needs a second reader; without it one can say: "The inequality $\int|v|^2d\bar\mu\le(\sum_{q\le n}E_q(M))^2$, which holds with equality for point masses and $K=\{1,\dots,n\}$, is false in general, already for one-element sets $K$." If Proposition C is confirmed, add to (e): "This is true for $K=\{1,\dots,n-1,k\}$." In (d) of the sheet the condition may be replaced by the weaker one of Proposition 6′, $\max_{\mathbb T}|v_{\mu,K}|\le\sum_{q\le n}E_q(M)$. The status of N134 does not change (partial).
