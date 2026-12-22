Curated by Paata Ivanisvili

# Blind reconstruction C — the version with a weight (problem N187), level 3

THIRD VERSION, 22 December 2026, 02:00 PT. Sections 1 and 2 contain complete proofs. Written from `blind_statements_C.md` and my own reports A and B (quoted as [A], [B]) alone.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem 9** (one weight w_N for all Ξ with N points, loss (1+log(1+log N))^4) | **VALID**, complete proof in Section 2, for the weight named in the statement; the exponent 4 can be replaced by ½ |
| **Theorem W** (new): every finite Ξ ⊂ ℝ has a C-good pair (w,(u_j)) with an **absolute** constant C and w = 1_J, J an interval, [−½,3/2] ⊂ J ⊂ [−1,2] | **proved**, Section 1 |

The two theorems are not comparable: in Theorem 9 the weight depends only on N; in Theorem W the interval J depends on Ξ (most intervals J work, see 1.7), but nothing is lost.

## 1. An absolute constant for a weight

**Theorem W.** *There is an absolute constant C_W with the following property. For every finite multiset Ξ of N ≥ 1 real numbers there are an interval J = [a,b] with −1 ≤ a ≤ −½ and 3/2 ≤ b ≤ 2 and a basis u_1,…,u_N of H(Ξ) which is orthonormal in L²(J) and satisfies sup_{x∈[0,1]}|u_j(x)| ≤ C_W for all j.*

The weight w = 1_J satisfies 1_I ≤ w ≤ 1_{3I}. So in the weighted form the question has a positive answer, without any loss.

*Idea.* On H = H(Ξ) ⊂ L²(J) the operator D = −i d/dx differs from a self-adjoint operator only by boundary terms of rank two. The eigenfunctions of a suitable self-adjoint operator form an orthonormal basis. On I they are plane waves up to an error which is a truncated Fourier integral of two fixed functions, evaluated at the eigenvalue. Averaging over a family of self-adjoint operators turns the sum over the eigenvalues into an integral dλ, and the Carleson–Hunt theorem bounds this integral.

### 1.0 Tools

- **(N)** (Nikolskii type inequality, in the statements file; proof in [A], (5.4)) |f(x)|² ≤ (N/δ)∫_{x−δ}^{x+δ}|f|² for f ∈ H(Ξ), x ∈ ℝ, δ > 0.
- **(CH)** (Carleson–Hunt theorem for p = 2) There is a constant C_0 with ‖sup_{n≥0}|S_ng|‖_{L²(𝕋)} ≤ C_0‖g‖_{L²(𝕋)} for all g ∈ L²(𝕋), where S_ng(θ) = Σ_{|k|≤n}ĝ(k)e^{ikθ}. Sources: L. Carleson, *On convergence and growth of partial sums of Fourier series*, Acta Math. 116 (1966), 135–157; R. A. Hunt, *On the convergence of Fourier series*, in: Orthogonal Expansions and their Continuous Analogues (Proc. Conf., Edwardsville, Ill., 1967), Southern Illinois Univ. Press 1968, 235–255 (Theorem 1 there: ‖sup_n|S_ng|‖_p ≤ C_p‖g‖_p, 1 < p < ∞). See Section 5 for the check of the source.
- **(R)** (Rellich) If A_0, B are Hermitian operators on a finite-dimensional Hilbert space, then A_0+sB, s ∈ ℝ, has an orthonormal basis of eigenvectors v_j(s) with eigenvalues λ_j(s) such that v_j and λ_j are real-analytic functions of s ∈ ℝ. Source: T. Kato, *Perturbation Theory for Linear Operators*, Chapter II, §6.1–6.2.
- **(Abs)** (absorption, Theorem 2 of [A]) If an orthonormal basis f_1,…,f_N of a space of bounded functions on X has N^{−1}Σ_j sup_X|f_j|² ≤ M², then there is an orthonormal basis with sup_X|g_j| ≤ 8M.

**Lemma C1 (continuous form of (CH)).** *With C_H = 2πC_0² we have for every continuous function f on [0,1]*

∫_ℝ sup_{0≤x≤1}|∫_0^x f(t)e^{−iλt}dt|² dλ ≤ C_H∫_0^1|f|²dt.

*Proof.* For M ≥ 1 let c_k = f(k/M), 0 ≤ k < M, and f_M = Σ_kc_k1_{[k/M,(k+1)/M)}. Let θ = −λ/M and P_m(θ) = Σ_{0≤k<m}c_ke^{ikθ}, 0 ≤ m ≤ M. For m/M ≤ x ≤ (m+1)/M

|∫_0^x f_M(t)e^{−iλt}dt| ≤ |P_m(θ)|·|∫_0^{1/M}e^{−iλt}dt| + ‖f‖_∞/M ≤ (|P_m(θ)| + ‖f‖_∞)/M.

The polynomial g(θ) = Σ_kc_ke^{i(k+M)θ} has all its frequencies in [M,2M−1], so S_{M+m−1}g(θ) = e^{iMθ}P_m(θ) for 1 ≤ m ≤ M, and max_m|P_m| ≤ sup_n|S_ng|. By (CH), ∫_{−π}^{π}max_m|P_m(θ)|²dθ ≤ 2πC_0²Σ_k|c_k|². With λ = −Mθ,

∫_{|λ|≤πM} M^{−2}max_m|P_m(−λ/M)|²dλ ≤ 2πC_0²·M^{−1}Σ_k|f(k/M)|²,

and the function ‖f‖_∞/M has norm ‖f‖_∞(2π/M)^{1/2} → 0 in L²(|λ| ≤ πM). As M → ∞, M^{−1}Σ_k|f(k/M)|² → ∫_0^1|f|², and f_M → f uniformly on [0,1), so for each λ the supremum for f_M converges to the supremum for f. Fatou's lemma gives the claim. ∎

### 1.1 The choice of J

For real a < b let K^{[a,b]} be the reproducing kernel of H with the inner product of L²(a,b): f(y) = ∫_a^b f(x)\overline{K^{[a,b]}(x,y)}dx for f ∈ H. (Functions in H are analytic, so this is an inner product on H.) If h = (h_1,…,h_N)^T is a basis of H, written as a column, and Γ = ∫_a^b h(x)h(x)*dx, then

K^{[a,b]}(x,y) = h(y)*Γ^{−1}h(x), x, y ∈ ℝ.

Since ∂_aΓ = −h(a)h(a)* and ∂_bΓ = h(b)h(b)*, we get for all x ∈ ℝ

∂_aK^{[a,b]}(x,x) = |K^{[a,b]}(x,a)|², ∂_bK^{[a,b]}(x,x) = −|K^{[a,b]}(x,b)|². (1.1)

If x ∈ I and [a,b] ⊃ [−½,3/2], then (N) with δ = ½ gives 0 ≤ K^{[a,b]}(x,x) ≤ 2N. Integrate (1.1): for x ∈ I

∫_{−1}^{−1/2}|K^{[a,b]}(x,a)|²da ≤ 2N (3/2 ≤ b ≤ 2), ∫_{3/2}^{2}|K^{[a,b]}(x,b)|²db ≤ 2N (−1 ≤ a ≤ −½).

So the integral of ∫_I(|K^{[a,b]}(x,a)|²+|K^{[a,b]}(x,b)|²)dx over the square 𝒮 = [−1,−½]×[3/2,2] is at most ½·2N+½·2N = 2N. Since |𝒮| = ¼, there is (a,b) ∈ 𝒮 with

∫_I(|K^{[a,b]}(x,a)|²+|K^{[a,b]}(x,b)|²)dx ≤ 8N. (1.2)

Fix such a pair, J = [a,b], K = K^J, ⟨f,g⟩ = ∫_J f\bar g, ‖f‖² = ⟨f,f⟩, and k_p = K(·,p) for p ∈ {a,b}. We have shown

K(x,x) ≤ 2N for x ∈ I, ∫_I(|k_a|²+|k_b|²)dx ≤ 8N. (1.3)

### 1.2 Self-adjoint operators

H is invariant under D = −i d/dx. For p ∈ {a,b} let Q_pf = f(p)k_p. Then ⟨Q_pf,g⟩ = f(p)\overline{g(p)}, so Q_p is self-adjoint, Q_p ≥ 0, of rank at most 1. For f, g ∈ H

⟨Df,g⟩ − ⟨f,Dg⟩ = −i∫_J(f\bar g)′dx = −i(f(b)\overline{g(b)} − f(a)\overline{g(a)}),

that is, D − D* = −i(Q_b − Q_a). For s ∈ [0,1] let

A_s = ½(D+D*) + s(Q_a+Q_b) = D + (s+i/2)Q_b + (s−i/2)Q_a. (1.4)

(The second equality follows from D* = D + i(Q_b−Q_a).) A_s is self-adjoint on (H,⟨·,·⟩).

### 1.3 Averaging over s

By (R) there are real-analytic eigenvalues λ_j(s) and orthonormal bases of eigenvectors v_j(s), 1 ≤ j ≤ N. Let

m_j(s) = |v_j(s)(a)|² + |v_j(s)(b)|² = ⟨(Q_a+Q_b)v_j,v_j⟩.

Differentiating λ_j = ⟨A_sv_j,v_j⟩ and using ‖v_j(s)‖ = 1 we get λ_j′(s) = m_j(s) ≥ 0.

**Lemma C2.** *For every Borel function F ≥ 0 on ℝ: ∫_0^1Σ_j m_j(s)F(λ_j(s))ds ≤ 2∫_ℝF(λ)dλ.*

*Proof.* λ_j is C¹ and nondecreasing, so ∫_0^1λ_j′(s)F(λ_j(s))ds = ∫_{λ_j(0)}^{λ_j(1)}F(λ)dλ. The sum over j is ∫F(λ)n(λ)dλ with n(λ) = #{j : λ_j(0) ≤ λ < λ_j(1)} for almost all λ, and n(λ) = #{j : λ_j(0) ≤ λ} − #{j : λ_j(1) ≤ λ}, because λ_j(0) ≤ λ_j(1). Let μ_1(s) ≤ … ≤ μ_N(s) be the eigenvalues of A_s in increasing order. A_1−A_0 = Q_a+Q_b has rank at most 2, so the min-max principle gives μ_i(1) ≤ μ_{i+2}(0) for i+2 ≤ N. If p eigenvalues of A_0 are ≤ λ, then at least p−2 eigenvalues of A_1 are ≤ λ. So n(λ) ≤ 2. ∎

### 1.4 The eigenfunctions

Let s ∈ [0,1], A_sv = λv, ‖v‖ = 1. By (1.4), −iv′ + R = λv with R = (s+i/2)v(b)k_b + (s−i/2)v(a)k_a. So v′ = iλv − iR, (e^{−iλx}v)′ = −ie^{−iλx}R, and

e^{−iλx}v(x) = v(0) − i∫_0^x e^{−iλt}R(t)dt. (1.5)

For p ∈ {a,b} let 𝒞_p(λ) = sup_{0≤x≤1}|∫_0^x e^{−iλt}k_p(t)dt|, and F = 𝒞_a²+𝒞_b². These are continuous functions of λ. Since |s ± i/2| ≤ 5^{1/2}/2, (1.5) and the Cauchy–Schwarz inequality give

sup_I|v|² ≤ (|v(0)| + (5^{1/2}/2)(|v(b)|𝒞_b(λ)+|v(a)|𝒞_a(λ)))² ≤ 2|v(0)|² + (5/2)(|v(a)|²+|v(b)|²)F(λ). (1.6)

### 1.5 End of the proof

By Lemma C1 for f = k_a, k_b and (1.3), ∫_ℝF dλ ≤ 8C_HN. For every s, Σ_j|v_j(s)(0)|² = K(0,0) ≤ 2N. By (1.6) and Lemma C2

∫_0^1Σ_j sup_I|v_j(s)|²ds ≤ 4N + (5/2)·2·8C_HN = (4+40C_H)N.

So there is an s ∈ [0,1] for which the orthonormal basis v_1(s),…,v_N(s) of H ⊂ L²(J) satisfies N^{−1}Σ_jsup_I|v_j(s)|² ≤ 4+40C_H. By (Abs) for X = I there is an orthonormal basis u_1,…,u_N of H ⊂ L²(J) with sup_I|u_j| ≤ 8(4+40C_H)^{1/2} =: C_W. ∎

### 1.6 What was used

Neither the splitting theorem (Theorem 6) nor the selection theorem (Theorem 1) is needed, and no reduction to clusters. The deep ingredient is the Carleson–Hunt theorem. It enters because the supremum over x ∈ I stands inside the sum over the eigenvalues.

### 1.7 Remarks

1. *Most intervals work.* By Chebyshev's inequality the set of (a,b) ∈ 𝒮 for which the left side of (1.2) exceeds 2N/η has measure at most η. So for every η ∈ (0,¼) all (a,b) ∈ 𝒮 outside a set of measure η have an orthonormal basis of H(Ξ) ⊂ L²(J) with sup_I|u_j| ≤ Cη^{−1/2}.
2. *Relation to Theorem 5 of part B.* The inner product of L²(J) lies between ‖·‖²_{L²(I)} and ‖·‖²_{L²(3I)}. So Theorem W contains the first part of Theorem 5 (existence of an inner product), with a new and shorter proof.
3. *A bound for a given interval.* The proof shows: for every interval J with [−½,3/2] ⊂ J ⊂ 3I and every Ξ there is an orthonormal basis of H(Ξ) ⊂ L²(J) with

   sup_I|u_j|² ≤ C(1 + N^{−1}∫_I(|K^J(x,a)|²+|K^J(x,b)|²)dx). (1.7)

## 2. Theorem 9 with the weight w_N

We prove Theorem 9 for the weight of the statement with (1+log(1+log N))^{1/2} in the place of the fourth power.

Let I_1 = [−½,3/2]. C_6 is the constant of Theorem 6. ‖·‖_J is the norm of L²(J). Constants C_7, C_8, C_0, chosen in this order, are absolute; C_0 ≥ e.

### 2.1 The weight

Let A = log(C_0N) ≥ 1, g(x) = e^{−2A}cosh(2A(x−½)), w = w_N = e^{−2g}1_{3I}.

- For x ∈ I_1, g(x) ≤ e^{−2A}cosh(2A) ≤ 1. So e^{−2} ≤ w ≤ 1 on I_1 ⊃ I, and w ≤ 1_{3I}.
- g(−1) = g(2) = e^{−2A}cosh(3A) ≥ e^A/2 = C_0N/2.
- g is entire and Re g(x+iy) = g(x)cos(2Ay). For |y| ≤ y_0 := π/(8A) (≤ ½) this is at least g(x)/2^{1/2} ≥ 0.

### 2.2 Groups and merged groups

Let Ξ = Ξ_1 ∪ … ∪ Ξ_r be the partition of Theorem 6 with ε = ½, n_i = #Ξ_i, c_i the midpoint of the convex hull of Ξ_i, T_i = max(n_i, diam Ξ_i) ≥ 1. Then

Σ_iT_i ≤ (1+2C_6)N, (2.1)

Σ_i‖v_i‖_I² ≤ C_6‖v‖_{I_1}² ≤ C_6e²‖v‖_w² for v = Σv_i ∈ H(Ξ), v_i ∈ H(Ξ_i). (2.2)

Let K_1 = C_8A² and Q_i = [c_i−K_1T_i, c_i+K_1T_i]. Put i and l into the same class if Q_i and Q_l lie in the same component of ∪Q_i. Let Λ_1,…,Λ_q be the unions of the Ξ_i over the classes, N_j = #Λ_j. Since Ξ_i ⊂ Q_i,

diam Λ_j ≤ 2K_1Σ_{Ξ_i⊂Λ_j}T_i, and |c_i−c_l| > K_1(T_i+T_l) if Ξ_i, Ξ_l lie in different Λ_j. (2.3)

### 2.3 Growth in one group

**Lemma C3.** *Let u ∈ H(Ξ_i) and ũ(z) = e^{−ic_iz}u(z). Then |ũ(z)| ≤ e^{C_7T_i}‖u‖_I for all z ∈ ℂ with |z−½| ≤ 2; C_7 = 32.*

*Proof.* Let n = n_i, T = T_i. The function x ↦ ũ(5x) belongs to H(5(Ξ_i−c_i)), and |5(ξ−c_i)| ≤ 5T/2 = K′n/2 with K′ = 5T/n. Lemma L6 of [A] for this set, K = K′ and x_0 = 1/20 says: if |z−¼| ≤ 5/2, then ũ(z) = Σ_{j<n}q_jũ(¼+j/(2T)) with Σ|q_j| ≤ e^{30T}. The nodes are in [¼,¾], because n ≤ T. By (N) with δ = ¼, |ũ| ≤ 2n^{1/2}‖u‖_I on [¼,¾]. If |z−½| ≤ 2, then |z−¼| ≤ 5/2, so |ũ(z)| ≤ 2T^{1/2}e^{30T}‖u‖_I ≤ e^{32T}‖u‖_I. ∎

### 2.4 Different merged groups are almost orthogonal

**Lemma C4.** *If C_8 and then C_0 are large enough, then |⟨u,v⟩_w| ≤ (C_0N)^{−6}‖u‖_I‖v‖_I for u ∈ H(Ξ_i), v ∈ H(Ξ_l) with Ξ_i, Ξ_l in different merged groups.*

*Proof.* By symmetry let c_i > c_l. Let v^#(z) = \overline{v(\bar z)}. The function

G(z) = u(z)v^#(z)e^{−2g(z)} = e^{i(c_i−c_l)z}ũ(z)ṽ^#(z)e^{−2g(z)}

is entire, and ⟨u,v⟩_w = ∫_{−1}^2G(x)dx. By Cauchy's theorem this is the integral of G over the other three sides of the rectangle with vertices −1, 2, 2+iy_0, −1+iy_0, which lies in |z−½| ≤ 2 since (3/2)²+¼ ≤ 4. On the rectangle |ũṽ^#| ≤ e^{C_7(T_i+T_l)}‖u‖_I‖v‖_I. On the upper side |e^{i(c_i−c_l)z}| = e^{−(c_i−c_l)y_0} and |e^{−2g}| ≤ 1. On the vertical sides |e^{i(c_i−c_l)z}| ≤ 1 and |e^{−2g}| ≤ exp(−2^{1/2}·C_0N/2). So

|⟨u,v⟩_w| ≤ (3e^{−|c_i−c_l|π/(8A)} + e^{−C_0N/2^{1/2}})e^{C_7(T_i+T_l)}‖u‖_I‖v‖_I.

By (2.3) the first exponent plus C_7(T_i+T_l) is at most −(πC_8/8−C_7)A(T_i+T_l) ≤ −8A, if C_8 ≥ 8(C_7+4)/π, because T_i+T_l ≥ 2. By (2.1) the second exponent plus C_7(T_i+T_l) is at most −(C_0/2^{1/2}−C_7(1+2C_6))N ≤ −C_0N/2 for large C_0. So the factor is at most 3(C_0N)^{−8}+e^{−C_0N/2} ≤ (C_0N)^{−6} for large C_0. ∎

*Consequence.* Let f ∈ H(Λ_j), f′ ∈ H(Λ_{j′}), j ≠ j′. By (2.2) applied to f and to f′ and the Cauchy–Schwarz inequality for the at most N groups,

|⟨f,f′⟩_w| ≤ (C_0N)^{−6}(Σ_i‖f_i‖_I)(Σ_l‖f′_l‖_I) ≤ (C_0N)^{−6}·N·C_6e²‖f‖_w‖f′‖_w ≤ (C_0N)^{−4}‖f‖_w‖f′‖_w, (2.4)

if C_0 ≥ C_6e².

### 2.5 Bases in the merged groups

**Lemma C5.** *Let Λ be a multiset of n ≥ 1 real numbers, K = max(1, diam Λ/n). The space H(Λ) has a basis which is orthonormal in L²(w) and satisfies sup_I|v|² ≤ C(1+log K) for all its elements v.*

*Proof.* Let φ(x) = ½+(2/3)(x−½); it maps 3I onto I_1. For f ∈ H(Λ) the function f∘φ belongs to H((2/3)Λ), and ‖f∘φ‖²_{3I} = (3/2)‖f‖²_{I_1} ≤ (3/2)e²‖f‖_w². Apply the statement "from A, proof of Theorem 3" to (2/3)Λ (compare [A], 5.3–5.5). It gives finitely many linear functionals ψ_y(f) = ⟨f∘φ,a_y⟩_{L²(3I)} on H(Λ) with

|ψ_y(f)|² ≤ (3/2)e²‖f‖_w², Σ_y|ψ_y(f)|² ≤ C(K+1)(3/2)e²‖f‖_w², (3/4)sup_I|f| ≤ max{(3/2)^{1/2}e‖f‖_w, 3n^{1/2}max_y|ψ_y(f)|};

here d(x) ≥ ¾ was used for φ(x) ∈ I, that is, for −¼ ≤ x ≤ 5/4. So Theorem 1 of [A] applies to the vectors which represent ((3/2)e²)^{−1/2}ψ_y in (H(Λ),⟨·,·⟩_w), with B = max(1, C(K+1)). It gives an orthonormal basis with |ψ_y(v)|² ≤ C C_1(B)²/n, C_1(B)² = C(1+log B). ∎

Take such a basis in every H(Λ_j) ⊂ L²(w), and let e_1,…,e_N be all these functions. With K_j = max(1,diam Λ_j/N_j), Lemma C5, Jensen's inequality for the concave function log, (2.3) and (2.1)

N^{−1}Σ_k sup_I|e_k|² ≤ CΣ_j(N_j/N)(1+log K_j) ≤ C(1+log(Σ_jN_jK_j/N)) ≤ C(1+log(1+2K_1(1+2C_6))) ≤ C′(1+log(1+log N)), (2.5)

because K_1 = C_8log²(C_0N).

### 2.6 End of the proof

The Gram matrix of (e_k) in L²(w) is 1+E, where E_{kl} = 0 if e_k, e_l are in the same H(Λ_j) and |E_{kl}| ≤ (C_0N)^{−4} otherwise, by (2.4). So ‖E‖ ≤ (C_0N)^{−3} ≤ ½. Hence (e_k) is a basis of H(Ξ), and f_k = Σ_l((1+E)^{−1/2})_{lk}e_l (or with the transposed matrix, according to the convention for the Gram matrix) is an orthonormal basis of H(Ξ) ⊂ L²(w). By (N) with δ = ½, |e_l| ≤ (2N)^{1/2}‖e_l‖_{I_1} ≤ e(2N)^{1/2} on I. Since |(1+t)^{−1/2}−1| ≤ |t| for |t| ≤ ½, we have on I

|f_k−e_k| ≤ ‖(1+E)^{−1/2}−1‖(Σ_l|e_l|²)^{1/2} ≤ (C_0N)^{−3}·2^{1/2}eN ≤ 1.

So N^{−1}Σ_ksup_I|f_k|² ≤ 2N^{−1}Σ_ksup_I|e_k|²+2 ≤ C(1+log(1+log N)). By (Abs) there is an orthonormal basis u_1,…,u_N of H(Ξ) ⊂ L²(w_N) with

sup_I|u_j| ≤ C(1+log(1+log N))^{1/2}. ∎

*With the weaker form of Theorem 1 quoted in the statements file*, C_1(B) = C(1+log B)^4, the same proof gives exactly the fourth power: in (2.5) use the concavity of t ↦ (7+log t)^8 on [1,∞).

(Sections 3–6: attempts to refute, universal weight without loss, numerical checks, literature — in preparation.)
