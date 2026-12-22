Curated by Paata Ivanisvili

# Blind reconstruction C — the version with a weight (problem N187), level 3

FOURTH VERSION, 22 December 2026, 02:10 PT. Written from `blind_statements_C.md` and my own reports A and B (quoted as [A], [B]) alone. Sections 1 and 2 contain complete proofs.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem U** (new): for **every** finite Ξ the space H(Ξ) has a basis which is orthonormal in L²(3I) and satisfies sup_I\|u_j\| ≤ C, C **absolute**. So the single weight w = 1_{3I} works for all Ξ and all N, without any loss | **proved**, Section 1 |
| **Theorem 9**, first part (there is a weight w_N depending only on N) | **VALID**; it follows from Theorem U with w_N = 1_{3I} for all N, and the factor (1+log(1+log N))^4 can be omitted |
| **Theorem 9**, second part (the special weight w_N(x) = exp(−2e^{−2A}cosh(2A(x−½)))1_{3I}(x)) | **VALID**, complete proof in Section 2; the exponent 4 can be replaced by ½ |

Theorem U answers the question in the weighted form completely, with the most natural weight. It also contains the first part of Theorem 5, Theorem 7 and Corollary 8 of part B and Theorem 3 and Corollary 4 of part A, all with absolute constants. The proof uses none of them. It is short; its only deep ingredient is the Carleson–Hunt theorem.

## 1. One weight for all frequency sets, without loss

For a finite multiset Z of N ≥ 1 **complex** numbers let H(Z) = span{x^re^{iζx} : ζ ∈ Z, 0 ≤ r < m(ζ)}. (These are exactly the finite-dimensional translation invariant spaces of continuous functions on ℝ. For the question of the sheet only real Z are needed.)

**Theorem U.** *There is an absolute constant C_U with the following property. Let Z be a finite multiset of N ≥ 1 complex numbers, let J = (a,b) be a bounded interval and d(x) = min(x−a, b−x). Then H(Z) has a basis u_1,…,u_N which is orthonormal in L²(J) and satisfies*

|u_j(x)| ≤ C_U d(x)^{−1/2} for all x ∈ J and j = 1,…,N.

**Corollary.** *For every finite multiset Ξ of real numbers H(Ξ) has a basis u_1,…,u_N, orthonormal in L²(3I), with sup_I|u_j| ≤ C_U.* (Take J = (−1,2); then d ≥ 1 on I.)

*Idea.* On H = H(Z) ⊂ L²(J) the operator D = −i d/dx differs from a self-adjoint operator A only by boundary terms of rank two. The eigenfunctions of A form an orthonormal basis. Away from the end points they are plane waves up to an error, which is a truncated Fourier integral of two fixed functions k_a, k_b, evaluated at the eigenvalue. Two things are needed. (1) k_a and k_b are not large inside J; this follows from an exact identity (Lemma 1.2). (2) A sum over the eigenvalues must be compared with an integral dλ. For this we let A vary in a one-parameter family and average (Lemma 1.3). The Carleson–Hunt theorem then bounds the average of sup|v_j|² over the basis, and absorption (Theorem 2 of [A]) gives the bound for every function.

### 1.0 Tools

- **(CH)** (Carleson–Hunt theorem for p = 2) There is a constant C_0 with ‖sup_{n≥0}|S_ng|‖_{L²(𝕋)} ≤ C_0‖g‖_{L²(𝕋)} for all g ∈ L²(𝕋), S_ng(θ) = Σ_{|k|≤n}ĝ(k)e^{ikθ}. Sources: L. Carleson, *On convergence and growth of partial sums of Fourier series*, Acta Math. 116 (1966), 135–157; R. A. Hunt, *On the convergence of Fourier series*, in: Orthogonal Expansions and their Continuous Analogues (Proc. Conf., Edwardsville, Ill., 1967), Southern Illinois Univ. Press 1968, 235–255. (Check of the source: Section 5.)
- **(R)** (Rellich) If A_0, B are self-adjoint operators on a finite-dimensional Hilbert space, then A_0+sB, s ∈ ℝ, has an orthonormal basis of eigenvectors v_j(s) with eigenvalues λ_j(s) such that all v_j and λ_j are real-analytic functions of s ∈ ℝ. Source: T. Kato, *Perturbation Theory for Linear Operators*, Chapter II, §6.1–6.2.
- **(Abs)** (absorption, Theorem 2 of [A] with C_2 = 8) If f_1,…,f_N is an orthonormal basis of an N-dimensional inner product space of bounded functions on a set X and N^{−1}Σ_j sup_X|f_j|² ≤ M², then the space has an orthonormal basis g_1,…,g_N with sup_X|g_j| ≤ 8M.

**Lemma 1.1 (continuous form of (CH)).** *Let C_H = 2πC_0². For every compact interval S with left end point σ and every continuous function f on S*

∫_ℝ sup_{x∈S}|∫_σ^x f(t)e^{−iλt}dt|² dλ ≤ C_H∫_S|f|²dt.

*Proof.* By the substitution t = σ+|S|t′, λ = λ′/|S| both sides are |S| times the corresponding quantities for S = [0,1]. So let S = [0,1]. For M ≥ 1 let c_k = f(k/M), 0 ≤ k < M, and f_M = Σ_kc_k1_{[k/M,(k+1)/M)}. Let θ = −λ/M and P_m(θ) = Σ_{0≤k<m}c_ke^{ikθ}, 0 ≤ m ≤ M. For m/M ≤ x ≤ (m+1)/M

|∫_0^x f_M(t)e^{−iλt}dt| ≤ |P_m(θ)|·|∫_0^{1/M}e^{−iλt}dt| + ‖f‖_∞/M ≤ (|P_m(θ)| + ‖f‖_∞)/M.

The polynomial g(θ) = Σ_kc_ke^{i(k+M)θ} has its frequencies in [M,2M−1], so S_{M+m−1}g(θ) = e^{iMθ}P_m(θ) for 1 ≤ m ≤ M. Hence max_m|P_m| ≤ sup_n|S_ng|, and by (CH) ∫_{−π}^{π}max_m|P_m(θ)|²dθ ≤ 2πC_0²Σ_k|c_k|². With λ = −Mθ

∫_{|λ|≤πM}M^{−2}max_m|P_m(−λ/M)|²dλ ≤ 2πC_0²·M^{−1}Σ_k|f(k/M)|²,

and the constant function ‖f‖_∞/M has the norm ‖f‖_∞(2π/M)^{1/2} → 0 in L²(|λ| ≤ πM). As M → ∞, M^{−1}Σ_k|f(k/M)|² → ∫_0^1|f|², and f_M → f uniformly on [0,1), so for each λ the supremum for f_M tends to the supremum for f. Fatou's lemma gives the claim. ∎

### 1.1 The kernel and an identity

Let H = H(Z), ⟨f,g⟩ = ∫_J f\bar g dx, ‖f‖² = ⟨f,f⟩, ℓ = b−a. The functions of H are entire, so ⟨·,·⟩ is an inner product on H. Let K be the reproducing kernel of (H,⟨·,·⟩): for an orthonormal basis (e_j) of H

K(x,y) = Σ_je_j(x)\overline{e_j(y)} (x, y ∈ ℝ), f(y) = ⟨f,K(·,y)⟩ (f ∈ H, y ∈ ℝ).

So ∫_JK(x,x)dx = N, and ∫_J|K(x,y)|²dx = K(y,y) for y ∈ ℝ. Let k_a = K(·,a), k_b = K(·,b). The space H is invariant under D = −i d/dx.

**Lemma 1.2.** (a) K(·,·) *satisfies* (d/dx)K(x,x) = |k_b(x)|² − |k_a(x)|² *for x ∈ ℝ.*

(b) ∫_J(x−a)|k_a(x)|²dx + ∫_J(b−x)|k_b(x)|²dx = N.

*Proof.* (a) Since e_j′ ∈ H, e_j′ = Σ_k⟨e_j′,e_k⟩e_k. Therefore

(d/dx)K(x,x) = Σ_j(e_j′\bar e_j+e_j\overline{e_j′})(x) = Σ_{j,k}(⟨e_j′,e_k⟩+⟨e_j,e_k′⟩)e_k(x)\overline{e_j(x)};

in the second sum the names of j and k were exchanged. Now ⟨e_j′,e_k⟩+⟨e_j,e_k′⟩ = ∫_J(e_j\bar e_k)′dx = e_j(b)\overline{e_k(b)} − e_j(a)\overline{e_k(a)}, and Σ_{j,k}e_j(p)\overline{e_k(p)}e_k(x)\overline{e_j(x)} = |K(x,p)|².

(b) Let c = (a+b)/2. Integrate by parts and use (a), K(a,a) = ∫_J|k_a|², K(b,b) = ∫_J|k_b|²:

N = ∫_JK(x,x)dx = (ℓ/2)(K(b,b)+K(a,a)) − ∫_J(x−c)(|k_b|²−|k_a|²)dx = ∫_J(ℓ/2−x+c)|k_b|²dx + ∫_J(ℓ/2+x−c)|k_a|²dx,

and c+ℓ/2 = b, c−ℓ/2 = a. ∎

*Remark.* K(a,a) can be as large as N²/ℓ (one point of multiplicity N). So k_a can be very large near a. By (b) the mass of k_a at distance ≥ δ from a is nevertheless at most N/δ. This is what makes a fixed interval J possible.

### 1.2 Self-adjoint operators

For p ∈ {a,b} let Q_pf = f(p)k_p. Then ⟨Q_pf,g⟩ = f(p)\overline{g(p)}, so Q_p is self-adjoint, Q_p ≥ 0, of rank at most 1. For f, g ∈ H

⟨Df,g⟩ − ⟨f,Dg⟩ = −i∫_J(f\bar g)′dx = −i(f(b)\overline{g(b)} − f(a)\overline{g(a)}),

that is, D − D* = −i(Q_b − Q_a). For s ∈ [0,1] let

A_s = ½(D+D*) + s(Q_a+Q_b) = D + (s+i/2)Q_b + (s−i/2)Q_a. (1.1)

(The second equality follows from D* = D+i(Q_b−Q_a).) A_s is self-adjoint. By (R) there are real-analytic eigenvalues λ_j(s) and orthonormal bases of eigenvectors v_j(s), 1 ≤ j ≤ N. Let

m_j(s) = |v_j(s)(a)|² + |v_j(s)(b)|² = ⟨(Q_a+Q_b)v_j(s),v_j(s)⟩.

If we differentiate λ_j = ⟨A_sv_j,v_j⟩ and use ‖v_j(s)‖ = 1, we get λ_j′(s) = m_j(s) ≥ 0.

**Lemma 1.3 (averaging).** *For every continuous function F ≥ 0 on ℝ:* ∫_0^1Σ_jm_j(s)F(λ_j(s))ds ≤ 2∫_ℝF(λ)dλ.

*Proof.* λ_j is C¹ and nondecreasing, so ∫_0^1λ_j′(s)F(λ_j(s))ds = ∫_{λ_j(0)}^{λ_j(1)}F(λ)dλ. The sum over j is ∫F(λ)n(λ)dλ with n(λ) = #{j : λ_j(0) ≤ λ < λ_j(1)}. Since λ_j(0) ≤ λ_j(1), n(λ) = n_0(λ)−n_1(λ), where n_s(λ) is the number of eigenvalues of A_s which are ≤ λ, with multiplicities. A_1−A_0 = Q_a+Q_b has rank at most 2. By the min-max principle the (i+2)-nd eigenvalue of A_0 in increasing order is at least the i-th eigenvalue of A_1. So n_1(λ) ≥ n_0(λ)−2, that is, n(λ) ≤ 2. ∎

### 1.3 The eigenfunctions

Let s ∈ [0,1], A_sv = λv, ‖v‖ = 1, m = |v(a)|²+|v(b)|². By (1.1), −iv′+R = λv with R = (s+i/2)v(b)k_b+(s−i/2)v(a)k_a. So v′ = iλv−iR and (e^{−iλx}v)′ = −ie^{−iλx}R. For all x, y ∈ J

e^{−iλx}v(x) − e^{−iλy}v(y) = −i∫_y^xe^{−iλt}R(t)dt. (1.2)

*Shells.* Let 𝒮 be the family of the intervals [a+2^{−k−1}ℓ, a+2^{−k}ℓ] and [b−2^{−k}ℓ, b−2^{−k−1}ℓ], k = 1, 2, …. They cover J and overlap only at end points, and

|S| ≤ d(x) ≤ 2|S| for x ∈ S ∈ 𝒮. (1.3)

For S ∈ 𝒮 with left end point σ and p ∈ {a,b} let 𝒞_{p,S}(λ) = sup_{x∈S}|∫_σ^xe^{−iλt}k_p(t)dt| and F_S = 𝒞_{a,S}²+𝒞_{b,S}², and let

F = Σ_{S∈𝒮}|S|F_S.

By the Cauchy–Schwarz inequality F_S ≤ |S|(K(a,a)+K(b,b)), so the series converges uniformly, and F is continuous. By Lemma 1.1, (1.3), d(x) ≤ x−a, d(x) ≤ b−x and Lemma 1.2(b)

∫_ℝF dλ ≤ C_HΣ_S|S|∫_S(|k_a|²+|k_b|²)dx ≤ C_H∫_J((x−a)|k_a|²+(b−x)|k_b|²)dx = C_HN. (1.4)

In every S ∈ 𝒮 choose a point y_S with K(y_S,y_S) ≤ |S|^{−1}∫_SK(x,x)dx. Let x ∈ S. In (1.2) with y = y_S the integral over [y_S,x] is a difference of two integrals starting at σ. Since |s±i/2| ≤ 5^{1/2}/2,

|v(x)| ≤ |v(y_S)| + (5^{1/2}/2)·2(|v(b)|𝒞_{b,S}(λ)+|v(a)|𝒞_{a,S}(λ)) ≤ |v(y_S)| + (5mF_S(λ))^{1/2}.

So |v(x)|² ≤ 2|v(y_S)|²+10mF_S(λ), and with (1.3)

sup_{x∈J}d(x)|v(x)|² ≤ Σ_S sup_{x∈S}d(x)|v(x)|² ≤ 4Σ_S|S||v(y_S)|² + 20mF(λ). (1.5)

### 1.4 End of the proof of Theorem U

Apply (1.5) to v = v_j(s) and sum over j. For every s, Σ_j|v_j(s)(y_S)|² = K(y_S,y_S), and Σ_S|S|K(y_S,y_S) ≤ ∫_JK(x,x)dx = N. By Lemma 1.3 and (1.4)

∫_0^1Σ_jsup_{x∈J}d(x)|v_j(s)(x)|²ds ≤ 4N + 20·2∫F dλ ≤ (4+40C_H)N.

(The integrand is a continuous function of s, since f ↦ sup_Jd^{1/2}|f| is a norm on H.) So there is an s ∈ [0,1] for which the orthonormal basis f_j = v_j(s) of H ⊂ L²(J) satisfies

N^{−1}Σ_jsup_Jd|f_j|² ≤ 4+40C_H. (1.6)

Apply (Abs) to X = J and the space {d^{1/2}f : f ∈ H} with the inner product transported from H. This gives an orthonormal basis u_1,…,u_N of H ⊂ L²(J) with sup_Jd^{1/2}|u_j| ≤ 8(4+40C_H)^{1/2} =: C_U. ∎

### 1.5 Remarks

1. *Reality of the frequencies is not used.* Only the invariance of H under d/dx enters. For N = 1 and H = span{e^{κx}}, κ > 0, the normalized function has |u(x)|² = 2κe^{−2κ(b−x)}/(1−e^{−2κℓ}) ≥ 1/(e·d(x)) at the point with b−x = 1/(2κ) (if κℓ ≥ 1). So for complex exponents the order d(x)^{−1/2} is best possible.
2. *J cannot be replaced by I.* For one point of multiplicity N, J = (0,1): N^{−1}Σ_jsup_J|u_j|² ≥ K(0,0)/N = N for every orthonormal basis of the space of polynomials of degree < N in L²(0,1).
3. *Other pairs of intervals.* If I′ ⊂ J and dist(I′,∂J) ≥ δ, then sup_{I′}|u_j| ≤ C_Uδ^{−1/2}, whatever the lengths of I′ and J are.
4. *Not every inner product works.* See Section 3: between c‖·‖²_{L²(I)} and C‖·‖²_{L²(3I)} there are inner products for which every orthonormal basis has an element with sup_I|u_j| ≥ cN^{1/4}. So the choice of L²(J) is essential, and Theorem U is not a consequence of soft arguments.
5. *Why the average over s.* The numbers m_j(s) are not bounded: Σ_jm_j(s) = K(a,a)+K(b,b), which can be of order N². For a single operator A_s nothing prevents a large m_j to meet a large value F(λ_j). The average over s excludes this for most s.

## 2. Theorem 9

**First part.** Let w_N = 1_{3I} for all N. Then e^{−2}1_I ≤ w_N ≤ 1_{3I}, and the Corollary of Theorem U gives for every Ξ a basis of H(Ξ), orthonormal in L²(w_N), with sup_I|u_j| ≤ C_U. ∎

**Second part.** It remains to show that also the special weight of the statement can be taken. We prove this with (1+log(1+log N))^{1/2} in the place of the fourth power. This part is independent of Section 1.

Tool: **(N)** (in the statements file; proof in [A], (5.4)) |f(x)|² ≤ (N/δ)∫_{x−δ}^{x+δ}|f|² for f ∈ H(Ξ), x ∈ ℝ, δ > 0. Let I_1 = [−½,3/2]. C_6 is the constant of Theorem 6 of [B]. ‖·‖_S is the norm of L²(S). The constants C_7, C_8, C_0, chosen in this order, are absolute; C_0 ≥ e.

### 2.1 The weight

Let A = log(C_0N) ≥ 1, g(x) = e^{−2A}cosh(2A(x−½)), w = w_N = e^{−2g}1_{3I}.

- For x ∈ I_1, g(x) ≤ e^{−2A}cosh(2A) ≤ 1. So e^{−2} ≤ w ≤ 1 on I_1 ⊃ I, and w ≤ 1_{3I}.
- g(−1) = g(2) = e^{−2A}cosh(3A) ≥ e^A/2 = C_0N/2.
- g is entire and Re g(x+iy) = g(x)cos(2Ay). For |y| ≤ y_0 := π/(8A) (< ½) this is at least g(x)/2^{1/2} ≥ 0.

### 2.2 Groups and merged groups

Let Ξ = Ξ_1 ∪ … ∪ Ξ_r be the partition of Theorem 6 with ε = ½, n_i = #Ξ_i, c_i the midpoint of the convex hull of Ξ_i, T_i = max(n_i, diam Ξ_i) ≥ 1. Then

Σ_iT_i ≤ (1+2C_6)N, (2.1)

Σ_i‖v_i‖_I² ≤ C_6‖v‖_{I_1}² ≤ C_6e²‖v‖_w² for v = Σv_i ∈ H(Ξ), v_i ∈ H(Ξ_i). (2.2)

Let K_1 = C_8A² ≥ 1 and Q_i = [c_i−K_1T_i, c_i+K_1T_i]. Put i and l into the same class if Q_i and Q_l lie in the same component of ∪Q_i. Let Λ_1,…,Λ_q be the unions of the Ξ_i over the classes, N_j = #Λ_j. Since Ξ_i ⊂ Q_i,

diam Λ_j ≤ 2K_1Σ_{Ξ_i⊂Λ_j}T_i, and |c_i−c_l| > K_1(T_i+T_l) if Ξ_i, Ξ_l lie in different Λ_j. (2.3)

### 2.3 Growth in one group

**Lemma 2.1.** *Let u ∈ H(Ξ_i) and ũ(z) = e^{−ic_iz}u(z). Then |ũ(z)| ≤ e^{C_7T_i}‖u‖_I for all z ∈ ℂ with |z−½| ≤ 2; C_7 = 32.*

*Proof.* Let n = n_i, T = T_i. The function x ↦ ũ(5x) belongs to H(5(Ξ_i−c_i)), and |5(ξ−c_i)| ≤ 5T/2 = K′n/2 with K′ = 5T/n. Lemma L6 of [A] for this set, with K = K′ and x_0 = 1/20, says: if |z−¼| ≤ 5/2, then ũ(z) = Σ_{j<n}q_jũ(¼+j/(2T)) with Σ|q_j| ≤ e^{30T}. The nodes are in [¼,¾], because n ≤ T. By (N) with δ = ¼, |ũ| ≤ 2n^{1/2}‖u‖_I on [¼,¾]. If |z−½| ≤ 2, then |z−¼| ≤ 5/2, so |ũ(z)| ≤ 2T^{1/2}e^{30T}‖u‖_I ≤ e^{32T}‖u‖_I. ∎

### 2.4 Different merged groups are almost orthogonal

**Lemma 2.2.** *If C_8 and then C_0 are large enough, then |⟨u,v⟩_w| ≤ (C_0N)^{−6}‖u‖_I‖v‖_I for u ∈ H(Ξ_i), v ∈ H(Ξ_l) with Ξ_i, Ξ_l in different merged groups.*

*Proof.* By symmetry let c_i > c_l. Let v^#(z) = \overline{v(\bar z)}. The function

G(z) = u(z)v^#(z)e^{−2g(z)} = e^{i(c_i−c_l)z}ũ(z)ṽ^#(z)e^{−2g(z)}

is entire, and ⟨u,v⟩_w = ∫_{−1}^2G(x)dx. By Cauchy's theorem this is the integral of G over the other three sides of the rectangle with vertices −1, 2, 2+iy_0, −1+iy_0, which lies in |z−½| ≤ 2 since (3/2)²+¼ ≤ 4. On the rectangle |ũṽ^#| ≤ e^{C_7(T_i+T_l)}‖u‖_I‖v‖_I. On the upper side |e^{i(c_i−c_l)z}| = e^{−(c_i−c_l)y_0} and |e^{−2g}| ≤ 1. On the vertical sides, of total length 2y_0 ≤ 1, |e^{i(c_i−c_l)z}| ≤ 1 and |e^{−2g}| ≤ exp(−2·2^{−1/2}·C_0N/2). So

|⟨u,v⟩_w| ≤ (3e^{−|c_i−c_l|π/(8A)} + e^{−C_0N/2^{1/2}})e^{C_7(T_i+T_l)}‖u‖_I‖v‖_I.

By (2.3) the first exponent plus C_7(T_i+T_l) is at most −(πC_8/8−C_7)A(T_i+T_l) ≤ −8A, if C_8 ≥ 8(C_7+4)/π, because A ≥ 1 and T_i+T_l ≥ 2. By (2.1) the second exponent plus C_7(T_i+T_l) is at most −(C_0/2^{1/2}−C_7(1+2C_6))N ≤ −C_0N/2 for large C_0. So the factor is at most 3(C_0N)^{−8}+e^{−C_0N/2} ≤ (C_0N)^{−6} for large C_0. ∎

*Consequence.* Let f ∈ H(Λ_j), f′ ∈ H(Λ_{j′}), j ≠ j′. By (2.2) applied to f and to f′ and the Cauchy–Schwarz inequality for the at most N groups,

|⟨f,f′⟩_w| ≤ (C_0N)^{−6}(Σ_i‖f_i‖_I)(Σ_l‖f′_l‖_I) ≤ (C_0N)^{−6}·N·C_6e²‖f‖_w‖f′‖_w ≤ (C_0N)^{−4}‖f‖_w‖f′‖_w, (2.4)

if C_0 ≥ C_6e².

### 2.5 Bases in the merged groups

**Lemma 2.3.** *Let Λ be a multiset of n ≥ 1 real numbers, K = max(1, diam Λ/n). The space H(Λ) has a basis which is orthonormal in L²(w) and satisfies sup_I|v|² ≤ C(1+log K) for all its elements v.*

*Proof.* Let φ(x) = ½+(2/3)(x−½); it maps 3I onto I_1. For f ∈ H(Λ) the function f∘φ belongs to H((2/3)Λ), and ‖f∘φ‖²_{3I} = (3/2)‖f‖²_{I_1} ≤ (3/2)e²‖f‖_w². Apply the statement "from A, proof of Theorem 3" to (2/3)Λ (compare [A], 5.3–5.5). It gives finitely many linear functionals ψ_y(f) = ⟨f∘φ,a_y⟩_{L²(3I)} on H(Λ) with

|ψ_y(f)|² ≤ (3/2)e²‖f‖_w², Σ_y|ψ_y(f)|² ≤ C(K+1)(3/2)e²‖f‖_w², (3/4)sup_I|f| ≤ max{(3/2)^{1/2}e‖f‖_w, 3n^{1/2}max_y|ψ_y(f)|};

here d(x) ≥ ¾ was used for φ(x) ∈ I, that is, for −¼ ≤ x ≤ 5/4. So Theorem 1 of [A] applies to the vectors which represent ((3/2)e²)^{−1/2}ψ_y in (H(Λ),⟨·,·⟩_w), with B = max(1, C(K+1)). It gives an orthonormal basis with |ψ_y(v)|² ≤ C·C_1(B)²/n, C_1(B)² = C(1+log B). ∎

Take such a basis in every H(Λ_j) ⊂ L²(w), and let e_1,…,e_N be all these functions. With K_j = max(1,diam Λ_j/N_j), Lemma 2.3, Jensen's inequality for the concave function log, (2.3) and (2.1)

N^{−1}Σ_k sup_I|e_k|² ≤ CΣ_j(N_j/N)(1+log K_j) ≤ C(1+log(Σ_jN_jK_j/N)) ≤ C(1+log(1+2K_1(1+2C_6))) ≤ C′(1+log(1+log N)), (2.5)

because K_1 = C_8log²(C_0N).

### 2.6 End of the proof

Let M = (⟨e_l,e_k⟩_w)_{k,l} = 1+E. Here E_{kl} = 0 if e_k, e_l are in the same H(Λ_j), and |E_{kl}| ≤ (C_0N)^{−4} otherwise, by (2.4). So ‖E‖ ≤ (C_0N)^{−3} ≤ ½. Hence (e_k) is a basis of H(Ξ), and the functions f_k = Σ_l(M^{−1/2})_{lk}e_l form an orthonormal basis of H(Ξ) ⊂ L²(w). By (N) with δ = ½, |e_l| ≤ (2N)^{1/2}‖e_l‖_{I_1} ≤ e(2N)^{1/2} on I. Since |(1+t)^{−1/2}−1| ≤ |t| for |t| ≤ ½, we have on I

|f_k−e_k| ≤ ‖M^{−1/2}−1‖(Σ_l|e_l|²)^{1/2} ≤ (C_0N)^{−3}·2^{1/2}eN ≤ 1.

So N^{−1}Σ_ksup_I|f_k|² ≤ 2N^{−1}Σ_ksup_I|e_k|²+2 ≤ C(1+log(1+log N)). By (Abs) there is an orthonormal basis u_1,…,u_N of H(Ξ) ⊂ L²(w_N) with

sup_I|u_j| ≤ C(1+log(1+log N))^{1/2}. ∎

*With the weaker form of Theorem 1 quoted in the statements file*, C_1(B) = C(1+log B)^4, the same proof gives exactly the fourth power: in (2.5) use the concavity of t ↦ (7+log t)^8 on [1,∞).

(Sections 3–6: attempts to refute, numerical checks, literature, comments — in preparation.)
