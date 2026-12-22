Curated by Paata Ivanisvili

# The separated bump theorem for every Young function, 1 < p < ∞ (N020, N021)

Problems N020 (source: Nazarov–Reznikov–Volberg, arXiv:1306.2653, §1.2) and N021 (same paper, §3). Written Monday 21 December 2026, 21:15–21:45 PT.

**Status: PROVED (complete written proof; hostile audit and blind reconstruction not yet done).**
What is proved: for 1 < p < ∞, for all Young functions Φ_1, Φ_2 with the natural integrability at infinity (for p = 2: ∫^∞dt/Φ < ∞) and nothing else (no doubling, no monotonicity of Φ(t)/(t log t), no regularity), the two separated bump conditions imply the two-weight L^p inequality for every Calderón–Zygmund operator with a Dini kernel (Theorems 1 and 2); one of the two conditions implies the weak type (p,p) inequality (Theorem 3). In particular the one-sided bump conjecture of the source is true for all Φ with (4), and the ε-restriction of its Theorem 3.1 can be removed.
What is not claimed: necessity of the conditions; dependence of the constants on Φ; Young functions A applied to u^{1/p′} that are not of the form A(t) = Φ(t^{p′}) (see 12.3); anything about the Bellman function method; priority for the idea of the proof.

**Credit.** The method is due to Y. Zhou, *The Separated Orlicz Bump Theorem in L²*, arXiv:2610.35949v2 (8 November 2026, unrefereed). He proves the theorem for p = 2 for doubling Φ_i with Φ_i(t)/(t log t) increasing (his Theorem 2.5), and his Section 8 outlines, in about one page, the argument for all Φ_i when p = 2 and the changes for 1 < p < ∞, including the key choices used below: the potential G(r) = 1−r^{−(p−1)/2}, the rule to stop when the ratio ρ has dropped below half of its last value, and the thresholds proportional to λρ^{−1/(2p′)}. What is added here: a complete and self-contained proof, in the dyadic setting, of the statements which are only outlined there; weights with zeros and Young functions vanishing near 0; the testing theorem with proof; Theorem 3. Details in Section 12.

---

## 1. Claims

> **Definitions.** Cubes are half-open cubes with sides parallel to the axes; ⟨f⟩_Q = |Q|^{−1}∫_Qf dx; u(E) = ∫_Eu dx. A *weight* is a locally integrable u: R^n → [0,∞) (zeros allowed). A *Young function* is a convex Φ: [0,∞) → [0,∞) with Φ(0) = 0, Φ ≢ 0. ‖f‖_{Φ,Q} = inf{λ > 0: ⟨Φ(|f|/λ)⟩_Q ≤ 1}, inf ∅ = ∞; 0·∞ = 0. For 1 < q < ∞, Φ ∈ (I_q) means ∫_{t_0}^∞(t/Φ(t))^{q−1}dt/t < ∞ for some t_0 > 0 with Φ(t_0) > 0. A *Calderón–Zygmund operator* T is linear and bounded on L²(R^n), with kernel K, |K(x,y)| ≤ C_K|x−y|^{−n}, |K(x,y)−K(x′,y)|+|K(y,x)−K(y,x′)| ≤ ω(|x−x′|/|x−y|)|x−y|^{−n} for |x−y| > 2|x−x′|, ω increasing, subadditive, ω(0) = 0, ‖ω‖_Dini = ∫_0^1ω(t)dt/t < ∞, Tf(x) = ∫K(x,y)f(y)dy for x ∉ supp f; T acts on L¹ through its extension L¹ → L^{1,∞}. C_T = ‖T‖_{L²→L²}+C_K+‖ω‖_Dini. 1 < p < ∞, p′ = p/(p−1).
>
> **Theorem 1 (p = 2).** Let ∫^∞dt/Φ_i(t) < ∞ (i = 1,2), K_1 = sup_Q‖u‖_{Φ_1,Q}⟨v⟩_Q < ∞, K_2 = sup_Q⟨u⟩_Q‖v‖_{Φ_2,Q} < ∞. Then ∫|T(fu)|²v ≤ C(K_1+K_2)∫|f|²u for every Calderón–Zygmund operator T and every bounded f with compact support; C depends only on n, C_T, Φ_1, Φ_2.
>
> **Theorem 2 (1 < p < ∞).** Let Φ_1 ∈ (I_p), Φ_2 ∈ (I_{p′}), K_1 = sup_Q‖u‖_{Φ_1,Q}^{p−1}⟨v⟩_Q < ∞, K_2 = sup_Q⟨u⟩_Q‖v‖_{Φ_2,Q}^{p′−1} < ∞. Then ‖T(fu)‖_{L^p(v)} ≤ C(K_1^{1/p}+K_2^{1/p′})‖f‖_{L^p(u)} for the same T and f; C depends only on n, p, C_T, Φ_1, Φ_2.
>
> **Theorem 3 (weak type).** Let Φ_2 ∈ (I_{p′}) and K_2 = sup_Q⟨u⟩_Q‖v‖_{Φ_2,Q}^{p′−1} < ∞; nothing is assumed on ‖u‖_{Φ,Q}. Then v{|T(fu)| > λ} ≤ C K_2^{p−1}λ^{−p}∫|f|^pu for all λ > 0 and the same T and f; C depends only on n, p, C_T, Φ_2.

Since (p−1)(p′−1) = 1, the condition K_2 < ∞ is equivalent to sup_Q⟨u⟩_Q^{p−1}‖v‖_{Φ_2,Q} < ∞. Theorem 1 is the case p = 2 of Theorem 2 (use (a+b)² ≤ 2a²+2b²).

## 2. Claim ledger

| Claim | Tag | Where |
|---|---|---|
| Theorem 1 | [proved], using Lerner's sparse domination theorem (refereed) | §§3–5, 7, 8 |
| Theorem 2 | [proved], same black box | §§3, 4, 6, 7, 8 |
| Theorem 3 | [proved], same black box | §§6, 7, 8 |
| Prop. 5.5 / 6.5: one-sided testing for dyadic sparse operators | [proved], no black box | §§5, 6 |
| Lemma 7.1: testing ⇒ strong and weak type for dyadic sparse operators | [proved] (known; proof included) | §7 |
| Behaviour of the constants in examples | [numerical] | §10 |

The only external theorem used is the pointwise sparse domination (8.1). Doob's maximal inequality is used as a textbook fact.

---

## 3. Preliminaries

### 3.1 Facts on Orlicz norms
Q is a cube, f, g ≥ 0 are measurable on Q, Φ is a Young function. Φ is continuous and nondecreasing, Φ(t)/t is nondecreasing on (0,∞), Φ(t) → ∞.

**(O1)** If 0 < ‖f‖_{Φ,Q} < ∞, then ⟨Φ(f/‖f‖_{Φ,Q})⟩_Q ≤ 1. (Take λ_j ↓ ‖f‖ and use monotone convergence.) If ‖f‖_{Φ,Q} = 0, then f = 0 a.e. on Q. (If f > ε on a set of measure c|Q| > 0, then ⟨Φ(f/λ)⟩_Q ≥ cΦ(ε/λ) → ∞ as λ → 0.)

**(O2)** Suppose Ψ(s) = sup_{t≥0}(st−Φ(t)) is finite for all s ≥ 0. Then Ψ is a Young function (a supremum of affine functions of s, Ψ(0) = 0, Ψ(s) ≥ s−Φ(1) > 0 for large s), and ⟨fg⟩_Q ≤ 2‖f‖_{Φ,Q}‖g‖_{Ψ,Q}. Proof: if one of the norms is 0, fg = 0 a.e. by (O1); if both are positive and finite, integrate st ≤ Φ(t)+Ψ(s) with t = f/‖f‖, s = g/‖g‖.

**(O3)** For r ≥ 1 the function A(t) = Φ(t^r) is a Young function and ‖g‖_{A,Q} = ‖g^r‖_{Φ,Q}^{1/r}.

**(O4)** Let A_Q(u) = inf_{λ>0} λ(1+⟨Φ(u/λ)⟩_Q). Then ‖u‖_{Φ,Q} ≤ A_Q(u) ≤ 2‖u‖_{Φ,Q}. Proof. Upper bound: take λ = ‖u‖ if this is in (0,∞); if ‖u‖ = 0, then u = 0 a.e. and A_Q = 0; if ‖u‖ = ∞ nothing is claimed. Lower bound: let m = ⟨Φ(u/λ)⟩_Q < ∞. If m ≤ 1, then ‖u‖ ≤ λ. If m > 1, then Φ(u/(λm)) ≤ Φ(u/λ)/m by convexity and Φ(0) = 0, so ‖u‖ ≤ λm. In both cases ‖u‖ ≤ λ(1+m).

**(O5)** If Φ(1) ≥ 1, then A_Q(u) ≥ ⟨u⟩_Q for u ∈ L¹(Q). Proof: for s = ⟨u⟩_Q/λ, Jensen gives λ(1+⟨Φ(u/λ)⟩_Q) ≥ λ(1+Φ(s)), and 1+Φ(s) ≥ s: trivial for s ≤ 1, and for s > 1, Φ(s) ≥ sΦ(1) ≥ s.

**(O6) Normalization.** Let Φ ∈ (I_q). Choose κ = κ(Φ) > 0 with Φ(κ) ≥ 1 and put Φ̃(t) = Φ(κt). Then Φ̃(1) ≥ 1, ‖f‖_{Φ̃,Q} = κ‖f‖_{Φ,Q}, and J_q(Φ̃) := ∫_1^∞(t/Φ̃(t))^{q−1}dt/t = κ^{−(q−1)}∫_κ^∞(t/Φ(t))^{q−1}dt/t < ∞ (between κ and t_0 the function Φ is ≥ min(Φ(κ),Φ(t_0)) > 0). So replacing Φ by Φ̃ multiplies the constants K_1, K_2 of the theorems by powers of κ(Φ_i) only. **From now on all Young functions satisfy Φ(1) ≥ 1, and (I_q) reads J_q(Φ) < ∞.**

**Lemma 3.1.** Let 1 < p < ∞, Φ(1) ≥ 1, J = J_p(Φ) < ∞, A(t) = Φ(t^{p′}), and let Ψ be the complementary function of A. Then Ψ is finite and ∫_1^∞Ψ(s)s^{−p−1}ds ≤ (p−1)^{−1}(1+J/p′).
*Proof.* A(t)/t = t^{p′−1}·Φ(t^{p′})/t^{p′} is nondecreasing and tends to ∞ (for t ≥ 1 it is ≥ t^{p′−1}). For s > 0 let t(s) = sup{t ≥ 0: A(t) ≤ st} < ∞. If t > t(s), then st−A(t) < 0; if t ≤ t(s), then st−A(t) ≤ s t(s). Hence Ψ(s) ≤ s t(s) < ∞. The function t(·) is nondecreasing. If 0 < τ < t(s), there is t > τ with A(t) ≤ st, so s ≥ A(t)/t ≥ A(τ)/τ. By Tonelli
 ∫_1^∞Ψ(s)s^{−p−1}ds ≤ ∫_1^∞t(s)s^{−p}ds = ∫_0^∞∫_{{s≥1, t(s)>τ}}s^{−p}ds dτ ≤ (p−1)^{−1}∫_0^∞max(1,A(τ)/τ)^{−(p−1)}dτ ≤ (p−1)^{−1}(1+∫_1^∞(τ/Φ(τ^{p′}))^{p−1}dτ).
Put w = τ^{p′}. Then τ^{p−1}dτ = (1/p′)w^{(p−1)/p′+1/p′−1}dw = (1/p′)w^{p−2}dw, because p/p′−1 = p−2. So the last integral is (1/p′)∫_1^∞w^{p−2}Φ(w)^{−(p−1)}dw = J/p′. ∎
(For p = 2: A(t) = Φ(t²), ∫_1^∞Ψ(s)s^{−3}ds ≤ 1+½∫_1^∞dw/Φ(w).)

### 3.2 An Orlicz maximal function
A *dyadic lattice* is 𝔇 = ∪_{k∈Z}𝔇_k, where 𝔇_k is a partition of R^n into half-open cubes of side 2^{−k} ("generation k") and every cube of 𝔇_k is the union of 2^n cubes of 𝔇_{k+1}, its *children*; ch(Q) is the set of children of Q. Two cubes of 𝔇 are disjoint or nested. For R ∈ 𝔇 let 𝔇(R) = {Q ∈ 𝔇: Q ⊂ R}.

**Lemma 3.2.** Let 1 < p < ∞ and let Ψ be a Young function with ∫_1^∞Ψ(s)s^{−p−1}ds < ∞. There is C = C(p,Ψ) such that for R ∈ 𝔇, h ≥ 0 on R and M_{Ψ,R}h(x) = sup{‖h‖_{Ψ,Q}: x ∈ Q ∈ 𝔇(R)}: ∫_R(M_{Ψ,R}h)^p ≤ C∫_Rh^p.
*Proof.* Choose c ∈ (0,1] with Ψ(c) ≤ ½. Let λ > 0. {M_{Ψ,R}h > λ} is the disjoint union of the maximal Q_j ∈ 𝔇(R) with ‖h‖_{Ψ,Q_j} > λ. For such a cube 1 < ⟨Ψ(h/λ)⟩_{Q_j}, so |Q_j| ≤ Ψ(c)|Q_j|+∫_{Q_j∩{h>cλ}}Ψ(h/λ), i.e. |Q_j| ≤ 2∫_{Q_j∩{h>cλ}}Ψ(h/λ). Sum over j, multiply by pλ^{p−1}, integrate in λ and substitute s = h(x)/λ:
 ∫_R(M_{Ψ,R}h)^p ≤ 2p∫_R∫_0^{h(x)/c}λ^{p−1}Ψ(h(x)/λ)dλdx = 2p(∫_c^∞Ψ(s)s^{−p−1}ds)∫_Rh^p,
and ∫_c^1Ψ(s)s^{−p−1}ds ≤ Ψ(1)c^{−p−1}. ∎

### 3.3 Sparse families
A family S ⊂ 𝔇 is called **½-sparse** if |∪{Q′ ∈ S: Q′ ⊊ Q}| ≤ ½|Q| for every Q ∈ S. Subfamilies of ½-sparse families are ½-sparse. For a finite S ⊂ 𝔇 and F ≥ 0 put 𝒜_SF = Σ_{Q∈S}⟨F⟩_Q1_Q.

**Lemma 3.3.** For every n and η ∈ (0,1) there are 2^n dyadic lattices 𝔇^t and numbers m, C depending only on n, η such that: if S is a family of cubes with pairwise disjoint measurable E_Q ⊂ Q, |E_Q| ≥ η|Q| (Q ∈ S), and S_0 ⊂ S is finite, then there are finite ½-sparse families S_{t,i} ⊂ 𝔇^t (1 ≤ i ≤ m) with Σ_{Q∈S_0}⟨F⟩_Q1_Q ≤ C Σ_{t,i}𝒜_{S_{t,i}}F for all locally integrable F ≥ 0.
*Proof.* (1) *Lattices.* In R let 𝔇^0_k = {2^{−k}([0,1)+j)} and 𝔇^{1/3}_k = {2^{−k}([0,1)+j+(−1)^k/3)}, j ∈ Z. The second is a dyadic lattice: an endpoint of generation k−1 is 2^{−k+1}(j+(−1)^{k−1}/3) = 2^{−k}((2j−(−1)^k)+(−1)^k/3), an endpoint of generation k. For t ∈ {0,1/3}^n let 𝔇^t_k consist of the products ∏I_i, I_i ∈ 𝔇^{t_i}_k. Let Q = ∏[α_i,α_i+h), and choose k with 3h ≤ 2^{−k} < 6h. An endpoint of 𝔇^0_k and one of 𝔇^{1/3}_k have distance ≥ 2^{−k}/3 ≥ h, so the open interval (α_i,α_i+h) cannot contain one of each kind; hence there is t_i such that it contains no endpoint of 𝔇^{t_i}_k, and [α_i,α_i+h) lies in one interval of 𝔇^{t_i}_k. So Q ⊂ Q* for some Q* ∈ 𝔇^t_k, ℓ(Q*) < 6ℓ(Q). Fix such a choice Q ↦ (t(Q),Q*).
(2) *Passage to Q*.* Let S*_t = {Q*: Q ∈ S_0, t(Q) = t}. For P ∈ S*_t the cubes Q with Q* = P have disjoint E_Q ⊂ P with |E_Q| ≥ η6^{−n}|P|, so there are at most 6^n/η of them. As ⟨F⟩_Q ≤ 6^n⟨F⟩_{Q*}, Σ_{S_0}⟨F⟩_Q1_Q ≤ 6^{2n}η^{−1}Σ_tΣ_{P∈S*_t}⟨F⟩_P1_P. Choosing for each P one Q with Q* = P we get disjoint sets E*_P ⊂ P, |E*_P| ≥ η6^{−n}|P|, so Σ_{P∈S*_t,P⊂P_0}|P| ≤ Λ|P_0| for every P_0 ∈ 𝔇^t, Λ = 6^n/η.
(3) *Splitting.* For P ∈ S*_t let g(P) be the number of cubes of S*_t strictly containing P. Let m = ⌈2Λ⌉ and S_{t,i} = {P ∈ S*_t: g(P) ≡ i mod m}. Fix P_0 ∈ S_{t,i} and let G_j be the union of the P ∈ S*_t with P ⊂ P_0, g(P) = g(P_0)+j. Cubes with equal g are disjoint, G_0 = P_0, and G_{j+1} ⊂ G_j: if P ⊊ P_0 has g(P) = g(P_0)+j+1, the smallest cube of S*_t strictly containing P is contained in P_0 and has g = g(P_0)+j. So (m+1)|G_m| ≤ Σ_{j=0}^m|G_j| ≤ Σ_{P⊂P_0}|P| ≤ Λ|P_0| ≤ (m/2)|P_0|, hence |G_m| ≤ ½|P_0|. The cubes of S_{t,i} strictly inside P_0 have g ≥ g(P_0)+m and lie in G_m. ∎

---

## 4. The dyadic model: what does not depend on p

**Standing assumptions of Sections 4–6.** 1 < p < ∞; Φ is a Young function with Φ(1) ≥ 1; 𝔇 is a dyadic lattice; u, v are weights with

 (4.1) ‖u‖_{Φ,Q}^{p−1}⟨v⟩_Q ≤ 1 for all Q ∈ 𝔇;

S ⊂ 𝔇 is finite and ½-sparse; R ∈ 𝔇, u(R) > 0, v(R) > 0. Write u_Q = ⟨u⟩_Q, v_Q = ⟨v⟩_Q, A_Q = A_Q(u) from (O4).

Since v_R > 0, ‖u‖_{Φ,R} < ∞ and A_R < ∞. For Q ∈ 𝔇(R) put ρ_Q = A_Q/u_Q if u_Q > 0 and ρ_Q = 1 if u_Q = 0.

**Lemma 4.1.** Let Q ∈ 𝔇(R). (a) If 𝒬 is a family of pairwise disjoint cubes of 𝔇(Q), then Σ_{Q′∈𝒬}u(Q′)ρ_{Q′} ≤ u(Q)ρ_Q. (b) 1 ≤ ρ_Q < ∞. (c) u_Q^{p−1}v_Q ≤ 2^{p−1}ρ_Q^{−(p−1)}.
*Proof.* First, u(Q′)ρ_{Q′} = |Q′|A_{Q′} for all Q′ ∈ 𝔇(R) with A_{Q′} < ∞ (if u_{Q′} = 0 both sides are 0). For λ > 0, Σ_{𝒬}|Q′|A_{Q′} ≤ Σ_{𝒬}λ(|Q′|+∫_{Q′}Φ(u/λ)) ≤ λ(|Q|+∫_QΦ(u/λ)) = |Q|λ(1+⟨Φ(u/λ)⟩_Q). The infimum over λ gives Σ|Q′|A_{Q′} ≤ |Q|A_Q. With Q = R this shows A_{Q′} < ∞ for all Q′ ∈ 𝔇(R), and then it is (a). (b) follows from (O5). (c) If u_Q > 0: u_Q^{p−1}v_Qρ_Q^{p−1} = A_Q^{p−1}v_Q ≤ 2^{p−1}‖u‖_{Φ,Q}^{p−1}v_Q ≤ 2^{p−1}. If u_Q = 0 the left side is 0. ∎

**Lemma 4.2 (potential).** Let G: [1,∞) → [0,1) be differentiable, nondecreasing and concave. For Q ∈ 𝔇(R) let e_Q = u(Q)G(ρ_Q)−Σ_{Q′∈ch(Q)}u(Q′)G(ρ_{Q′}), and for r, s ≥ 1 let d_r(s) = G(r)+G′(r)(s−r)−G(s) ≥ 0.
(a) e_Q ≥ 0 and Σ_{Q∈𝔇(R)}e_Q ≤ u(R).
(b) Let Q ∈ 𝔇(R), let 𝒬 be a family of pairwise disjoint cubes of 𝔇, all strictly contained in Q, and 𝒯 = {P ∈ 𝔇(Q): P is not contained in a cube of 𝒬}. Then Σ_{Q′∈𝒬}u(Q′)d_{ρ_Q}(ρ_{Q′}) ≤ Σ_{P∈𝒯}e_P.
*Proof.* Let k_0 be the generation of Q, N ≥ 0, and 𝒯_N = {P ∈ 𝒯: generation(P) ≤ k_0+N}. Then Q ∈ 𝒯_N, and if P ∈ 𝒯_N, P ⊂ P″ ∈ 𝔇(Q), then P″ ∈ 𝒯_N (if P″ were inside a cube of 𝒬, so would be P). Let ∂_N be the set of children of cubes of 𝒯_N which are not in 𝒯_N. For x ∈ Q the decreasing chain of the cubes of 𝔇(Q) containing x starts in 𝒯_N and leaves it exactly once; so ∂_N is a partition of Q into finitely many cubes. Moreover ∂_N contains every Q′ ∈ 𝒬 of generation ≤ k_0+N+1: its parent P is in 𝔇(Q), is not inside a cube Q″ of 𝒬 (else Q′ ⊊ Q″), so P ∈ 𝒯_N, while Q′ ∉ 𝒯. In Σ_{P∈𝒯_N}e_P every cube of 𝒯_N other than Q occurs once with a plus and once, as a child of its parent, with a minus sign. Hence
 (4.2) Σ_{P∈𝒯_N}e_P = u(Q)G(ρ_Q)−Σ_{P′∈∂_N}u(P′)G(ρ_{P′}).
With r = ρ_Q and G(s) = G(r)+G′(r)(s−r)−d_r(s), and since Σ_{∂_N}u(P′) = u(Q),
 Σ_{P′∈∂_N}u(P′)G(ρ_{P′}) = u(Q)G(r)+G′(r)(Σ_{∂_N}u(P′)ρ_{P′}−u(Q)r)−Σ_{∂_N}u(P′)d_r(ρ_{P′}) ≤ u(Q)G(r)−Σ_{∂_N}u(P′)d_r(ρ_{P′}),
because the bracket is ≤ 0 by Lemma 4.1(a) and G′(r) ≥ 0. So Σ_{𝒯_N}e_P ≥ Σ_{∂_N}u(P′)d_r(ρ_{P′}). For 𝒬 = ch(Q) we have 𝒯 = {Q}, and this is e_Q ≥ 0. Now let N → ∞ (all terms are ≥ 0) to get (b). For Q = R, 𝒬 = ∅, (4.2) gives Σ_{𝒯_N}e_P ≤ u(R)G(ρ_R) ≤ u(R), and N → ∞ gives the second part of (a). ∎

**Partial sums.** Let S_R = {Q ∈ S: Q ⊂ R, u_Q > 0}. For Q ∈ 𝔇(R) let s(Q) = Σ{u_P: P ∈ S_R, P ⊃ Q}. So s(Q′) ≥ s(Q) if Q′ ⊂ Q. On R let H = Σ_{Q∈S_R}u_Q1_Q and L = max_{Q∈S_R}u_Q1_Q (0 where no cube of S_R contains the point). For λ > 0 let
 𝒫_λ = {P ∈ S_R: s(P)−u_P ≤ λ < s(P), u_P ≤ λ/2}, E_λ = {x ∈ R: H(x) > 4λ, L(x) ≤ λ/2}.

**Lemma 4.3 (principal cubes).**
(i) The cubes of 𝒫_λ are pairwise disjoint.
(ii) For P ∈ 𝒫_λ let S^P = {Q ∈ S_R: Q ⊂ P, s(Q) ≤ 4λ}. Then P ∈ S^P. Define 𝒞_0 = {P}; for Z ∈ 𝒞_m let 𝒞(Z) be the set of maximal elements of {Q ∈ S^P: Q ⊊ Z, ρ_Q < ½ρ_Z}, and 𝒞_{m+1} = ∪_{Z∈𝒞_m}𝒞(Z); 𝒞 = 𝒞^P = ∪_m𝒞_m ("principal cubes"). For x ∈ P the principal cubes containing x form a chain P = Z_0 ⊋ Z_1 ⊋ … ⊋ Z_M with Z_m ∈ 𝒞(Z_{m−1}), and ρ_{Z_{M−j}} ≥ 2^j for 0 ≤ j ≤ M.
(iii) For Z ∈ 𝒞 let S^P(Z) = {Q ∈ S^P: Q ⊂ Z, Q not contained in a cube of 𝒞(Z)} and T_Z = Σ_{Q∈S^P(Z)}u_Q1_Q. Then ρ_Q ≥ ½ρ_Z for Q ∈ S^P(Z). If x ∈ E_λ, then x belongs to some P ∈ 𝒫_λ, and Σ_{Z∈𝒞^P, Z∋x}T_Z(x) > 5λ/2.
(iv) For Z ∈ 𝒞 let 𝒩(Z) be the set of maximal elements of {Q ∈ S_R: Q ⊊ Z, s(Q) > 4λ, Q not contained in a cube of 𝒞(Z)}. Then 𝒞(Z)∪𝒩(Z) is a family of pairwise disjoint cubes strictly contained in Z. Let 𝒯(Z) = {Q ∈ 𝔇(Z): Q not contained in a cube of 𝒞(Z)∪𝒩(Z)}. Then λ < s(Q) ≤ 4λ for all Q ∈ 𝒯(Z), and the sets 𝒯(Z), Z ∈ 𝒞^P, P ∈ 𝒫_λ, are pairwise disjoint.
*Proof.* (i) If P ⊊ P′ are both in 𝒫_λ, then s(P)−u_P ≥ s(P′) > λ, a contradiction.
(ii) s(P) = (s(P)−u_P)+u_P ≤ 3λ/2, so P ∈ S^P. By induction the cubes of each 𝒞_m are pairwise disjoint, and each cube of 𝒞_{m} (m ≥ 1) lies in 𝒞(Z) for exactly one Z ∈ 𝒞_{m−1} and is strictly contained in it. No cube belongs to two different 𝒞_m, 𝒞_{m′}, m < m′: it would be strictly contained in another cube of 𝒞_m. If x lies in a cube of 𝒞_m, it lies in a cube of 𝒞_{m−1}, …, 𝒞_0. This gives the chain (finite since S is finite). ρ_{Z_m} < ½ρ_{Z_{m−1}} and ρ_{Z_M} ≥ 1 give ρ_{Z_{M−j}} ≥ 2^jρ_{Z_M} ≥ 2^j.
(iii) If Q ∈ S^P(Z), Q ⊊ Z and ρ_Q < ½ρ_Z, then Q would be contained in a cube of 𝒞(Z). So ρ_Q ≥ ½ρ_Z. Let x ∈ E_λ and let Q_1 ⊋ … ⊋ Q_l be all cubes of S_R containing x; s(Q_i) = u_{Q_1}+…+u_{Q_i}, s(Q_l) = H(x) > 4λ, all u_{Q_i} ≤ λ/2. Let i_0 be the least i with s(Q_i) > λ and P = Q_{i_0}. Then s(P)−u_P ≤ λ, u_P ≤ λ/2, so P ∈ 𝒫_λ. Let i_1 be the largest i with s(Q_i) ≤ 4λ. By s(P) ≤ 3λ/2, i_0 ≤ i_1 < l, and s(Q_{i_1}) = s(Q_{i_1+1})−u_{Q_{i_1+1}} > 4λ−λ/2. The cubes of S^P containing x are Q_{i_0}, …, Q_{i_1}, and the sum of their averages is s(Q_{i_1})−(s(P)−u_P) > 7λ/2−λ = 5λ/2. Each of them, say Q_i, belongs to S^P(Z), where Z is the smallest principal cube containing Q_i (a cube of 𝒞(Z) containing Q_i would be a smaller one), and x ∈ Z. So the sum of the T_Z(x) is at least that sum.
(iv) The cubes of 𝒞(Z) are pairwise disjoint, so are those of 𝒩(Z). Let Q_1 ∈ 𝒞(Z), Q_2 ∈ 𝒩(Z). Q_2 ⊄ Q_1 by definition, and Q_1 ⊂ Q_2 would give s(Q_1) ≥ s(Q_2) > 4λ, against Q_1 ∈ S^P. So they are disjoint. Let Q ∈ 𝒯(Z). As Q ⊂ P, s(Q) ≥ s(P) > λ. Suppose s(Q) > 4λ. Let Q̂ be the smallest cube of S_R containing Q; since Z ∈ S_R contains Q, Q̂ ⊂ Z, and s(Q̂) = s(Q) > 4λ ≥ s(Z), so Q̂ ⊊ Z. Either Q̂ is contained in a cube of 𝒞(Z), or Q̂ belongs to the set whose maximal elements form 𝒩(Z). In both cases Q is contained in a cube of 𝒞(Z)∪𝒩(Z), a contradiction. Disjointness: for different P ∈ 𝒫_λ the cubes of 𝒯(Z) lie in disjoint cubes P. For Z ≠ Z′ in 𝒞^P with Z∩Z′ = ∅ it is trivial. If Z′ ⊊ Z, then by (ii), applied to a point of Z′, Z′ is contained in a cube of 𝒞(Z), so no cube inside Z′ is in 𝒯(Z). ∎

---

## 5. One-sided testing for p = 2

Assumptions of Section 4 with p = 2, and J = ∫_1^∞dt/Φ(t) < ∞. So u_Qv_Q ≤ 2/ρ_Q for Q ∈ 𝔇(R).

**Lemma 5.1 (Carleson property).** Σ_{Q∈S_R}u(Q)/ρ_Q ≤ C_2u(R), C_2 = C_2(Φ).
*Proof.* Let A(t) = Φ(t²) and Ψ its complementary function; by Lemma 3.1 (p = 2) Ψ is finite and ∫_1^∞Ψ(s)s^{−3}ds < ∞. By (O2), (O3), u_Q = ⟨u^{1/2}u^{1/2}⟩_Q ≤ 2‖u^{1/2}‖_{A,Q}‖u^{1/2}‖_{Ψ,Q} = 2‖u‖_{Φ,Q}^{1/2}‖u^{1/2}‖_{Ψ,Q}. For Q ∈ S_R, ‖u‖_{Φ,Q} > 0, so
 u(Q)/ρ_Q = |Q|u_Q²/A_Q ≤ |Q|u_Q²/‖u‖_{Φ,Q} ≤ 4|Q|‖u^{1/2}‖²_{Ψ,Q}.
Let E_Q = Q∖∪{Q′ ∈ S_R: Q′ ⊊ Q}; these sets are disjoint and |E_Q| ≥ ½|Q|. With h = u^{1/2}1_R, |Q|‖u^{1/2}‖²_{Ψ,Q} ≤ 2∫_{E_Q}(M_{Ψ,R}h)². Sum over Q and use Lemma 3.2 with p = 2: Σu(Q)/ρ_Q ≤ 8∫_R(M_{Ψ,R}h)² ≤ C_2∫_Ru. ∎

**Lemma 5.2 (gain).** Let G(r) = 1−r^{−1/2}. For r ≥ 1 and 1 ≤ s < r/2, d_r(s) ≥ c_*s^{−1/2} with c_* = 1−(5/4)2^{−1/2} > 0. Consequently, for Z ∈ 𝒞^P, P ∈ 𝒫_λ: Σ_{Z′∈𝒞(Z)}u(Z′)ρ_{Z′}^{−1/2} ≤ c_*^{−1}Σ_{Q∈𝒯(Z)}e_Q.
*Proof.* G is increasing and concave on [1,∞) with values in [0,1), G′(r) = ½r^{−3/2}. With θ = s/r ∈ (0,½), d_r(s) = s^{−1/2}−r^{−1/2}−½r^{−1/2}(1−θ) = s^{−1/2}[1−(3/2)θ^{1/2}+½θ^{3/2}]. The bracket has the derivative −¾θ^{−1/2}+¾θ^{1/2} < 0, so it is at least its value at θ = ½, which is 1−2^{−1/2}(3/2−1/4) = c_*; and 2^{1/2} > 5/4. The second statement is Lemma 4.2(b) for the cube Z and 𝒬 = 𝒞(Z)∪𝒩(Z), whose tree is 𝒯(Z): drop the terms with Q′ ∈ 𝒩(Z), which are ≥ 0, and use 1 ≤ ρ_{Z′} < ½ρ_Z for Z′ ∈ 𝒞(Z). ∎

**Lemma 5.3 (weak estimate).** Let Z ∈ 𝔇(R), let S′ ⊂ S_R consist of cubes contained in Z, and let u_Qv_Q ≤ q for all Q ∈ S′. Then v{Σ_{Q∈S′}u_Q1_Q > t} ≤ C_3 q t^{−2}u(Z) for all t > 0, C_3 = 288.
*Proof.* Let h = t/12. *Large averages.* Let Q_i be the maximal cubes of S′ with u_Q > h. v(Q_i) = |Q_i|v_{Q_i} ≤ q|Q_i|/u_{Q_i} = q u(Q_i)/u_{Q_i}² ≤ q h^{−2}u(Q_i), so v(∪Q_i) ≤ q h^{−2}u(Z). *Small averages.* For m ≥ 0 let S′_m = {Q ∈ S′: 2^{−m−1}h < u_Q ≤ 2^{−m}h} and N_m = Σ_{Q∈S′_m}1_Q. Let 𝒬^1 be the maximal cubes of S′_m, and 𝒬^{k+1} the maximal cubes among the cubes of S′_m strictly contained in a cube of 𝒬^k. Then {N_m ≥ k} = ∪𝒬^k, and by sparseness Σ_{𝒬^{k+1}}|Q| ≤ ½Σ_{𝒬^k}|Q|. For Q ∈ S′_m, v(Q) ≤ q|Q|/u_Q ≤ q2^{m+1}h^{−1}|Q| and |Q| = u(Q)/u_Q ≤ 2^{m+1}h^{−1}u(Q). So v{N_m ≥ k} ≤ q2^{m+1}h^{−1}2^{1−k}Σ_{𝒬^1}|Q| ≤ q h^{−2}2^{2m+3−k}u(Z). For k = 3m+4 this is q h^{−2}2^{−m−1}u(Z), and the sum over m ≥ 0 is q h^{−2}u(Z). Outside ∪Q_i and all sets {N_m ≥ 3m+4} every cube of S′ containing the point belongs to some S′_m, and the sum is ≤ Σ_m2^{−m}h(3m+3) = 12h = t. So the measure is at most 2q h^{−2}u(Z) = 288q t^{−2}u(Z). ∎

**Proposition 5.4 (good-λ inequality).** For all λ > 0, with an absolute constant C_4,
 λ²v(E_λ) ≤ C_4[Σ_{P∈𝒫_λ}u(P)/ρ_P + Σ{e_Q: Q ∈ 𝔇(R), λ < s(Q) ≤ 4λ}].
*Proof.* Let P ∈ 𝒫_λ and Z ∈ 𝒞^P. For Q ∈ S^P(Z), u_Qv_Q ≤ 2/ρ_Q ≤ 4/ρ_Z by Lemma 4.3(iii). By Lemma 5.3, v{T_Z > t} ≤ 4C_3t^{−2}u(Z)/ρ_Z. Choose the thresholds t_P = λ/2 and t_Z = c_0λρ_Z^{−1/4} for Z ∈ 𝒞^P∖{P}, c_0 = 1−2^{−1/4}. Let x ∈ E_λ∩P; P is then the cube of Lemma 4.3(iii), because the cubes of 𝒫_λ are disjoint. If T_Z(x) ≤ t_Z for all principal Z ∋ x, then by Lemma 4.3(ii) Σ_ZT_Z(x) ≤ λ/2+c_0λΣ_{j≥0}2^{−j/4} = 3λ/2 < 5λ/2, a contradiction. So E_λ∩P ⊂ ∪_Z{T_Z > t_Z} and
 λ²v(E_λ∩P) ≤ 4C_3[4u(P)/ρ_P+c_0^{−2}Σ_{Z∈𝒞^P∖{P}}ρ_Z^{1/2}u(Z)/ρ_Z] = 4C_3[4u(P)/ρ_P+c_0^{−2}Σ_{Z∈𝒞^P}Σ_{Z′∈𝒞(Z)}u(Z′)ρ_{Z′}^{−1/2}].
By Lemma 5.2 the double sum is ≤ c_*^{−1}Σ_{Z∈𝒞^P}Σ_{Q∈𝒯(Z)}e_Q. Sum over P ∈ 𝒫_λ: these cubes cover E_λ, and by Lemma 4.3(iv) all the sets 𝒯(Z) are disjoint and contain only cubes with λ < s(Q) ≤ 4λ. C_4 = 4C_3max(4,c_0^{−2}c_*^{−1}). ∎

**Proposition 5.5 (one-sided testing, p = 2).** ∫_RH²v ≤ C_1u(R) with C_1 = C_1(Φ).
*Proof.* *(1)* For P ∈ S_R, P ∈ 𝒫_λ implies s(P)−u_P ≤ λ < s(P) and λ ≥ 2u_P; so λ runs through a set of length ≤ u_P in [2u_P,∞) and ∫_0^∞1{P∈𝒫_λ}dλ/λ ≤ ½. For Q ∈ 𝔇(R) with s(Q) > 0, ∫_0^∞1{λ<s(Q)≤4λ}dλ/λ = log 4 < 2. So Proposition 5.4, Lemma 5.1 and Lemma 4.2(a) give ∫_0^∞λv(E_λ)dλ ≤ C_4(½C_2+2)u(R).
*(2)* ∫_RL²v ≤ Σ_{Q∈S_R}u_Q²v(Q) = Σu(Q)u_Qv_Q ≤ 2Σu(Q)/ρ_Q ≤ 2C_2u(R).
*(3)* {H > 4λ} ⊂ E_λ∪{L > λ/2}, so ∫_RH²v = 32∫_0^∞λv{H > 4λ}dλ ≤ 32∫_0^∞λv(E_λ)dλ+32∫_0^∞λv{L > λ/2}dλ, and the last integral is 2∫_RL²v. Hence ∫_RH²v ≤ [32C_4(½C_2+2)+128C_2]u(R). ∎

There is no absorption and no a priori finiteness in this argument. Order of the choices: Φ determines Ψ, c (Lemma 3.2) and C_2; c_*, C_3, c_0, C_4 are absolute; then C_1.

---

## 6. One-sided testing for 1 < p < ∞

Assumptions of Section 4, and J_p(Φ) < ∞. So u_Q^{p−1}v_Q ≤ 2^{p−1}ρ_Q^{−(p−1)} for Q ∈ 𝔇(R). Put

 a = (p−1)/2, b = a/p = 1/(2p′); so p−1 = 2a and bp−(p−1) = −a.

**Lemma 6.1.** Σ_{Q∈S_R}u(Q)ρ_Q^{−(p−1)} ≤ C_2u(R), C_2 = C_2(p,Φ).
*Proof.* Let A(t) = Φ(t^{p′}) and Ψ its complementary function; by Lemma 3.1 Ψ is finite and ∫_1^∞Ψ(s)s^{−p−1}ds < ∞. By (O2), (O3), u_Q = ⟨u^{1/p}u^{1/p′}⟩_Q ≤ 2‖u^{1/p}‖_{Ψ,Q}‖u^{1/p′}‖_{A,Q} = 2‖u^{1/p}‖_{Ψ,Q}‖u‖_{Φ,Q}^{1/p′}. Raise to the power p and use p/p′ = p−1: u_Q^p ≤ 2^p‖u^{1/p}‖_{Ψ,Q}^p‖u‖_{Φ,Q}^{p−1}. Hence for Q ∈ S_R
 u(Q)ρ_Q^{−(p−1)} = |Q|u_Q^p/A_Q^{p−1} ≤ |Q|u_Q^p/‖u‖_{Φ,Q}^{p−1} ≤ 2^p|Q|‖u^{1/p}‖_{Ψ,Q}^p ≤ 2^{p+1}∫_{E_Q}(M_{Ψ,R}(u^{1/p}1_R))^p,
with E_Q as in Lemma 5.1. Sum and apply Lemma 3.2 with this p to h = u^{1/p}1_R, h^p = u1_R. ∎

**Lemma 6.2.** Let G(r) = 1−r^{−a}. For r ≥ 1 and 1 ≤ s < r/2, d_r(s) ≥ c_*s^{−a} with c_* = 1−2^{−a}(1+a/2) > 0. Consequently Σ_{Z′∈𝒞(Z)}u(Z′)ρ_{Z′}^{−a} ≤ c_*^{−1}Σ_{Q∈𝒯(Z)}e_Q for Z ∈ 𝒞^P, P ∈ 𝒫_λ (e_Q formed with this G).
*Proof.* G′(r) = ar^{−a−1} > 0 is decreasing, 0 ≤ G < 1. With θ = s/r ∈ (0,½): d_r(s) = s^{−a}−r^{−a}−ar^{−a}(1−θ) = s^{−a}[1−(1+a)θ^a+aθ^{a+1}]. The bracket has the derivative −a(1+a)θ^{a−1}(1−θ) < 0, so it is at least its value at θ = ½: 1−2^{−a}(1+a−a/2) = c_*. Positivity: 2^a = e^{a log 2} ≥ 1+a log 2 > 1+a/2. The second statement follows from Lemma 4.2(b) exactly as in Lemma 5.2 (Lemma 4.2 holds for every G as described there, and the definition of 𝒞(Z) uses the same rule ρ_{Z′} < ½ρ_Z). ∎

**Lemma 6.3.** Let Z ∈ 𝔇(R), let S′ ⊂ S_R consist of cubes contained in Z, and let u_Q^{p−1}v_Q ≤ q for all Q ∈ S′. Then v{Σ_{Q∈S′}u_Q1_Q > t} ≤ C_3 q t^{−p}u(Z) for all t > 0, C_3 = 3(4(p+1))^p.
*Proof.* Let h = t/(4(p+1)). *Large averages.* For the maximal cubes Q_i of S′ with u_Q > h: v(Q_i) ≤ q|Q_i|u_{Q_i}^{−(p−1)} = q u(Q_i)u_{Q_i}^{−p} ≤ q h^{−p}u(Q_i); so v(∪Q_i) ≤ q h^{−p}u(Z). *Small averages.* Define S′_m, N_m, 𝒬^k (for fixed m) as in Lemma 5.3. For Q ∈ S′_m, v(Q) ≤ q|Q|u_Q^{−(p−1)} ≤ q(2^{m+1}/h)^{p−1}|Q| and |Q| ≤ (2^{m+1}/h)u(Q). So v{N_m ≥ k} = Σ_{𝒬^k}v(Q) ≤ q(2^{m+1}/h)^{p−1}2^{1−k}Σ_{𝒬^1}|Q| ≤ q h^{−p}2^{(m+1)p+1−k}u(Z). Let k_m be the least integer ≥ (m+1)p+m+1. Then v{N_m ≥ k_m} ≤ q h^{−p}2^{−m}u(Z), and the sum over m ≥ 0 is 2q h^{−p}u(Z). Outside ∪Q_i and all {N_m ≥ k_m} the sum is ≤ Σ_m2^{−m}h(k_m−1) ≤ hΣ_m2^{−m}((m+1)p+m+1) = h(p+1)Σ_m(m+1)2^{−m} = 4(p+1)h = t. Total: 3q h^{−p}u(Z). ∎

**Proposition 6.4.** For all λ > 0, with C_4 = C_4(p),
 λ^pv(E_λ) ≤ C_4[Σ_{P∈𝒫_λ}u(P)ρ_P^{−(p−1)} + Σ{e_Q: Q ∈ 𝔇(R), λ < s(Q) ≤ 4λ}].
*Proof.* Let P ∈ 𝒫_λ, Z ∈ 𝒞^P. For Q ∈ S^P(Z), ρ_Q ≥ ½ρ_Z, so u_Q^{p−1}v_Q ≤ 2^{p−1}ρ_Q^{−(p−1)} ≤ 4^{p−1}ρ_Z^{−(p−1)}, and Lemma 6.3 gives v{T_Z > t} ≤ 4^{p−1}C_3t^{−p}u(Z)ρ_Z^{−(p−1)}. Thresholds: t_P = λ/2, and t_Z = c_0λρ_Z^{−b} for Z ∈ 𝒞^P∖{P}, c_0 = 1−2^{−b}. For x ∈ E_λ∩P with T_Z(x) ≤ t_Z for all principal Z ∋ x we would get Σ_ZT_Z(x) ≤ λ/2+c_0λΣ_{j≥0}2^{−jb} = 3λ/2 < 5λ/2, against Lemma 4.3(iii). So E_λ∩P ⊂ ∪_Z{T_Z > t_Z}, and since λ^pt_Z^{−p}ρ_Z^{−(p−1)} = c_0^{−p}ρ_Z^{bp−(p−1)} = c_0^{−p}ρ_Z^{−a},
 λ^pv(E_λ∩P) ≤ 4^{p−1}C_3[2^pu(P)ρ_P^{−(p−1)}+c_0^{−p}Σ_{Z∈𝒞^P}Σ_{Z′∈𝒞(Z)}u(Z′)ρ_{Z′}^{−a}] ≤ 4^{p−1}C_3[2^pu(P)ρ_P^{−(p−1)}+c_0^{−p}c_*^{−1}Σ_{Z∈𝒞^P}Σ_{Q∈𝒯(Z)}e_Q]
by Lemma 6.2. Sum over P ∈ 𝒫_λ and use Lemma 4.3(iv). C_4 = 4^{p−1}C_3max(2^p,c_0^{−p}c_*^{−1}). ∎

**Proposition 6.5 (one-sided testing).** Under the standing assumptions of Section 4 and J_p(Φ) < ∞,
 ∫_R(Σ_{Q∈S,Q⊂R}⟨u⟩_Q1_Q)^p v dx ≤ C_1u(R), C_1 = C_1(p,Φ).
This also holds (trivially) if u(R) = 0 or v(R) = 0.
*Proof.* If u(R)v(R) = 0 the left side is 0. Otherwise the integrand is H^pv. As in Proposition 5.5(1), ∫_0^∞1{P∈𝒫_λ}dλ/λ ≤ ½ and ∫_0^∞1{λ<s(Q)≤4λ}dλ/λ ≤ log 4 < 2, so Proposition 6.4, Lemma 6.1 and Lemma 4.2(a) give ∫_0^∞λ^{p−1}v(E_λ)dλ ≤ C_4(½C_2+2)u(R). Next, ∫_RL^pv ≤ Σ_{S_R}u_Q^pv(Q) = Σu(Q)u_Q^{p−1}v_Q ≤ 2^{p−1}Σu(Q)ρ_Q^{−(p−1)} ≤ 2^{p−1}C_2u(R). Finally
 ∫_RH^pv = p4^p∫_0^∞λ^{p−1}v{H > 4λ}dλ ≤ p4^p[∫_0^∞λ^{p−1}v(E_λ)dλ+∫_0^∞λ^{p−1}v{L > λ/2}dλ] and ∫_0^∞λ^{p−1}v{L > λ/2}dλ = (2^p/p)∫_RL^pv. ∎

Order of the choices: p, Φ determine Ψ, c, C_2; p determines a, b, c_*, C_3, c_0, C_4; then C_1. The dimension n does not enter C_1.

---

## 7. From testing to norm inequalities for dyadic sparse operators

**Lemma 7.1.** Let 𝔇 be a dyadic lattice, S ⊂ 𝔇 finite, u, v weights, B_1, B_2 ≥ 0.
(a) If for all R ∈ S
 (7.1) ∫_R(Σ_{Q∈S,Q⊂R}⟨u⟩_Q1_Q)^pv ≤ B_1u(R) and (7.2) ∫_R(Σ_{Q∈S,Q⊂R}⟨v⟩_Q1_Q)^{p′}u ≤ B_2v(R),
then ‖𝒜_S(fu)‖_{L^p(v)} ≤ 8pp′(B_1^{1/p}+B_2^{1/p′})‖f‖_{L^p(u)} for f ≥ 0.
(b) If (7.2) holds for all R ∈ S, then sup_{λ>0}λ^pv{𝒜_S(fu) > λ} ≤ C(p)B_2^{p−1}‖f‖^p_{L^p(u)} for f ≥ 0.
(Known: Lacey–Sawyer–Uriarte-Tuero, arXiv:0911.3437; for (a) also Treil 2015. The proof is included so that nothing depends on the form in which those theorems are stated.)

*Proof of (a).* Let f ∈ L^p(u), g ∈ L^{p′}(v), f, g ≥ 0. We estimate ∫𝒜_S(fu)gv = Σ_{Q∈S}|Q|^{−1}∫_Qfu∫_Qgv; cubes with u(Q)v(Q) = 0 contribute 0, let S′ be the set of the others. ⟨f⟩^u_Q = u(Q)^{−1}∫_Qfu, ⟨g⟩^v_Q = v(Q)^{−1}∫_Qgv.
*Stopping cubes.* 𝓕 is the smallest subfamily of S′ which contains the maximal cubes of S′ and, with each F, the set ch_𝓕(F) of the maximal Q ∈ S′ with Q ⊊ F, ⟨f⟩^u_Q > 2⟨f⟩^u_F. For Q ∈ S′ let π_𝓕(Q) be the smallest cube of 𝓕 containing Q. Then ⟨f⟩^u_Q ≤ 2⟨f⟩^u_{π_𝓕(Q)}, since otherwise Q would lie in a cube of ch_𝓕(π_𝓕(Q)). If ⟨f⟩^u_F > 0, then Σ_{F′∈ch_𝓕(F)}u(F′) ≤ Σ(2⟨f⟩^u_F)^{−1}∫_{F′}fu ≤ ½u(F); if ⟨f⟩^u_F = 0, there are no such F′. So the sets F∖∪ch_𝓕(F) are disjoint and have u-measure ≥ ½u(F), and by Doob's inequality for the maximal function with respect to u dx,
 Σ_{F∈𝓕}(⟨f⟩^u_F)^pu(F) ≤ 2∫(max_{Q∈S′}⟨f⟩^u_Q1_Q)^pu ≤ 2(p′)^p‖f‖^p_{L^p(u)}.
Define 𝓖 and π_𝓖 in the same way from g, v; then Σ_{G∈𝓖}(⟨g⟩^v_G)^{p′}v(G) ≤ 2p^{p′}‖g‖^{p′}_{L^{p′}(v)}.
*Splitting.* For Q ∈ S′ the cubes F = π_𝓕(Q), G = π_𝓖(Q) both contain Q, so G ⊂ F or F ⊊ G. *Case G ⊂ F.* Then π_𝓕(G) = F: π_𝓕(G) contains Q, so it contains F by minimality of F, and it is contained in F because G ⊂ F ∈ 𝓕. For F ∈ 𝓕 let g_F = max{⟨g⟩^v_G1_G: G ∈ 𝓖, π_𝓕(G) = F}. For the cubes Q of this case, ∫_Qfu ≤ 2⟨f⟩^u_Fu(Q) and ∫_Qgv ≤ 2⟨g⟩^v_Gv(Q) ≤ 2∫_Qg_Fv. So the sum over these Q is at most
 Σ_{F∈𝓕}4⟨f⟩^u_F∫_F(Σ_{Q∈S,Q⊂F}⟨u⟩_Q1_Q)g_Fv ≤ 4B_1^{1/p}Σ_F⟨f⟩^u_Fu(F)^{1/p}‖g_F‖_{L^{p′}(v)} ≤ 4B_1^{1/p}(Σ_F(⟨f⟩^u_F)^pu(F))^{1/p}(Σ_F‖g_F‖^{p′}_{L^{p′}(v)})^{1/p′},
by (7.1) with R = F, and Σ_F‖g_F‖^{p′}_{L^{p′}(v)} ≤ Σ_FΣ_{G:π_𝓕(G)=F}(⟨g⟩^v_G)^{p′}v(G) = Σ_{G∈𝓖}(⟨g⟩^v_G)^{p′}v(G). Altogether ≤ 4·2^{1/p}p′·2^{1/p′}p B_1^{1/p}‖f‖‖g‖ = 8pp′B_1^{1/p}‖f‖‖g‖. *Case F ⊊ G.* Then π_𝓖(F) = G by the same argument with the roles exchanged. With f_G = max{⟨f⟩^u_F1_F: F ∈ 𝓕, π_𝓖(F) = G} we have ∫_Qfu ≤ 2∫_Qf_Gu, ∫_Qgv ≤ 2⟨g⟩^v_Gv(Q), so the sum is at most Σ_G4⟨g⟩^v_G∫_G(Σ_{Q∈S,Q⊂G}⟨v⟩_Q1_Q)f_Gu ≤ 8pp′B_2^{1/p′}‖f‖‖g‖ by (7.2) with R = G and Hölder with the exponents p′, p. Duality gives (a).

*Proof of (b).* Let F = fu, f ∈ L^p(u), Ω_λ = {𝒜_SF > λ}, and for Q ∈ S let σ(Q) = Σ_{P∈S,P⊃Q}⟨F⟩_P. Ω_λ is the disjoint union of the maximal cubes R_i ∈ S with σ(R_i) > λ. Let G_i = {x ∈ R_i: 𝒜_SF(x) > 2λ}. By maximality σ(R_i)−⟨F⟩_{R_i} ≤ λ, so on G_i Σ_{Q∈S,Q⊂R_i}⟨F⟩_Q1_Q > λ. Integrate over G_i with respect to v:
 λv(G_i) ≤ Σ_{Q∈S,Q⊂R_i}⟨fu⟩_Qv(Q∩G_i) = ∫_{R_i}f(Σ_{Q∈S,Q⊂R_i}|Q|^{−1}v(Q∩G_i)1_Q)u ≤ ‖f1_{R_i}‖_{L^p(u)}(B_2v(R_i))^{1/p′}
by Hölder and (7.2). Let ε = 2^{−p−1}. If v(G_i) ≥ εv(R_i) > 0, this gives v(G_i) ≤ v(R_i) ≤ (ελ)^{−p}B_2^{p−1}‖f1_{R_i}‖^p (p/p′ = p−1). Otherwise v(G_i) ≤ εv(R_i). Since Ω_{2λ} ⊂ ∪R_i, summation gives v(Ω_{2λ}) ≤ εv(Ω_λ)+(ελ)^{−p}B_2^{p−1}‖f‖^p. For Λ > 0 let m(Λ) = sup_{0<λ≤Λ}λ^pv(Ω_λ) ≤ Λ^pv(∪S) < ∞. Then m(Λ) = sup_{λ≤Λ/2}(2λ)^pv(Ω_{2λ}) ≤ 2^pε m(Λ)+2^pε^{−p}B_2^{p−1}‖f‖^p = ½m(Λ)+2^pε^{−p}B_2^{p−1}‖f‖^p, so m(Λ) ≤ 2^{p+1}ε^{−p}B_2^{p−1}‖f‖^p for all Λ. ∎

**Proposition 7.2.** Let 𝔇 be a dyadic lattice and S ⊂ 𝔇 finite and ½-sparse.
(a) Under the hypotheses of Theorem 2, ‖𝒜_S(fu)‖_{L^p(v)} ≤ C(K_1^{1/p}+K_2^{1/p′})‖f‖_{L^p(u)}, f ≥ 0, C = C(p,Φ_1,Φ_2).
(b) Under the hypotheses of Theorem 3, v{𝒜_S(fu) > λ} ≤ C K_2^{p−1}λ^{−p}‖f‖^p_{L^p(u)}, C = C(p,Φ_2).
*Proof.* Normalize Φ_1, Φ_2 by (O6). Let K > K_1 (K = K_1 is allowed if K_1 > 0). The pair (u, v/K) satisfies (4.1) with Φ = Φ_1. Proposition 6.5 gives (7.1) for all R ∈ 𝔇 with B_1 = C_1(p,Φ_1)K, and K → K_1. For (7.2) apply Proposition 6.5 with (p, Φ, u, v) replaced by (p′, Φ_2, v, u/K), K > K_2: (4.1) becomes ‖v‖_{Φ_2,Q}^{p′−1}⟨u⟩_Q ≤ K, which holds, and J_{p′}(Φ_2) < ∞. So B_2 = C_1(p′,Φ_2)K_2. Now use Lemma 7.1. ∎

---

## 8. Proof of the theorems

**Black box (8.1).** A. K. Lerner, *On pointwise estimates involving sparse operators*, New York J. Math. 22 (2016), 341–349, Theorem 3.1 (read in arXiv:1512.07247v1): *Let T be an ω-Calderón–Zygmund operator with ω satisfying the Dini condition. Then for every compactly supported f ∈ L¹(R^n) there exists a sparse family S such that for a.e. x, |Tf(x)| ≤ c_n(‖T‖_{L²→L²}+C_K+‖ω‖_Dini)Σ_{Q∈S}⟨|f|⟩_Q1_Q(x).* There "ω-Calderón–Zygmund operator" is the class defined in Section 1, cubes are half-open, and "sparse" means: there are pairwise disjoint measurable E_Q ⊂ Q with |E_Q| ≥ η|Q|; the proof gives η = 1/(2·3^n).

*Proof of Theorem 2.* Let f be bounded with compact support. fu is integrable with compact support, so (8.1) applies to fu: |T(fu)| ≤ c_nC_TΣ_{Q∈S}⟨|f|u⟩_Q1_Q a.e. S is countable, because the sets E_Q are disjoint and have positive measure; let S_N ↑ S, S_N finite. By Lemma 3.3 (η = η_n) Σ_{Q∈S_N}⟨|f|u⟩_Q1_Q ≤ C(n)Σ_{t,i}𝒜_{S^N_{t,i}}(|f|u) with at most C(n) finite ½-sparse families S^N_{t,i} ⊂ 𝔇^t. By Proposition 7.2(a) its L^p(v) norm is ≤ C(K_1^{1/p}+K_2^{1/p′})‖f‖_{L^p(u)} with C independent of N. (The hypotheses are assumed for all cubes, in particular for those of 𝔇^t.) Let N → ∞ (monotone convergence). Since v dx ≪ dx, the a.e. inequality holds v-a.e. ∎

*Proof of Theorem 1.* Theorem 2 with p = 2. For p = 2 the reader can use Section 5 instead of Section 6. ∎

*Proof of Theorem 3.* As for Theorem 2, with Proposition 7.2(b): if g_1, …, g_l ≥ 0, l = l(n), then v{Σg_j > λ} ≤ Σ_jv{g_j > λ/l}. The bound for S_N is uniform in N, and {Σ_{S_N}… > λ} increases to {Σ_S… > λ}. ∎

---

## 9. Edge cases checked
- *Zeros of the weights; infinite norms.* If v = 0 a.e. on Q, ‖u‖_{Φ,Q} may be ∞. The proof uses A_Q only for Q ⊂ R with v(R) > 0, and then A_R < ∞ and A_Q ≤ |R|A_R/|Q| < ∞ (Lemma 4.1), also for subcubes with v(Q) = 0.
- *Cubes with u(Q) = 0:* ρ_Q = 1; they have weight u(Q) = 0 in all sums, and they are not in S_R.
- *Young functions that vanish near 0, or grow like t on long intervals:* covered by (O6); no doubling is used. Lemma 3.1 needs only that Φ(t)/t is nondecreasing.
- *Φ(0) > 0.* The source says only "convex increasing". If 0 < Φ(0) < 1, then ‖·‖_{Φ,Q} is the norm of the Young function (Φ−Φ(0))/(1−Φ(0)), which satisfies the same integrability. If Φ(0) = 1 and Φ = 1 exactly on [0,t_1], t_1 > 0, then ‖f‖_{Φ,Q} = ‖f‖_{L^∞(Q)}/t_1, which dominates a multiple of every Luxemburg norm over Q, so the theorems apply. In the remaining cases (Φ(0) = 1 < Φ(t) for t > 0, or Φ(0) > 1) the expression is ∞ for every f ≠ 0, and the hypothesis forces u = 0 a.e. or v = 0 a.e. on every cube; then the conclusions are trivial.
- *K_1 = 0 or K_2 = 0:* included by K ↓ K_1 in Proposition 7.2.
- *f complex, or of either sign:* only |f| enters after (8.1).
- *Infinite sparse families:* only finite subfamilies are used before the last limit.

## 10. Sanity checks (numerical, not used in the proof)
Scripts in `code_A/` (one process each, about one minute).
- `check_dyadic.py`: dyadic model on [0,1), 9 generations, p = 1.5, 2, 3, Φ(t) = t(1+log⁺t)^β and a convex piecewise linear Φ with slopes on [2^{2^j},2^{2^{j+1}}) for which Φ(t)/(t log t) is not monotone. Checked on random cascades: ρ ≥ 1, Lemma 4.1(a), e_Q ≥ 0, Σe_Q ≤ u(R), the Carleson constant (at most 1.5), the testing constant ∫H^pv/u(R) (at most 0.63), the weak estimate (ratio at most 3.7; proved bounds 95, 432, 12288).
- `check_goodlambda.py`: in the first test E_λ is empty for all λ (chains of at most 10 cubes), so Proposition 6.4 was tested separately: 4 children, 10 generations, families with 2 of 4 children, u almost constant on coarse and rough on fine scales, v placed where H is large. 74–98 nonempty cases for each (p,Φ); the ratio LHS/RHS in Proposition 6.4 was at most 0.02.
- By hand: for u = v = c constant, ρ_Q does not depend on Q, all e_Q are 0, the only principal cube in P is P itself, and Proposition 6.5 reduces to the exponential decay |{Σ_{Q∈S}1_Q > k}| ≤ C2^{−k} of ½-sparse families, as it should.

## 11. Match with the sheets
**N020.** Verbatim: "suppose (5) holds for all intervals (cubes), and suppose Φ satisfies integrability condition (4), then any Calderón–Zygmund operator is bounded from L²(u) into L²(v) in the sense (1)". Theorem 1 with Φ_1 = Φ_2 = Φ is this statement, for all Φ with (4). So the conjecture is true; the remark of the source that it "in full generality … might be actually wrong" is answered in the negative. The generalization in the sheet (two Young functions, 1 < p < ∞) is Theorem 2.
**N021.** Verbatim: "the last condition in the statement of the theorem is actually an important restriction. This is the restriction one would wish to get rid of. Or to prove that it is actually needed. Lately we believe that one cannot get rid of it." Answer: it can be removed, and so can all other hypotheses on Φ_0, ε and the regularity of Φ: the conclusion of Theorem 3.1 of the source holds for every Φ with (4). The conclusion of its Theorem 3.2 (weak type from one condition) also holds for every Φ with (4): Theorem 3 with p = 2.
**What stays open.** (i) Whether the *method* of the source (the Bellman function B_2) can avoid the ε-condition; the present proof is different, it uses the maximum of the summands along a branch and a good-λ comparison. (ii) Sharp dependence of the constants on Φ. (iii) The slightly more general formulation described in 12.3.

## 12. Literature, novelty and credit
**12.1 What is known.** Log bumps and some loglog bumps: Cruz-Uribe, Reznikov, Volberg, Adv. Math. 255 (2014), 706–729 (arXiv:1112.0676), Theorems 1.2, 1.3. With an ε-condition: the source, Theorems 3.1, 3.2; for p ≠ 2 Lacey, Hokkaido Math. J. 45 (2016), 223–242. Separated entropy bumps with a square: Treil, Volberg, Adv. Math. 301 (2016), 499–548. Lerner, Proc. AMS 150 (2022), 1197–1208: "This conjecture is still open". Weak type for log bumps: Cruz-Uribe, Pérez, Math. Res. Lett. 6 (1999), 417–427.
**12.2 Zhou's preprint** (arXiv:2610.35949v2; read completely in the sweep of 21 December). *Proved there:* the theorem for operators T_a given by Carleson sequences on a filtered probability space, p = 2, under doubling and monotonicity of Φ(t)/(t log t) (Theorem 2.5), through an entropy bump theorem with the first power of the penalty (Theorem 2.6); in Section 8 the analogues of Lemmas 3.2 and 5.1 for all Young functions (Propositions 8.1, 8.2). *Outlined there:* the direct Orlicz argument for all Young functions, p = 2 (half a page: G(r) = 1−r^{−1/2}, the stopping times, the thresholds), and the changes for 1 < p < ∞ (third of a page). *Not stated there:* a weak type theorem. *Provenance:* unrefereed, single author; the author discloses the use of automated tools for exploring strategies, developing arguments and writing, and takes responsibility.
So the statements of Theorems 1 and 2 (for dyadic and sparse operators, hence for all CZOs) are claimed in that preprint, with a proof in outline for general Φ and p. **The correct attribution is: theorem and method, Zhou; complete proof for all Young functions and all p, this note.** Theorem 3 is a consequence of the one-sided testing estimate (Proposition 6.5) and of a known weak-type testing argument; I found no statement of it for general Φ. It is Conjecture 2 of Cruz-Uribe–Reznikov–Volberg in the form described in 12.3.
**12.3 Relation to Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg.** They bump v^{1/p} (in the present notation) by a Young function A with complementary function in B_{p′}: ∫^∞Ā(s)s^{−p′−1}ds < ∞. If A(t)/t^p is nondecreasing for large t, this is the present setting: with h(τ) = A(τ^{1/p})/τ, nondecreasing for large τ, the function Φ(t) = ∫_0^th is (after a change near 0) a Young function with Φ(t) ≤ t h(t) = A(t^{1/p}) and Φ(t) ≥ (t/2)h(t/2) = A((t/2)^{1/p}), so ‖v‖_{Φ,Q} and ‖v^{1/p}‖^p_{A,Q} are equivalent; and Ā ∈ B_{p′} is then equivalent to Φ ∈ (I_{p′}): "⇐" is Lemma 3.1, "⇒": put T_j = 2^j, s_j = 2A(T_j)/T_j; for s ≥ s_j, Ā(s) ≥ sT_j−A(T_j) ≥ A(T_j), and s_{j+1} ≥ 2^{p−1}s_j, so ∫_{s_j}^{s_{j+1}}Ā(s)s^{−p′−1}ds ≥ c_pA(T_j)s_j^{−p′} = c′_p(T_j^p/A(T_j))^{p′−1}, and the sum over j dominates ∫^∞(t^p/A(t))^{p′−1}dt/t. All log and loglog bumps are of this kind. For Young functions A with Ā ∈ B_{p′} for which A(t)/t^p is not equivalent to a nondecreasing function the two conjectures are not covered by this note (Lemma 4.1(a) would fail). The source of N020/N021 bumps the weight itself by a convex Φ, which is exactly the setting here.
**12.4 Searches** (21 December 2026): arXiv abs:"separated bump" (5), abs:"entropy bump" OR "bump conjecture" OR "bump condition" (33), Zhou's paper for "weak"; zbMATH "separated bump conjecture" (4); web (4 queries, the last one on the weak-type conjecture for general Young functions); full texts of the papers in 12.1. Verdict: Theorems 1 and 2: KNOWN AS A CLAIM with an outline of proof (Zhou), no complete proof for general Φ found; Theorem 3: NEW AS FAR AS WE CAN TELL, but a short consequence.

## 13. Where an auditor should attack
1. Lemma 4.3(iv): the trees 𝒯(Z) contain only cubes with λ < s(Q) ≤ 4λ and are disjoint for all Z and all P ∈ 𝒫_λ. This is what makes the e_Q summable in ∫dλ/λ.
2. Lemma 4.2(b): the sign of the bracket (Lemma 4.1(a) for the partition ∂_N) and the use of G′ ≥ 0.
3. Proposition 6.4: the arithmetic bp−(p−1) = −a, and that the term Z = P is estimated by u(P)ρ_P^{−(p−1)} (Carleson) and not by e_Q.
4. Lemma 3.1 for Young functions that are not doubling.
5. Proposition 7.2: the exchange (p,Φ_1,u,v) → (p′,Φ_2,v,u).
6. The transfer to T: (8.1) for fu ∈ L¹ with compact support, and Lemma 3.3.

## 14. Proposed sheet text (LaTeX)

```latex
% N020, section "Previous results" / "Our progress"
\textbf{Solved (positively).} \emph{Theorem.} Let $1<p<\infty$ and let $\Phi_1,\Phi_2$ be Young functions with
$\int^\infty (t/\Phi_1(t))^{p-1}\frac{dt}{t}<\infty$ and $\int^\infty (t/\Phi_2(t))^{p'-1}\frac{dt}{t}<\infty$
(for $p=2$: $\int^\infty dt/\Phi_i(t)<\infty$). If
$\sup_Q\|u\|_{L^{\Phi_1}_Q}^{p-1}\langle v\rangle_Q<\infty$ and $\sup_Q\langle u\rangle_Q^{p-1}\|v\|_{L^{\Phi_2}_Q}<\infty$,
then $\|T(fu)\|_{L^p(v)}\le C\|f\|_{L^p(u)}$ for every Calder\'on--Zygmund operator $T$. The second condition alone gives
$\|T(fu)\|_{L^{p,\infty}(v)}\le C\|f\|_{L^p(u)}$. No doubling or regularity of $\Phi_i$ is needed.
\emph{Credit.} The theorem and the method (principal cubes, a concave potential of the ratio
$\rho_Q=\|u\|_{L^{\Phi}_Q}/\langle u\rangle_Q$, a good-$\lambda$ inequality) are due to Y.~Zhou \cite{Zh}, who proves the case $p=2$ for
doubling $\Phi_i$ with $\Phi_i(t)/(t\log t)$ increasing and outlines the general case; a complete proof for all Young functions and all $p$,
and the weak-type statement, are in this project (\texttt{targets/separated-bumps}).
\emph{Idea.} By sparse domination and Sawyer-type testing it suffices to bound $\int_R(\sum_{Q\in S,\,Q\subset R}\langle u\rangle_Q\mathbf 1_Q)^pv$
by $C\,u(R)$. The numbers $\rho_Q$ form a supermartingale with respect to $u\,dx$; between two levels $\lambda$ and $4\lambda$ of the partial sums one
stops when $\rho$ has dropped by a factor $2$, and each drop is paid for by the decrease of $\int(1-\rho^{-(p-1)/2})\,u$, which is summable over all levels.

% N021
\textbf{Answer: the restriction can be removed.} The conclusion of Theorem~3.1 (and of Theorem~3.2) of the source holds for every
convex increasing $\Phi$ with $\int_1^\infty dt/\Phi(t)<\infty$; see N020.
```
Bibliography: [Zh] Y. Zhou, *The Separated Orlicz Bump Theorem in L²*, arXiv:2610.35949v2 (2026), preprint.

## 15. Errata after the audit (21 December 2026; wording, credits and references; no proof is changed)

The hostile audit (`audit_hostile_A.md`, 23:44 PT) and the blind reconstruction of level 1 (`blind_reconstruction_A.md`, 23:13 PT) found Theorems 1-3 correct as stated, with complete proofs. The following texts replace or complete the places named in them.

**F1 (Header, "What is added here", and 12.2).** Weights with zeros and Young functions vanishing near 0 are not an addition: Zhou sets ρ_n = 1 where u_n = 0 (his Section 3), and his Section 8 treats every finite Young function normalized by Φ(1) = 1. Read: "What is added here: a complete proof, in the dyadic setting, of what is only outlined there (all Φ for p = 2; 1 < p < ∞); cubes on which ‖u‖_{Φ,Q} = ∞; the testing theorem for all p with proof; Theorem 3."

**F2 (12.1).** Cruz-Uribe-Reznikov-Volberg: log bumps are Theorems 1.2 (strong type) and 1.3 (weak type); loglog bumps with sufficiently large exponent are Theorems 1.4 and 1.5 (numbering of arXiv:1112.0676); by their Remark 4, for p = 2 this is Φ(t) = t log t (loglog t)^{1+δ} with δ > 1.

**F3 (12.1, 12.4: literature to be added).** K. Li, Collect. Math. 68 (2017), 129-144 (arXiv:1511.07250), Conjecture 5.1: a strengthening of the separated bump conjecture. Y. Wu, arXiv:2612.24322 (15 December 2026, unrefereed): this strengthening is false; the paper quotes Zhou. X. Cen, arXiv:2611.22097 (17 November 2026, unrefereed): quotes and uses Zhou's Theorem 2.6. S. Kakaroumpas, Trans. Amer. Math. Soc. 375 (2022), 3003-3037.

**F4 (Section 14).** The proposed text is replaced by the text on the sheets N020 and N021.

**F5 (Section 11, "What stays open", (i)).** Whether the Bellman function scheme of the source can avoid the ε-condition is problem N022, and it is settled in this project: a function B with the properties (27) of the source does not exist (`targets/bellman-bump/AUDIT.md`).

**Optional remark (Section 9).** The case 0 < Φ(0) < 1 is the case Φ(0) < 1: the same formula works for negative values of Φ(0).

**Complement (blind reconstruction, Lemma B and Section 2.5; read line by line by the author of the audit).** There is a shorter proof of Proposition 6.5 without the good-λ inequality and without the potential G: with the superadditivity of Lemma 4.1(a), the cubes Q on which ρ_Q has dropped by a factor 2 below its value on their principal cube form, for each fixed level of ⟨u⟩_Q^{p−1}⟨v⟩_Q, a family with a Carleson packing with respect to u dx and an absolute constant. This is the proof on the sheet N020.

**F6 (credit; added 22 December 2026, 01:00 PT).** The words "first complete proof" (Header, 12.2, and F1 above in substance) are wrong. M. Pavlov, *Entropy Packing and the Separated Orlicz Bump Conjecture*, Zenodo, version 1.0, public since 20 December 2026 (DOI 10.5281/zenodo.25449018, unrefereed), Theorem 1.1, contains a complete proof of Theorems 1 and 2 of this file, for all Young functions (also those of Cruz-Uribe-Reznikov-Volberg that are not of the form Φ(t^{p'})), one day before this file was finished. The preprint was not known when this file was written. Theorem 3 (weak type from one condition) is not in it. Section 11, open points: Conjecture 1 of Cruz-Uribe-Reznikov-Volberg for general Young functions is settled by that preprint.
