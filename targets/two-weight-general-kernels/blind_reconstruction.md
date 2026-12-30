Curated by Paata Ivanisvili

# Blind reconstruction N017: two-weight boundedness of truncated kernels tested on polynomials times indicators (Claims 1, 2, 3)

Started: 29 December 2026, 21:37 PT. Finished: 30 December 2026, 01:28 PT. Input: `blind_inputs/n017_blind_statements.md` (md5 af28fe5c269487dc9eff23366fca9a40), `briefs/CHECK_BRIEF.md`, `briefs/OWN_VM_RULES.md`; from 30 December, 01:06 PT, also `blind_inputs/n017_level2_hints.md`. No other file on this target was opened, and no paper on the subject.

| claim | verdict | level | where |
|---|---|---|---|
| Claim 1 | PROVED | 2 (hints 1–5 used) | Section "Claim 1" |
| Claim 2 | PROVED | 1 | Section "Claim 2" |
| Claim 3 | PROVED | 2 (it uses the proof of Claim 1; its own part without hints) | Section "Claim 3" |

**Level 2 request:** 30 December 2026, 01:06 PT. At that time Claim 2 was proved; for Claim 1 there was a complete scheme only for r = 1 with constants in place of 𝒫. Then the hints were opened.

## Claim 1 — PROVED (level 2)

### 1.0. Notation
C denotes constants that depend only on n, r, C₀ (and on the integer ρ and γ chosen in 1.3, which depend only on n). 𝒜, 𝓑, 𝓑* are assumed finite. μ_σ = tr σ, dσ = S dμ_σ, dw = W dμ_w. ⟨Tf,g⟩_w = ∬k(x,y)⟨dσ(y)f(y),dw(x)g(x)⟩.

**(1.1)** For Borel sets E, F and a measurable κ with |κ| ≤ M on F×E,
  ∬_{F×E}|κ(x,y)||⟨dσ(y)f(y),dw(x)g(x)⟩| ≤ M tr(σ(E)w(F))^{1/2}‖1_Ef‖_σ‖1_Fg‖_w,
since |⟨Sf,Wg⟩| ≤ ‖W^{1/2}S^{1/2}‖_{HS}|S^{1/2}f||W^{1/2}g|, ‖W(x)^{1/2}S(y)^{1/2}‖²_{HS} = tr(S(y)W(x)), and by Cauchy–Schwarz.
**(1.2)** If Q is a cube and E ⊂ MQ, then tr(σ(E)w(Q)) ≤ C_M𝒜²ℓ(Q)^{2n}, and the same with σ, w exchanged. (Definition of 𝒜.)
**(1.3)** N := ‖T‖ < ∞: split ℝⁿ into cubes Q of side b; k(x,y) = 0 for x ∈ Q, y ∉ 3Q; by (1.1), (1.2) |⟨Tf,g⟩| ≤ sup|k|Σ_QC𝒜bⁿ‖1_{3Q}f‖‖1_Qg‖ ≤ C sup|k|bⁿ𝒜‖f‖‖g‖.

### 1.1. Three lemmas on a dyadic tree
Q₀ is a cube, 𝒟 the set of its (half-open) dyadic subcubes, R⁺ the parent of R, ch(P) the set of children. For p ∈ 𝒫 let q_P(p) = ‖1_Pp‖_σ². Let 𝒵 = {p ∈ 𝒫: q_{Q₀}(p) = 0} and V a complement of 𝒵 in 𝒫; D = dim V ≤ D(n,r). All forms below vanish on 𝒵, so we work on V. We use the same letter for a form and its matrix.

*Trees with a boundary form.* Put G_{Q₀} = q_{Q₀} and G_R = q_R+2^{−2n}G_{R⁺}; so
  G_R = Σ_{A⊇R}(ℓ(R)/ℓ(A))^{2n}q_A > 0 on V.
Let S ∈ 𝒟, W_S = 2^{−2n}G_{S⁺} (W_{Q₀} = 0), and let h ∈ L²(1_Sσ). Put Φ_S(c) = ‖1_S(h−c)‖²+W_S(c) and Φ_R(c) = ‖1_R(h−c)‖²+2^{−2n}Φ_{R⁺}(c) for R ⊊ S (c ∈ V). The quadratic part of Φ_R is G_R. Let g_R be the minimizer of Φ_R, d_R = g_R−g_{R⁺} (R ⊊ S), and f_R the projection of h: q_R-minimizer of ‖1_R(h−c)‖², unique modulo ker q_R.

**Lemma 1.** (a) Σ_{R⊊S}G_{R⁺}(d_R) ≤ 2^{2n}‖h‖². (b) Σ_{R⊂S, gen. m}‖1_R(h−g_R)‖² ≤ ‖h‖² for every generation m. (c) For R ⊊ S and every p ∈ 𝒫: ∫_R⟨dσ(h−g_R),p⟩ = 2^{−2n}⟨G_{R⁺}d_R,p⟩.
*Proof.* Let m_P = min Φ_P, e_P = ‖1_P(h−g_P)‖². So Φ_P(c) = m_P+G_P(c−g_P). For R ∈ ch(P), m_R = Φ_R(g_R) = e_R+2^{−2n}(m_P+G_P(d_R)), and m_R ≤ Φ_R(g_P) = ‖1_R(h−g_P)‖²+2^{−2n}m_P. Sum over the children: Σ_Re_R+2^{−2n}Σ_RG_P(d_R) ≤ e_P. Iterate, starting from e_S ≤ Φ_S(g_S) ≤ Φ_S(0) = ‖h‖². (c): g_R minimizes q_R(c−f_R)+2^{−2n}G_{R⁺}(c−g_{R⁺}); so q_R(f_R−g_R) = 2^{−2n}G_{R⁺}d_R (matrices), and ∫_R⟨dσ(h−f_R),p⟩ = 0. ∎

**Lemma 2.** Let β_Q ≥ 0 (Q ⊂ S) be quadratic forms on V with B_R := Σ_{Q⊂R}β_Q ≤ KΣ_{R⊂A⊂S}(ℓ(R)/ℓ(A))^{2n+1}q_A for all R ⊂ S. Then Σ_{Q⊂S}β_Q(g_Q) ≤ CK‖h‖².
*Proof.* Let K = 1. For s ∈ [0,1] put loc_R^s(c) = ‖1_R(h−c)‖²+sB_R(c), Ψ_S^s = loc_S^s+W_S, Ψ_R^s = loc_R^s+2^{−2n}Ψ_{R⁺}^s, g_R^s the minimizer, m_R^s the minimum. As in Lemma 1, for R ∈ ch(P): loc_R^s(g_R^s)+2^{−2n}m_P^s ≤ m_R^s ≤ loc_R^s(g_P^s)+2^{−2n}m_P^s. Sum over R and use Σ_RB_R = B_P−β_P: Σ_Rloc_R^s(g_R^s) ≤ loc_P^s(g_P^s)−sβ_P(g_P^s). Iterate: sΣ_{Q⊂S}β_Q(g_Q^s) ≤ loc_S^s(g_S^s) ≤ Ψ_S^s(0) = ‖h‖².
*From s to 0.* The matrix of Ψ_R^s is G_R+s𝔅_R, 𝔅_R = Σ_{R⊂A⊂S}(ℓ(R)/ℓ(A))^{2n}B_A ≤ Σ_{A'}(ℓ(R)/ℓ(A'))^{2n}q_{A'}Σ_{A⊂A'}ℓ(A)/ℓ(A') ≤ 2G_R. And g_R^s = (G_R+s𝔅_R)^{−1}x_R with x_R independent of s. So δ(s) = det(G_R+s𝔅_R)/det G_R ∈ [1,3^D], and by Cramer's rule δ(s)g_R^s is a V-valued polynomial in s of degree < D with value g_R at s = 0. For polynomials u of degree < D and a seminorm, |u(0)|² ≤ C_D∫_{1/2}^1|u(s)|²ds. So β_R(g_R) ≤ C∫_{1/2}^1β_R(g_R^s)ds; sum over R. ∎

*The part f_R−g_R.* Let L_R = 1−G_R^{−1}q_R: V → V. Two facts. (i) q_R(L_Ru) ≤ q_R(u), because q_R^{1/2}L_R = (1−q_R^{1/2}G_R^{−1}q_R^{1/2})q_R^{1/2} and 0 ≤ q_R ≤ G_R; and L_Ru = u if q_Ru = 0. (ii) By the proof of Lemma 1(c), G_R(g_R−g_{R⁺}) = q_R(f_R−g_{R⁺}). So on the tree S, with the convention g_{S⁺} := 0,
  y_R := f_R−g_R = L_R(f_R−g_{R⁺}), R ⊂ S  (modulo ker q_R).  (1.4)
For h = 1_Sc, c ∈ V, we can take f_R = c; then y_S = L_Sc and y_R = L_Ry_{R⁺}. We denote these vectors by Π_{R,S}c. So Π_{R,S}c = Π_{R,S′}L_Sc for R ⊂ S′ ∈ ch(S).

**Lemma 3.** Let α_R (R ∈ 𝒟) be quadratic forms on V, 0 ≤ α_R ≤ Kq_R, and suppose that
  B̂_S(c) := Σ_{R⊂S}α_R(Π_{R,S}c) ≤ Kq_S(c) for all S ∈ 𝒟, c ∈ V.  (1.5)
Then for every h ∈ L²(1_{Q₀}σ), with y_R formed on the tree Q₀, Σ_{R∈𝒟}α_R(y_R) ≤ CK‖h‖².
*Proof.* Let K = 1. By the last remark, B̂_P(c) = α_P(L_Pc)+Σ_{R∈ch(P)}B̂_R(L_Pc). (1.6)
Let u_P = g_{P⁺} (u_{Q₀} = 0). For s ∈ [0,1] let E_P^s = min_{c∈V}{‖1_P(h−c)‖²+sB̂_P(c−u_P)}, attained at c_P^s; we take z_P^s := c_P^s−u_P in a fixed complement V_P of ker q_P in V; then it is unique. Put y_P^s = L_Pz_P^s. For R ∈ ch(P) we have u_R = g_P, and c′ := g_P+y_P^s is a competitor for E_R^s. Hence, by (1.6),
  Σ_{R∈ch(P)}E_R^s ≤ ‖1_P(h−c′)‖²+sΣ_RB̂_R(y_P^s) = ‖1_P(h−f_P)‖²+q_P(c′−f_P)+s[B̂_P(z_P^s)−α_P(y_P^s)].
Now c′−f_P = y_P^s−y_P = L_P(c_P^s−f_P) by (1.4) (modulo ker q_P), so q_P(c′−f_P) ≤ q_P(c_P^s−f_P) by (i). Therefore Σ_RE_R^s ≤ E_P^s−sα_P(y_P^s). Iterate from Q₀: sΣ_Pα_P(y_P^s) ≤ E_{Q₀}^s ≤ ‖h‖² (take c = 0).
*From s to 0.* z_P^s minimizes q_P(z−(f_P−u_P))+sB̂_P(z) on V_P, where q_P > 0 and B̂_P ≤ q_P. As in Lemma 2, δ(s) = det(q_P+sB̂_P)/det q_P ∈ [1,2^D] (matrices on V_P), and δ(s)z_P^s is a polynomial of degree < D in s; at s = 0 it is f_P−u_P modulo ker q_P, and L_P of it is y_P. So α_P(y_P) ≤ C∫_{1/2}^1α_P(y_P^s)ds. Sum over P. ∎

### 1.2. Kernel estimates
Let γ = 1/(8n+4). φ_J denotes a function in L²(w) that vanishes off a cube J and satisfies ∫_J⟨dwφ_J,p⟩ = 0 for all p ∈ 𝒫; then ∫_Jx^α dw(x)φ_J(x) = 0 ∈ ℂʳ for |α| ≤ n. For a set or cube R put D(J,R) = max(dist(J,R),ℓ(R)).

**Lemma 4.** Let ℓ(R) = 2^mℓ(J), m ≥ 0, dist(J,R) ≥ ℓ(J)^γℓ(R)^{1−γ}, D = D(J,R) = 2^iℓ(R) (i ≥ 0 real). For every y ∈ R there is κ̃(·,y) on J with ∫κ̃(x,y)dw(x)φ_J(x) = ∫k(x,y)dw(x)φ_J(x) and |κ̃| ≤ CD^{−n}2^{−(n+3/4)(m+i)}. Hence |⟨Tu,φ_J⟩_w| ≤ CD^{−n}2^{−(n+3/4)(m+i)}tr(σ(R)w(J))^{1/2}‖u‖_σ‖φ_J‖_w if u = 0 off R.
*Proof.* Let κ̃(x,y) = k(x,y) minus its Taylor polynomial of degree n in x at c_J. Since dist(J,R) ≥ ℓ(J), |x′−y| ≥ c|y−c_J| for x′ ∈ J, so |κ̃| ≤ Cℓ(J)^{n+1}|y−c_J|^{−2n−1}. If dist(J,R) ≥ ℓ(R), then |y−c_J| ≥ D and the bound is D^{−n}2^{−(n+1)(m+i)}. Otherwise D = ℓ(R), |y−c_J| ≥ 2^{−γm}ℓ(R), and the bound is CD^{−n}2^{−(n+1)m+γ(2n+1)m}, γ(2n+1) = ¼. The last claim is (1.1). ∎

**Lemma 5.** Let 𝒟^σ, 𝒟^w be two dyadic grids, u_R ∈ L²(σ) with u_R = 0 off R (R ∈ 𝒟^σ), φ_J as in 1.2 (J ∈ 𝒟^w), and let 𝒬 be a set of pairs (J,R) with ℓ(J) ≤ ℓ(R), dist(J,R) ≥ ℓ(J)^γℓ(R)^{1−γ}. Then Σ_𝒬|⟨Tu_R,φ_J⟩_w| ≤ C𝒜(Σ_R‖u_R‖²)^{1/2}(Σ_J‖φ_J‖²)^{1/2}.
*Proof.* Consider first the pairs with ℓ(J) = ℓ, ℓ(R) = 2^mℓ and 2^i ≤ D(J,R)/ℓ(R) < 2^{i+1}, for fixed ℓ, m, i. Put D₀ = 2^{i+m}ℓ and divide ℝⁿ into cubes B of side D₀. If c_J ∈ B, then J ⊂ 3B and R ⊂ C′B. By Lemma 4 and Cauchy–Schwarz the sum over these pairs with c_J ∈ B is at most
  CD₀^{−n}2^{−(n+3/4)(m+i)}[Σ_{J⊂3B}Σ_{R⊂C′B}tr(σ(R)w(J))]^{1/2}(Σ_{R⊂C′B}‖u_R‖²)^{1/2}(Σ_{c_J∈B}‖φ_J‖²)^{1/2},
and [...] ≤ tr(σ(C′B)w(3B)) ≤ C𝒜²D₀^{2n} by (1.2). Sum over B (the cubes C′B have bounded overlap) and over ℓ, by Cauchy–Schwarz, and then over m, i ≥ 0. ∎

**Lemma 6.** Let d_R ∈ V for R ∈ 𝒟 = 𝒟^σ, R ≠ Q₀, and let 𝐅_R ∈ ℂʳ be defined by ⟨𝐅_R,v⟩ = 2^{−2n}⟨G_{R⁺}d_R,v⟩ for v ∈ ℂʳ (constant polynomials). Let ℓ, ℓ′ > 0, D₀ ≥ c max(ℓ,ℓ′), and let 𝒬 be a set of pairs (J,R) with ℓ(J) = ℓ, ℓ(R) = ℓ′ and R ⊂ B(c_J,CD₀). For each pair let κ_{J,R} be a function on J, |κ_{J,R}| ≤ D₀^{−n}. Then
  Σ_𝒬|∫_Jκ_{J,R}(x)⟨𝐅_R,dw(x)φ_J(x)⟩| ≤ C𝒜(Σ_{ℓ(R)=ℓ′}G_{R⁺}(d_R))^{1/2}(Σ_{ℓ(J)=ℓ}‖φ_J‖²)^{1/2}.
*Proof.* Let v = ∫_Jκ̄_{J,R}dwφ_J ∈ ℂʳ (complex conjugates play no role). Then |⟨𝐅_R,v⟩| ≤ G_{R⁺}(d_R)^{1/2}G_{R⁺}(v)^{1/2}, and G_{R⁺}(v) = Σ_{A⊇R⁺}(ℓ(R⁺)/ℓ(A))^{2n}|σ(A)^{1/2}v|², where |σ(A)^{1/2}v| ≤ ∫_J|κ|‖σ(A)^{1/2}W(x)^{1/2}‖_{HS}|W^{1/2}φ_J|dμ_w ≤ D₀^{−n}tr(σ(A)w(J))^{1/2}‖φ_J‖. As in Lemma 5 it is enough to show, for a cube B of side D₀,
  Σ_{c_J∈B}Σ_{R⊂C′B,ℓ(R)=ℓ′}Σ_{A⊇R⁺}(ℓ′/ℓ(A))^{2n}tr(σ(A)w(J)) ≤ C𝒜²D₀^{2n}.
A cube A occurs for at most C(min(ℓ(A),D₀)/ℓ′)ⁿ cubes R. The A with ℓ(A) = 2^jℓ′ ≤ D₀ are disjoint and lie in C″B; they contribute C2^{−nj}tr(σ(C″B)w(3B)). The A with 2^{j−1}D₀ < ℓ(A) ≤ 2^jD₀, j ≥ 1, lie in C″2^jB; they contribute at most C2^{−2nj}(ℓ′/D₀)ⁿtr(σ(C″2^jB)w(3B)). The sum over j is at most C tr(w(3B)∫(D₀/(D₀+|y−c_B|))^{2n}dσ(y)) ≤ C𝒜²D₀^{2n}. ∎

By symmetry all statements of 1.1 and 1.2 hold with (σ,k(x,y),T) and (w,k̄(x,y) as a kernel in (y,x),T*) exchanged; the hypotheses on k and the numbers 𝒜, 𝓑+𝓑* are symmetric.

### 1.3. Random grids, reduction to one form
*Grids.* Let f, g be bounded with support in K₀ = [−2^{M−1},2^{M−1})ⁿ. For ω ∈ K₀ let 𝒟(ω) be the set of dyadic subcubes of ω+[−2^M,2^M)ⁿ ⊃ K₀. Take 𝒟^σ = 𝒟(ω₁), 𝒟^w = 𝒟(ω₂), ω₁, ω₂ independent, uniform in K₀; top cubes Q₀^σ, Q₀^w of side L = 2^{M+1}. For almost all ω₁, ω₂ no face of a cube of the grids is charged by μ_σ or μ_w, so it does not matter whether the cubes in 𝓑, 𝓑* are open, closed or half-open. J ∈ 𝒟^w is *good* if dist(J,∂I) ≥ ℓ(J)^γℓ(I)^{1−γ} for all I ∈ 𝒟^σ with ℓ(I) ≥ 2^ρℓ(J); good cubes of 𝒟^σ are defined in the same way with 𝒟^w. For fixed J, the probability (in ω₁) that J is bad is at most CΣ_{i≥ρ}2^{−γi} =: π(ρ) → 0 as ρ → ∞.
*Expansions.* For I ∈ 𝒟^σ let E_If = 1_If_I (projection onto 1_I𝒫 in L²(σ)), Δ_If = Σ_{I′∈ch(I)}E_{I′}f−E_If. Then f = E_{Q₀^σ}f+Σ_IΔ_If, orthogonal, Δ_If is a polynomial of degree ≤ n on each child of I, and ∫_I⟨dσΔ_If,p⟩ = 0 for p ∈ 𝒫. (Completeness: piecewise constant functions on 𝒟^σ are dense in L²(1_{Q₀}σ).) The same for g with 𝒟^w, w, Δ_Jg.
*Absorption.* Let f_bad = Σ_{I bad}Δ_If, f_good = f−f_bad, and the same for g. The set of I depends on ω₁ only, and 𝔼‖f_bad‖² ≤ π(ρ)‖f‖². From ⟨Tf,g⟩ = ⟨Tf_good,g_good⟩+⟨Tf_bad,g_good⟩+⟨Tf,g_bad⟩ we get |⟨Tf,g⟩| ≤ 𝔼|⟨Tf_good,g_good⟩|+2Nπ(ρ)^{1/2}‖f‖‖g‖. Fix ρ = ρ(n) with 2π(ρ)^{1/2} ≤ ½. So, as N < ∞, Claim 1 follows from

**Proposition 7.** If F ∈ L²(1_{Q₀^σ}σ), G ∈ L²(1_{Q₀^w}w) and Δ_IF = 0, Δ_JG = 0 for all bad I, J, then |⟨TF,G⟩_w| ≤ C(𝒜+𝓑+𝓑*)‖F‖‖G‖.

By continuity of T we may assume that only finitely many Δ_IF, Δ_JG are ≠ 0.

### 1.4. Decomposition of ⟨TF,G⟩
"O(·)" means: bounded by C(𝒜+𝓑+𝓑*)‖F‖‖G‖. All cubes I ∈ 𝒟^σ, J ∈ 𝒟^w that occur with Δ_IF, Δ_JG are good. On the children of I (of J) the function Δ_IF (Δ_JG) is a polynomial from 𝒫, so ‖TΔ_IF‖_w ≤ C𝓑‖Δ_IF‖, ‖T*Δ_JG‖_σ ≤ C𝓑*‖Δ_JG‖, and the same for E_{Q₀^σ}F, E_{Q₀^w}G. (1.7)

*Large cubes.* There are at most C cubes J with ℓ(J) > 2^{−ρ}L. By (1.7) they and E_{Q₀^w}G contribute O(·), also if F is replaced by any partial sum of its expansion. Let 𝒥_A (𝒥_B) be the set of good J ∈ 𝒟^w with ℓ(J) ≤ 2^{−ρ}L and J ⊂ Q₀^σ (J∩Q₀^σ = ∅); there are no other good J of this size. Define ℐ_A, ℐ_B ⊂ 𝒟^σ in the same way with Q₀^w.

For J ∈ 𝒥_A let Q(J) ∈ 𝒟^σ be the cube with J ⊂ Q(J), ℓ(Q(J)) = 2^ρℓ(J). For I ∈ ℐ_A let K(I) ∈ 𝒟^w be the cube with I ⊂ K(I), ℓ(K(I)) = 2^ρℓ(I). Put
  F^J = 1_{Q₀^σ∖Q(J)}F+1_{Q(J)}F_{Q(J)} = F−Σ_{I⊂Q(J)}Δ_IF,
  G^I = 1_{Q₀^w∖K(I)}G+1_{K(I)}G_{K(I)} = E_{Q₀^w}G+Σ_{J⊋K(I)}Δ_JG+Σ_{J∩K(I)=∅}Δ_JG.
**(1.8)** ⟨TF,G⟩ = Σ_{J∈𝒥_A}⟨TF^J,Δ_JG⟩+Σ_{J∈𝒥_B}⟨TF,Δ_JG⟩+Σ_{I∈ℐ_A}⟨TΔ_IF,G^I⟩+O(·).
*Proof.* What is missing after the large cubes, and after the first two sums, is Σ_{J∈𝒥_A}Σ_{I⊂Q(J)}⟨TΔ_IF,Δ_JG⟩.
(i) Pairs with 2^{−ρ}ℓ(J) ≤ ℓ(I) (≤ 2^ρℓ(J)). Each J has at most C partners I and vice versa. By (1.7) they give O(·).
(ii) ℓ(I) < 2^{−ρ}ℓ(J), I∩J = ∅. As I is good, dist(I,J) ≥ ℓ(I)^γℓ(J)^{1−γ}. Lemma 5 for T* gives O(·).
(iii) ℓ(I) < 2^{−ρ}ℓ(J), I ⊂ J (no other case, since I is good). Then I ∈ ℐ_A and J ⊋ K(I), ℓ(J) ≤ 2^{−ρ}L. Conversely, if I ∈ ℐ_A, J is good, J ⊋ K(I) and ℓ(J) ≤ 2^{−ρ}L, then J meets Q₀^σ, so J ∈ 𝒥_A, and I ⊂ J ⊂ Q(J). So these pairs give, by the formula for G^I,
  Σ_{I∈ℐ_A}⟨TΔ_IF,G^I⟩−Σ_{I∈ℐ_A}⟨TΔ_IF,E_{Q₀^w}G+Σ_{J⊋K(I),ℓ(J)>2^{−ρ}L}Δ_JG⟩−Σ_{I∈ℐ_A}Σ_{J∩K(I)=∅}⟨TΔ_IF,Δ_JG⟩.
The second sum is O(·) (large cubes). In the third I∩J = ∅. If ℓ(J) ≤ 2^{−ρ}ℓ(I), then J is good with respect to I and dist(I,J) ≥ ℓ(J)^γℓ(I)^{1−γ}: Lemma 5 for T. If ℓ(J) ≥ 2^ρℓ(I): Lemma 5 for T*, since I is good. If the sizes are closer and dist(I,J) ≥ max(ℓ(I),ℓ(J)): Lemma 5 again. The remaining pairs have comparable sizes and distance at most the larger size; each cube has at most C partners, and (1.7) gives O(·). ∎

The third sum in (1.8) is the first one for T* in place of T (roles of σ, w and of F, G exchanged). So Proposition 7 follows from

**Proposition 8.** For φ_J ∈ Δ_JL²(w) with Σ‖φ_J‖² ≤ 1: Σ_{J∈𝒥_A}|⟨TF^J,φ_J⟩|+Σ_{J∈𝒥_B}|⟨TF,φ_J⟩| ≤ C(𝒜+𝓑)‖F‖ for every F ∈ L²(1_{Q₀^σ}σ).

### 1.5. Proof of Proposition 8
*Setting.* Let S ∈ 𝒟^σ, h ∈ L²(1_Sσ), and form g_R, d_R, f_R, y_R (R ⊂ S) on the tree S. For J ∈ 𝒥_A with Q = Q(J) ⊂ S and Q ⊊ P ⊂ S let P′ be the child of P that contains Q. Put
  U_J = 1_Qg_Q+Σ_{Q⊊P⊂S}1_{P∖P′}g_P, Z_J = Σ_{Q⊊P⊂S}1_{P∖P′}(h−g_P); so 1_{S∖Q}h+1_Qf_Q = U_J+Z_J+1_Qy_Q. (1.9)
Sums over J are over J ∈ 𝒥_A with Q(J) ⊂ S; Σ‖φ_J‖² ≤ 1. Every such J is good, so dist(J,R) ≥ ℓ(J)^γℓ(R)^{1−γ} for all R ∈ 𝒟^σ with ℓ(R) ≥ ℓ(Q(J)), R∩Q(J) = ∅. (1.10)

**(A1)** Σ_J|⟨TU_J,φ_J⟩| ≤ C(𝒜+𝓑)‖h‖.
*Proof.* Let a_{J,P}(c) = ‖Δ_JT(1_{P∖P′}c)‖_w, c ∈ V. Apply Lemma 4 to the children R ≠ P′ of P: if ℓ(P) = 2^jℓ(Q(J)), j ≥ 1, then a_{J,P}(c)² ≤ Cℓ(P)^{−2n}2^{−(2n+3/2)j}tr(σ(P)w(J))q_P(c). For fixed P and j these J are disjoint subsets of P. So by (1.2)
  Σ_{J: Q(J)⊂P, ℓ(Q(J))=2^{−j}ℓ(P)}a_{J,P}(c)² ≤ C𝒜²2^{−(2n+3/2)j}q_P(c), (1.11)
also if J is restricted to Q(J) ⊂ R, for a cube R ⊂ P. Write U_J = 1_Sg_Q+Σ_{Q⊊P⊂S}1_{P∖P′}(g_P−g_Q) and g_P−g_Q = −Σ_{Q⊂R⊊P}d_R.
*Increments.* Let R^{(i)} be the ancestor of R with side 2^iℓ(R). By Minkowski's inequality (sum over i = log₂(ℓ(P)/ℓ(R)) and j = log₂(ℓ(P)/ℓ(Q))) and (1.11),
  (Σ_J‖Δ_JTΣ_P1_{P∖P′}(g_P−g_Q)‖²)^{1/2} ≤ Σ_{j≥i≥1}(C𝒜²2^{−(2n+3/2)j}Σ_{R: R^{(i)}⊂S}q_{R^{(i)}}(d_R))^{1/2} ≤ C𝒜Σ_{j≥i≥1}2^{−(n+3/4)j+ni}‖h‖ ≤ C𝒜‖h‖,
because q_{R^{(i)}} ≤ 2^{2n(i−1)}G_{R⁺} and by Lemma 1(a). (Here 2n+2 > 2n, that is, the degree n of 𝒫, is used.)
*Carleson part.* Let β_Q(c) = Σ_{J: Q(J)=Q}‖Δ_JT(1_Sc)‖². For R ⊂ S we have 1_S = 1_R+Σ_{i≥1,R^{(i)}⊂S}1_{R^{(i)}∖R^{(i−1)}}; by (1.11) with P = R^{(i)}, j ≥ i,
  Σ_{Q⊂R}β_Q(c) ≤ 2‖T(1_Rc)‖_w²+C𝒜²(Σ_i2^{−(n+3/4)i}q_{R^{(i)}}(c)^{1/2})² ≤ 2𝓑²q_R(c)+C𝒜²Σ_i2^{−(2n+1)i}q_{R^{(i)}}(c).
So Lemma 2 applies with K = C(𝒜²+𝓑²): Σ_J‖Δ_JT(1_Sg_{Q(J)})‖² = Σ_Qβ_Q(g_Q) ≤ C(𝒜²+𝓑²)‖h‖². ∎

**(A2)** Σ_J|⟨TZ_J,φ_J⟩| ≤ C𝒜‖h‖.
*Proof.* Let ℓ_J = ℓ(Q(J)) = 2^ρℓ(J) and ℛ_J = {R ∈ 𝒟^σ: R ⊊ S, R∩Q(J) = ∅, ℓ(R) ≥ ℓ_J}. On a child R of P we have h−g_P = d_R+(h−g_R). Hence
  Z_J = Σ_{R∈ℛ_J}1_Rd_R+Σ_{R∈ℛ_J,ℓ(R)=ℓ_J}1_R(h−g_R). (1.12)
*First sum.* By (1.10), Lemma 5 with u_R = 1_Rd_R and Lemma 1(a) its contribution is at most C𝒜(Σ_Rq_R(d_R))^{1/2} ≤ C𝒜‖h‖.
*Second sum.* Fix R in it, D = D(J,R) = 2^iℓ(R). By (1.10) |x−y| ≥ cD for x ∈ J, y ∈ R. For cubes R₁ ⊂ R let 𝐅_{R₁} = ∫_{R₁}dσ(h−g_{R₁}) ∈ ℂʳ. By Lemma 1(c) this is the vector of Lemma 6. Put ε_{R₁}(x) = ∫_{R₁}(k(x,y)−k(x,c_{R₁}))dσ(y)(h−g_{R₁})(y). For R₂ ∈ ch(R₁) we have h−g_{R₁} = d_{R₂}+(h−g_{R₂}) on R₂; so
  ε_{R₁}(x) = Σ_{R₂∈ch(R₁)}{∫_{R₂}(k(x,y)−k(x,c_{R₁}))dσ(y)d_{R₂}(y)+(k(x,c_{R₂})−k(x,c_{R₁}))𝐅_{R₂}+ε_{R₂}(x)}.
Iterate. In generation m below R the remainders satisfy Σ|ε_{R₁}(x)| ≤ C2^{−m}ℓ(R)D^{−n−1}μ_σ(R)^{1/2}(Σ‖1_{R₁}(h−g_{R₁})‖²)^{1/2} → 0, uniformly for x ∈ J, by Lemma 1(b). Hence, uniformly on J,
  T(1_R(h−g_R))(x) = k(x,c_R)𝐅_R+Σ_{R₁⊊R}{∫_{R₁}(k(x,y)−k(x,c_{R₁⁺}))dσ(y)d_{R₁}(y)+(k(x,c_{R₁})−k(x,c_{R₁⁺}))𝐅_{R₁}}. (1.13)

Now pair (1.13) with φ_J. In the first term subtract from k(·,c_R) its Taylor polynomial of degree n in x at c_J: this does not change the pairing, and the new kernel is ≤ Cℓ(J)^{n+1}D^{−2n−1} ≤ CD^{−n}2^{−(n+1)i}. In the other terms let ℓ(R₁) = 2^{−m}ℓ(R), m ≥ 1. The differences κ(x) of two values k(x,·) are at most Cℓ(R₁)D^{−n−1}; after subtraction of the Taylor polynomial in x they are at most Cℓ(J)^{n+1}D^{−2n−1}. We use for each pair (J,R₁) the version with the smaller of these two bounds (they do not depend on y); it is at most
  CD^{−n}(ℓ(R₁)/D)^{1/2}(ℓ(J)/D)^{(n+1)/2} ≤ CD^{−n}2^{−m/2−i}. (No mixed derivatives of k are needed.)
Fix i (up to a factor 2 in D), m and the scale ℓ_J = λ, and let D₀ = 2^iλ. By Lemma 6 (with ℓ′ = λ, and with ℓ′ = 2^{−m}λ) the terms with 𝐅_R and with 𝐅_{R₁} contribute at most
  C𝒜(2^{−(n+1)i}X_λ+2^{−m/2−i}X_{2^{−m}λ})Y_λ, X_λ² = Σ_{ℓ(R)=λ}G_{R⁺}(d_R), Y_λ² = Σ_{J: ℓ_J=λ}‖φ_J‖².
The terms with d_{R₁} are bounded, by (1.1) and the argument in the proof of Lemma 5, by C𝒜2^{−m/2−i}X_{2^{−m}λ}Y_λ, since q_{R₁}(d_{R₁}) ≤ G_{R₁⁺}(d_{R₁}). Sum over λ by Cauchy–Schwarz, then over i ≥ 0 and m ≥ 1; Lemma 1(a) gives C𝒜‖h‖. ∎

**The local term.** Let S = Q₀^σ, h = F, and α_Q(c) = Σ_{J∈𝒥_A: Q(J)=Q}‖Δ_JT(1_Qc)‖_w² ≤ 𝓑²q_Q(c). We check the test condition (1.5) of Lemma 3. Let S′ ∈ 𝒟^σ, c ∈ V, and apply (1.9), (A1), (A2) to the tree S′ and h = 1_{S′}c. Here f_Q = c and y_Q = Π_{Q,S′}c for Q ⊂ S′, and the left side of (1.9) is 1_{S′}c for every J. Hence Δ_JT(1_Qy_Q) = Δ_JT(1_{S′}c)−Δ_JTU_J−Δ_JTZ_J, Q = Q(J), and
  (Σ_{Q⊂S′}α_Q(Π_{Q,S′}c))^{1/2} ≤ ‖T(1_{S′}c)‖_w+C(𝒜+𝓑)‖1_{S′}c‖_σ ≤ C(𝒜+𝓑)q_{S′}(c)^{1/2}.
So Lemma 3 with K = C(𝒜+𝓑)² gives, for the tree Q₀^σ and h = F, Σ_Qα_Q(y_Q) ≤ C(𝒜+𝓑)²‖F‖². Together with (1.9), (A1), (A2) for S = Q₀^σ, h = F we get Σ_{J∈𝒥_A}|⟨TF^J,φ_J⟩| ≤ C(𝒜+𝓑)‖F‖.

**The cubes J ∈ 𝒥_B.** Here J∩Q₀^σ = ∅, ℓ(Q₀^σ) ≥ ℓ_J := 2^ρℓ(J), and J is good. On the tree S = Q₀^σ with h = F: F = 1_{Q₀^σ}g_{Q₀^σ}+(F−g_{Q₀^σ}), and g_{Q₀^σ} = f_{Q₀^σ}, so Σ_{J∈𝒥_B}|⟨T(1_{Q₀^σ}g_{Q₀^σ}),φ_J⟩| ≤ 𝓑‖F‖. The function F−g_{Q₀^σ} is the sum (1.12) with ℛ_J replaced by the set of all R ⊊ Q₀^σ with ℓ(R) ≥ ℓ_J (if ℓ_J = L, it is the single term R = Q₀^σ of the second sum, with 𝐅_R = 0). All these R satisfy dist(J,R) ≥ ℓ(J)^γℓ(R)^{1−γ}. So the proof of (A2) applies word for word and gives C𝒜‖F‖. ∎ (Proposition 8)

Propositions 8 and (1.8) prove Proposition 7, and with the absorption argument of 1.3 (N ≤ C(𝒜+𝓑+𝓑*)+½N, N < ∞) **Claim 1 is proved.** ∎

*Remarks.* (1) Common point masses are not excluded in the proof; but then 𝒜 = ∞ as soon as tr(σ({t})w({t})) ≠ 0 for one t. (2) The order of the choices: γ = 1/(8n+4), ρ = ρ(n), D = dim V ≤ r·binom(2n,n); nothing depends on b, sup|k|, σ, w; these enter only through N < ∞. (3) The degree n of the test polynomials is used only for Σ_i2^{ni−(n+3/4)i} < ∞ in (A1), against the factor ℓ(A)^{2n} allowed by 𝒜.

## Claim 2 — PROVED (level 1)

*Convention.* "Cube" may mean closed, open or half-open; the proof works for each choice. We may assume 𝒜_h < ∞. C = C(n).

**Step 1. A grid with null boundaries.** Let Q be a cube. At most countably many hyperplanes {x_i = a} have positive σ- or w-measure (σ, w are locally finite). Hence there is a half-open cube Q̃ ⊃ Q, ℓ(Q̃) = 2ℓ(Q), such that no hyperplane that bounds a dyadic subcube of Q̃ (of any generation) is charged by σ or w: each coordinate of the corner of Q̃ can vary in an interval and has to avoid only countably many values.

**Step 2. σ(Q̃)w(Q̃) ≤ C𝒜_h²ℓ(Q̃)^{2n}.** Put P(R) = σ(R)w(R). For a dyadic subcube R of Q̃ with children R_1,…,R_{2ⁿ}, P(R) = Σ_iP(R_i)+Σ_{i≠j}σ(R_i)w(R_j). For i ≠ j, up to null sets R_i ⊂ ℝⁿ∖R_j, and ℓ(R_j)+|y−c_{R_j}| ≤ Cℓ(R) for y ∈ R_i; so
  σ(R_i)w(R_j) ≤ Cℓ(R)^{2n}·w(R_j)∫_{ℝⁿ∖R_j}dσ(y)/(ℓ(R_j)+|y−c_{R_j}|)^{2n} ≤ C𝒜_h²ℓ(R)^{2n}.
Iterate m times; there are 2^{nk} subcubes of generation k, with side 2^{−k}ℓ(Q̃):
  P(Q̃) ≤ Σ_{R of gen. m}P(R)+C𝒜_h²Σ_{k<m}2^{nk}2^{−2nk}ℓ(Q̃)^{2n} ≤ (σ⊗w)(⋃_{R of gen. m}R×R)+C𝒜_h²ℓ(Q̃)^{2n}.
The sets ⋃R×R decrease, as m → ∞, to the diagonal {(x,x): x ∈ Q̃}, and (σ⊗w)(Q̃×Q̃) < ∞; so the first term tends to ∫_{Q̃}σ({x})dw(x) = Σ_{t∈Q̃}σ({t})w({t}) = 0 (σ({x}) ≠ 0 only for countably many x).

**Step 3.** w(Q)∫_{ℝⁿ}dσ(y)/(ℓ(Q)+|y−c_Q|)^{2n} ≤ w(Q)∫_{ℝⁿ∖Q}(same)+w(Q)σ(Q)ℓ(Q)^{−2n} ≤ 𝒜_h²+C𝒜_h², by Step 2 and Q ⊂ Q̃. The same with σ and w exchanged. ∎

## Claim 3 — PROVED (r = 1; by the proof of Claim 1 with 𝒜_h in place of 𝒜)

Let r = 1, σ_t = σ({t}), w_t = w({t}). Assume 𝒜_h, 𝓑, 𝓑* < ∞. Letting cubes centred at t shrink to t we get
  w_t∫_{y≠t}dσ(y)/|y−t|^{2n} ≤ 𝒜_h², σ_t∫_{x≠t}dw(x)/|x−t|^{2n} ≤ 𝒜_h² for all t; (3.1)
  ‖T1_{{t}}‖_w ≤ 𝓑σ_t^{1/2}, ‖T*1_{{t}}‖_σ ≤ 𝓑*w_t^{1/2} (Fatou; k is bounded). (3.2)
Order the set 𝒯 of common atoms (σ_tw_t > 0) by decreasing σ_tw_t in every bounded set; ties are broken by a fixed enumeration of 𝒯. For a bounded set Q with Q∩𝒯 ≠ ∅ let t_Q be the first element of Q∩𝒯 (it exists, since Σ_{t∈Q}σ_tw_t ≤ σ(Q)w(Q) < ∞). If Q∩𝒯 = ∅, no point is removed below ({t_Q} := ∅). *If Q ⊂ B and t_B ∈ Q, then t_Q = t_B.* (3.3)

**Lemma 9.** σ(Q)w(Q∖{t_Q}) ≤ C𝒜_h²ℓ(Q)^{2n} and w(Q)σ(Q∖{t_Q}) ≤ C𝒜_h²ℓ(Q)^{2n} for every cube Q.
*Proof.* Replace σ by σ|_Q and w by w|_{Q∖{t_Q}}; this does not increase 𝒜_h. Step 2 of the proof of Claim 2 did not use the hypothesis of Claim 2 before the last line; it gives σ(Q)w(Q∖{t_Q}) ≤ C𝒜_h²ℓ(Q)^{2n}+Σ_{t∈Q∩𝒯,t≠t_Q}σ_tw_t. Let t₁ be a point of Q∩𝒯∖{t_Q} with the largest σ_t. By (3.1) Σ_{t≠t_Q,t₁}σ_tw_t ≤ σ_{t₁}w(Q∖{t₁}) ≤ C𝒜_h²ℓ(Q)^{2n}. And σ_{t₁}w_{t₁} ≤ (σ_{t₁}w_{t₁}σ_{t_Q}w_{t_Q})^{1/2} = (σ_{t₁}w_{t_Q}·σ_{t_Q}w_{t₁})^{1/2} ≤ 𝒜_h²|t₁−t_Q|^{2n}, by the choice of t_Q and (3.1). The second inequality is symmetric. ∎

Now go through the proof of Claim 1. Lemmas 1, 2, 3 and 4 do not involve 𝒜. The number 𝒜 was used in the following places only.

**(a) N < ∞.** Let Q be a cube of side b of a grid, and t = t_{3Q}. Split 1_{3Q}f = f(t)1_{{t}}+f′, 1_Qg = g(t)1_{{t}}+g′ (the second only if t ∈ Q). By (3.2) and Lemma 9 |⟨T(1_{3Q}f),1_Qg⟩| ≤ C(𝓑+𝓑*+sup|k|bⁿ𝒜_h)‖1_{3Q}f‖‖1_Qg‖. Sum over Q.

**(b) Lemma 5** (pairs J∩R = ∅). We have to show that Σσ(R)w(J) ≤ C𝒜_h²D₀^{2n} for the sum over the pairs (J,R) ∈ 𝒬 with ℓ(J) = ℓ, ℓ(R) = 2^mℓ, D₀ ≤ D(J,R) < 2D₀, c_J ∈ B, ℓ(B) = D₀. Pairs with dist(J,R) < ℓ(R): then D₀ ≤ ℓ(R) < 2D₀, there are at most C such R, and for each of them Σ_Jσ(R)w(J) ≤ σ(R)w(CR∖R) ≤ C𝒜_h²ℓ(R)^{2n}. Pairs with dist(J,R) ≥ ℓ(R): then dist(J,R) ≥ D₀. If ℓ(J) ≥ c_nD₀, there are at most C such J, and for each of them Σ_Rσ(R)w(J) ≤ σ(CB∖J)w(J) ≤ C𝒜_h²D₀^{2n}. If ℓ(J) < c_nD₀, divide B into cubes B₁ of side comparable to c_nD₀; for c_J ∈ B₁ we have J ⊂ 3B₁ and R∩3B₁ = ∅, so the sum over these pairs is at most w(3B₁)σ(CB∖3B₁) ≤ C𝒜_h²D₀^{2n}. The rest of the proof of Lemma 5 is unchanged. The same bound is what is needed for the terms with d_{R₁} at the end of the proof of (A2), because R₁ ⊂ R and R∩J = ∅.

**(c) (1.11).** Lemma 4 for the children R ≠ P′ of P gives a_{J,P}(c)² ≤ Cℓ(P)^{−2n}2^{−(2n+3/2)j}σ(P∖P′)w(J)q_P(c). For a fixed child P′ the sum over J ⊂ P′ is at most Cℓ(P)^{−2n}2^{−(2n+3/2)j}σ(P∖P′)w(P′)q_P(c) ≤ C𝒜_h²2^{−(2n+3/2)j}q_P(c). Sum over the 2ⁿ children P′.

**(d) Lemma 6.** Here the vanishing mean of φ_J is used once more. Let v = ∫_Jκ̄φ_Jdw. As ∫φ_Jdw = 0,
  |v| = |∫_J(κ̄(x)−κ̄(t_J))φ_J(x)dw(x)| ≤ 2D₀^{−n}w(J∖{t_J})^{1/2}‖φ_J‖ (if J∩𝒯 = ∅: |v| ≤ D₀^{−n}w(J)^{1/2}‖φ_J‖).
So in the proof of Lemma 6 w(J) can be replaced by w(J∖{t_J}). Let B̂ be the cube with centre c_B and side C″D₀ that contains all J and R in question. By (3.3) the disjoint cubes J ⊂ B̂ satisfy Σ_Jw(J∖{t_J}) ≤ w(B̂∖{t_{B̂}}). Hence the sum in the proof of Lemma 6 is at most
  C w(B̂∖{t_{B̂}})∫(D₀/(D₀+|y−c_B|))^{2n}dσ(y) ≤ C w(B̂∖{t_{B̂}})σ(B̂)+C D₀^{2n}w(B̂)∫_{ℝⁿ∖B̂}dσ(y)/(D₀+|y−c_B|)^{2n} ≤ C𝒜_h²D₀^{2n},
by Lemma 9 and the definition of 𝒜_h.

All other steps use only 𝓑, 𝓑*, (1.7), and these four facts, for T and for T* (Lemma 9 and (3.1) are symmetric). So N ≤ C(𝒜_h+𝓑+𝓑*)+½N, and N < ∞. **Claim 3 is proved.** Hardy's inequality is not needed. ∎

## Summary, facts used, points for a hostile reader

*Main idea.* On the f-side the ordinary averages f_P are replaced by the averages g_P with respect to the measure with tails Σ_{A⊇P}(ℓ(P)/ℓ(A))^{2n}1_Aσ. Their increments d_R are square summable together with their tails (Lemma 1), which is exactly what 𝒜 (exponent 2n) can use against the decay of order n+1 on the w-side. The difference y_Q = f_Q−g_Q appears only in the local term T(1_Qy_Q); Lemma 3 reduces its estimate to the functions 1_Sp, and for these it follows from the testing condition by subtraction. No stopping cubes, no pivotal or energy condition.

*Facts used.* Alpert-type projections (elementary), random grids and good cubes of Nazarov, Treil and Volberg (proved here as far as needed), Cramer's rule, Schur/Cauchy–Schwarz. No two-weight theorem, no Carleson embedding theorem as a black box (Lemmas 2 and 3 are proved), no Hardy inequality.

*What came from the hints (level 2):* the choice of g_P, the three facts "increments of g_P, embedding for g_P, embedding for y_P tested on 1_Sp", the parameter s with Cramer's rule, the absorption. *Own:* the proofs of Lemmas 1–3, the identity of Lemma 1(c) and its use in (1.13) for the cubes R next to J, the reduction (1.8), all of Claim 2, and Lemma 9 with the changes (a)–(d) for Claim 3. The level 1 attempt gave a different scheme (stopping cubes and zones) that I could complete only for r = 1 and constants in place of 𝒫; it is not used.

*Points to check first.*
1. Lemma 3: the competitor c′ = g_P+y_P^s, and that L_P is a contraction for q_P (not for G_P).
2. (A2), second sum: the functions 1_R(h−g_R) with ℓ(R) = ℓ(Q(J)) are not square summable over all scales; only their moments 𝐅_R are controlled (by Lemma 1(c)). This is why (1.13) is needed. I did not find a termwise estimate of Σ_P‖Δ_JT(1_{P∖P′}y_P)‖², and I doubt that there is one for n ≥ 2: a measure σ near a hyperplane, with polynomials that are small on it, seems to be a counterexample (not worked out).
3. The local term: the test condition (1.5) is verified with (A1), (A2) on the tree S′ with its boundary form W_{S′} = 2^{−2n}G_{S′⁺}; so (A1), (A2) must be proved for all trees S, not only for Q₀.
4. Lemma 6 is the only place where the mass of J itself meets σ(A), A ⊃ J. For Claim 3 this is repaired with the mean value zero of φ_J and Lemma 9.
5. In 1.3 the grids are finite trees with random top cubes; J outside Q₀^σ are treated separately (𝒥_B).

*Numerical evidence* (`n017_blind_code/tree_lemmas.py`, n = 1, r = 1, 2, random and very unbalanced matrix measures with up to 128 atoms): the exact operator norms in Lemmas 1(a), 2, 3 stay below 1.7, 1.1 and 1.3 (with K = 1), without growth in the depth; Lemma 1(c) holds up to rounding. No proof depends on this.

*Not checked:* the literature, novelty and credit; no second reader has gone through this report.

## Addendum (30 December 2026, written after the blind phase, when all files of the target could be opened)

The text above is unchanged; without this addendum the file has the md5 77c32fdfee55f8b7848cdd678dd7c671. [GK] is `paper/two-weight-general-kernels/main.tex`, md5 3cba0d8b09abbad214d9b5705bc10694.

**1. Comparison with the theorems on the sheet N017 and in [GK].** No difference in the hypotheses or in the dependence of the constants.
- *Claim 1* is [GK, Theorem 1.5]: scalar complex kernel, bounded and of bounded range, k(x,x) = 0, matrix measures of size r, the integrals in the A₂ constants over ℝⁿ, ℂʳ-valued polynomials of degree ≤ n, constant C(n,r,C₀).
- *Claim 3* gives [GK, Theorem 1.1], that is, (H) in Theorem 1 of the sheet. Apply it to the real components k^{(i)} of k_{a,b}. The derivatives of χ(|x−y|/a) and χ(b/|x−y|) of order j ≤ n+1 are at most C(n,χ)|x−y|^{−j}, so k^{(i)} satisfies the bounds with C(n,C₀,χ); it is bounded and vanishes for |x−y| ≥ b. The tests for one component are at most those for k_{a,b} with the same a, b. For a real kernel ‖T(1_Q(p₁+ip₂))‖² = ‖T(1_Qp₁)‖²+‖T(1_Qp₂)‖², so real polynomials are enough. 𝒜_h² is the sum of the squares of the two one-tailed constants, 𝒜 on the sheet is the sum of the constants; so 𝒜_h ≤ 𝒜 ≤ √2𝒜_h. Adding over the m components we get C(n,m,C₀,χ), as stated.
- *Claims 1 and 2* together give (H) for pairs with σ({t})w({t}) = 0 for all t. The proof of Claim 2 works for matrix measures too, with tr(σ(R)w(R′)) in place of σ(R)w(R′), if tr(σ({t})w({t})) = 0 for all t. So for such matrix measures the one-tailed constants (with traces) can be used in Claim 1, as the sheet says.
- The proof of (H) in [GK] for common point masses (a length ℓ_t at every such point, a near field, Hardy's inequality) is different from the proof of Claim 3 (Lemma 9 and the changes (a)–(d)). The statement is the same.

**2. Correction of point 2 in "Points to check first".** The doubt in the last sentence of that point is wrong. There is a termwise bound: [GK, Lemma 6.2] says Σ_PΣ_{Q⊂P,ℓ(Q)=2^{−m}ℓ(P)}‖a_{P,Q}y_P‖² ≤ C𝒜²(κ+m)²2^{−2m}‖f‖² for m ≥ 1. I read its proof (Lemmas 4.4(b), 4.6, 5.6, 6.2) line by line and found no error. It uses the regularity of the kernel in y after the Taylor polynomial in x has been subtracted, and the identity
  q_Cy_P = G_Cd_C−q_C(f_C−f_P)+Σ_tq_Cd_{C_t}
for the cubes C below P; this is the same cancellation as in Lemma 1(c) and (1.13). The measure near a hyperplane that I had in mind concerns only the cruder estimate with absolute values under the integral, which is not used in [GK]. The proofs above are not affected.
