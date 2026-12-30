Curated by Paata Ivanisvili

# N028, one weight, second part: the family of all components of the m-linear Riesz transforms, p < 2

Role: constructor A, folder `targets/sparse-information-loss-5`. Started 29 December 2026, 14:55 PT. Continues `constructor_A.md` (frozen, called [A]).

**Status (19:15 PT, 29 December): Theorems 1, 2 (n = 1) and 3 (all n, porous families): [proved], not audited.** Open: n ≥ 2 for non-porous families, Section 6. Section 7 contains only heuristic notes.

## 1. Claims

Question (M2) of the brief: all m functions carry the same weight w ∈ A_{mp}; how much can A_{𝒮,m} exceed the norm N_2(w) = max_{i,j}‖R_j^{(i)}‖ of all components of the m-linear Riesz transforms? [A] answers this for p ≥ 2, and for p < 2 if mp ≥ 2+p′. Here the remaining pairs (m,p) are treated: completely for n = 1, and for porous sparse families for all n.

**Setting.** As in [A, Section 1], with n = 1: m ≥ 2, 1 < p < ∞, r = mp, r′ = r/(r−1), p′ = p/(p−1), σ = w^{−1/(r−1)}, [w] = [w]_{A_r}, and
 R^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)|(x−y_1,…,x−y_m)|^{−m−1}f_1(y_1)…f_m(y_m)dy, 1 ≤ i ≤ m.
These are all components of the m-linear Riesz transforms on ℝ. N_2(w) = max_i‖R^{(i)}‖, norms L^r(w)×…×L^r(w) → L^p(w). R^{(i)}(f,…,f) does not depend on i. For an interval I let I^* be the interval with the same centre and |I^*| = 2|I|.

> **Theorem 1 (an m-linear L log L theorem).** Let n = 1, m ≥ 2. Let I be an interval, f ≥ 0 bounded, f = 0 outside I^*. Then
> ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|R^{(1)}(f,…,f)|^{1/m}dx+∫_{I^*}f dx), C = C(m).

For m = 1 this is a classical theorem (Zygmund, Stein) for the Hilbert transform.

> **Corollary 1 (packing).** Let n = 1, m ≥ 2, 1 < p < ∞, w ∈ A_{mp}. For every finite ½-thin family 𝒮 of dyadic intervals and every dyadic Q: Σ_{R∈𝒮,R⊂Q}σ(R) ≤ C‖R^{(1)}‖^{1/m}σ(Q), C = C(m,p).

> **Theorem 2 ((M2), n = 1, p < 2).** Let n = 1, m ≥ 2, 1 < p < 2, and
> γ = max(1/(mp+p′),1/(2mp+p−2)), β = 1+max(1/(m−1+p′),1/(2m)).
> For all w ∈ A_{mp} and all Λ-Carleson families 𝒮: ‖A_{𝒮,m}‖ ≤ C[w]^γN_2(w) and ‖A_{𝒮,m}‖ ≤ CN_2(w)^β, C = C(m,p,Λ).

By [A, Theorem 2(b), (7.1), (7.11)] neither γ nor β can be replaced by a smaller number. So for n = 1 the exact exponent of the characteristic in (M2) is now known for all m ≥ 2 and 1 < p < ∞: 1/(mp+2) for p ≥ 2, γ for p < 2. The exact power of the norm is 1+1/(m+1) for p ≥ 2, β for p < 2.

> **Theorem 3 (all dimensions, porous families; precise statement in Section 5).** If every cube R of the family contains a cube of side ≥ ϑℓ(R) that is disjoint from the smaller cubes of the family, then Corollary 1 and Theorem 2 hold for every n ≥ 1, with constants that depend also on n and ϑ. The extremal families of [A] have this property. So γ and β are the exact exponents for porous families in every dimension.

**Ledger.** Theorems 1–3, Corollary 1: [proved], Sections 2–5. Used from [A]: Propositions 1, 3(a), 4(a), (b), (2.4), (2.7), 2.2, and for the sharpness the examples 7.1–7.8. An independent proof of Corollary 1 (n = 1), with log F in place of F^{1/m}, was found by constructor B on the same day (`NOTE_FOR_A.md`). Section 6: open. Section 7: [heuristic], [numerical].

---

## 2. Proof of Theorem 1

The statement does not change under translations and dilations of ℝ or under f → λf. So let I = (−1,1), I^* = (−2,2), ∫f = 1. C, c > 0 depend only on m.

**2.1 The extension to the half-plane.** For x ∈ ℝ, t > 0 let ρ² = t²+Σ_{i=1}^m(x−y_i)² and
 U(x,t) = ∫Πf(y_i)ρ^{−m+1}dy, P = −∂_tU, V = −∂_xU, Q = (∂_x²+∂_t²)U, F = P+iV,
 p(x,t) = π^{−1}∫f(y)t(t²+(x−y)²)^{−1}dy (the Poisson extension of f).
So P = (m−1)∫Πf(y_i)tρ^{−m−1}dy > 0 and V = (m−1)∫Πf(y_i)Σ_i(x−y_i)ρ^{−m−1}dy. By definition
 ∂_tV = ∂_xP, ∂_tP+∂_xV = −Q. (2.1)
∇ = (∂_x,∂_t), Δ₂ = ∂_x²+∂_t².

**Lemma 1.** *For all x ∈ ℝ, t > 0:* (a) Q ≥ 0. (b) |∇P|+|∇V|+Q ≤ CP/t, |∇p| ≤ Cp/t. (c) p ≤ CP^{1/m} ≤ C|F|^{1/m}. (d) |F|^{1/m} ≤ C∫f(y)(t+|x−y|)^{−1}dy. *If |x| ≤ 2 and t = 2, then P, p ≥ c and |F| ≤ C.*
Proof. (a) Since ρ^{−m+1} = c∫_0^∞s^{−(m+1)/2}e^{−ρ²/(4s)}ds, we have
 U(x,t) = c∫_0^∞g(t,s)u(x,s)^mds, g(t,s) = s^{−1/2}e^{−t²/(4s)}, u(x,s) = (4πs)^{−1/2}∫f(y)e^{−(x−y)²/(4s)}dy.
Here ∂_t²g = ∂_sg and ∂_su = ∂_x²u. Integrate by parts in s: gu^m → 0 for s → 0 (t > 0, u bounded) and for s → ∞. So
 Q = c∫_0^∞(g∂_x²(u^m)+u^m∂_sg)ds = c∫_0^∞g(∂_x²−∂_s)(u^m)ds = cm(m−1)∫_0^∞g u^{m−2}(∂_xu)²ds ≥ 0. (2.2)
(b) The first derivatives of tρ^{−m−1} and of (x−y_i)ρ^{−m−1} are at most Cρ^{−m−1} = Ct^{−1}·tρ^{−m−1} in absolute value, because t, |x−y_i| ≤ ρ; and Q = −∂_tP−∂_xV. The proof for p is the same.
(c) Let R ≥ t. If |x−y_i| ≤ R for all i, then ρ² ≤ (m+1)R². So P ≥ ctR^{−m−1}(∫_{|x−y|≤R}f)^m, that is ∫_{|x−y|≤R}f ≤ C(P/t)^{1/m}R^{1+1/m}. With R = 2^kt, k ≥ 0,
 p ≤ CΣ_{k≥0}t^{−1}4^{−k}∫_{|x−y|≤2^kt}f ≤ CΣ_kt^{−1}4^{−k}(P/t)^{1/m}(2^kt)^{1+1/m} = CP^{1/m}Σ_k2^{−k(1−1/m)} ≤ CP^{1/m}.
(d) |F| ≤ C∫Πf(y_i)ρ^{−m}dy and ρ ≥ c max_i(t+|x−y_i|) ≥ cΠ_i(t+|x−y_i|)^{1/m}. If |x| ≤ 2, t = 2 and |y_i| ≤ 2, then 2 ≤ ρ ≤ C. ∎

**2.2 The domain.** By Lemma 1(d) and ∫p(x,t)dx = 1,
 ∫_{−2}^2∫_0^2(|F(x,t)|^{1/m}+p(x,t)log(e/t))dtdx ≤ C∫_0^2(1+log(e/t))dt ≤ C (log(e/t) > 0.3 for t ≤ 2).
So there are a_− ∈ (−2,−1), a_+ ∈ (1,2) with
 ∫_0^2(|F(a_±,t)|^{1/m}+p(a_±,t)log(e/t))dt ≤ C. (2.3)
Let 0 < ε < 1, Ω = (a_−,a_+)×(ε,2), s = t−ε, so 0 ≤ s ≤ t in Ω. Let ∂′Ω be ∂Ω without the lower side. By (2.3) and Lemma 1(d) ∮_{∂′Ω}|F|^{1/m} ≤ C. Put
 B_ε = 1+∫_{a_−}^{a_+}|F(x,ε)|^{1/m}dx.
All functions are smooth on the closure of Ω, and P, p > 0 there.

**2.3 The first area integral.** *∫∫_Ω|F|^{1/m−1}Q dxdt ≤ CB_ε.* (2.4)
Proof. Let ∂̄ = ½(∂_x+i∂_t). By (2.1) ∂̄F = ½((∂_xP−∂_tV)+i(∂_xV+∂_tP)) = −iQ/2. As Re F = P > 0, G = F^{1/m} is defined with the principal branch, and ∂̄G = −(i/(2m))F^{1/m−1}Q. The formula ∮_{∂Ω}G dz = 2i∫∫_Ω∂̄G dxdt gives
 (1/m)∫∫_ΩF^{1/m−1}Q dxdt = ∮_{∂Ω}F^{1/m}dz.
Since |arg F| < π/2 and Q ≥ 0, the real part of the left side is ≥ (1/m)sin(π/(2m))∫∫|F|^{1/m−1}Q. The right side is at most B_ε+∮_{∂′Ω}|F|^{1/m}. ∎

**2.4 Green's formula for functions of F.** Let Φ = Φ(P,V) be smooth on {P > 0}, and h > 0 smooth on the closure of Ω. By (2.1)
 ∇V = (−∂_tP−Q,∂_xP), |∇V|² = |∇P|²+2Q∂_tP+Q², ∇P·∇V = −Q∂_xP, Δ₂P = −∂_tQ, Δ₂V = −∂_xQ, so
 Δ₂Φ(F) = (Φ_{PP}+Φ_{VV})|∇P|²+Φ_{VV}(2Q∂_tP+Q²)−2Φ_{PV}Q∂_xP−Φ_P∂_tQ−Φ_V∂_xQ. (2.5)
Multiply by sh, integrate over Ω and integrate by parts in the last two terms (s = 0 on the lower side), with
 ∂_t(shΦ_P)+∂_x(shΦ_V) = hΦ_P+s(∂_th·Φ_P+∂_xh·Φ_V)+sh((Φ_{PP}−Φ_{VV})∂_tP+2Φ_{PV}∂_xP−Φ_{VV}Q).
The terms with Φ_{PV} and with Q² cancel, and we get
 ∫∫_ΩshΔ₂Φ(F) = ∫∫_Ω{sh(Φ_{PP}+Φ_{VV})(|∇P|²+Q∂_tP)+Q[hΦ_P+s(∂_th·Φ_P+∂_xh·Φ_V)]}dxdt+𝓔_1, (2.6)
 |𝓔_1| ≤ ∮_{∂′Ω}shQ(|Φ_P|+|Φ_V|).
On the other hand, for smooth H, by Green's formula and Δ₂s = 0,
 ∫∫_ΩsΔ₂H = ∫_{a_−}^{a_+}H(x,ε)dx+𝓔_2, |𝓔_2| ≤ ∫_{a_−}^{a_+}|H(x,2)|dx+∮_{∂′Ω}s|∇H|. (2.7)

**2.5 The second area integral.** *∫∫_Ωs|F|^{1/m−2}(|∇P|²+|∇V|²)dxdt ≤ CB_ε.* (2.8)
Proof. Take Φ = |F|^{1/m}, h = 1, H = Φ(F). Then Φ_{PP}+Φ_{VV} = m^{−2}|F|^{1/m−2}, Φ_P = m^{−1}P|F|^{1/m−2} ≥ 0, |Φ_P|, |Φ_V| ≤ |F|^{1/m−1}. By Lemma 1(b) s(|∇F|+Q) ≤ CP ≤ C|F|; so 𝓔_1 and 𝓔_2 are at most C∮_{∂′Ω}|F|^{1/m} ≤ C. Hence
 m^{−2}∫∫_Ωs|F|^{1/m−2}|∇P|² ≤ ∫_{a_−}^{a_+}|F(x,ε)|^{1/m}dx+C+∫∫_Ω|F|^{1/m−2}·s|∂_tP|·Q ≤ CB_ε,
because s|∂_tP| ≤ CP ≤ C|F| and (2.4). Finally |∇V|² ≤ 2|∇P|²+2Q² and sQ² ≤ CPQ ≤ C|F|Q; use (2.4) again. ∎

**2.6 The entropy.** *∫∫_Ωs|∇p|²p^{−1}dxdt ≤ CB_ε.* (2.9)
Proof. Let H = p log(|F|/p^m) = p log|F|−mp log p. By Lemma 1(c) H ≥ −Cp. Since Δ₂p = 0,
 Δ₂H = 2∇p·∇log|F|+pΔ₂log|F|−m|∇p|²/p. (2.10)
Apply (2.6) with h = p and Φ = log|F|. Here Φ_{PP}+Φ_{VV} = 0 and |Φ_P|, |Φ_V| ≤ 1/|F|. By Lemma 1(b), (c), s|∇p| ≤ Cp ≤ C|F|^{1/m}; so by (2.4) |∫∫_ΩspΔ₂log|F|| ≤ C∫∫_Ω|F|^{1/m−1}Q+|𝓔_1| ≤ CB_ε+|𝓔_1|. Moreover
 2|∇p·∇log|F|| ≤ |∇p|²/p+p|∇F|²/|F|² ≤ |∇p|²/p+C|F|^{1/m−2}|∇F|².
So (2.10), (2.7), (2.8) and −∫H(x,ε)dx ≤ C∫p(x,ε)dx ≤ C give
 m∫∫_Ωs|∇p|²/p = ∫∫_Ωs(2∇p·∇log|F|+pΔ₂log|F|)−∫∫_ΩsΔ₂H ≤ ∫∫_Ωs|∇p|²/p+CB_ε+|𝓔_1|+|𝓔_2|.
As m ≥ 2, the integral on the right side can be absorbed. *The boundary terms.* 𝓔_1 ≤ ∮_{∂′Ω}spQ/|F| ≤ C∮_{∂′Ω}p ≤ C∮_{∂′Ω}|F|^{1/m} ≤ C. By Lemma 1(c) |log(|F|/p^m)| ≤ C+m log^+(|F|^{1/m}/p), and p log^+(|F|^{1/m}/p) ≤ |F|^{1/m}. So |H| and s|∇H| ≤ Cp(1+|log(|F|/p^m)|) are at most C|F|^{1/m}, and 𝓔_2 ≤ C∮_{∂′Ω}|F|^{1/m} ≤ C. ∎

**2.7 End of the proof.** Since Δ₂(p log p) = |∇p|²/p, (2.7) with H = p log p and (2.9) give
 ∫_{a_−}^{a_+}p log p(x,ε)dx ≤ CB_ε+C+C∮_{∂′Ω}p(1+|log p|) ≤ CB_ε.
(On the side t = 2 p is bounded from both sides. On the sides x = a_± we have p ≤ 1/(πt); so p(1+|log p|) ≤ 2 if p ≤ 1 and ≤ p log(e/t) if p > 1; use (2.3).)
Let ε → 0. Almost everywhere p(x,ε) → f(x) and P(x,ε) → cf(x)^m, and both are bounded because f is bounded. V(·,ε) = (m−1)Σ_iR_ε^{(i)}(f,…,f), where R_ε^{(i)} has the kernel (x−y_i)(ε²+|(x−y_1,…,x−y_m)|²)^{−(m+1)/2}. These kernels satisfy the m-linear Calderón–Zygmund estimates uniformly in ε. So V(·,ε) → m(m−1)R^{(1)}(f,…,f) in L¹(ℝ): this holds for f ∈ C_c^∞, and the operators R_ε^{(i)}: L^m×…×L^m → L¹ are uniformly bounded [Grafakos–Torres]. Hence
 ∫_{a_−}^{a_+}f log f dx ≤ C+C∫_{−2}^2(f+|R^{(1)}(f,…,f)|^{1/m})dx.
Since u log u ≥ −1/e, the left side is ≥ ∫_{−1}^1f log^+f dx−2. As ⟨f⟩_{I^*} = 1/4, log(e+4f) ≤ C+log^+f, and Theorem 1 follows. ∎

**Remark (why it works).** The defect Q of the Cauchy–Riemann equations is ≥ 0, and F has values in the right half plane. So F^{1/m} can be used although 1/m < 1, and ∫∫|F|^{1/m−1}Q is an area integral with a sign. The signs of the contributions of different scales to R^{(1)}(f,…,f) play no role.

---

## 3. Proof of Corollary 1

Let N = ‖R^{(1)}‖. By [A, (2.7)] N ≥ c, since R^{(1)} and R^{(2)} have the same norm by symmetry. For K > 0 and E ⊂ ℝ let f = σ1_{E∩{σ≤K}}. This is a bounded function, ‖f‖^r_{L^r(w)} ≤ σ(E). For an interval I with E ⊂ I, Hölder's inequality with 1 = w^{1/r}σ^{1/r′} and r/m = p gives
 ∫_I|R^{(1)}(f,…,f)|^{1/m}dx ≤ (∫|R^{(1)}(f,…,f)|^pw)^{1/r}σ(I)^{1/r′} ≤ (N^pσ(E)^{mp/r})^{1/r}σ(I)^{1/r′} = N^{1/m}σ(E)^{1/r}σ(I)^{1/r′}. (3.1)
We let K → ∞ at the end of each step (monotone convergence) and do not mention K.

*Step 1. For every interval S: Σ_{R∈𝒮,R⊂S}σ(R) ≤ CN^{1/m}σ(S^*), if S is dyadic.* The sets E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R} are disjoint and |E_R| ≥ ½|R|. With the dyadic maximal function on S,
 Σ_{R⊂S}σ(R) ≤ 2Σ_{R⊂S}∫_{E_R}M^d(σ1_S)dx ≤ 2∫_SM^d(σ1_S)dx ≤ C∫_Sσ log(e+σ/⟨σ⟩_S)dx
 ≤ C∫_Sσ log(e+σ/⟨σ⟩_{S^*})dx+Cσ(S)log^+(⟨σ⟩_{S^*}/⟨σ⟩_S).
The last term is ≤ C|S|⟨σ⟩_{S^*} = ½Cσ(S^*), because x log(a/x) ≤ a/e. Theorem 1 with I = S, f = σ1_{S^*}, and (3.1) with E = I = S^* bound the first term by C(N^{1/m}+1)σ(S^*).

*Step 2. The intervals that touch an end point.* Let Q be dyadic; by dilation Q = [0,1). Let L_k = [0,2^{−k}), S_k = [2^{−k},2^{1−k}), k ≥ 1. We show Σ_{k≥1}σ(L_k) ≤ CN^{1/m}σ(Q). Let k ≥ 2 and 1 ≤ l < k. For x ∈ S_l and y_i ∈ L_k we have y_i < 2^{−k} ≤ 2^{−l−1}, so 2^{−l−1} ≤ x−y_i ≤ 2^{1−l}. So with f = σ1_{L_k}, |R^{(1)}(f,…,f)| ≥ c(2^lσ(L_k))^m on S_l, and ∫_{S_l}|R^{(1)}(f,…,f)|^{1/m} ≥ cσ(L_k). Add over l < k and use (3.1) with E = L_k, I = Q:
 c(k−1)σ(L_k) ≤ N^{1/m}σ(L_k)^{1/r}σ(Q)^{1/r′}, so σ(L_k) ≤ (CN^{1/m}/(k−1))^{r′}σ(Q).
We use this for k > 2+N^{1/m} and σ(L_k) ≤ σ(Q) for the other k. As r′ > 1, the sum over k is ≤ CN^{1/m}σ(Q).

*Step 3.* A dyadic interval R ⊊ Q is contained in [0,½) or in [½,1). In the first case R is one of the L_k, k ≥ 1, or R ⊂ S_k for some k ≥ 2. For k ≥ 2, S_k^* = [2^{−k−1},5·2^{−k−1}) ⊂ Q, and every point lies in at most three of these intervals. By Step 1 Σ_{k≥2}Σ_{R⊂S_k}σ(R) ≤ CN^{1/m}Σ_kσ(S_k^*) ≤ CN^{1/m}σ(Q). With Step 2 and the same argument at the right end point the corollary follows. ∎

---

## 4. Proof of Theorem 2

By [A, 2.2] we may assume that 𝒮 is finite and η-thin, with the η of [A, Lemma 3]. Let N = N_2(w), M = m_σ(𝒮) ≥ 1. We use from [A]:
 ‖A_{𝒮,m}‖ ≤ C(τ_1+τ_2) (Proposition 1); τ_2 ≤ CN[w]^{1/(mp+p′)}, τ_2 ≤ CN^{1+1/(m−1+p′)} (Proposition 3(a));
 τ_1 ≤ C([w]M)^{1/p}, τ_1 ≤ CNM^{1/2} (Proposition 4(a), (b)).
By Corollary 1 (and N ≥ c) M ≤ CN^{1/m}. Let κ = 2/(2mp+p−2). If M ≤ [w]^κ, then τ_1 ≤ CN[w]^{κ/2}. If M > [w]^κ, then N ≥ cM^m and 1/p−m < 0 give
 τ_1 ≤ C([w]M)^{1/p} ≤ CN[w]^{1/p}M^{1/p−m} ≤ CN[w]^{1/p−κ(mp−1)/p} = CN[w]^{κ/2},
because 1−κ(mp−1) = p/(2mp+p−2) = pκ/2. So τ_1 ≤ CN[w]^{1/(2mp+p−2)} in both cases, and the first claim follows. For the second one, τ_1 ≤ CNM^{1/2} ≤ CN^{1+1/(2m)}. ∎

*Sharpness.* The first example in [A] (Theorem 2(b), (c)) gives 1/(mp+p′) and 1+1/(m−1+p′), the third example [A, 7.8] gives 1/(2mp+p−2) and 1+1/(2m), in each case up to powers of log(e+[w]), log(e+N). Both exist for n = 1. Which term is the larger one: 1/(mp+p′) ≥ 1/(2mp+p−2) if and only if mp+p−2 ≥ p′; 1/(m−1+p′) ≥ 1/(2m) if and only if p′ ≤ m+1.

---

## 5. Dimension n ≥ 2: porous families

In this section n ≥ 1, T(f) = (R_1^{(1)}(f,…,f),…,R_n^{(1)}(f,…,f)), and C, c > 0 may depend on n too.

**Definition.** A family 𝒮 of dyadic cubes is ϑ-porous (0 < ϑ ≤ ½) if every R ∈ 𝒮 contains a cube S_R with ℓ(S_R) ≥ ϑℓ(R) that is disjoint from all R′ ∈ 𝒮, R′ ⊊ R. Subfamilies of ϑ-porous families are ϑ-porous. Example: 𝒮 is ½-thin and ℓ(R′) ≥ ϑℓ(R) for all maximal R′ ∈ 𝒮, R′ ⊊ R (take a dyadic cube of side about ϑℓ(R) outside ∪R′). The families in the examples of [A, 7.7, 7.8] are ϑ-porous with ϑ = ϑ(n).

> **Theorem 3 (all dimensions).** Let n ≥ 1, m ≥ 2, 1 < p < ∞, w ∈ A_{mp}, and let 𝒮 be finite, ½-thin and ϑ-porous. Then m_σ(𝒮) ≤ C max_j‖R_j^{(1)}‖^{1/m}, C = C(n,m,p,ϑ). Consequently, for 1 < p < 2 the two upper bounds of Theorem 2 hold in every dimension for all ϑ-porous Λ-Carleson families, with C = C(n,m,p,Λ,ϑ).

So in every dimension γ and β are the exact exponents for porous families, and these families contain the extremal ones. For n ≥ 2 only families whose small cubes are spread densely in the large ones are not covered.

**Lemma 2 (gap lemma).** *Let f ≥ 0 be bounded with bounded support, f = 0 on B(x_0,ρ), A ≥ 1. Then |T(f)| ≥ c(ρ^{−n}∫_{B(x_0,Aρ)}f)^m on a subset of B(x_0,ρ/2) of measure ≥ cρⁿ, c = c(n,m,A) > 0.*
Proof. Let U(x) = ∫Πf(y_i)|(x−y_1,…,x−y_m)|^{−mn+1}dy. On B(x_0,ρ) U is smooth and ∇U = −m(mn−1)T(f). As in the proof of Lemma 1(a), U = c∫_0^∞u^ms^{−1/2}ds with u(x,s) = e^{sΔ}f(x), ∂_su = Δu, and u(x,s)^ms^{−1/2} → 0 for s → 0 and s → ∞, if x ∈ B(x_0,ρ). So there
 ΔU = c∫_0^∞(∂_s(u^m)+m(m−1)u^{m−2}|∇u|²)s^{−1/2}ds ≥ ½c∫_0^∞u^ms^{−3/2}ds = c′𝖬(x), 𝖬(x) = ∫Πf(y_i)|(x−y_1,…,x−y_m)|^{−mn−1}dy.
Also |D²U| ≤ C𝖬. For x ∈ B(x_0,ρ/2) and y in the support of f, ½|x_0−y| ≤ |x−y| ≤ (3/2)|x_0−y|; so 𝖬(x) is comparable to 𝖬(x_0). By the divergence theorem on B(x_0,ρ/4) there is x_1 with |x_1−x_0| = ρ/4 and |∇U(x_1)| ≥ (ρ/(4n))min_{B(x_0,ρ/4)}ΔU ≥ c_1ρ𝖬(x_0). By the bound for D²U, |∇U| ≥ ½c_1ρ𝖬(x_0) on B(x_1,c_2ρ) ⊂ B(x_0,ρ/2). Finally ρ𝖬(x_0) ≥ cρ(Aρ)^{−mn−1}(∫_{B(x_0,Aρ)}f)^m. ∎

**Proof of Theorem 3.** Let N = max_j‖R_j^{(1)}‖ and J = m_σ(𝒮). N ≥ c by [A, (2.7)], because ‖R_1^{(2)}‖ = ‖R_1^{(1)}‖ by symmetry. If J < 8 there is nothing to prove. Choose Q ∈ 𝒟 with Σ_{R∈𝒮,R⊂Q}σ(R) ≥ ½Jσ(Q). Let 𝒢_1 be the set of the maximal cubes of 𝒮 in Q, 𝒢_{k+1} the set of the maximal cubes of 𝒮 strictly contained in a cube of 𝒢_k, 𝒪_k = ∪𝒢_k; so 𝒪_1 ⊃ 𝒪_2 ⊃ …, and Σ_kσ(𝒪_k) ≥ ½Jσ(Q). Let k_0 = ⌈J/4⌉ ≥ 2. Since (k_0−1)σ(Q) ≤ ¼Jσ(Q),
 ¼Jσ(Q) ≤ Σ_{k≥k_0}σ(𝒪_k) = Σ_{R∈𝒢_{k_0}}Σ_{R′∈𝒮,R′⊂R}σ(R′) ≤ Jσ(𝒪_{k_0}), so σ(𝒪_{k_0}) ≥ ¼σ(Q).
Let f = σ1_{𝒪_{k_0}} (more exactly f = σ1_{𝒪_{k_0}∩{σ≤K}}, K → ∞ at the end). Let R ∈ 𝒢_k, k < k_0. Then f = 0 on S_R, because 𝒪_{k_0}∩R lies in the union of the R′ ∈ 𝒮, R′ ⊊ R. Lemma 2 with the centre x_0 of S_R, ρ = ½ℓ(S_R) and A = 2√n/ϑ (so R ⊂ B(x_0,Aρ)) gives
 ∫_{S_R}|T(f)|^{1/m}dx ≥ c∫_Rf.
The sets S_R, R ∈ 𝒮, are disjoint and lie in Q. Add over R ∈ 𝒢_k and k < k_0; as 𝒪_{k_0} ⊂ 𝒪_k,
 c(k_0−1)∫f ≤ ∫_Q|T(f)|^{1/m}dx ≤ CN^{1/m}σ(𝒪_{k_0})^{1/r}σ(Q)^{1/r′}
by Hölder's inequality as in (3.1). With K → ∞ and σ(𝒪_{k_0}) ≥ ¼σ(Q) we get J ≤ CN^{1/m}. The last statement of the theorem: a ϑ-porous Λ-Carleson family is a union of C(Λ,η) η-thin ϑ-porous families [A, 2.2]; then the proof of Theorem 2 in Section 4 applies word for word, since [A, Propositions 1, 3(a), 4] hold for all n. ∎

---

## 6. What stays open

1. **(M2), p < 2, mp < 2+p′, n ≥ 2, families that are not porous.** There [A, Theorem 2] gives the upper exponent 1/(2mp−2); the truth is expected to be γ, as for n = 1 [heuristic]. It is enough to prove m_σ(𝒮) ≤ C_εN_2^{1/m+ε} for all finite thin families, or the inequality of Theorem 1 with Σ_j|R_j^{(1)}(f,…,f)|^{1/m} for n ≥ 2. The proof in Section 2 uses that F^{1/m} is analytic. For n ≥ 2, |F|^{q} is a subsolution (F = −∇_{x,t}U harmonic gradient) only for q ≥ (n−1)/n, and 1/m is smaller, except for n = m = 2, where it is equal.
 *A precise form of the question (periodic model).* Let f ≥ 0 on the torus 𝕋ⁿ have mean 1, f ≢ 1, let v = −∇U_f, where U_f = π^{−1/2}∫_0^∞(u^m−1)s^{−1/2}ds, and V_0 ∈ ℝⁿ. Is mean Re(f^m+i|V_0+v|)^{1/m} > Re(1+i|V_0|)^{1/m}? For n = 1 this is (2.4). Numerical minimization for n = 2, 3 (few Fourier modes, m = 2 and m → ∞) found no counterexample; the smallest gain was 0.37 of the entropy of f, after normalization, for |V_0| ≥ ½ [numerical]. In the linear model with positive harmonic functions the same functional can decrease slightly for n = 2 [numerical]; so the positivity of the defect Q must be used.
2. The logarithms in [A, Theorem 2(c)] for p > 2 and in the examples. (The upper bounds of Theorem 2 above have no logarithms.)

## 7. Appendix: notes on n ≥ 2 (heuristic, not used, not claimed)

Notes of 29 December, in the order in which they were made; q = 1/m.

**(8)** With F = −∇U, 𝓜 = DF (symmetric, trace −Q): ∫∫tΔ_{n+1}Φ(F) = ∫∫[tD²Φ:(𝓜²+Q𝓜)+Φ_PQ]. For Φ homogeneous of degree q = 1/m and trace-free 𝓜 one needs n²λ_min(D²Φ)+(sum of the others) ≥ 0. With the other requirement Φ_P ≥ 0 this is impossible on the whole half space {P > 0} if q < (n−1)/n (the angular part would have to be a subsolution that decreases at the boundary). So the area integral with a sign must come from another function, or from an averaging argument. In the regime of small steps (plane waves, frozen coefficients) Φ = Re(P+i|V|)^q works for all n and q ∈ (0,1).
**(9)** If the density has gaps (or strong drops) at every generation, the gap lemma (∇U_f cannot be constant on a ball where f = 0, by (2.2)) gives Corollary 1 in all dimensions.
**(10)** Exact statement that would give everything for n ≥ 2 (periodic model): for f ≥ 0 on the torus 𝕋ⁿ with mean 1, v = −∇U_f and V_0 ∈ ℝⁿ, mean Re(f^m+i|V_0+v|)^{1/m} ≥ Re(1+i|V_0|)^{1/m}+(positive gain). Since Re(P+ib)^q increases in |b|, Re(P+i|V|)^q = max_e Re(P+iV·e)^q; so it would be enough to treat one direction e at a time. For fixed V the function f → Re(f^m+iV)^{1/m} is convex (its second derivative is (m−1)f^{m−2}|V|·|w|^{1−2m}sin((2m−1)arg w) > 0 with w^m = f^m+i|V|), so waves orthogonal to e do no harm. Numerical minimization (`code_A/step_check.py`, `step_fix.py`; n = 2, 3, m = ∞, few modes) found no f that violates it [numerical].
**(11) A reduction to convexity.** Let 𝒥[f] = mean Re(f^m+i(y−∂_1U_f))^{1/m} on 𝕋ⁿ. 𝒥 is invariant under translations, so 𝒥[mean f] ≤ 𝒥[f] would follow if 𝒥 were convex in f ≥ 0 (average over the translates of f). Weaker and also sufficient: D²𝒥[f](∂_jf,∂_jf) ≥ 0, because along the heat flow f_λ = e^{λΔ}f one has (d/dλ)𝒥[f_λ] = D𝒥(Δf_λ) = −Σ_jD²𝒥[f_λ](∂_jf_λ,∂_jf_λ). At f = 1 the form D²𝒥 is ≥ 0 (small steps). Test (`code_A/convex_check.py`): already for n = 1 𝒥 is NOT convex (large negative second derivatives where F is near 0). So this way is closed.
**(12) A stochastic version that works in all dimensions, but for another operator.** Let p be the Poisson extension of f to ℝ^{n+1}_+, B the Brownian motion from infinity to the boundary, Y = y+∫m p^{m−1}A∇p·dB, A = rotation in the (t,e)-plane. Then for Φ(u,V) = Re(u^m+iV)^{1/m} the drift of Φ(p(B),Y) is ½[(∂_u²Φ)|∇p|²−m²p^{2m−2}Φ_{PP}|A∇p|²] ≥ 0, since it is an interpolation between ∂_u²Φ ≥ 0 and m(m−1)p^{m−2}Φ_P ≥ 0. So mean Φ(f,Y_end) ≥ Φ(1,y) in every dimension. But the conditional mean of Y_end given the end point is another m-linear operator T̃_e(f,…,f), and Φ is not concave in V for |V| ≤ cu^m, so Jensen's inequality does not transfer the bound to R_e.
**(13) The exact gain for all n, and null forms.** Let F = (P,V) = −∇U, Φ = Φ(P,ϱ), ϱ = |V|; at a point let e_1 = V̂, P_a = ∂_aP = ∂_tV_a, V_{ab} = ∂_aV_b. Integration by parts with the weight t gives
 mean Φ(0)−Φ(∞) = ∫∫{Φ_PQ+t[A(P_1²−V_{11}P_t)+BΣ_{j≥2}(P_j²−V_{jj}P_t)+Φ_{Pϱ}Σ_{j≥2}(P_jV_{1j}−P_1V_{jj})]}, A = Φ_{PP}+Φ_{ϱϱ}, B = Φ_{PP}+Φ_ϱ/ϱ,
and for every c = c(P,ϱ) the null form ∫{c[(div V)²−|DV|²]+∇c·(V div V−½∇|V|²)}dx = 0 can be added. For n = 1 and harmonic Φ this is (2.4). For n ≥ 2 one can ask whether Φ, c exist such that the integrand is ≥ 0 at every point (a linear matrix inequality in the angle θ = arctan(ϱ/P)). Near θ = 0 and near θ = π/2 there is no obstruction; the middle range is a finite problem.
**(14) Results of the linear programme (`code_A/lmi_check.py`).** With Φ(P,ϱ), c(P,ϱ) alone the matrix inequality has solutions only for q = 1/m ≥ (n−1)/n. (Harmonic model with P > 0, `code_A/harm_check.py`: for n = 2 the functional Re(P+i|V|)^q can decrease a little, by at most ≈ 0.1·q·entropy in the examples found; so positivity must come from Q.) Numerics for the true functional, all n = 2, 3, m = 2, ∞: gain/entropy ≥ 0.37 for |V_0| ≥ 0.5 [numerical]. Next: use the linear extension p of f instead of P (Φ(p,V)); then the term (1−q)Φ_P/P also multiplies P_t².
*Result:* with the linear extension p in place of P, i.e. for functionals Φ(p,V), and with the null forms c, the matrix inequality has STRICT solutions for all tested n = 2, 3, 5 and q = 1/2, 1/3, 1/10. So in the regime of slowly varying densities (t|∇P| ≤ ε_0P everywhere) (9.1) should hold in all dimensions. What remains for n ≥ 2 are steps of size one: there P ≠ p^m, Q is not small, and one needs a true one-step inequality on the torus, for some function Φ (see (10)).
**(16) Traps and an extremal principle.** In the model with separated scales, (9.1) can fail only if there is a "trap": a compact set 𝒯 ⊂ ℝⁿ of values Y = V/u^m such that from every Y_0 ∈ 𝒯 some nonconstant step f keeps Y(x) = (Y_0+v(x))/f(x)^m in 𝒯 for all x. Take Y_0 ∈ 𝒯 with |Y_0| maximal: then |Y_0+v(x)| ≤ |Y_0|f(x)^m for all x. So it is enough to exclude this for nonconstant f (mean f = 1). At a critical point x of U_f, v(x) = 0, so f(x) ≥ 1 would be necessary there. *Question:* is f < 1 at the global minimum of U_f? For m = 1 yes (f−1 = (−Δ)^{1/2}U_f). In general f(x)^m−1 = (1/2π)∫_0^∞(U_f(x)−U_{e^{τΔ}f}(x))τ^{−3/2}dτ. The minimum of |Y| over a trap must be < 1 (from mean(P²−|V|²) = 1−|V_0|²+2∫∫PQ).
**(15)** Only |V| ≤ Ku^m matters: for |V| ≥ Ku^m, K large, functions u·ψ(|V|/u^m) with local exponent β = 1/m+C|Y|^{−1/2} have a gain by convexity in u alone. So ψ may be taken quadratic (or any large power) for |Y| ≤ K.

---

## 8. The steps an auditor should attack first

1. Lemma 1(a): the sign of Q (heat formula, integration by parts in s). Test: m = 2, f = 1_{(−1,1)}.
2. Lemma 1(c): p ≤ CP^{1/m} needs m ≥ 2 (the sum over k converges because 1/m < 1). For m = 1, p = P.
3. (2.4): ∂̄F = −iQ/2, the orientation of ∂Ω, the sign of the real part of F^{1/m−1}. This is the only place where n = 1 is used in an essential way.
4. (2.6): the cancellation of the terms with Φ_{PV} and Q² (checked symbolically for three functions Φ), the boundary terms, h = p.
5. (2.9): the inequality H ≥ −Cp and the absorption of ∫∫s|∇p|²/p (needs m > 1; for m = 1 split 2ab ≤ a²/2+2b²).
6. 2.2, 2.7: the choice of a_±, the bounds on the sides x = a_±, where f need not vanish; the limit ε → 0 for bounded f.
7. Section 3: no doubling property of σ is used; Step 2 replaces it.
8. Section 4: M ≤ CN^{1/m} is used in the form N ≥ cM^m in the case M > [w]^κ.
9. Lemma 2: ΔU ≥ c𝖬 uses f = 0 near the point; the comparison of 𝖬(x) and 𝖬(x_0).
10. Proof of Theorem 3: the choice of k_0 uses that J is the supremum over all Q.

## 9. Literature

* [A] = `constructor_A.md` of this folder (frozen, md5 8bf0e039801f336754077cead527b6a8).
* E. M. Stein, *Note on the class L log L*, Studia Math. 32 (1969); A. Zygmund, *Trigonometric Series*, VII.2: for m = 1, f ≥ 0 and the Hilbert (Riesz) transform in L¹ give f log f ∈ L¹. Theorem 1 is the m-linear version for n = 1. We do not know a source for it.
* E. M. Stein, G. Weiss, *On the theory of harmonic functions of several variables I*, Acta Math. 103 (1960): |F|^q is subharmonic for q ≥ (n−1)/n; the reason why Section 2 does not extend directly to n ≥ 2.
* J. Bourgain, T. Wolff, *A remark on gradients of harmonic functions in dimension ≥ 3*, Colloq. Math. 60/61 (1990): for n ≥ 2 a harmonic gradient can vanish on a set of positive measure of the boundary; a warning for small q (their functions are not of the form used here: P > 0 and Q ≥ 0).
* L. Grafakos, R. H. Torres, *Multilinear Calderón–Zygmund theory*, Adv. Math. 165 (2002): bounds L^m×…×L^m → L¹ (used in 2.7).

## 10. Proposed text for the sheet

(M2), equal weights: against all components of the m-linear Riesz transforms on ℝ the largest loss of a sparse operator on L^{mp}(w) is, for every m ≥ 2 and 1 < p < ∞, of the order [w]^{γ} with γ = 1/(mp+2) for p ≥ 2 and γ = max(1/(mp+p′),1/(2mp+p−2)) for p < 2 (up to logarithms in the examples); in terms of the norm N it is N^{1+δ}, δ = 1/(m+1) for p ≥ 2 and δ = max(1/(m−1+p′),1/(2m)) for p < 2. For n ≥ 2 the same holds for p ≥ 2, for p < 2 if mp ≥ 2+p′, and in the remaining cases for porous sparse families. The new tool is an m-linear version of the theorem of Zygmund and Stein: f log f is controlled by |R^{(1)}(f,…,f)|^{1/m}.
