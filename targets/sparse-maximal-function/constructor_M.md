Curated by Paata Ivanisvili

# The maximal function sup⟨f⟩_Q⟨g⟩_Q on the line is controlled in L¹ by one combination of the adjoint bilinear Riesz transforms

Self-contained text for auditors, 29 December 2026. **What is proved:** the inequality of the third open point of the problem sheet N028 for n = 1, for all f, g ≥ 0 in L²(R) (Theorem 0.1), and its consequence for sparse operators with two weights on the line (Corollary 0.2). **What is not proved:** nothing is said here about n ≥ 2, which stays open; the constants are absolute, but so large that they have no practical value; no sharp constant is claimed. **Status:** own result. Every step was derived again from this text by a reader who had not worked on it (29 December 2026); earlier forms were checked by four other readers. Not audited.

## 0. Results, relation to the problem sheet, quoted results, order of choices

**0.1. The operator and the result.** For functions f, g on R put
D[f,g](z) = (1/2π) p.v.∬ f(u)g(x) κ(u,x,z) dudx, κ(u,x,z) = (z−u)((x−u)²+(x−z)²)^{−3/2}.
The principal value is the limit for δ → 0 of the integrals over (x−u)²+(x−z)² > δ². As a function of (z−u,z−x) the kernel is odd, homogeneous of degree −2 and smooth off the origin. With f at the frequency ξ and g at the frequency η (f = e^{iξx}, g = e^{iηx}) and ζ = ξ+η, D is the bilinear multiplier with the symbol
−i(ζ+ξ)(ξ²+ζ²)^{−1/2},
which is smooth off the origin and homogeneous of degree 0; so D is bounded from L²×L² to L¹ ((Q1) below). For f, g ∈ L² D[f,g] is the extension by continuity; it is given by the principal value at almost every z, by (Q2); the principal value exists at every z near which f and g are smooth.

> **Theorem 0.1.** There is an absolute constant C such that for all f, g ≥ 0 in L²(R)
> ∫_R sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q dx ≤ C∫_R|D[f,g]|dx.
> Here Q runs through all intervals that contain x, and ⟨f⟩_Q is the mean of f on Q.

*Computation of the symbol.* The Fourier transform of s_j|s|^{−3} on R² is ∫s_j|s|^{−3}e^{−is·τ}ds = −2πiτ_j/|τ|. The kernel is the difference κ = (x−u)|s|^{−3}−(x−z)|s|^{−3} with s = (x−u,x−z). Pair D[f,g] with h = e^{−iζz}: for fixed x the integral over (u,z) of e^{iξu}e^{−iζz}s_1|s|^{−3} is e^{i(ξ−ζ)x}∫s_1|s|^{−3}e^{−iξs_1+iζs_2}ds = e^{i(ξ−ζ)x}(−2πi)ξ(ξ²+ζ²)^{−1/2}, and with s_2 in place of s_1 it is e^{i(ξ−ζ)x}(+2πi)ζ(ξ²+ζ²)^{−1/2}. The difference, divided by 2π, is −i(ξ+ζ)(ξ²+ζ²)^{−1/2}. ∎

**0.2. Relation to the problem sheet N028.** On the sheet R_j^{(i)}, 1 ≤ i ≤ m, 1 ≤ j ≤ n, are the components of the m-linear Riesz transforms, with the kernels (x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}, x, y_1,…,y_m ∈ R^n, and ∗2 denotes the adjoint in the second function. The third point of the list "What remains open" reads:
> *m-linear operators with one function without weight:* is the logarithm in Theorem (b) [‖𝒜_𝒮‖_{L^p(w)} ≤ C(log(e+[w]_{A_p}))^{1/2}N(w), N(w) the larger of the norms of R_1^{(1)} and R_1^{(2)} from L^p(w)×L^∞ to L^p(w)] needed if one compares with all components R_j^{(i)}, i = 1,2, 1 ≤ j ≤ n, together, and for n = 1? With ∗2 for the adjoint in the second function, nothing would be lost, even for two weights, if
> (0.1) ‖sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q‖_{L¹(R^n)} ≤ CΣ_{i,j}‖(R_j^{(i)})^{∗2}[f,g]‖_{L¹(R^n)} for all f, g ≥ 0.

(The words in square brackets and the label (0.1) are added here. 𝒜_𝒮[φ,h] = Σ_{Q∈𝒮}⟨φ⟩_Q⟨h⟩_Q1_Q, and [w]_{A_p} is the Muckenhoupt constant; neither is used below.)

*Normalization, n = 1, m = 2.* From ∫R^{(i)}[f,h]g dx = ∫(R^{(i)})^{∗2}[f,g]h dz and the kernels one reads off
(R^{(1)})^{∗2}[f,g](z) = p.v.∬(x−u)|s|^{−3}f(u)g(x)dudx, (R^{(2)})^{∗2}[f,g](z) = p.v.∬(x−z)|s|^{−3}f(u)g(x)dudx, |s|² = (x−u)²+(x−z)².
As z−u = (x−u)−(x−z), D = (2π)^{−1}{(R^{(1)})^{∗2}−(R^{(2)})^{∗2}} exactly. Hence
‖D[f,g]‖_1 ≤ (2π)^{−1}Σ_{i=1,2}‖(R^{(i)})^{∗2}[f,g]‖_1,
and Theorem 0.1 gives (0.1) for n = 1, with one operator, the difference of the two components, in place of their sum. **For n ≥ 2 (0.1) stays open;** the proof uses analytic functions of one variable in Section 2.

> **Corollary 0.2 (n = 1).** Let 1 < p < ∞, 1/p+1/p′ = 1, let σ, w ≥ 0 be locally integrable on R, and let 𝒮 be a Λ-Carleson family of dyadic intervals (Σ_{Q′⊂Q, Q′∈𝒮}|Q′| ≤ Λ|Q| for Q ∈ 𝒮). Then the norm of (φ,h) ↦ Σ_{Q∈𝒮}⟨φσ⟩_Q⟨h⟩_Q1_Q from L^p(σ)×L^∞ to L^p(w) is at most CΛ times the norm of (φ,h) ↦ (R^{(1)}−R^{(2)})[φσ,h] between the same spaces (norms over bounded functions with bounded support), C absolute.

So for n = 1 nothing is lost for bilinear operators with one function without weight, not even a logarithm, and even for two weights.

*Proof.* Let φ, ψ ≥ 0 be bounded with bounded support and |h| ≤ 1. By monotone convergence one may replace φ, ψ by φ1_{σ≤k}, ψ1_{w≤k}, k → ∞; this does not increase their norms, and f = φσ, g = ψw are then in L². A Λ-Carleson family is Λ^{−1}-sparse by (Q8), that is, there are pairwise disjoint sets E_Q ⊂ Q with |E_Q| ≥ |Q|/Λ, so
∫Σ_{Q∈𝒮}⟨φσ⟩_Q⟨|h|⟩_Q1_Qψw dx ≤ Σ_{Q∈𝒮}⟨f⟩_Q⟨g⟩_Q|Q| ≤ ΛΣ_Q∫_{E_Q}sup_{I∋x}⟨f⟩_I⟨g⟩_I dx ≤ CΛ‖D[f,g]‖_1.
‖D[f,g]‖_1 is the supremum of ∫D[f,g]k over bounded k with bounded support, |k| ≤ 1, and by the definition of ∗2 ∫D[f,g]k = (2π)^{−1}∫(R^{(1)}−R^{(2)})[φσ,k]ψw dx ≤ (2π)^{−1}‖R^{(1)}−R^{(2)}‖·‖φ‖_{L^p(σ)}‖ψ‖_{L^{p′}(w)}. Take the supremum over ψ. ∎

**0.3. Quoted results.** Everything that is not in this list is proved in this text, except standard facts named in its last line. (For Grafakos–Torres and Lerner–Nazarov the numbering is that of the versions on the first author's page and on arXiv.)
- **(Q1) Coifman–Meyer, Grafakos–Torres** (Grafakos–Torres, *Multilinear Calderón–Zygmund theory*, Adv. Math. 165 (2002), 124–164, Proposition 6; for symbols that are also smooth at the origin Coifman–Meyer, Ann. Inst. Fourier 28 (1978), no. 3, 177–202, Théorème 1). Let σ ∈ C^∞(R²∖{0}) be homogeneous of degree 0. The bilinear multiplier T[f,g](x) = ∬σ(ξ,η)f̂(ξ)ĝ(η)e^{ix(ξ+η)}dξdη is bounded from L^p×L^q to L^r for 1 < p, q < ∞, 1/r = 1/p+1/q ≤ 1. *Used:* p = q = 2, r = 1, for D.
- **(Q2) Grafakos–Torres,** *Maximal operator and weighted norm inequalities for multilinear singular integrals*, Indiana Univ. Math. J. 51 (2002), no. 5, 1261–1276, DOI 10.1512/iumj.2002.51.2114. An m-linear Calderón–Zygmund operator T is an operator with a kernel K(y_0,…,y_m) of size ≤ A(Σ|y_k−y_l|)^{−mn} and the corresponding Hölder condition of order ε that is bounded on one product of Lebesgue spaces; T_max = sup_{δ>0}|T_δ|, T_δ the integral over |x−y_1|²+…+|x−y_m|² > δ². *Theorem 1:* for all η > 0 and f_j ∈ L^{q_j}, 1 ≤ q_j < ∞, T_max(f_1,…,f_m)(x) ≤ C_η(M(|T(f_1,…,f_m)|^η)(x))^{1/η}+C(A+W)ΠMf_j(x), W the norm of T from L¹×…×L¹ to L^{1/m,∞} (it is finite). *Corollary 1:* for 1/q = Σ1/q_j, T_max maps L^{q_1}×…×L^{q_m} to L^q if 1 < q_1,…,q_m ≤ ∞ and q < ∞, and to L^{q,∞} if at least one q_j is equal to 1, with norm ≤ C(A+W). *Used:* m = 2, n = 1, q_1 = q_2 = 1, for D: |{T_max(f,g) > λ}| ≤ C(‖f‖_1‖g‖_1/λ)^{1/2}. (By (Q1) D is bounded on one product; for q_1 = q_2 = 4 one gets the exponent 2.) Moreover, in 0.1, the bound L²×L² → L¹ for T_max: it gives the principal value at almost every z, because for f, g ∈ C_c^∞ the limit exists everywhere. (The truncations (x−u)²+(x−z)² > δ² of 0.1 and (z−u)²+(z−x)² > δ² of (Q2) differ only where d ~ δ; so their maximal operators differ by ≤ CMf·Mg, and for smooth f, g their limits are equal, since κ is odd.)
- **(Q3) Kolmogorov.** For 0 < p < 1, |E| < ∞, h ∈ L¹: ∫_E(Mh)^pdx ≤ C_p|E|^{1−p}‖h‖_1^p (M the Hardy–Littlewood maximal operator). It follows from the weak type (1,1) of M.
- **(Q4) Fefferman–Stein** (*H^p spaces of several variables*, Acta Math. 129 (1972), 137–193, Theorem 9 for p = n = 1). If p ∈ L¹(R) and its Hilbert transform Hp ∈ L¹(R), then ‖sup_{y>0}|P_y∗p|‖_1 ≤ C(‖p‖_1+‖Hp‖_1). We write p ∈ H¹, ‖p‖_{H¹} = ‖p‖_1+‖Hp‖_1. **(Q4′) Coifman–Weiss** (*Extensions of Hardy spaces and their use in analysis*, Bull. Amer. Math. Soc. 83 (1977), no. 4, 569–645, Theorem (4.1)). The dual of the closure of C_c^∞(R) in BMO is H¹, with equivalent norms. (There C_c(R) is taken, which has the same closure, and H¹ is defined with atoms; by Section 1 of that paper this is the same space with an equivalent norm.)
- **(Q5) Tent spaces** (Coifman–Meyer–Stein, *Some new function spaces and their applications to harmonic analysis*, J. Funct. Anal. 62 (1985), 304–335, Theorem 1; the statement is taken from Duong–Yan, J. Amer. Math. Soc. 18 (2005), no. 4, 943–973, Proposition 4.1(a)). Let A, B be measurable on the half-plane, 𝒜 ∈ L¹(R), and let the supremum below be bounded in x. Then ∬|A||B|dxdy/y ≤ C∫_R𝒜(x)·sup_{I∋x}(|I|^{−1}∬_{I×(0,|I|)}|B|²dx′dy/y)^{1/2}dx with 𝒜(x)² = ∬_{|x′−x|<y}|A|²dx′dy/y². (In the source the integral of |B|² is taken over the tent over I, which is contained in I×(0,|I|).) And (Fefferman–Stein, the paper in (Q4), Theorem 3, (i) ⇒ (iii)) for h ∈ BMO with Poisson extension h_y: ∬_{I×(0,|I|)}y|∇h_y|²dxdy ≤ C|I|‖h‖²_{BMO}.
- **(Q6) Hadamard's three circles theorem** (J. B. Conway, *Functions of One Complex Variable I*, Theorem VI.3.13). If G is analytic in |w| < R and M(r) = max_{|w|=r}|G|, then log M(r) is a convex function of log r, 0 < r < R.
- **(Q7) Littlewood–Paley pieces:** only smooth partitions of unity on the Fourier side, no theorem.
- **(Q8) Lerner–Nazarov** (*Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), no. 3, 225–265, Lemma 6.3; arXiv:1508.05639). A Λ-Carleson family 𝒮 of dyadic intervals is Λ^{−1}-sparse: there are pairwise disjoint sets E_Q ⊂ Q, Q ∈ 𝒮, with |E_Q| ≥ |Q|/Λ. (There the Carleson condition is assumed for all dyadic Q; it follows from the one for Q ∈ 𝒮, applied to the maximal elements of 𝒮 in Q.) *Used:* only in Corollary 0.2.
- *Standard:* Harnack's inequality for positive harmonic functions; subharmonicity of |∇u|² for harmonic u; the maximal theorem in L² and its weak type (1,1) (J. B. Garnett, *Bounded Analytic Functions*, Theorem I.4.3); Fatou's lemma; the lemma of Schwarz and Pick, used in 2.6 (Garnett, Section I.1); ‖Hf‖_2 = ‖f‖_2; for f ∈ L² f_y → f and y∇f_y → 0 almost everywhere on the line, used in (S1), Step 4 (y∇P_y has the integral 0, and |y∇P_y| = P_y); ‖(∬_{|x′−x|<y}|∇f_y|²dx′dy)^{1/2}‖_{L²(dx)} = ‖f‖_2, used in (S2) (Fubini and Plancherel); the Riesz decomposition, used in (S5), Step 3: a subharmonic function in the half-plane that has a harmonic majorant is its least harmonic majorant minus a Green potential (J. L. Doob, *Classical Potential Theory and Its Probabilistic Counterpart*, Part 1, Section IV.8).

**0.4. Order of choices.** Each line depends only on the lines before it.
1. *Exponents* 0 < s < s′ < ½, for instance s = ¼, s′ = ⅖.
2. *Absolute constants* C_0 (generic, may change from line to line) and B_0 (Proposition 3). They depend on s, s′ only.
3. *Λ (large) and c_1 (small, a power of 2)* with C_0²B_0(Λ^{−1}+c_1) ≤ ¼, see (8.5). They depend on C_0, B_0 only.
4. *C* (generic): the largest of the finitely many constants in Sections 4–8. It depends on s, s′, Λ, c_1, and on nothing that is chosen later. Also Λ_w = Cc_1^{−3/2}Λ.
5. *r_0* ≥ 8C.
6. *r_1* ≥ Cr_0 with C(r_0/r_1)^{s′−s} ≤ ⅛, Cr_1^{−(1−s/s′)/2} ≤ ⅛, r_1^{1−s} ≥ 2. It depends on C, r_0.
7. *n_0 ≥ 1, a free parameter;* the next lines define C_9, r_2, v, K, A as functions of n_0.
8. *C_9* = 8C{(n_0+1)³+r_1}.
9. *r_2* = (8C_9)^{1/s}, *v* = sup_{ρ≥0}[C_9(1+ρ)^{1−s}−ρ/4].
10. *K* = 8CvΛ_wr_1.
11. *A* = 8C(KΛ_w)²r_1, and C_1 = C_9A.
12. *Now n_0 is fixed:* so large that C_0B_0CA(n_0+1)²2^{−n_0} ≤ ¼. This is possible, because v, K, A are bounded by a constant times a power of n_0+1.
13. *The functions and the first interval.* f, g > 0 smooth and bounded in L¹∩L²; Q_0 long; at the end |Q_0| → ∞, and then general f, g ≥ 0 in L² by approximation.

*The random grid* (Section 4) is chosen after c_1 and Q_0 and does not depend on f, g, n_0, r_i, K, A. *What is conditioned on what:* 𝓕_n is the σ-algebra of the positions of all division points of generation ≤ n up to cells of length c_12^{−n}|Q_0|. Every decision about an interval of generation n (whether it is cut, whether it is a stop, whether the next period is NEAR or FAR, the shift ĉ) is 𝓕_n-measurable. Expectations of the edge terms ℰ_Q are taken conditionally on 𝓕_n, for one end point of Q at a time; the independence of the two end points is never used. Lemma 8 is an expectation over the whole grid for a fixed point of the half-plane; it does not refer to the stops.

**0.5. Plan of the proof.** Let f_y, g_y be the Poisson extensions. (1) *Theorem E* (Section 2) is an exact inequality: ∫g|f+iHf|+(an area integral) ≤ (π/2)‖D[f,g]‖_1. It has two uses: it bounds ∫fg, and it is applied to localized functions, where Hf appears only up to an additive constant. (2) *Section 3* reduces the maximal function to the area integral 𝒢_f^{loc} = ∬g_{(z)}f_y|a|²dxdy/y, a = y∇f_y/f_y. This is of the type H¹–BMO. (3) *Sections 4–8* bound 𝒢_f^{loc} by ‖D[f,g]‖_1 with a stopping time argument. Intervals Q are compared with the size of D at the scale of Q: D_Q is the part of D[f,g] on Q that comes from outside of Q×Q, and X∗_Q is ⟨f⟩_Q⟨g⟩_Q with tails (Section 4.3). If |D_Q| ≫ X∗_Q (FAR), then the operator produces only a small relative change of D_Q, and Jensen's inequality for |D| and Hölder's inequality are enough. If |D_Q| ≲ X∗_Q (NEAR), Theorem E is applied to the localized functions. It must be restarted whenever Hf has moved by K times f; the restart costs a multiple of X∗, and it is paid by the term g|f+iHf| ≥ KX∗ of Theorem E. The potential V(Q) = C_1X∗_Q(1+|D_Q|/X∗_Q)^{1−s}−A|D_Q| keeps the accounts: in every period V|Q| decreases, up to A∫|D[f,g]| and errors, at least by the part of the area integral that belongs to the period.

## 1. Notation
*Points and extensions.* z = (x,y), y > 0, is a point of the upper half-plane. P_y(t) = π^{−1}y(y²+t²)^{−1}, f_y = P_y∗f (convolution), and (Hf)_y is the Poisson extension of the Hilbert transform Hf. F = f+iHf is analytic in the half-plane. As |∇P_y| = P_y/y exactly (the gradient in (t,y)), |∇f_y| = |∇(Hf)_y| ≤ f_y/y for f ≥ 0. "Hyperbolic" refers to the metric |dz|/y; B(z,r) is the hyperbolic ball; by Harnack's inequality f_y changes at most by the factor e^r over the hyperbolic distance r.
X = f_yg_y, a = y∇f_y/f_y, b = y∇g_y/g_y; so |a|, |b| ≤ 1.
*Means.* m_f(B) = ∫_Bf, ⟨f⟩_Q = m_f(Q)/|Q|, X_Q = ⟨f⟩_Q⟨g⟩_Q, 𝓜(x) = sup_{Q∋x}X_Q; kQ is the interval with the same centre and the length k|Q|. In this text the star as an upper index is written ∗ and is not a convolution:
f∗_Q = Σ_{k≥0}2^{−k/2}⟨f⟩_{2^kQ}, f∗(z) = Σ_{k≥0}2^{−k/2}f_{2^ky}(x).
If Q, Q̃ have comparable lengths and a distance ≤ C|Q|, then 2^kQ̃ ⊂ 2^{k+m}Q with a fixed m, so f∗_Q and f∗_Q̃ are comparable; the same holds for f∗(z) under bounded hyperbolic moves. Since P_y ≤ C_0Σ_k2^{−k}(2^ky)^{−1}1_{|t|≤2^ky}, f_y(x) ≤ C_0f∗_Q for x ∈ 3Q, y ~ |Q|.
*Kernel.* In Sections 3–8 the variable of f is u, the variable of g is x (or x′), the variable of D[f,g] is z ∈ R when it stands in κ. d = |x−u|+|x−z|; then |κ| ≤ C_0d^{−2}, |∇κ| ≤ C_0d^{−3}.
*Truncations.* Let θ be smooth on [0,∞), θ = 0 on [0,1], θ = 1 on [2,∞), and
N(x,y) = (1/2π)∬f(u)g(x′)κ(u,x′,x)θ(d/y)dudx′, d = |x′−u|+|x′−x|.
This is D truncated at the scale y; the integral converges absolutely, because ∬_{d≥y}f(u)g(x′)d^{−2}dudx′ ≤ C_0Σ_{k≥0}X_{2^kQ} for Q = [x−y,x+y], and X_{2^kQ} ≤ (2^k|Q|)^{−1}‖f‖_2‖g‖_2. For z, z′ ∈ 3Q×[|Q|/4,4|Q|]
(1.1) |N(z)−N(z′)| ≤ C_0f∗_Qg∗_Q.
*Proof.* The gradient of κθ(d/y) in (x,y) is ≤ C_0d^{−3} and vanishes for d < y. So the left side is ≤ C_0|Q|Σ_{k≥0}(2^k|Q|)^{−3}m_f(2^{k+4}Q)m_g(2^{k+4}Q) ≤ C_0Σ_k2^{−k}X_{2^{k+4}Q}, and 2^{−k}X_{2^kQ} = 2^{−k/2}⟨f⟩_{2^kQ}·2^{−k/2}⟨g⟩_{2^kQ}. ∎
*Area integrals* (over the half-plane). g_{(z)} is the mean of g over |x′−x| < y/2 (a LOCAL mean, without tails), and
𝒢_f = ∬X|a|²dxdy/y, 𝒢_g = ∬X|b|²dxdy/y, 𝒢 = 𝒢_f+𝒢_g, 𝒢_f^{loc} = ∬g_{(z)}f_y|a|²dxdy/y ≤ C_0𝒢_f.
The difference between g_{(z)} and g_y is important: Theorem E controls only 𝒢_f^{loc}, and g_{(z)}, in contrast to g_y, is not stable under hyperbolic moves.
*Constants.* C_0, C, s, s′, Λ, c_1: see 0.4. A ~ B means C^{−1}A ≤ B ≤ CA. ∎ marks the end of a proof.
*Letters with more than one meaning.* Δ is the Laplacian when it stands before a function of (x,y), also in Δ_w in (S5) and in Δw in the proof of Lemma 7; but Δ = D[f̂,ĝ] in Sections 5–7, and Δ_jf is a piece of f in (S3). f̂ is the Fourier transform of f in 0.3 and in Section 3, but a modified function in Sections 5–7. a, b are the vectors above, but a ∈ R in 2.4–2.7. E is the expectation over the random grid; E_Q, E_S, E_k are sets, E_ω is a mean over ω in (S1), E(z) is an error term in (N2). Λ is the Carleson constant in Corollary 0.2 and (Q8), otherwise the constant of 0.4. s is an exponent, but a vector in 0.1, 0.2 and 2.2. d is |x−u|+|x−z| where κ or θ stands; in 4.5 and in Lemma 4 it is a dyadic number, in Section 7 a distance or a dyadic number. Mf is the maximal function; M, M_i, M_j, M(y) are defined at their place. A, J, L, S, T, V, W, p, φ, ω are used locally, with the meaning that was given last. A *window* is always a stop of the second kind in Section 7.

## 2. Theorem E: an exact inequality with an area term
*What is proved and how it is used.* The test function ϑ = arg(f+iHf) turns ‖D[f,g]‖_1 into a lower bound for ∫g|f+iHf| plus an area integral of f(∇log(f+iHf))². The first term will pay for the restarts in the NEAR periods (Section 7) and gives ∫fg ≤ (π/2)‖D[f,g]‖_1 (Section 3); the area term is the source of the bound for 𝒢_f^{loc}. In this section w = x+iy denotes a point of the upper half-plane, u is the variable of f, t the variable of D[f,g], x the variable of g.

> **Theorem E.** There is an absolute constant c_0 > 0 such that for all f, g ≥ 0 in L²(R), f ≢ 0, with the analytic function F(x+iy) = f_y(x)+i(Hf)_y(x),
> ∫_Rg|f+iHf|dx+c_0∬𝐦g(x,y) f_y(x)|F′(x+iy)/F(x+iy)|² y dxdy ≤ (π/2)∫_R|D[f,g]|dt,
> where 𝐦g(x,y) is the mean of g over |x′−x| < ¾y. In particular ∫fg dx ≤ (π/2)‖D[f,g]‖_1.

*(In the normalization of the sheet the constant π/2 becomes ¼, because D = (2π)^{−1}{(R^{(1)})^{∗2}−(R^{(2)})^{∗2}}.)*

**2.1. First class of functions.** Until 2.7 let f_0 ≥ 0 be bounded with bounded support, f_0 ≢ 0, M = ∫f_0, ε > 0, f = P_ε∗f_0, and let g ≥ 0 be in C_c^∞. Then
F(w) = (i/π)∫f_0(v)(w+iε−v)^{−1}dv
is analytic in Im w > −ε, because i/(w−v) = (y+i(x−v))/|w−v|² gives the Poisson kernel and its conjugate; on the real line F = f+iHf (H has the symbol −i sgn ξ). For Im w ≥ 0 we have Re F > 0, and for |w| → ∞
(2.1) F(w) = iM/(πw)+O(|w|^{−2}), F′(w) = −iM/(πw²)+O(|w|^{−3}).
Let L = log F be the principal branch, ϑ = Im L on the real line, |ϑ| < π/2, so Hf = f tan ϑ. By (2.1) L′ = F′/F is bounded and L′(w) = −1/w+O(|w|^{−2}). Note that ϑ does not decay: by (2.1) ϑ(x) → ±π/2 for x → ±∞, and L is unbounded at infinity; both facts are harmless, see 2.3 and 2.4.

**2.2. The pairing.** Let κ_x(u,t) = (t−u)((x−u)²+(x−t)²)^{−3/2} and
Π(x) = (1/2π) p.v.∬f(u)ϑ(t)κ_x(u,t)dudt.
*Claim:* ∫D[f,g]ϑ dt = ∫gΠ dx. Let κ^δ be κ multiplied by the indicator of (x−u)²+(x−t)² > δ². Since |κ| ≤ 2|s|^{−2}, |s|² = (x−u)²+(x−t)², and ∫_{|s|>δ}|s|^{−2}dt ≤ C/max(|x−u|,δ), the triple integral of f(u)g(x)|ϑ(t)||κ^δ| is finite, and Fubini's theorem gives the claim for κ^δ. For δ → 0: κ is odd in s, so the integral of f(u)g(x)κ over |s| < δ with t fixed is ≤ Cδ sup(|∇f||g|+|f||∇g|), the supremum over a ball of radius δ; this is ≤ Cδ times a fixed integrable function of t. In the same way for x fixed the integral of f(u)ϑ(t)κ over |s| < δ is ≤ Cδ sup(|f′|+|ϑ′|). So both sides converge. ∎

**2.3. The kernel as a mean over two rays.** By translation let x = 0. For −π/4 < φ < π/4 put ω(φ) = (√2/π)(cos 2φ)^{−1/2}. It is even, and with τ = √2 sin φ
(2.2) ∫_{−π/4}^{π/4}ω(φ)cos φ dφ = (1/π)∫_{−1}^{1}(1−τ²)^{−1/2}dτ = 1.
*Arcsine law.* For real u, t, not both 0,
(2.3) (u²+t²)^{−1/2} = ∫_{−π/4}^{π/4}ω(φ)(|u|e^{−iφ}+|t|e^{iφ})^{−1}dφ.
*Proof.* For A > 0, B ∈ R, ∫_{−1}^{1}(1−σ²)^{−1/2}(A+iBσ)^{−1}dσ = ½∫_0^{2π}(A+iB sin θ)^{−1}dθ = π(A²+B²)^{−1/2}. Take A = |u|+|t|, B = |t|−|u|, σ = tan φ. Then |u|e^{−iφ}+|t|e^{iφ} = cos φ(A+iBσ), dσ = dφ/cos²φ, (1−σ²)^{1/2} = (cos 2φ)^{1/2}/cos φ, and A²+B² = 2(u²+t²). ∎
The denominator in (2.3) satisfies ||u|e^{−iφ}+|t|e^{iφ}|² = u²+t²+2|ut|cos 2φ ≥ u²+t². So for u, t ≠ 0 one may differentiate under the integral; ∂_u−∂_t gives
(2.4) (t−u)(u²+t²)^{−3/2} = ∫ω(φ)[sgn(t)e^{iφ}−sgn(u)e^{−iφ}](|u|e^{−iφ}+|t|e^{iφ})^{−2}dφ.
*Rays.* For η > 0 write F(iη) = p(η)+iq(η), L(iη) = U(η)+iΘ(η). By the Poisson formulas, with the bounded function ϑ = Im L,
p(η) = π^{−1}∫f(u)η(η²+u²)^{−1}du, q(η) = −π^{−1}∫f(u)u(η²+u²)^{−1}du, Θ(η) = π^{−1}∫ϑ(t)η(η²+t²)^{−1}dt, U′(η) = −2π^{−1}∫ϑ(t)tη(η²+t²)^{−2}dt.
(The last formula: L′(w) = π^{−1}∫ϑ(t)(t−w)^{−2}dt, because the imaginary part of a primitive of the right side is the Poisson integral of ϑ; take w = iη. The integral converges absolutely, although ϑ does not decay.) These functions extend analytically to |arg η| < π/2. For |φ| < π/4 let
(2.5) I(φ) = −∫_0^∞p(ρe^{iφ})U′(ρe^{−iφ})dρ−∫_0^∞Θ(ρe^{−iφ})q′(ρe^{iφ})dρ.
*Claim:* Π(0) = ∫_{−π/4}^{π/4}ω(φ)I(φ)dφ.
*Proof.* Put α = |u|e^{−iφ}, β = |t|e^{iφ}; both have positive real part, ρ²e^{2iφ}+u² = e^{2iφ}(ρ²+α²), ρ²e^{−2iφ}+t² = e^{−2iφ}(ρ²+β²). Hence
−p(ρe^{iφ})U′(ρe^{−iφ}) = 2π^{−2}e^{iφ}∬f(u)ϑ(t)sgn(t)βρ²(ρ²+α²)^{−1}(ρ²+β²)^{−2}dudt,
−Θ(ρe^{−iφ})q′(ρe^{iφ}) = −2π^{−2}e^{−iφ}∬f(u)ϑ(t)sgn(u)αρ²(ρ²+α²)^{−2}(ρ²+β²)^{−1}dudt.
From ∫_0^∞ρ²(ρ²+α²)^{−1}(ρ²+β²)^{−1}dρ = π/(2(α+β)) (partial fractions for α, β > 0; both sides are analytic for Re α, Re β > 0, |arg α|, |arg β| < π/4) one gets, by −∂_β and −∂_α, ∫_0^∞2βρ²(ρ²+α²)^{−1}(ρ²+β²)^{−2}dρ = ∫_0^∞2αρ²(ρ²+α²)^{−2}(ρ²+β²)^{−1}dρ = π/(2(α+β)²). So, if the integrals may be interchanged,
I(φ) = (1/2π)∬f(u)ϑ(t)[sgn(t)e^{iφ}−sgn(u)e^{−iφ}](α+β)^{−2}dudt,
and (2.4) gives the claim.
*Interchange of the integrals.* The integral Π(0) is a principal value at (u,t) = (0,0). Split f = f_e+f_o, ϑ = ϑ_e+ϑ_o into even and odd parts. The two parts t(u²+t²)^{−3/2} and u(u²+t²)^{−3/2} of the kernel are odd in one variable and even in the other, so on the symmetric domains u²+t² > δ² only f_eϑ_o and f_oϑ_e contribute; the same holds for (2.4) and for the integrands of (2.5): p contains f_e only, U′ contains ϑ_o only, q′ contains f_o only, Θ contains ϑ_e only. As f and ϑ are smooth, |ϑ_o(t)| ≤ C min(1,|t|), |f_o(u)| ≤ C min(|u|,u^{−2}), f_e(u) ≤ C(1+u²)^{−1}. Moreover |ρ²+α²|² ≥ ρ⁴+u⁴ and |ρ²+β²|² ≥ ρ⁴+t⁴ for |φ| ≤ π/4, so the integrals over ρ of the absolute values are ≤ C(|u|+|t|)^{−2}, uniformly in φ. Finally
∬(f_e(u)|ϑ_o(t)|+|f_o(u)||ϑ_e(t)|)(|u|+|t|)^{−2}dudt < ∞:
near the origin the numerator is ≤ C(|u|+|t|); for large |t| use ∫_{|t|>1}(|u|+|t|)^{−2}dt ≤ 2, and for large |u| the decay of f. So all integrals converge absolutely after the splitting, Fubini's theorem applies, and ω is integrable. ∎

**2.4. Algebra.** For a ∈ R put F_±(a) = F(ie^{a±iφ}), L_±(a) = log F_±(a); a prime denotes d/da here. Since p(η) = ½(F(iη)+\overline{F(iη̄)}) and so on for complex η, with ρ = e^a
p(ρe^{iφ}) = ½(F_++F̄_−), q(ρe^{iφ}) = (F_+−F̄_−)/(2i), U(ρe^{−iφ}) = ½(L_−+L̄_+), Θ(ρe^{−iφ}) = (L_−−L̄_+)/(2i).
In (2.5) U′(ρe^{−iφ})dρ = e^{iφ}d[U(ρe^{−iφ})] and q′(ρe^{iφ})dρ = e^{−iφ}d[q(ρe^{iφ})]. So
I(φ) = −¼e^{iφ}∫_R(F_++F̄_−)(L_−+L̄_+)′da+¼e^{−iφ}∫_R(L_−−L̄_+)(F_+−F̄_−)′da.
*Behaviour at the ends.* For a → −∞: F_± → F(0), L_± → L(0), and F_±′, L_±′ = O(e^a). For a → +∞, by (2.1): F_±, F_±′ = O(e^{−a}), L_±′ → −1, and L_−−L̄_+ → 0, because F(ie^{a−iφ}) and the conjugate of F(ie^{a+iφ}) both are (M/π)e^{−a+iφ}+O(e^{−2a}). So all integrals converge absolutely, and in the second one partial integration gives the boundary term
[(L_−−L̄_+)(F_+−F̄_−)]_{−∞}^{∞} = 0−(2iϑ(0))(2iHf(0)) = 4ϑ(0)Hf(0).
Collecting the products F_+L_−′, F̄_−L̄_+′ (factor e^{iφ}+e^{−iφ}) and F_+L̄_+′, F̄_−L_−′ (factor e^{iφ}−e^{−iφ}),
I(φ) = e^{−iφ}ϑHf−½cos φ∫(F_+L_−′+F̄_−L̄_+′)da−(i/2)sin φ∫(F_+L̄_+′+F̄_−L_−′)da, with ϑHf at the point 0.
Exchanging φ and −φ exchanges the indices ±, so I(−φ) = \overline{I(φ)}, and since ω is even, Π(0) = ∫ω(φ)Re I(φ)dφ. Now F_±L_±′ = F_±′, hence F_+L_−′+F_−L_+′ = F_+′+F_−′−(F_+−F_−)(L_+−L_−)′, and ∫(F_+′+F_−′)da = −2F(0). Therefore
(2.6) Re I(φ) = cos φ (f+ϑHf)(0)+½cos φ T(φ)+½sin φ V(φ),
T(φ) = Re∫(F_+−F_−)(L_+−L_−)′da, V(φ) = −∫Im[F̄_+L_+′−F̄_−L_−′]da.

**2.5. The derivatives of T and V.** Let 0 ≤ φ ≤ π/4. T(0) = V(0) = 0, because F_+ = F_− and L_+ = L_− for φ = 0. As functions of (a,φ) F_± and L_± are analytic in a±iφ, so ∂_φF_± = ±iF_±′, ∂_φL_± = ±iL_±′. By the behaviour at the ends (which holds, with one more derivative, uniformly for φ ∈ [0,π/4], by Cauchy's estimates in a slightly larger strip) one may differentiate under the integral, and all boundary terms below vanish: at a = +∞ F_±, F_±′ → 0 and L_±′, L_±″ are bounded, at a = −∞ F_+−F_− → 0 and F_±′, L_±′ → 0. Partial integration gives
T′(φ) = Re i∫[(F_+′+F_−′)(L_+−L_−)′+(F_+−F_−)(L_+′+L_−′)′]da = Re i∫[(F_+′+F_−′)(L_+′−L_−′)−(F_+′−F_−′)(L_+′+L_−′)]da = 2Re i∫(F_−′L_+′−F_+′L_−′)da,
and with F_±′ = F_±L_±′
(2.7) T′(φ) = 2Im∫(F_+−F_−)L_+′L_−′da.
In the same way ∂_φ∫F̄_+L_+′da = ∫(−iF̄_+′L_+′+iF̄_+L_+″)da = −2i∫F̄_+′L_+′da = −2i∫F̄_+|L_+′|²da and ∂_φ∫F̄_−L_−′da = 2i∫F̄_−|L_−′|²da. With f_± = Re F_± > 0
(2.8) V′(φ) = 2∫(f_+|L_+′|²+f_−|L_−′|²)da ≥ 0.

**2.6. Schwarz–Pick (this is the place where f ≥ 0 is used).** Let 0 < ψ ≤ π/4, w_± = ie^{a±iψ}. Then |w_+−w_−| = 2e^a sin ψ and |w_+−w̄_−| = 2e^a, so the pseudohyperbolic distance of w_+, w_− in the upper half-plane is sin ψ. F maps the upper half-plane into the right half-plane; by the lemma of Schwarz and Pick |F_+−F_−| ≤ sin ψ|F_++F̄_−|. Since |F_++F̄_−|² = |F_+−F_−|²+4f_+f_−, this gives
(2.9) |F_+−F_−| ≤ 2tan ψ (f_+f_−)^{1/2} at the angle ψ.
From (2.7), (2.9), 2(f_+f_−)^{1/2}|L_+′L_−′| ≤ f_+|L_+′|²+f_−|L_−′|² and (2.8): |T′(ψ)| ≤ tan ψ·V′(ψ). So for 0 ≤ φ < π/4
(2.10) ½cos φ T(φ)+½sin φ V(φ) ≥ ½∫_0^φ(sin φ−cos φ tan ψ)V′(ψ)dψ = ½∫_0^φ[sin(φ−ψ)/cos ψ]V′(ψ)dψ ≥ 0.

**2.7. The pointwise inequality.** T is even and V is odd in φ. Insert (2.10) into (2.6), multiply by ω, integrate over (−π/4,π/4) and use (2.2). In (2.8) put w = ie^{a±iψ} = ire^{±iψ}, r = e^a: |L_±′|²da = r²|L′(w)|²dr/r, and dA = r dr dψ. So for every x (translate back)
(2.11) Π(x) ≥ f(x)+ϑ(x)Hf(x)+∬_{|ψ|<π/4}W(ψ)Re F(w)|L′(w)|²dA(w), w = x+ire^{iψ}, W(ψ) = 2∫_{|ψ|}^{π/4}ω(φ)[sin(φ−|ψ|)/cos ψ]dφ.
W is continuous and positive for |ψ| < π/4. Moreover
(2.12) f+ϑHf ≥ |f+iHf|, because Hf = f tan ϑ and 1+ϑ tan ϑ ≥ 1/cos ϑ; the last inequality says cos ϑ+ϑ sin ϑ ≥ 1, and the left side has the derivative ϑ cos ϑ.
Integrate (2.11) against g ≥ 0. By 2.2 and |ϑ| ≤ π/2 the left side is ∫D[f,g]ϑ ≤ (π/2)‖D[f,g]‖_1. In the area term let w = x′+iy; then x = x′+y tan ψ, and the points x with |x−x′| < ¾y are those with |ψ| < arctan ¾. *Why ¾ is allowed:* arctan ¾ = 0.6435 < π/4 = 0.7853, so W ≥ c_W := min_{|ψ|≤arctan ¾}W > 0 there, and ∫g(x)W(ψ)dx ≥ c_W∫_{|x−x′|<¾y}g dx = (3/2)c_W y 𝐦g(x′,y). (Any width < 1 would do in place of ¾.) As |L′| = |F′/F| and Re F = f_y, Theorem E follows for the functions of 2.1, with c_0 = (3/2)c_W.

**2.8. All f, g ≥ 0 in L².** Let f, g ≥ 0 in L²(R), f ≢ 0. Put f_j = P_{1/j}∗(min(f,j)1_{[−j,j]}), and let g_j ≥ 0 be in C_c^∞ with g_j → g in L²; then f_j → f in L². Theorem E holds for f_j, g_j (j large, so that f_j ≢ 0). *Right side:* D[f_j,g_j] → D[f,g] in L¹ by (Q1). *First term:* Hf_j → Hf in L², so ∫g_j|f_j+iHf_j| → ∫g|f+iHf|. *Area term:* at every point of the half-plane 𝐦g_j → 𝐦g, F_j → F, F_j′ → F′, because these are integrals against functions in L², and F ≠ 0 there since Re F = f_y > 0; Fatou's lemma. Finally ∫fg ≤ ∫g|f+iHf|. ∎

*Remarks.* (1) Theorem E is applied in Section 7 to functions f̂, ĝ that are bounded, have bounded support and may have jumps; they are in L², so 2.8 covers them. (2) In the class of 2.1 the inequality (2.11) holds pointwise, for every x; only its integral against g is used later.

## 3. Reduction to the area integral of f
*What is proved and how it is used.* The L¹ norm of the maximal function 𝓜 is bounded by ‖D[f,g]‖_1 and the area integral 𝒢_f^{loc}. So after this section only 𝒢_f^{loc} has to be estimated. The proof is of the type H¹–BMO: D[f,g] is, up to errors of the size of the area integrals, the Hilbert transform of a paraproduct, and the paraproduct itself is controlled by fg. The section contains also two facts for later use: (3.1), and the bound 𝒢 ≤ C_0‖𝓜‖_1, which allows us to absorb small multiples of the full area integral 𝒢 at the very end.

> **Proposition 3.** There is an absolute constant B_0 (depending on s only) such that ‖𝓜‖_1 ≤ B_0(‖D[f,g]‖_1+𝒢_f^{loc}) for all smooth f, g > 0 in L²(R).

Throughout this section f, g > 0 are smooth and in L²(R). Then ‖𝓜‖_1 ≤ ‖Mf‖_2‖Mg‖_2 < ∞.

**(S1)** *‖sup_{y>0}f∗(x,y)g∗(x,y)‖_{L¹(dx)} ≤ C_0‖𝓜‖_1 and 𝒢 ≤ C_0‖𝓜‖_1.*
*Step 1.* Let Q = [x−y,x+y]. Since f_{2^ky}(x) ≤ C_0Σ_m2^{−m}⟨f⟩_{2^{k+m}Q}, f∗(x,y) ≤ C_0f∗_Q. For i ≥ 0 let M_i(x) be the supremum over all intervals Q ∋ x of ⟨f⟩_{2^iQ}⟨g⟩_Q and ⟨f⟩_Q⟨g⟩_{2^iQ}. In the double sum f∗_Qg∗_Q = Σ_{k,l}2^{−(k+l)/2}⟨f⟩_{2^kQ}⟨g⟩_{2^lQ} the terms with |k−l| = i are ≤ 2^{−min(k,l)−i/2}M_i(x). So sup_yf∗g∗ ≤ C_0Σ_{i≥0}2^{−i/2}M_i, and it is enough to show ‖M_i‖_1 ≤ C_0(i+1)‖𝓜‖_1. By symmetry consider ⟨f⟩_{2^iQ}⟨g⟩_Q.
*Step 2, dyadic intervals.* Let T be a large interval of a dyadic grid. The family 𝒮 of principal intervals contains T, and with S ∈ 𝒮 all maximal dyadic S′ ⊂ S with ⟨f⟩_{S′} > 4⟨f⟩_S or ⟨g⟩_{S′} > 4⟨g⟩_S (the children of S). The children of S have total length ≤ (¼+¼)|S|, so the sets E_S = S∖∪S′ are disjoint with |E_S| ≥ ½|S|, and Σ_{S∈𝒮}X_S|S| ≤ 2Σ_S∫_{E_S}𝓜 ≤ 2‖𝓜‖_1. For a dyadic I ⊂ T let S(I) be the smallest element of 𝒮 that contains I; then ⟨f⟩_I ≤ 4⟨f⟩_{S(I)}, ⟨g⟩_I ≤ 4⟨g⟩_{S(I)}. Let Q ⊂ J ⊂ T be dyadic, |J| = 2^i|Q|, and let S(J) be the j-th ancestor of S(Q) in 𝒮. The j elements S(Q) = S_0 ⊊ S_1 ⊊ … ⊊ S_{j−1} of 𝒮 below S(J) contain Q but not J, so they are dyadic intervals between Q and J, strictly smaller than J; hence j ≤ i. With S^{(j)} for the j-th ancestor of S,
∫sup_{Q∋x}⟨f⟩_J⟨g⟩_Qdx ≤ 16Σ_{j≤i}Σ_{S∈𝒮}⟨f⟩_{S^{(j)}}⟨g⟩_S|S| = 16Σ_{j≤i}Σ_{S′∈𝒮}⟨f⟩_{S′}Σ_{S^{(j)}=S′}m_g(S) ≤ 16(i+1)Σ_{S′}X_{S′}|S′| ≤ 32(i+1)‖𝓜‖_1,
because for fixed j the S with S^{(j)} = S′ are pairwise disjoint subsets of S′. Add this over all T of a partition of R into dyadic intervals of one length (the sets E_S of different T are disjoint, so the bound is again 32(i+1)‖𝓜‖_1), and let the length increase.
*Step 3, all intervals.* Let 𝒟_ω be the standard dyadic grid translated by a random ω, uniformly distributed in [0,2^R); consider first the intervals with 2^{i+4}|Q| ≤ 2^R, at the end R → ∞. An interval Q lies with probability ≥ ⅞ in an interval of 𝒟_ω of the length 2^r ∈ [8|Q|,16|Q|), and J = 2^iQ with probability ≥ ⅞ in one of the length 2^{r+i}. With probability ≥ ¾ both happen; the two dyadic intervals are then nested, and ⟨f⟩_J⟨g⟩_Q ≤ 16²·(the corresponding product of dyadic means). So M_i(x) ≤ C_0E_ω(dyadic supremum at x for 𝒟_ω), and integration in x gives ‖M_i‖_1 ≤ C_0(i+1)‖𝓜‖_1. This proves the first claim.
*Step 4, superharmonic powers.* Let U = X^s = f_y^sg_y^s. As f_y is harmonic, y²Δlog f_y = −|a|²; with log U = s(log f_y+log g_y)
y²ΔU = U(y²|∇log U|²+y²Δlog U) = U(s²|a+b|²−s(|a|²+|b|²)) ≤ −s(1−2s)U(|a|²+|b|²),
because |a+b|² ≤ 2|a|²+2|b|² and 2s < 1. *Consequence:* for all f, g ≥ 0 in L² (not 0) and every interval Q
(3.1) ∬_{Q×(0,|Q|)}X^s(|a|²+|b|²)dxdy/y ≤ C_0|Q|(f∗_Qg∗_Q)^s.
*Proof.* Let φ(x) = 1 on Q, η(y) = 1 for y ≤ |Q|, 0 ≤ φ, η ≤ 1 smooth with supports in 2Q and [0,2|Q|], and v = yφη; then |Δv| ≤ C_0/|Q|. Green's formula on {y > ε} and ε → 0 give
∬v(−ΔU)dxdy = −∬UΔv dxdy−∫U(x,0)φ(x)dx ≤ (C_0/|Q|)∫_0^{2|Q|}∫_{2Q}X^sdxdy.
(The terms on y = ε: ∫U∂_yv → ∫U(x,0)φ, and |v∂_yU| ≤ εφ·|∇U| ≤ φU(|a|+|b|), which tends to 0 almost everywhere, because y∇f_y → 0 and y∇g_y → 0 at almost every boundary point, and is dominated by (Mf·Mg)^s ∈ L¹_{loc}.) For x ∈ 2Q, y ≤ 2|Q| one has f_y ≤ P_y∗(f1_{4Q})+C_0f∗_Q, since P_y(x−u) ≤ C_0|Q||x−u|^{−2} for u ∉ 4Q. By Cauchy–Schwarz ∫_{2Q}X^s ≤ (∫_{2Q}f_y^{2s})^{1/2}(∫_{2Q}g_y^{2s})^{1/2}, and by Hölder's inequality with 2s < 1
∫_{2Q}f_y^{2s}dx ≤ |2Q|^{1−2s}m_f(4Q)^{2s}+C_0|Q|(f∗_Q)^{2s} ≤ C_0|Q|(f∗_Q)^{2s}.
Together with the lower bound for −ΔU this is (3.1), the factor 1/(s(1−2s)) being part of C_0. ∎
*Step 5, the bound for 𝒢.* For k ∈ Z let 𝓛_k be the family of the maximal dyadic intervals I with f∗_Ig∗_I > 2^k. They exist, because f∗_Ig∗_I ≤ C_0‖f‖_2‖g‖_2/|I| → 0 for |I| → ∞, and f∗_Ig∗_I ≤ C_02^k for I ∈ 𝓛_k, since the parent of I does not have the property. For z = (x,y) let I(z) ∋ x be the dyadic interval with y ≤ |I(z)| < 2y. Every z belongs to exactly one set 𝓡_k = {z: I(z) is contained in an element of 𝓛_k, but not in an element of 𝓛_{k+1}}. For z ∈ 𝓡_k f∗_{I(z)}g∗_{I(z)} ≤ 2^{k+1}, so X(z) ≤ C_02^k. By (3.1)
∬_{𝓡_k}X(|a|²+|b|²)dxdy/y ≤ (C_02^k)^{1−s}Σ_{I∈𝓛_k}∬_{I×(0,|I|]}X^s(|a|²+|b|²)dxdy/y ≤ (C_02^k)^{1−s}Σ_{I∈𝓛_k}C_0|I|(C_02^k)^s = C_02^k|∪𝓛_k|.
On ∪𝓛_k one has C_0sup_yf∗g∗ > 2^k, so Σ_k2^k|∪𝓛_k| ≤ C_0‖sup_yf∗g∗‖_1, and the first claim gives 𝒢 ≤ C_0‖𝓜‖_1. ∎

**(S2) Paraproducts.** Define functions P_f(g), P_g(f), β, β′ by their pairings with h ∈ C_c^∞(R):
∫P_f(g)h = ∬2yf_y∇g_y·∇h_y dxdy, ∫P_g(f)h = ∬2yg_y∇f_y·∇h_y dxdy, ∫βh = ∬2yh_y∇f_y·∇g_y dxdy, ∫β′h = ∬2yh_y∇f_y·∇(Hg)_y dxdy.
The first two integrals converge absolutely, also for h ∈ BMO, and define functions in H¹: apply (Q5) to A = yf_y|∇g_y|, B = y|∇h_y|; here 𝒜(x) ≤ C_0Mf(x)·(∬_{|x′−x|<y}|∇g_y|²dx′dy)^{1/2} is a product of two functions in L², so it is in L¹, and (Q4′) applies. (This is only qualitative; a bound by the right quantities follows in (S5).) β and β′ are functions in L¹ with ‖β‖_1, ‖β′‖_1 ≤ ∬2y|∇f_y||∇g_y|dxdy = 2∬X|a||b|dxdy/y ≤ 2(𝒢_f𝒢_g)^{1/2}, because ∫h_y(x)μ(dxdy) is the integral of h against the balayage of μ, whose total mass is that of μ. From Δ(f_yg_yh_y) = 2(h_y∇f_y·∇g_y+f_y∇g_y·∇h_y+g_y∇f_y·∇h_y) and ∬yΔ(f_yg_yh_y)dxdy = ∫fgh dx we get
(3.2) fg = P_f(g)+P_g(f)+β.
Put
(3.3) D^♭ = HP_f(g)+√2HP_g(f)−β′.
*Symbols.* Take f, g, h with the frequencies ξ, η, −ζ, ζ = ξ+η. Then ∇g_y·∇h_y has the symbol (ηζ+|ηζ|)e^{−y(|η|+|ζ|)}, and ∫_0^∞2ye^{−yσ}dy = 2σ^{−2}. So with σ = |ξ|+|η|+|ζ| the symbols are
P_f(g): 2(ηζ+|ηζ|)σ^{−2}; P_g(f): 2(ξζ+|ξζ|)σ^{−2}; β′: 2(|ξη|−ξη)(−i sgn η)σ^{−2}.
On the line ξ = 0 (η = ζ, σ = 2|η|) they are 1, 0, 0; on η = 0 they are 0, 1, 0; on ζ = 0 (η = −ξ, σ = 2|ξ|) they are 0, 0, i sgn ξ. Hence D^♭ has the values −i sgn η, −√2 i sgn ξ, −i sgn ξ on the three lines, and these are the values of the symbol −i(ζ+ξ)(ξ²+ζ²)^{−1/2} of D. **So the symbol m of D−D^♭ is bounded, homogeneous of degree 0, smooth in each of the six closed sectors between the three lines (without the origin), and zero on the three lines.**

**(S3)** *‖D[f,g]−D^♭‖_1 ≤ C_0(𝒢_f^{sum}𝒢_g^{sum})^{1/2}*, where
𝒢_f^{sum} = Σ_{i≥0}2^{−i/2}T_i, T_i = ∬f_y|a|²g^{[i]}(z)dxdy/y, g^{[i]}(z) = the mean of g on |x′−x| < 2^iy,
and 𝒢_g^{sum} is defined with f and g exchanged and |b| in place of |a|. Since g_y ≤ C_0Σ_i2^{−i}g^{[i]}, 𝒢_f ≤ C_0𝒢_f^{sum} and 𝒢_g ≤ C_0𝒢_g^{sum}.
*Proof.* Take a smooth partition of unity in |ξ| ~ 2^j, |η| ~ 2^k, |ζ| ~ 2^l. Since ζ = ξ+η, the two largest of the three frequencies are comparable; the cases are: ξ smallest (j ≤ k−4, |k−l| ≤ 2), η smallest (k ≤ j−4, |j−l| ≤ 2), ζ smallest (l ≤ k−4, |j−k| ≤ 2), and finitely many differences j−k, k−l in which all three are comparable.
*One function.* Let ω_j(t) = 2^j(1+2^j|t|)^{−8}. For G ≥ 0 ω_j∗G ≤ C_0P_y∗G with y = 2^{−j} (convolutions), because (1+τ)^{−8} ≤ (1+τ²)^{−1}. The piece Δ_jf of f with |ξ| ~ 2^j is Φ_j∗(y∂_yf_y), y = 2^{−j}: the symbol of y∂_yP_y is −y|ξ|e^{−y|ξ|}, and the quotient of the cut-off ψ(2^{−j}ξ) and this symbol is a smooth function of 2^{−j}ξ with compact support off 0; so |Φ_j| ≤ C_0ω_j. Hence, with Cauchy–Schwarz,
(3.4) |Δ_jf| ≤ C_0P_y∗(f_y|a|) ≤ C_0(P_y∗(f_y|a|²))^{1/2}(P_y∗f_y)^{1/2}, P_y∗f_y = f_{2y}, y = 2^{−j}; the same with g and b.
*Case 1, ξ smallest.* Fix the signs of ξ and η. In the two closed sectors at the line ξ = 0 we may write m = ξn, n smooth and homogeneous of degree −1 off the origin, because m = 0 for ξ = 0. On the piece the signs are smooth cut-offs, since |ξ| ~ 2^j. So the multiplier of the piece is 2^{j−k}μ(2^{−j}ξ,2^{−k}η) with μ smooth, of compact support, and with bounds for all derivatives that do not depend on j, k. Its kernel is ≤ C_02^{j−k}ω_j(x−u)ω_k(x−v), u, v the variables of f, g.
Let y = 2^{−j}, i = k−j ≥ 4, y′ = 2^{−k} = 2^{−i}y. At the point x the piece is ≤ C_02^{−i}(ω_j∗|Δ_jf|)(x)(ω_k∗|Δ_kg|)(x) ≤ C_02^{−i}(P_y∗|Δ_jf|)(x)(P_{y′}∗|Δ_kg|)(x). By (3.4), Cauchy–Schwarz and P_y∗P_y = P_{2y}, P_y∗|Δ_jf| ≤ C_0(P_{2y}∗(f_y|a|²))^{1/2}(f_{3y})^{1/2}, and the same for g. So the L¹ norm of the piece is at most
C_02^{−i}∫(P_{2y}∗(f_y|a|²))^{1/2}(f_{3y})^{1/2}(P_{2y′}∗(g_{y′}|b|²))^{1/2}(g_{3y′})^{1/2}dx ≤ C_02^{−i}(∫P_{2y}∗(f_y|a|²)·g_{3y′}dx)^{1/2}(∫P_{2y′}∗(g_{y′}|b|²)·f_{3y}dx)^{1/2},
here a is taken at the height y and b at the height y′. Move the Poisson kernels to the other factor (P is even): P_{2y}∗g_{3y′} = g_{2y+3y′} ≤ C_0g_y and P_{2y′}∗f_{3y} = f_{3y+2y′} ≤ C_0f_y, by Harnack. So the piece is ≤
(3.5) C_02^{−i}(∫f_y|a|²g_ydx)^{1/2}(∫g_{y′}|b|²f_{2^iy′}dx)^{1/2}.
Sum over j and i with Cauchy–Schwarz. A sum over the heights 2^{−j} is ≤ C_0 times the integral with dy/y: |∇f_y|² is subharmonic, so its value at a point is at most C_0 times its mean over a hyperbolic ball of radius ½, and f_y, g_y are comparable on this ball. Moreover f_{2^iy′}(x) ≤ C_0Σ_{m≥0}2^{−m}f^{[i+m]}(x,y′). So the second factors add up to Σ_i2^{−i}Σ_m2^{−m}∬g_{y′}|b|²f^{[i+m]}dxdy′/y′ = Σ_{r}(number of i ≤ r)·2^{−r}∬g_{y′}|b|²f^{[r]}dxdy′/y′ ≤ C_0𝒢_g^{sum}. The first factors add up to ≤ C_0𝒢_f. Hence Case 1 contributes ≤ C_0(𝒢_f𝒢_g^{sum})^{1/2}.
*Case 2, η smallest.* The only properties of m that were used in Case 1 are smoothness in the closed sectors and m = 0 on the line of the smallest frequency. They hold for η = 0 as well; so Case 1 with f and g exchanged gives ≤ C_0(𝒢_f^{sum}𝒢_g)^{1/2}.
*Case 3, ζ smallest.* Now ξ and η have opposite signs, and m = ζn near the line ζ = 0. In the variables (ζ,η) the multiplier of the piece is 2^{l−k}μ(2^{−l}ζ,2^{−k}η). With the phase e^{iξ(x−u)+iη(x−v)} = e^{iζ(x−u)+iη(u−v)} the kernel is ≤ C_02^{l−k}ω_l(x−u)ω_k(u−v). Integrate in x first and then sum over l ≤ k−4: the L¹ norm of the sum of these pieces for fixed j, k is ≤ C_0∫|Δ_jf|(ω_k∗|Δ_kg|)du. As |j−k| ≤ 2, this is an expression of the kind estimated in Case 1 with i = 0 and heights that differ at most by the factor 4; it is ≤ C_0(∫f_y|a|²g_ydx)^{1/2}(∫g_y|b|²f_ydx)^{1/2}, up to replacing y by comparable heights.
*Comparable frequencies.* There are finitely many differences j−k, k−l, and |ξ|, |η|, |ζ| are comparable on the piece. So the support of the cut-off has a positive (scale invariant) distance from the three lines, m is smooth there, the multiplier is μ(2^{−k}ξ,2^{−k}η) with μ from a finite set of smooth functions with compact support, the kernel is ≤ C_0ω_k(x−u)ω_k(x−v), and the estimate of Case 1 with i = 0 applies.
Altogether ‖Σ pieces‖_1 ≤ C_0{(𝒢_f𝒢_g^{sum})^{1/2}+(𝒢_f^{sum}𝒢_g)^{1/2}+(𝒢_f𝒢_g)^{1/2}}. Since m is bounded and f, g ∈ L², the pairing with a Schwartz function h is the absolutely convergent sum of the pairings of the pieces (∬|f̂(ξ)ĝ(η)ĥ(ξ+η)|dξdη ≤ ‖f̂‖_2‖ĝ‖_2‖ĥ‖_1); so D[f,g]−D^♭ is this function in L¹. ∎

**(S4)** *(i) 𝒢_f^{sum}+𝒢_g^{sum} ≤ C_0𝒢 ≤ C_0‖𝓜‖_1. (ii) For every ε > 0 there is C_ε, depending on ε and s only, with 𝒢_f^{sum} ≤ ε‖𝓜‖_1+C_ε𝒢_f^{loc}.*
*Remark.* 𝒢_f^{sum} contains means of g over larger intervals, 𝒢_f^{loc} only the mean over |x′−x| < y/2. (ii) says that the difference is harmless: where the larger mean is much larger than the local one, g has dropped just before, and this is seen by 𝒢_g.
*Proof.* Fix i ≥ 0 and split the half-plane into A = {g^{[i]}(z) ≤ Λ_12^{i/4}g_{(z)}} and its complement B, Λ_1 a large absolute constant.
*Part A.* The integral over A is ≤ Λ_12^{i/4}𝒢_f^{loc}, by definition. (It is important here that T_i contains |a|² itself and not its maximum over a hyperbolic ball: the averaging interval of g_{(z)} is not stable under hyperbolic moves.)
*Part B.* For |u| ≥ y/2 one has P_{y/20}(u) ≤ ¼P_y(u) (the quotient is (u²+y²)/(20(u²+y²/400)) ≤ 0.2476), and P_{y/20}(u) ≤ 20/(πy) for all u. Hence g_{y/20}(x) ≤ 20g_{(z)}+¼g_y(x), so
either (1) g_y(x) ≤ 80g_{(z)}, or (2) g_{y/20}(x) ≤ ½g_y(x).
Note that g_{2^iy}(x) ≥ c_0′g^{[i]}(z) with an absolute c_0′ > 0. *If g_{y′}(x) ≤ ½g_{2^iy}(x) for some y′ ∈ [y/20,2^iy], start at t = 2^iy.* This holds in case (1): on B g_{2^iy}(x) ≥ c_0′Λ_1g_{(z)} ≥ (c_0′Λ_1/80)g_y(x) ≥ 2g_y(x), if Λ_1 is large. *If not,* we are in case (2), and g_t(x) > ½g_{2^iy}(x) for all t ∈ [y/20,2^iy]; start at t = y. In both cases t ↦ g_t(x) loses at least half of its starting value on the way down to y/20, and g_t(x) ≥ ½g_{2^iy}(x) up to the first time when this has happened. On this stretch ∫|∂_t log g_t(x)|dt ≥ log 2, and |t∂_t log g_t| ≤ |b(x,t)|. The stretch has the logarithmic length ≤ (i+C_0)log 2, so by Cauchy–Schwarz ∫|b(x,t)|²dt/t ≥ c/(i+1), and
(3.6) g^{[i]}(z) ≤ C_0g_{2^iy}(x) ≤ C_0(i+1)∫_{y/20}^{2^iy}g_t(x)|b(x,t)|²dt/t.
Let t = 2^jy, −5 ≤ j ≤ i (up to a factor in [1,2)), and let G(x) = g_t(x)|b(x,t)|². Its maximum G^{max}(x) over the hyperbolic ball of radius 1 about (x,t) satisfies ∫f_yG dx ≤ C_0∫f_tG^{max}dx: for t ≥ y G ≤ C_0P_t∗G^{max}, and P_t∗f_y = f_{t+y} ≤ C_0f_t; for t ∈ [y/20,y] f_y ≤ C_0f_t by Harnack. Since |∇g_t|² is subharmonic and f_t, g_t satisfy Harnack's inequality, ∬f_tG^{max}dxdt/t ≤ C_0𝒢_g. So, with S_B = the supremum of |a|² over the points of B that are counted,
(3.7) the part of T_i over B is ≤ C_0(i+1)²·S_B·𝒢_g.
*Proof of (i).* Take S_B ≤ 1 and sum A and B with the weights 2^{−i/2}: 𝒢_f^{sum} ≤ C_0(𝒢_f^{loc}+𝒢_g) ≤ C_0𝒢; exchange f and g for 𝒢_g^{sum}. The second inequality is (S1).
*Proof of (ii).* Part A gives ≤ C_0𝒢_f^{loc}. For part B choose i_0 = i_0(ε) with Σ_{i>i_0}2^{−i/2}C_0(i+1)²·C_0 ≤ ε/2; so the terms i > i_0 of B give ≤ (ε/2)‖𝓜‖_1 by (3.7) and (S1). For i ≤ i_0 consider first the points of B with |a(z)| < ε′; by (3.7) with S_B ≤ ε′² they give ≤ (ε/2)‖𝓜‖_1, if ε′ = ε′(ε) > 0 is small. There remain
B_i = {z ∈ B: |a(z)| ≥ ε′}, i ≤ i_0.
For z = (x,y) ∈ B_i let J = {x′: |x′−x| < 2^iy}, so g^{[i]}(z)|J| = m_g(J).
*Chain of balls.* On the half-plane F_1(z) = ∂_xf_y−i∂_yf_y is analytic, and |F_1| = |∇f_y|. Let x′ ∈ J, z′ = (x′,y). Join z = z_0 with z_M = z′ by points z_0,…,z_M with hyperbolic distances ≤ ½ between neighbours: go up to the height 2^iy, across, and down; M ≤ C_0(i_0+1). Let 𝒰 be the union of the balls B(z_l,1). By Harnack y|F_1| ≤ f_y ≤ C(i_0)f_y(x) =: S on 𝒰. Put s_l = S^{−1}sup_{B(z_l,1/8)}y|F_1|; so s_l ≤ 1. Map the half-plane onto the unit disc with z_{l+1} ↦ 0; hyperbolic balls with centre z_{l+1} become discs with centre 0, y changes on B(z_{l+1},1) at most by the factor e², and B(z_l,1/8) ⊂ B(z_{l+1},5/8). (Q6), applied to F_1 with the three radii that belong to the hyperbolic radii 1/8, 5/8, 1, gives s_l ≤ C_0s_{l+1}^{θ_0} with an absolute θ_0 ∈ (0,1). Since s_0 ≥ ε′/C(i_0), it follows that s_M ≥ c(ε′,i_0) > 0. So there is a point z″ ∈ B(z′,1/8) with y|∇f_y|(z″) ≥ c(ε′,i_0)f_y(x); by the subharmonicity of |∇f_y|² on the ball B(z″,1/8) ⊂ B(z′,¼) and Harnack
(3.8) ∬_{B(z′,1/4)}f|a|²dA ≥ c(ε′,i_0)f_y(x)y² for all z′ = (x′,y), x′ ∈ J.
*Summation.* Let x′ run through finitely many points of J, neighbours at the distance ≤ y/8 (and ≥ y/16), the first and the last one at a distance < y/10 from the ends of J. For z″ = (x″,y″) ∈ B(z′,¼) one has y″ ≥ e^{−1/4}y and |x″−x′| ≤ y sinh ¼, so ½y″−|x″−x′| ≥ (0.389−0.253)y > y/10: the averaging interval of g_{(z″)} contains |u−x′| < y/10. The intervals |u−x′| < y/10 cover J, so Σ_{x′}yg_{(z″_{x′})} ≥ c_0″m_g(J) for all choices z″_{x′} ∈ B(z′,¼). With |a(z)| ≤ 1 and (3.8)
f_y(x)|a(z)|²g^{[i]}(z)|J| ≤ f_y(x)m_g(J) ≤ C(ε′,i_0)Σ_{x′}∬_{B(z′,1/4)}f|a|²g_{(z″)}dA(z″)/y″.
(For each x′ replace g_{(z″)} by its infimum over the ball, which is ≥ c_0″y^{−1}m_g(|u−x′| < y/10).) Divide by |J| = 2^{i+1}y and integrate over z ∈ B_i with dxdy/y. A given point z″ occurs only for z with y ~ y″, |x−x″| ≤ C_02^iy″, and for ≤ C_0 points x′ of the net; so its total weight is ≤ C_0, and the part of T_i over B_i is ≤ C(ε′,i_0)∬f|a|²g_{(z″)}dA(z″)/y″ = C(ε′,i_0)𝒢_f^{loc}. Sum over i ≤ i_0. ∎

**(S5) End of the proof of Proposition 3.**
*Step 1, P_g(f).* For h ∈ C_c^∞, by (Q5) with A = yg_y|∇f_y| and B = y|∇h_y|,
|∫P_g(f)h| ≤ 2∬(yg_y|∇f_y|)(y|∇h_y|)dxdy/y ≤ C_0‖h‖_{BMO}∫_R(∬_{Γ(x)}g_y²|∇f_y|²dx′dy)^{1/2}dx, Γ(x) = {(x′,y): |x′−x| < y}.
By (Q4′) ‖P_g(f)‖_{H¹} is at most C_0 times the last integral. Since g_y²|∇f_y|² = X·X|a|²y^{−2}, the inner integral is ≤ sup_{Γ(x)}X·∬_{Γ(x)}X|a|²y^{−2}dx′dy. By Cauchy–Schwarz in x and Fubini (∫_R1_{Γ(x)}(x′,y)dx = 2y) the outer integral is ≤ ‖sup_{Γ(x)}X‖_1^{1/2}(2𝒢_f)^{1/2}. By Harnack X changes only by a bounded factor between (x′,y) ∈ Γ(x) and (x,y), so sup_{Γ(x)}X ≤ C_0sup_yf∗g∗(x,y), and (S1) gives
(3.9) ‖P_g(f)‖_{H¹} ≤ C_0(‖𝓜‖_1𝒢_f)^{1/2} ≤ C_0(‖𝓜‖_1𝒢_f^{sum})^{1/2}.
*Step 2, P_f(g).* Let p = P_f(g). By (3.2) p = fg−P_g(f)−β, and by (3.3) Hp = D[f,g]−(D[f,g]−D^♭)−√2HP_g(f)+β′. Theorem E gives ∫fg ≤ (π/2)‖D[f,g]‖_1; with (3.9), (S2), (S3) and 𝒢_g ≤ C_0𝒢_g^{sum} ≤ C_0‖𝓜‖_1, 𝒢_f ≤ C_0𝒢_f^{sum}:
(3.10) ‖p‖_{H¹} ≤ C_0‖D[f,g]‖_1+C_0(‖𝓜‖_1𝒢_f^{sum})^{1/2}.
*Step 3, f_yg_y against P_y(fg).* Let G(z,w) ≥ 0 be the Green function of the half-plane, w = (w_1,w_2), and Δ_w = Δ(f_yg_y) at w, that is, 2∇f·∇g. Then f_yg_y(x) = P_y∗(fg)(x)−∬G(z,w)Δ_wdA(w). (By f_yg_y = ¼((f+g)_y²−(f−g)_y²) it is enough to know this for v_y², v ∈ L²: v_y² is subharmonic, its least harmonic majorant lies between v_y² and P_y∗(v²), so it is the Poisson integral of a function that is ≤ v² and, since v_y² → v² almost everywhere on the line, also ≥ v²; so it is P_y∗(v²), and the formula is the Riesz decomposition.) Since ∫βh = ∬w_2h_{w_2}(w_1)Δ_wdA(w), P_y∗β(x) = ∬w_2P_{y+w_2}(x−w_1)Δ_wdA(w). With fg = p+P_g(f)+β,
f_yg_y(x) = P_y∗p(x)+P_y∗P_g(f)(x)+∬k(z,w)Δ_wdA(w), k(z,w) = w_2P_{y+w_2}(x−w_1)−G(z,w).
Let t = |x−w_1|; G = (1/4π)log(1+4yw_2/(t²+(y−w_2)²)).
– y ≥ 2w_2: |G−π^{−1}yw_2/(t²+(y−w_2)²)| ≤ C_0y²w_2²/(t²+y²)² ≤ C_0w_2²/(t²+y²), and π^{−1}yw_2/(t²+(y−w_2)²) and π^{−1}(y+w_2)w_2/(t²+(y+w_2)²) differ from π^{−1}yw_2/(t²+y²) by ≤ C_0w_2²/(t²+y²). So |k| ≤ C_0w_2²/(t²+y²).
– y ≤ w_2/2: both terms are ≥ 0 and ≤ C_0w_2²/(t²+w_2²), so |k| ≤ C_0w_2²/(t²+w_2²).
– w_2/2 < y < 2w_2: |k| ≤ C_0min(1,w_2²/t²)(1+log⁺(w_2/t)), because t²+(y−w_2)² ≥ t².
The three bounds do not depend on y after taking the supremum over y (in the first one insert y ≥ 2w_2), and each of them has an integral ≤ C_0w_2 over x ∈ R. So ∫_Rsup_{y>0}|k(z,w)|dx ≤ C_0w_2 and
(3.11) ∫_Rsup_y|∬k(z,w)Δ_wdA(w)|dx ≤ C_0∬w_2·2|∇f||∇g|dA(w) ≤ C_0(𝒢_f𝒢_g)^{1/2} ≤ C_0(‖𝓜‖_1𝒢_f^{sum})^{1/2}.
*Step 4.* For x ∈ Q and y = |Q| ⟨f⟩_Q ≤ C_0f_y(x), so 𝓜(x) ≤ C_0sup_yf_yg_y(x). By (Q4), (3.9)–(3.11) ‖𝓜‖_1 ≤ C_0‖D[f,g]‖_1+C_0(‖𝓜‖_1𝒢_f^{sum})^{1/2} ≤ C_0‖D[f,g]‖_1+½‖𝓜‖_1+C_0𝒢_f^{sum}. Since ‖𝓜‖_1 < ∞, ‖𝓜‖_1 ≤ C_0‖D[f,g]‖_1+C_0𝒢_f^{sum}; now use (S4)(ii) with ε so small that C_0ε ≤ ½. ∎

## 4. The random grid and the edge terms
*What is proved and how it is used.* From here to the last paragraph of 8.3 f, g > 0 are smooth and bounded and lie in L¹∩L². Sections 5–8 work with a tree of nested intervals. When f1_Q and g1_Q are cut out, the interaction of f and g near the two end points of Q produces errors that cannot be bounded by X∗_Q|Q|, if both functions are concentrated there. The remedy is to choose the end points at random and late: all decisions use only a coarse knowledge of the end points, and the *edge terms* ℰ_Q, which collect all these errors, have a small expectation given this knowledge (Lemma 4). Lemma 4 is used only once, in the summation in Section 8.

**4.1. Grid.** Scale so that the first interval Q_0 has length about 1 (for a long Q_0 all lengths below are multiplied by its length). *Cells of level n* are the dyadic intervals of length c_12^{−n}; c_1 ≤ 2^{−4} is a power of 2. The two end points of Q_0 (generation 0) are independent and uniformly distributed in two dyadic intervals of length ⅛ (their *slots*) whose centres have a distance in [1,2]. Let P be an interval of generation n−1, n ≥ 1, and let L be the distance of the centres of the two cells of level n that contain its end points.
– If L ≤ 2·2^{−n}, P is not cut; it is also an interval of generation n.
– If L > 2·2^{−n}, let k = ⌈L/(2·2^{−n})⌉ ≥ 2 and divide the interval between the two centres into k equal parts, of length L/k ∈ (2^{−n},2·2^{−n}]. For each of the k−1 division points take the dyadic interval of length 2^{−n−3} that contains it (the *slot*, a union of cells of level n), and let the new point be uniformly distributed in this slot, independently of everything else. The new points cut P into k intervals of generation n.
A new point is at a distance ≤ 2^{−n−3} from the division point, and an end point of P at a distance ≤ ½c_12^{−n} ≤ 2^{−n−5} from the centre of its cell. By induction every interval of generation n has a length in [¾·2^{−n},(9/4)·2^{−n}] (an interval that is not cut in generation n has length ≥ ¾·2^{−n+1}). So k ≤ 3. An interval that is not cut in generation n has length ≥ (3/2)2^{−n} > 2·2^{−(n+1)}+2^{−n−4}, so it is cut in generation n+1: *an interval belongs to at most two generations.* **It is essential that "cut or not cut" and k depend on the cells only, not on the true length.**

**4.2. What is random.** Let 𝓕_n be generated by the cells of level n of all points of generations ≤ n. As the cells are dyadic, 𝓕_n ⊂ 𝓕_{n+1}.
*Claim: given 𝓕_n, all points of generations ≤ n are independent and uniformly distributed in their cells of level n.* Induction: let it be true for n−1. The cells of level n of the old points are finer; a uniformly distributed point is, given its dyadic subcell, uniformly distributed in this subcell, and independence is kept. The slots of generation n are functions of the cells of level n of old points, so given these cells the new points are independent of the exact positions of the old ones, and uniform in the slots; given their cells of level n they are uniform in these cells. ∎

**4.3. The numbers X∗_Q, D^♯_Q, ρ_Q.** For Q of generation n let Q^♯ be the interval between the centres of the cells of level n of its end points, and
X∗_Q = f∗_{Q^♯}g∗_{Q^♯}, D^♯_Q = N(centre of Q^♯,|Q^♯|), ρ_Q = |D^♯_Q|/X∗_Q.
They are 𝓕_n-measurable, and X∗_Q ~ f∗_Qg∗_Q. From an interval to a piece of it X∗ changes at most by a bounded factor, and D^♯ by ≤ CX∗, by (1.1) (used twice, with an intermediate height, if the piece is shorter than a quarter of the interval). An interval that belongs to two generations is tested in both (Sections 6, 7). If it becomes a stop, its numbers X∗_Q, D^♯_Q, ρ_Q and V(Q) (Section 8) are formed in the generation in which this happens for the first time, and the next period starts with the same numbers.

**4.4. Points near the ends.** *For fixed x and n the probability that x lies within 100c_12^{−n} of an end point of the interval of generation n that contains x is ≤ C_0c_1.* Let such an end point be made in generation n_e ≤ n. Then it is one of the at most two new points in the interval P ∋ x of generation n_e−1 (or an end point of Q_0, n_e = 0), and given the position of P it is uniformly distributed in a slot of length 2^{−n_e−3}. So for each n_e the probability is ≤ 2·200c_12^{−n}/2^{−n_e−3} = 3200c_12^{−(n−n_e)}. Sum over n_e ≤ n. ∎

**4.5. Edge terms.** For an interval Q with the end points e let
φ_k(e) = f∗_Q+Σ_{j≤k}f_{2^{−j}|Q|}(e), γ_k(e) = g∗_Q+Σ_{j≤k}g_{2^{−j}|Q|}(e) (Poisson extensions at the point e), and
ℰ_Q = Σ_eΣ_{k≥0}2^{−k}|Q|φ_k(e)γ_k(e)
 +Σ_eΣ_dd^{−1}m_g(B(e,2d))Σ_{t≤d}m_f(B(e,t)) (d, t ∈ {2^{−j}|Q|: j ≥ 0})
 +Σ_eΣ_{k≥0}(k+1)²2^{−k}|Q|(f∗_Qγ_k(e)+g∗_Qφ_k(e)).
B(e,r) = (e−r,e+r). The first sum measures f and g near the same end point at the same scale; the second one is needed when f is seen from a larger distance than its own scale (Section 7); the third one is needed for the mass of f near one end point that is seen from the other end point, with a logarithm (Section 7, (e) and (β)). **ℰ_Q is used only as an upper bound for errors.**
*Remark on means.* The mean of f on B(e,2^{−k}|Q|) is ≤ C_0f_{2^{−k}|Q|}(e) ≤ C_0φ_k(e). Let f̃ arise from f by replacing it on disjoint intervals J of length ≤ C|Q| by its means. Then the mean of f̃ on B(e,2^{−k}|Q|) is still ≤ Cφ_k(e): the J that meet this ball and are shorter than its radius have the same mass for f and f̃ and lie in the ball of twice the radius; a longer J that meets the ball lies in B(e,2|J|), so ⟨f⟩_J ≤ C_0f_{|J|}(e), which is ≤ C_0 times a term of φ_k(e) (or ≤ Cf∗_Q, if |J| > |Q|).

> **Lemma 4.** E is the expectation over the random grid. Let Q have generation n, let n_0 ≥ 1, and let 𝒢(5Q;m) be the part of 𝒢 over x ∈ 5Q^♯, 2^{−m−1}|Q^♯| < y ≤ 2^{−m}|Q^♯| (it is 𝓕_n-measurable). Then
> E[ℰ_Q | 𝓕_n] ≤ C(n_0+1)³X∗_Q|Q|+CΣ_{m≥n_0}(m+1)²2^{−m}𝒢(5Q;m).
> Let 𝒯 be a random set of intervals of the grid, every interval counted at most once, in one of its generations n, and let {Q ∈ 𝒯} ∈ 𝓕_n for this n. Then
> E Σ_{Q∈𝒯}ℰ_Q ≤ C(n_0+1)³E Σ_{Q∈𝒯}X∗_Q|Q|+C(n_0+1)²2^{−n_0}𝒢.

*Proof.* Given 𝓕_n, |Q|, f∗_Q, g∗_Q are known up to bounded factors, and each end point e is uniformly distributed in a cell of length c_12^{−n} ≥ c|Q| with c = c(c_1). So for a function G ≥ 0 the conditional mean of G(e) is ≤ (C/|Q|)∫_{2Q^♯}G, because this cell lies in 2Q^♯. (Only one end point at a time is used.)
*Third sum.* For y ≤ |Q| ∫_{2Q^♯}g_ydx ≤ C|Q|g∗_Q. So the conditional mean of γ_k(e) is ≤ C(k+1)g∗_Q, that of φ_k(e) is ≤ C(k+1)f∗_Q, and the third sum contributes ≤ CΣ_k(k+1)³2^{−k}X∗_Q|Q| ≤ CX∗_Q|Q|.
*First and second sum: reduction to M_j.* Let ℓ = |Q^♯|, y_j = 2^{−j}ℓ, M_j = ∫_{4Q^♯}f_{y_j}g_{y_j}dx. By Harnack the scales 2^{−j}|Q| may be replaced by y_j.
(i) *For j ≤ l ∫_{2Q^♯}f_{y_j}g_{y_l}dx ≤ C(M_j+X∗_Q|Q|).* For j ≤ 1 f_{y_j} ≤ Cf∗_Q on 2Q^♯ and ∫_{2Q^♯}g_{y_l} ≤ C|Q|g∗_Q. Let j ≥ 2, y = y_j, y′ = y_l ≤ y. For an interval I of length y one has P_{y′}∗1_I ≤ C_0P_y∗1_I (convolutions): at a distance ≤ 2y from I the left side is ≤ 1 and the right side ≥ c_0, and at a larger distance P_{y′} ≤ C_0P_y. So ∫_Ig_{y′} = ∫g(P_{y′}∗1_I) ≤ C_0∫_Ig_y. As f_y is comparable with a constant on I, ∫_If_yg_{y′} ≤ C_0∫_If_yg_y. Sum over a partition into such I; those that meet 2Q^♯ lie in 4Q^♯.
(ii) *First sum.* Its conditional mean is ≤ CΣ_k2^{−k}∫_{2Q^♯}φ_kγ_kdx. Multiply out: the products with f∗_Q or g∗_Q give ≤ CΣ_k2^{−k}(k+1)X∗_Q|Q|, the products f_{y_j}g_{y_l} with j, l ≤ k give by (i) ≤ CΣ_k2^{−k}Σ_{j,l≤k}(M_{min(j,l)}+X∗_Q|Q|). Since there are ≤ 2(k−j+1) pairs with min = j, and Σ_{k≥j}(k−j+1)2^{−k} ≤ C2^{−j}, altogether ≤ CΣ_j2^{−j}M_j+CX∗_Q|Q|.
(iii) *Second sum.* For t ≤ d = y_j ∫_{2Q^♯}m_f(B(e,t))m_g(B(e,2d))de ≤ 2t∬_{|u−x|<3d}f(u)g(x)dudx, u in the t-neighbourhood of 2Q^♯. Divide into intervals I of length d: m_f(I)m_g(7I) ≤ Cd·∫_If_dg_ddx. So the double integral is ≤ Cd(M_j+X∗_Q|Q|) (for j ≤ 1 trivially), and the second sum contributes ≤ C|Q|^{−1}Σ_dd^{−1}Σ_{t≤d}td(M_j+X∗_Q|Q|) ≤ CΣ_j2^{−j}(M_j+X∗_Q|Q|).
*Estimate of M_j.* For j ≤ n_0 M_j ≤ C2^jX∗_Q|Q|, because P_{y_j} ≤ 2^jP_ℓ, so f_{y_j} ≤ C2^jf∗_Q on 4Q^♯, and ∫_{4Q^♯}g_{y_j} ≤ C|Q|g∗_Q. These j contribute ≤ C(n_0+1)X∗_Q|Q|.
For j > n_0 let φ be smooth, φ = 1 on 4Q^♯, φ = 0 outside of 5Q^♯, |φ″| ≤ C|Q|^{−2}, and M(y) = ∫φf_yg_ydx, y_0 = y_{n_0}. Since Δ(f_yg_y) = 2∇f_y·∇g_y,
M″ = 2∫φ∇f_y·∇g_ydx−∫φ″f_yg_ydx, |M′| ≤ 2M/y.
Taylor's formula at y_0, M(y) = M(y_0)−(y_0−y)M′(y_0)+∫_y^{y_0}(t−y)M″(t)dt, gives with 2t|∇f_t||∇g_t| ≤ f_tg_t(|a|²+|b|²)/t
M_j ≤ M(y_j) ≤ 3M(y_0)+CΣ_{n_0≤m<j}𝒢(5Q;m)+C|Q|^{−2}∫_0^{y_0}t∫_{5Q^♯}f_tg_tdxdt.
Here M(y_0) ≤ C2^{n_0}X∗_Q|Q| and ∫_{5Q^♯}f_tg_tdx ≤ C(ℓ/t)X∗_Q|Q|, as above; so the last term is ≤ CX∗_Q|Q|. Multiply by 2^{−j} and sum over j > n_0: ≤ CX∗_Q|Q|+CΣ_{m≥n_0}2^{−m}𝒢(5Q;m). This proves the first statement (with smaller powers of n_0+1 and m+1 than stated; the weaker form is enough).
*Second statement.* Number the intervals of generation n from the left to the right; this numbering and {Q ∈ 𝒯} are known from 𝓕_n. Take the conditional means and sum over Q and n. For fixed m a point (x,y) belongs to the region of 𝒢(5Q;m) only if |Q^♯| ∈ [2^my,2^{m+1}y) and x ∈ 5Q^♯; intervals of one generation are disjoint and of comparable length, so this happens for at most C intervals. So the sum of the second terms is ≤ CΣ_{m≥n_0}(m+1)²2^{−m}𝒢 ≤ C(n_0+1)²2^{−n_0}𝒢. ∎

> **For the auditor.** A deterministic bound of ℰ_Q by X∗_Q|Q| is false: f = g = r^{−1}1_{(e,e+r)} with r → 0 has X∗_Q|Q| ~ 1 for |Q| = 1, but ℰ_Q ~ 1/r. This is why the end points are random.

## 5. Localization
*What is proved and how it is used.* On an interval Q the function D[f,g] is, up to errors ≤ C(X∗_Q|Q|+ℰ_Q) in L¹, the sum of a number D_Q (the influence from outside) and of D[f1_Q,g1_Q] (Lemma 5). In a period with stops Q′ one may replace f, g on every Q′ by their means; the operator then produces Δ = D[f̂,ĝ], and D_{Q′} ≈ D_Q+Δ on Q′ (Lemma 6; used in (F4) and in (N0)). Lemma 5(b), the comparison of D_Q with the 𝓕_n-measurable number D^♯_Q, is used again in Proposition 9 and in 8.2. Lemma 7 expresses ∫ĝHf̂ by an area integral; it is used only in (F4).

For an interval Q let D_Q be the mean on Q of D[f,g]−D[f1_Q,g1_Q].

> **Lemma 5.** For all bounded smooth f, g ≥ 0 in L²(R)
> (a) ∫_Q|D[f,g]−D[f1_Q,g1_Q]−D_Q|dz+∫_{R∖Q}|D[f1_Q,g1_Q]|dz ≤ C(X∗_Q|Q|+ℰ_Q),
> (b) |D_Q−D^♯_Q||Q| ≤ C(X∗_Q|Q|+ℰ_Q).

*Proof.* Let z be an inner point of Q. The principal values in D[f,g](z) and D[f1_Q,g1_Q](z) belong to the same singularity u = x = z, and near it the two integrands agree; so
D[f,g](z)−D[f1_Q,g1_Q](z)−N(z,|Q|) = (1/2π)∬[1_{(u,x)∉Q×Q}−θ(d/|Q|)]f(u)g(x)κ dudx.
1. d ≥ 2|Q|: then (u,x) ∉ Q×Q (for u, x, z ∈ Q one has d < 2|Q|) and θ = 1; the bracket is 0.
2. |Q|/4 ≤ d < 2|Q|: |κ| ≤ C|Q|^{−2}, and u, x ∈ 7Q; the contribution is ≤ C|Q|^{−2}m_f(7Q)m_g(7Q) ≤ CX∗_Q for every z.
3. d < |Q|/4: θ = 0, the bracket is 1_{(u,x)∉Q×Q}. As z ∈ Q and one of u, x is outside of Q, there is an end point e between them, and all three points have a distance ≤ 2d from e. Let t = |x−u|+|x−e|. We have |x−e| ≤ 2d and |x−u| ≤ d, so d ≥ t/3, and d ≥ |x−z|. So the integral in z of d^{−2} is ≤ C∫dz/(t+|x−z|)² ≤ C/t. Also u, x ∈ B(e,2t). Sum over dyadic t ≤ |Q|:
≤ CΣ_tt^{−1}m_f(B(e,2t))m_g(B(e,2t)) ≤ CΣ_kt·f_t(e)g_t(e) ≤ Cℰ_Q (t = 2^{−k}|Q|; first sum in ℰ_Q).
By (1.1) N(·,|Q|) varies on Q by ≤ CX∗_Q and differs from D^♯_Q by ≤ CX∗_Q. So ∫_Q|D[f,g]−D[f1_Q,g1_Q]−D^♯_Q|dz ≤ C(X∗_Q|Q|+ℰ_Q). Taking the mean gives (b), and (b) gives the first part of (a).
For z ∉ Q, u, x ∈ Q the kernel is not singular except at the end points. Let δ_x = dist(x,R∖Q). d ≥ |x−z| ≥ δ_x and d ≥ |x−u|, so ∫_{R∖Q}d^{−2}dz ≤ C/(|x−u|+δ_x). With the end point e next to x, t = |x−u|+|x−e| ≤ 2|Q| and u, x ∈ B(e,2t); so one obtains the same sum over t, where the terms with t > |Q|/2 are ≤ CX∗_Q|Q|. ∎

**One period.** Let Q be an interval of the grid, Q′ finitely or infinitely many disjoint intervals of the grid in Q ("stops"), S = Q∖∪Q′,
f̂ = f1_S+Σ⟨f⟩_{Q′}1_{Q′}, ĝ = g1_S+Σ⟨g⟩_{Q′}1_{Q′}, Δ = D[f̂,ĝ],
Err(Q) = X∗_Q|Q|+ℰ_Q+Σ_{Q′}(X∗_{Q′}|Q′|+ℰ_{Q′}).
(So f̂, ĝ are not Fourier transforms here, and Δ is not the Laplacian.)

> **Lemma 6.** ∫_S|D[f,g]−D_Q−Δ|dz+Σ_{Q′}∫_{Q′}|D_{Q′}−D_Q−Δ|dz+∫_{R∖Q}|Δ|dz ≤ C Err(Q).

*Proof.* Let first the number of stops be finite. (In general keep the first M stops only: f̂_M → f̂ and ĝ_M → ĝ in L², so Δ_M → Δ in L¹ by (Q1); Err(Q) does not increase, and Fatou's lemma gives the Lemma for M → ∞.) The stops and the single points of S are called *atoms*. For z ∈ Q let 𝐁(f,g)(z) be D[f,g](z) without the triples (z,u,x) that lie in one and the same stop: 𝐁(f1_Q,g1_Q) = D[f1_Q,g1_Q] on S and = D[f1_Q,g1_Q]−D[f1_{Q′},g1_{Q′}] on Q′; the same for f̂, ĝ.
*Reduction.* On S: D[f,g]−D_Q−Δ = (D[f,g]−D[f1_Q,g1_Q]−D_Q)+𝐁(f1_Q,g1_Q)−𝐁(f̂,ĝ). On Q′:
D_{Q′}−D_Q−Δ = −(D[f,g]−D[f1_{Q′},g1_{Q′}]−D_{Q′})+(D[f,g]−D[f1_Q,g1_Q]−D_Q)+𝐁(f1_Q,g1_Q)−𝐁(f̂,ĝ)−X_{Q′}D[1_{Q′},1_{Q′}].
The brackets are estimated by Lemma 5(a) for Q and for the Q′, and ‖D[1_{Q′},1_{Q′}]‖_1 ≤ C|Q′| by (Q1). So the first two terms of the Lemma are ≤ C Err(Q)+∫_Q|𝐁(f1_Q,g1_Q)−𝐁(f̂,ĝ)|dz.
*The difference.* For two atoms Q_1 ∋ u, Q_2 ∋ x the part of the difference is ∬_{Q_1×Q_2}f(u′)g(x′)[κ(u′,x′,z)−(mean of κ(·,·,z) over Q_1×Q_2)]du′dx′ (no mean in a variable whose atom is a point). For every z that is not an end point these integrals converge absolutely, because the triples in one stop are left out and two points of S give no difference. Let ℓ be the larger of the two lengths and δ the distance of the atoms.
1. *δ ≥ ℓ > 0.* On Q_1×Q_2 d changes at most by 3ℓ ≤ 3δ ≤ 3d, so the bracket is ≤ Cℓd^{−3}, and its integral over z ∈ R is ≤ Cℓ|x−u|^{−2} ≤ Cℓδ^{−2}. Let ℓ = |Q_1|. The Q_2 with 2^k|Q_1| ≤ δ < 2^{k+1}|Q_1| lie in 2^{k+3}Q_1; so for fixed Q_1 the sum is ≤ Cm_f(Q_1)|Q_1|Σ_{k≥0}m_g(2^{k+3}Q_1)(2^k|Q_1|)^{−2} ≤ C⟨f⟩_{Q_1}|Q_1|Σ_k2^{−k}⟨g⟩_{2^{k+3}Q_1} ≤ CX∗_{Q_1}|Q_1|. The pairs with ℓ = |Q_2| give the same with f and g exchanged.
2. *δ < ℓ, Q_1 ≠ Q_2.* Estimate both terms in the bracket separately. ∫_Rd^{−2}dz ≤ C/|x−u|. Let ℓ = |Q_1|, and let e be the end point of Q_1 next to Q_2; then |x−u| = |x−e|+|u−e| and |x−e| ≤ 2|Q_1|. *The functions f, g:* the sum over Q_2 is ≤ CΣ_tt^{−1}m_f(B(e,t))m_g(B(e,t)), t ≤ 4|Q_1| dyadic, so ≤ Cℰ_{Q_1}. *The means:* ∫_{Q_1}du/(|x−e|+|u−e|) = log(1+|Q_1|/|x−e|), and the mean of this over x ∈ Q_2 is ≤ C+log⁺(|Q_1|/(δ+|Q_2|)). (For a point Q_2 = {x} it is ≤ C+log⁺(|Q_1|/δ).) Let E_k be the union of the Q_2 with 2^{−k−1}|Q_1| < δ+|Q_2| ≤ 2^{−k}|Q_1|, k ≥ −1. The E_k are disjoint, E_k ⊂ B(e,2^{−k}|Q_1|), and so the sum over Q_2 is
≤ C⟨f⟩_{Q_1}Σ_{k≥−1}(k+2)m_g(E_k) ≤ C⟨f⟩_{Q_1}Σ_{i≥−1}m_g(B(e,2^{−i}|Q_1|)) ≤ C(X∗_{Q_1}|Q_1|+ℰ_{Q_1}).
For ℓ = |Q_2| exchange f and g; the estimate ∫d^{−2}dz ≤ C/|x−u| is symmetric.
3. *Q_1 = Q_2 = Q′, z ∉ Q′.* By Lemma 5(a) ∫_{R∖Q′}|D[f1_{Q′},g1_{Q′}]|dz ≤ C(X∗_{Q′}|Q′|+ℰ_{Q′}), and for the constants the integral is ≤ CX_{Q′}|Q′|.
4. *Two points of S.* No difference.
Summation over the stops gives C Err(Q).
*The last integral.* f̂, ĝ vanish outside of Q. In the last part of the proof of Lemma 5 only the sums Σ_tt^{−1}m_{f̂}(B(e,2t))m_{ĝ}(B(e,2t)) occur, and by the remark on means in 4.5 they are ≤ CΣ_k2^{−k}|Q|φ_k(e)γ_k(e) ≤ Cℰ_Q. ∎

> **Lemma 7.** Let f, g be smooth, T_Q = Q×(0,|Q|), R_Q = T_Q∖∪T_{Q′}. Then |∫_Rĝ Hf̂dx−∬_{R_Q}2y∇g_y·∇(Hf)_ydxdy| ≤ C Err(Q).

*Proof.* *Step 1: one interval.* We show |∫_QgH(f1_Q)dx−∬_{T_Q}2y∇g_y·∇(Hf)_ydxdy| ≤ C(X∗_Q|Q|+ℰ_Q). Let x_Q be the centre of Q, c = (Hf)_{|Q|}(x_Q) and w = g_y((Hf)_y−c); so its Laplacian is Δw = 2∇g_y·∇(Hf)_y. Green's formula ∬(yΔw−wΔy) = ∮(y∂_νw−w∂_νy) in Q×(ε,|Q|) and ε → 0 (f, g are smooth, so (Hf)_y and g_y converge locally uniformly and y∇(Hf)_y, y∇g_y → 0) give
∬_{T_Q}yΔw = ∫_Qg(Hf−c)dx+∫_Q(|Q|∂_yw−w)(x,|Q|)dx±Σ_e∫_0^{|Q|}y∂_xw(e,y)dy.
*Top.* At the height |Q| |∇(Hf)_y| ≤ f_y/y ≤ Cf∗_Q/|Q|, so |(Hf)_y−c| ≤ Cf∗_Q; with g_y ≤ Cg∗_Q and |∇g_y| ≤ g_y/y the integral over the top is ≤ CX∗_Q|Q|.
*Sides.* y|∂_xw| ≤ g_y(|(Hf)_y−c|+f_y). Going from (x_Q,|Q|) to (e,|Q|) and then down, |(Hf)_y(e)−c| ≤ Cf∗_Q+∫_y^{|Q|}f_t(e)dt/t ≤ Cφ_k(e) for 2^{−k−1}|Q| < y ≤ 2^{−k}|Q|. So the sides give ≤ CΣ_eΣ_k2^{−k}|Q|γ_k(e)φ_k(e) ≤ Cℰ_Q.
*From Hf−c to H(f1_Q).* For x ∈ Q compare H(f1_{R∖Q})(x) = π^{−1}∫_{R∖Q}f(u)(x−u)^{−1}du with c = π^{−1}∫f(u)(x_Q−u)((x_Q−u)²+|Q|²)^{−1}du. For |u−x| ≥ |Q| the two kernels differ by ≤ C|Q||x−u|^{−2}, and for |u−x| < |Q| the second one is ≤ C/|Q|. So |H(f1_{R∖Q})(x)−c| ≤ Cf∗_Q+C∫_{u∉Q,|u−x|<|Q|}f(u)|x−u|^{−1}du. In the last integral u and x lie on different sides of an end point e, |x−u| = |x−e|+|u−e|; multiplied by g(x) and integrated over Q it gives ≤ CΣ_tt^{−1}m_f(B(e,t))m_g(B(e,t)) ≤ Cℰ_Q, t ≤ 2|Q| dyadic. So |∫_Qg(Hf−c)dx−∫_QgH(f1_Q)dx| ≤ C(X∗_Q|Q|+ℰ_Q), and Step 1 is proved.
*Step 2: the period.* Again let the number of stops be finite; the general case follows as in Lemma 6, because y|∇g_y||∇(Hf)_y| is integrable over the half-plane. Apply Step 1 to Q and to all stops and subtract; the T_{Q′} are disjoint subsets of T_Q. It remains to compare ∫ĝHf̂dx with ∫_QgH(f1_Q)dx−Σ_{Q′}∫_{Q′}gH(f1_{Q′})dx. Decompose into pairs of atoms, x ∈ Q_2, u ∈ Q_1, with the kernel π^{−1}(x−u)^{−1}. The pairs Q_1 = Q_2 = Q′ are absent in the second expression, and in the first one they give ⟨f⟩_{Q′}⟨g⟩_{Q′}∫_{Q′}H1_{Q′}dx = 0, because the kernel is odd. Two points of S give no difference. For Q_1 ≠ Q_2 the bounds used in 1 and 2 in the proof of Lemma 6 after the integration in z are ≤ Cℓ|x−u|^{−2} for δ ≥ ℓ, and ≤ C|x−u|^{−1} for each of the two terms for δ < ℓ. The kernel (x−u)^{−1} satisfies the same two bounds. So the sum is ≤ C Err(Q). ∎

## 6. FAR periods
*What is proved and how it is used.* Let |D^♯_Q| be much larger than X∗_Q. The period ends when this is no longer true or when D^♯ has changed by a half. Then f, g and their product cannot do much: 𝒢 on the period, the sum of all X∗_{Q′}|Q′| and the total length of the jumps are small compared with |D^♯_Q||Q| ((F1)–(F3), by Hölder's inequality, (3.1), Kolmogorov, (Q2)), and Σ|Q′||D_{Q′}| is almost not smaller than |Q||D_Q| ((F4), by Jensen's inequality). These facts are used in Proposition 9, case FAR. Theorem E is not used here.

Constants 8C ≤ r_0 ≪ r_1 (0.4). Let Q be an interval of the grid with ρ_Q > r_1, 𝔇 = |D^♯_Q|, so X∗_Q = 𝔇/ρ_Q ≤ 𝔇/r_1. Let 𝒢(Q) = ∬_{R_Q}X(|a|²+|b|²)dxdy/y.
*Stops:* the maximal intervals Q′ ⊂ Q of the grid with |D^♯_{Q′}| ≤ r_0X∗_{Q′} (*return*) or |D^♯_{Q′}−D^♯_Q| ≥ ½𝔇 (*jump*). Q itself satisfies neither condition. These are conditions on 𝓕_n-measurable numbers.

**(F0)** *X∗_{Q′} ≤ C𝔇/r_0 and |D^♯_{Q′}| ≤ 2𝔇 for all stops; X ≤ C𝔇/r_0 on R_Q.*
*Proof.* If I ⊂ Q is not contained in a stop, then r_0X∗_I < |D^♯_I| < (3/2)𝔇. For a stop Q′ let I be the interval of the generation before in which Q′ lies (possibly the same interval, tested one generation earlier); it is not contained in a stop. From I to Q′ X∗ changes by a bounded factor and D^♯ by ≤ CX∗_I ≤ C𝔇/r_0 ≤ ½𝔇. For z = (x,y) ∈ R_Q there is an interval I ∋ x of the grid, not contained in a stop, with |I| ~ y: if x lies in a stop Q′, then y ≥ |Q′|, and the interval before Q′ has length ≤ C|Q′|. So X(z) ≤ CX∗_I. ∎

**(F1)** *𝒢(Q) ≤ Cr_0^{−(1−s)}ρ_Q^{1−s}X∗_Q|Q|.*
*Proof.* On R_Q X ≤ X^s(C𝔇/r_0)^{1−s}. By (3.1) ∬_{T_Q}X^s(|a|²+|b|²)dxdy/y ≤ C(X∗_Q)^s|Q|; insert 𝔇 = ρ_QX∗_Q. ∎

**(F2)** *Σ_{Q′}X∗_{Q′}|Q′| ≤ C(ρ_Q/r_0)^{1−s′}X∗_Q|Q|, the sum over all stops.*
*Proof.* First, for every family of disjoint intervals Q′ ⊂ Q
(6.1) Σ|Q′|(X∗_{Q′})^{s′} ≤ (Σ|Q′|(f∗_{Q′})^{2s′})^{1/2}(Σ|Q′|(g∗_{Q′})^{2s′})^{1/2} ≤ C|Q|(X∗_Q)^{s′}.
For this let M be the maximal operator. If 2^k|Q′| ≤ |Q|, then 2^kQ′ ⊂ 4Q, so ⟨f⟩_{2^kQ′} ≤ C inf_{Q′}M(f1_{4Q}); if 2^k|Q′| ~ 2^m|Q|, m ≥ 0, then 2^kQ′ ⊂ 2^{m+3}Q and 2^{−k/2}⟨f⟩_{2^kQ′} ≤ C2^{−m/2}⟨f⟩_{2^{m+3}Q}. So f∗_{Q′} ≤ C inf_{Q′}M(f1_{4Q})+Cf∗_Q. Since 2s′ < 1, Kolmogorov's inequality (Q3) gives ∫_QM(f1_{4Q})^{2s′}dx ≤ C|Q|(⟨f⟩_{4Q})^{2s′} ≤ C|Q|(f∗_Q)^{2s′}; the same for g. This proves (6.1). Now X∗_{Q′} ≤ (C𝔇/r_0)^{1−s′}(X∗_{Q′})^{s′} by (F0), and (6.1) gives (F2). ∎

**(F3)** *Let J be the union of the jumps, p = |J|/|Q|. Then p ≤ Cr_1^{−1/2} and Σ_{jumps}|Q′|(X∗_{Q′})^s ≤ Cp^{1−s/s′}|Q|(X∗_Q)^s.*
*Proof.* Let x ∈ Q′ ⊂ J. By (1.1) and (F0) |N(x,|Q′|)−N(x,|Q|)| ≥ |D^♯_{Q′}−D^♯_Q|−CX∗_{Q′}−CX∗_Q ≥ ½𝔇−C𝔇/r_0−C𝔇/r_1 ≥ ¼𝔇. In this difference the kernel is multiplied by θ(d/|Q′|)−θ(d/|Q|), which is 0 for d ≥ 2|Q|. As d ≥ |x−x′| and d ≥ |x−u|, only u, x′ ∈ 5Q count, so f, g may be replaced by f1_{5Q}, g1_{5Q}. Hence sup_{y>0}|N(x,y)| ≥ ⅛𝔇 on J, N formed with f1_{5Q}, g1_{5Q}. *Smooth and sharp truncation:* θ(d/y) and the indicator of |x−u|²+|x−x′|² > y² differ only where d ~ y, and there |κ| ≤ Cy^{−2}; so sup_y|N(x,y)| ≤ T_max(x)+C M(f1_{5Q})(x)M(g1_{5Q})(x), T_max the maximal operator of (Q2) for D. For T_max use (Q2), and for the product |{Mf̃·Mg̃ > λ}| ≤ |{Mf̃ > (λ‖f̃‖_1/‖g̃‖_1)^{1/2}}|+|{Mg̃ > (λ‖g̃‖_1/‖f̃‖_1)^{1/2}}| ≤ C(‖f̃‖_1‖g̃‖_1/λ)^{1/2}. So
|J| ≤ C(‖f1_{5Q}‖_1‖g1_{5Q}‖_1/𝔇)^{1/2} ≤ C|Q|(X∗_Q/𝔇)^{1/2} = C|Q|ρ_Q^{−1/2} ≤ C|Q|r_1^{−1/2}.
The second claim: Hölder's inequality with the exponents (1−s/s′)^{−1} and s′/s gives Σ_{jumps}|Q′|(X∗_{Q′})^s ≤ |J|^{1−s/s′}(Σ|Q′|(X∗_{Q′})^{s′})^{s/s′}; insert (6.1). ∎

**(F4)** *Σ_{Q′}|Q′||D_{Q′}|+∫_S|D[f,g]| ≥ |Q||D_Q|−𝒢(Q)−C Err(Q).*
*Proof.* By Lemma 6 the left side is ≥ ∫_Q|D_Q+Δ|dz−C Err(Q), and
∫_Q|D_Q+Δ| ≥ |∫_Q(D_Q+Δ)| ≥ |Q||D_Q|−|∫_RΔ|−∫_{R∖Q}|Δ|, where the last integral is ≤ C Err(Q), again by Lemma 6.
*The integral of Δ over R.* Δ = D[f̂,ĝ] is in L¹, f̂, ĝ ∈ L². Its Fourier transform at ζ is ∫m_D(ξ,ζ−ξ) times the transforms of f̂ at ξ and of ĝ at ζ−ξ, integrated over ξ, where m_D is the symbol of D (computed in Section 0.1); this is continuous in ζ, since m_D is bounded and continuous off the origin. At ζ = 0 the symbol is −i(ζ+ξ)(ξ²+ζ²)^{−1/2} = −i sgn ξ, the symbol of H. So ∫_RΔ = ∫_RĝHf̂dx. By Lemma 7 this is ∬_{R_Q}2y∇g_y·∇(Hf)_ydxdy up to C Err(Q), and since |∇(Hf)_y| = |∇f_y|,
2y|∇g_y||∇(Hf)_y| = 2X|a||b|/y ≤ X(|a|²+|b|²)/y. ∎
The constant in front of |Q||D_Q| is 1; this is needed in Section 8, where the term is multiplied by the large constant A.

## 7. NEAR periods
*What is proved and how it is used.* Let |D^♯_Q| ≤ r_1X∗_Q. Theorem E is applied to the localized functions f̂, ĝ and gives (N0): the integral of ĝ|f̂+iHf̂| and an area integral are bounded by 𝔅(Q), the change of the L¹-mass of D in the period, up to errors. The area integral of Theorem E has the weight |∇log F̂|² with F̂ = f̂+iHf̂; it is comparable with |a|² only as long as |Hf̂| ≲ K·f. Therefore the period is ended also when a local version ĉ of Hf exceeds Kf∗ ("window"). (N1): such windows have a small total X∗, because the first term of Theorem E is large there. (N2): the area integral over the good points of the period is bounded. Lemma 8: the other points are few, in the mean over the random grid. (N1) and (N2) are used in Proposition 9, case NEAR; Lemma 8 is used in 8.3.

Constants r_2 ≫ r_1, K ≫ 1, Λ_w = Cc_1^{−3/2}Λ, see 0.4. Let Q be an interval of the grid with ρ_Q ≤ r_1.
**7.1. Stops.** For an interval J whose end points are points of the grid of generation ≤ n let J^{(n)} be the interval between the centres of the cells of level n of its end points. The period is decided generation by generation. Let I ⊂ Q have generation n, and let the stops of generations < n be known. Put
f^{[n]} = f1_{Q^{(n)}}, replaced on J^{(n)} by its mean over J^{(n)} for all stops J of generation < n,
ĉ_I = (Hf^{[n]})_y at the point (centre of I^♯,|I^♯|), I^♭ = I without its two end cells of level n.
So f^{[n]} and ĉ_I are 𝓕_n-measurable; ĉ_I is an approximation to the value of Hf̂ that one sees from I. *Stops:* the maximal Q′ ⊂ Q with
 ρ_{Q′} ≥ r_2 (*exit*), or
 |ĉ_{Q′}| ≥ Kf∗_{Q′^♯} and ⟨g⟩_{Q′^♭} ≥ Λ_w^{−1}g∗_{Q′^♯} (*window*).
⟨g⟩_{Q′^♭} here means the mean over the interval between the two end cells; it is known from 𝓕_n. **Q itself is never a stop of its own period:** ρ_Q ≤ r_1 < r_2, and for I = Q in its first generation there are no earlier stops, f^{[n]} = f1_{Q^♯}, and the value of its Hilbert transform at the point over the centre is ≤ Cf∗_{Q^♯} < Kf∗_{Q^♯}; the same in a second generation of Q.
Even for constant f, g there are windows at the two ends of Q, because Hf̂ has a logarithm there. This does no harm; see (N1).
S, f̂, ĝ, Δ, R_Q, Err(Q) are as in Section 5, F̂ = f̂+iHf̂, and
𝔅(Q) = ∫_S|D[f,g]|+Σ_{Q′}|Q′||D_{Q′}|+|Q||D_Q|.

**(N0)** ∫ĝ|F̂|dx+c_0∬𝐦ĝ(z)f̂_y|∇log F̂|²y dxdy ≤ (π/2)∫_R|Δ| ≤ (π/2)𝔅(Q)+C Err(Q).
*Proof.* The first inequality is Theorem E for f̂, ĝ ∈ L², f̂, ĝ ≥ 0; 𝐦ĝ(z) is the mean over |x′−x| < ¾y. By Lemma 6 |Δ| ≤ |D[f,g]|+|D_Q| on S and |Δ| ≤ |D_{Q′}|+|D_Q| on Q′, up to errors whose integrals have the sum ≤ C Err(Q), and ∫_{R∖Q}|Δ| ≤ C Err(Q). ∎

**7.2. (N1)** *Σ_{windows}X∗_{Q′}|Q′| ≤ (CΛ_w/K)(𝔅(Q)+Err(Q)).*
*Proof.* We show below
(7.1) Σ_{all stops}⟨g⟩_{Q′}|∫_{Q′}Hf̂dx−|Q′|ĉ_{Q′}| ≤ C Err(Q).
On a window f̂ and ĝ are constant, so ∫_{Q′}ĝ|F̂| ≥ ⟨g⟩_{Q′}|∫_{Q′}Hf̂dx|. Since Q′^♭ ⊂ Q′ has a length ≥ c|Q′|, ⟨g⟩_{Q′} ≥ cΛ_w^{−1}g∗_{Q′}; and |ĉ_{Q′}| ≥ cKf∗_{Q′}. So X∗_{Q′}|Q′| ≤ (CΛ_w/K)⟨g⟩_{Q′}|Q′||ĉ_{Q′}|, and with (7.1) and (N0)
Σ_{windows}X∗_{Q′}|Q′| ≤ (CΛ_w/K)(∫ĝ|F̂|dx+C Err(Q)) ≤ (CΛ_w/K)(𝔅(Q)+Err(Q)).
*Proof of (7.1).* Let Q′ be a stop of generation n and z′ = (x_0,y′) the point (centre of Q′^♯,|Q′^♯|) that belongs to ĉ_{Q′}; y′ ~ |Q′|. The kernel of (H·)_{y′}(x_0) is π^{−1}(x_0−u)((x_0−u)²+y′²)^{−1}; it is ≤ C(|x_0−u|+|Q′|)^{−1}, and its derivative in u is ≤ C(|x_0−u|+|Q′|)^{−2}. Write
|Q′|^{−1}∫_{Q′}Hf̂dx−ĉ_{Q′} = {|Q′|^{−1}∫_{Q′}Hf̂dx−(Hf̂)_{y′}(x_0)}+(H(f̂−f^{[n]}))_{y′}(x_0). (a)–(c) concern the first bracket, (d), (e) the last term. Everything is multiplied by ⟨g⟩_{Q′}|Q′| = m_g(Q′) and summed over Q′. Q″ denotes other stops, δ = dist(Q′,Q″).
(a) *f̂ on Q′.* ∫_{Q′}H1_{Q′}dx = 0, and in the second term f̂1_{Q′} gives ≤ C⟨f⟩_{Q′}. Sum: ≤ CΣX_{Q′}|Q′|.
(b) *f̂ at a distance < |Q′| from Q′.* Both terms are ≤ C|Q′|^{−1}∫f̂(u)log(2+|Q′|/dist(u,Q′))du over this set. *Points of S and stops with |Q″| ≤ |Q′|:* exactly as in 2 in the proof of Lemma 6 (the means, f and g exchanged, Q′ in the place of Q_1) the sum is ≤ C(X∗_{Q′}|Q′|+ℰ_{Q′}). *Stops with |Q″| > |Q′|:* the integral is ≤ C⟨f⟩_{Q″}|Q′|, so we get C⟨f⟩_{Q″}m_g(Q′). For fixed Q″ these Q′ are disjoint and lie in 5Q″; so the sum over Q′ is ≤ C⟨f⟩_{Q″}m_g(5Q″) ≤ CX∗_{Q″}|Q″|.
(c) *f̂ at a distance ≥ |Q′| from Q′.* The two kernels differ by ≤ C|Q′||x_0−u|^{−2}. *Points of S and stops with |Q″| ≤ max(δ,|Q′|):* on Q″ |x_0−u| is comparable with a constant, so the mean may be replaced by f, and we get ≤ C|Q′|∫f(u)(|x_0−u|+|Q′|)^{−2}du ≤ CΣ_k2^{−k}⟨f⟩_{2^kQ′} ≤ Cf∗_{Q′}. *Stops with |Q″| > max(δ,|Q′|):* ≤ C⟨f⟩_{Q″}|Q′|/max(δ,|Q′|) ≤ C⟨f⟩_{Q″}; for fixed Q″ the Q′ lie in 5Q″, and the sum is ≤ CX∗_{Q″}|Q″| as in (b).
(d) *Stops Q″ of generation ≥ n (also Q″ = Q′)* carry their mean in f̂, but f itself in f^{[n]}. (⟨f⟩_{Q″}−f)1_{Q″} has integral 0 and |Q″| ≤ C|Q′|, so it gives ≤ Cm_f(Q″)|Q′|(δ+|Q′|)^{−2}. Sum over the disjoint Q″: ≤ Cf∗_{Q′}.
(e) *End cells.* Let f̃ be f1_Q with means on the true stops Q″ of generation < n. By (d) it remains to estimate f̃−f^{[n]} = Σ_{Q″}G_{Q″}+(f1_Q−f1_{Q^{(n)}}), the sum over the stops of generation < n,
G_{Q″} = (⟨f⟩_{Q″}−f)1_{Q″}−(⟨f⟩_{Q″^{(n)}}−f)1_{Q″^{(n)}}, ∫G_{Q″} = 0.
On Q″∩Q″^{(n)} G_{Q″} is the constant γ = ⟨f⟩_{Q″}−⟨f⟩_{Q″^{(n)}}; the rest lies in the end cells at the two end points e of Q″. So G_{Q″} = γ1_{Q″}+Σ_eμ_e with μ_e supported in B(e,c_12^{−n}), and since c_12^{−n} ≤ |Q″|,
‖μ_e‖_1 ≤ C{m_f(B(e,c_12^{−n}))+c_12^{−n}⟨f⟩_{Q″}+c_12^{−n}|Q″|^{−1}m_f(B(e′,c_12^{−n}))}, |γ| ≤ C|Q″|^{−1}Σ_e‖μ_e‖_1,
the last because ∫G_{Q″} = 0; e′ is always *the other end point of the same stop*. Note that c_12^{−n} ≤ |Q′| ≤ C|Q″|.
Let e be the end point of Q″ next to Q′, d = dist(e,Q′), d_1 = max(d,|Q′|).
*Case d ≤ |Q″|.* μ_e is seen from z′ with the kernel ≤ C/d_1, μ_{e′} with ≤ C/|Q″|, and γ1_{Q″} gives ≤ C|γ|(1+log⁺(|Q″|/d_1)): the Hilbert transform of an indicator has a logarithm at both ends, and γ contains the masses at both ends. For the masses at e and for |Q′|⟨f⟩_{Q″} the logarithm is harmless, because (1+log r)/r ≤ C for r = |Q″|/d_1 ≥ c. So G_{Q″} contributes at most
(7.2) C{m_f(B(e,|Q′|))+|Q′|⟨f⟩_{Q″}}/d_1+C(1+log⁺(|Q″|/d_1))m_f(B(e′,|Q′|))/|Q″|.
Multiply by m_g(Q′) and sum over the Q′ for fixed Q″ and e. The Q′ with d_1 ∈ (r/2,r], r dyadic, are disjoint and lie in B(e,2r), and |Q′| ≤ r. So
– the first mass gives ≤ CΣ_rr^{−1}m_f(B(e,r))m_g(B(e,2r)) ≤ C(ℰ_{Q″}+X∗_{Q″}|Q″|) (*second sum* in ℰ);
– |Q′|⟨f⟩_{Q″}/d_1 ≤ ⟨f⟩_{Q″} gives ≤ C⟨f⟩_{Q″}m_g(7Q″) ≤ CX∗_{Q″}|Q″|;
– in the last term m_f(B(e′,|Q′|)) ≤ C|Q″|f∗_{Q″}, and we get ≤ Cf∗_{Q″}Σ_{k≥0}(k+1)m_g(B(e,2^{2−k}|Q″|)) ≤ Cf∗_{Q″}Σ_k(k+1)2^{−k}|Q″|γ_k(e) ≤ Cℰ_{Q″} (*third sum* in ℰ; this is the only reason why the third sum is there, together with the same term in (N2)(β)).
*Case d > |Q″|.* Since ∫G_{Q″} = 0 and |Q″| < d, the contribution is ≤ C‖G_{Q″}‖_1|Q″|d^{−2} ≤ Cm_f(3Q″)|Q″|d^{−2}. The Q′ with d ~ 2^k|Q″| are disjoint and lie in 2^{k+4}Q″; so the sum is ≤ Cm_f(3Q″)Σ_k2^{−2k}|Q″|^{−1}m_g(2^{k+4}Q″) ≤ Cm_f(3Q″)Σ_k2^{−k}⟨g⟩_{2^{k+4}Q″} ≤ CX∗_{Q″}|Q″|.
*The end points of Q.* f1_Q−f1_{Q^{(n)}} consists of masses ≤ m_f(B(e,|Q′|)) at the end points e of Q, d ≤ |Q|; as in the first item the sum is ≤ C(ℰ_Q+X∗_Q|Q|).
Finally sum over the stops Q″. This proves (7.1) and (N1). ∎

**7.3. Good points.** For 0 < y ≤ c_1 (after the scaling |Q_0| ~ 1) let n(y) ≥ 0 be defined by c_12^{−n−1} < y ≤ c_12^{−n}. A point z = (x,y) is *good* if
f_y(x) ≥ Λ^{−1}f∗(z), g_{(z)} ≥ Λ^{−1}g∗(z), and x is not within 10y of an end point of the interval of generation n(y) of the grid that contains x
(for y > c_1 the third condition is void). 𝒢_f^{good}(Q) is the part of 𝒢_f^{loc} over the good points of R_Q.

**7.4. (N2)** *𝒢_f^{good}(Q) ≤ C(KΛ_w)²(𝔅(Q)+Err(Q)).*
The proof has three steps in this order: (α) f̂_y is compared with f_y, and the points where they are not comparable are removed; (β) then |F̂| ≤ CKΛf̂_y at the other good points, up to removable ones; (γ) then (N0).
*(α) f̂ against f.* The following points are removed first; since f_y|a|² ≤ f_y, it is enough to estimate ∬g_{(z)}f_ydxdy/y over them.
– y > (4/9)c_1|Q|: ≤ CX∗_Q|Q|. (All points with y > c_1 are of this kind, as |Q| ≤ 9/4.)
– x within 10y of an end point e of Q or of a stop with |Q′| ≥ y/10: by Harnack f_y(x) ≤ Cf_y(e), g_{(z)} ≤ C_0g_y(x) ≤ Cg_y(e), so for one e these points give ≤ C∫_0^{10|Q′|}f_y(e)g_y(e)dy ≤ CΣ_{k≥−4}2^{−k}|Q′|(f_yg_y)(e)|_{y=2^{−k}|Q′|} ≤ C(ℰ_{Q′}+X∗_{Q′}|Q′|), and the same for Q.
Let z be another point of R_Q, and for a stop Q′ let δ = dist(x,Q′).
– *Stops with |Q′| ≤ y+δ.* (f̂−f)1_{Q′} has integral 0, and the u-derivatives of P_y(x−u) and of y∇P_y(x−u) are ≤ Cy(y+|x−u|)^{−3}. So its Poisson extension and y times the gradient of it are at z ≤ e_{Q′}(z) = Cm_f(Q′)|Q′|y(y+δ)^{−3}. Integrating over y+δ ~ 2^k|Q′|, k ≥ −1: ∬g_{(z)}e_{Q′}dxdy/y ≤ Cm_f(Q′)|Q′|Σ_k(2^k|Q′|)^{−3}·2^k|Q′|·m_g(2^{k+4}Q′) ≤ Cm_f(Q′)Σ_k2^{−k}⟨g⟩_{2^{k+4}Q′} ≤ CX∗_{Q′}|Q′|.
– *Stops with |Q′| > y+δ.* Then x ∉ Q′ (otherwise z ∈ T_{Q′}), and δ ≥ 10y by the second item. Let e be the end point of Q′ next to x, |x−e| = δ. For u ∈ Q′ |x−u| = δ+|u−e|. With φ(t) = φ_k(e), k the integer with 2^{−k−1}|Q′| < t ≤ 2^{−k}|Q′|, the masses of f and f̂ in B(e,2t) are ≤ Ctφ(t) (remark on means in 4.5), so the Poisson extensions of f1_{Q′}, f̂1_{Q′} and y times their gradients are at z ≤ CΣ_{t≥δ}yt^{−2}·tφ(t) ≤ C(y/δ)φ(δ), because φ decreases in t. The integral is ≤ CΣ_{δ dyadic}φ(δ)m_g(B(e,3δ))∫_{y<δ}(y/δ)dy/y ≤ CΣ_k2^{−k}|Q′|φ_k(e)γ_k(e)+CX∗_{Q′}|Q′| ≤ C(ℰ_{Q′}+X∗_{Q′}|Q′|).
– *f1_{R∖Q}.* The same with Q in the place of Q′, δ = |x−e| for each of the two end points e of Q; the part of f at a distance ≥ |Q| gives ≤ C(y/|Q|)f∗_Q. The integral is ≤ C(ℰ_Q+X∗_Q|Q|).
Let e(z) be the sum of all these bounds. Then
(7.3) |f̂_y−f_y|(z)+|y∇(f̂−f)_y|(z) ≤ e(z), ∬g_{(z)}e(z)dxdy/y ≤ C Err(Q), the integral over the points that are not removed.
If f̂_y/f_y ∉ [½,2] at z, then f_y ≤ 2e(z), so f_y|a|² ≤ 2e(z); these points are removed, too. At the others |y∇(f̂−f)_y| ≤ f̂_y+f_y ≤ 3f_y, and
(7.4) f_y|a|² = |y∇f_y|²/f_y ≤ 4|y∇f̂_y|²/f̂_y+6e(z).
*(β) The size of F̂.* Let z = (x,y) be a good point of R_Q that was not removed in (α); so f̂_y ~ f_y at z. Let n = n(y) and I ∋ x the interval of generation n; so 2^{−n} ~ y/c_1 ~ |I|, and I ⊂ Q because y ≤ (4/9)c_1|Q|. I is not contained in a stop Q′ (otherwise x ∈ Q′, y < |Q′|, z ∈ T_{Q′}). So I was tested in generation n and satisfies neither stopping condition.
*The number ĉ_I.* By the third condition for good points the averaging interval |x′−x| < y/2 of g_{(z)} has a distance ≥ 9y from the end points of I, and the end cells have the length c_12^{−n} < 2y; so it lies in I^♭ and ⟨g⟩_{I^♭} ≥ cc_1g_{(z)} ≥ cc_1Λ^{−1}g∗(z) ≥ cc_1^{3/2}Λ^{−1}g∗_{I^♯} ≥ Λ_w^{−1}g∗_{I^♯}. (For the third inequality drop the terms with 2^ky < |I| in g∗(z); the others have the factor 2^{−k/2} ~ c_1^{1/2}2^{−j/2}, 2^ky ~ 2^j|I|.) As I is not a window, |ĉ_I| < Kf∗_{I^♯} ≤ CKf∗(z).
*(Hf^{[n]})_y(z) against ĉ_I.* The point of ĉ_I and z have a hyperbolic distance ≤ C, and |∇(Hf^{[n]})_t| ≤ f^{[n]}_t/t; by Harnack |(Hf^{[n]})_y(z)−ĉ_I| ≤ Cf^{[n]}_y(z).
*Hf̂ against Hf^{[n]}.* f̂−f^{[n]} = (f̂−f̃)+(f̃−f^{[n]}) as in the proof of (7.1). The stops of generation ≥ n in f̂−f̃ have lengths ≤ Cy, so as in (d) their contribution to (H·)_y(z) is ≤ CΣm_f(Q″)y(y+δ)^{−2} ≤ Cf_y(z). The end cells in f̃−f^{[n]} belong to stops Q″ of generation < n, so |Q″| ≥ y, and to Q. Here z takes the place of z′, y that of |Q′| (the cells have the length < 2y), and the derivation of (7.2) gives for the contribution to (H·)_y(z) and to the Poisson extension at z the bound
(7.5) E(z) = CΣ_e{m_f(B(e,2y))+y⟨f⟩_{Q″}}d_e^{−1}min(1,|Q″|/d_e)+CΣ_{e: d_e≤|Q″|}(1+log(|Q″|/d_e))m_f(B(e′,2y))/|Q″|, d_e = |x−e| ≥ 10y;
e runs through the end points of these Q″, e′ is the other end point of the same Q″; for the end points of Q the first sum is taken without y⟨f⟩_{Q″} and the second one is absent. (d_e ≥ 10y by (α).)
Since f̃ ≤ f̂+f, we have f^{[n]}_y ≤ f̂_y+f_y+E at z. **Here f̂_y ~ f_y is used, and this is why (α) comes first.** Altogether
(7.6) |F̂(z)| ≤ f̂_y(z)+|(Hf̂)_y(z)| ≤ CKf∗(z)+CE(z).
*Removal of the points with E(z) ≥ Kf∗(z).* There f_y|a|² ≤ Cf∗(z) ≤ CE(z), so it is enough that
(7.7) ∬g_{(z)}E(z)dxdy/y ≤ C Err(Q), the integral over the points with d_e ≥ 10y for all e.
Fix Q″ and e, and let d/2 < d_e ≤ d, d dyadic; the averaging intervals lie in B(e,2d).
– *First sum, d ≤ |Q″|:* ≤ CΣ_dd^{−1}m_g(B(e,2d))Σ_{t≤d}m_f(B(e,t))+C⟨f⟩_{Q″}Σ_dm_g(B(e,2d)) ≤ C(ℰ_{Q″}+X∗_{Q″}|Q″|); second sum and third sum in ℰ.
– *Second sum:* log(|Q″|/d_e) ≤ log(|Q″|/y), and ∫_{|x−e|≤|Q″|}g_{(z)}dx ≤ C|Q″|g∗_{Q″}. So we get ≤ Cg∗_{Q″}Σ_{t≤|Q″|}(1+log(|Q″|/t))m_f(B(e′,2t)) ≤ Cg∗_{Q″}Σ_k(k+1)2^{−k}|Q″|φ_k(e′)+CX∗_{Q″}|Q″| ≤ C(ℰ_{Q″}+X∗_{Q″}|Q″|); third sum in ℰ.
– *First sum, d = 2^j|Q″|, j ≥ 1:* d^{−2}|Q″|m_g(B(e,2d)) ≤ C2^{−j}⟨g⟩_{2^{j+3}Q″}; the sum over j is ≤ Cg∗_{Q″}. So we get ≤ Cg∗_{Q″}{Σ_{t≤|Q″|}m_f(B(e,2t))+|Q″|⟨f⟩_{Q″}} ≤ C(ℰ_{Q″}+X∗_{Q″}|Q″|).
– *End points of Q:* d_e ≤ |Q|, as in the first item, ≤ C(ℰ_Q+X∗_Q|Q|).
Sum over the stops Q″. This proves (7.7).
*(γ) End of the proof of (N2).* At the good points that remain E(z) < Kf∗(z), so by (7.6) |F̂(z)| ≤ CKf∗(z) ≤ CKΛf_y(z) ≤ CKΛf̂_y(z). Since |F̂′| = |∇f̂_y|,
f̂_y|∇log F̂|² = f̂_y|∇f̂_y|²/|F̂|² ≥ c(KΛ)^{−2}|∇f̂_y|²/f̂_y.
The stops that meet |x′−x| < y/2 are shorter than y/10 (the others have been treated in the second item of (α)), so they lie in |x′−x| < ¾y; hence ∫_{|x′−x|<3y/4}ĝ ≥ ∫_{|x′−x|<y/2}g and 𝐦ĝ(z) ≥ ⅔g_{(z)}. **This is why the mean in Theorem E is taken over ¾y and the one in g_{(z)} over ½y.** With (7.4), (7.3) and (N0)
𝒢_f^{good}(Q) ≤ C(KΛ)²∬𝐦ĝ f̂_y|∇log F̂|²y dxdy+C Err(Q) ≤ C(KΛ_w)²(𝔅(Q)+Err(Q)). ∎

> **Lemma 8 (points that are not good).** The expectation of the part of 𝒢_f^{loc} over the points of T_{Q_0} that are not good is ≤ C_0(Λ^{−1}+c_1)𝒢, with an absolute constant C_0.

*Proof.* *1. Points with g_{(z)} < Λ^{−1}g∗(z).* Since g_{2^iy}(x) ≤ C_0Σ_{k≥0}2^{−k}g^{[i+k]}(z), g∗(z) ≤ C_0Σ_i2^{−i/2}g^{[i]}(z). So this part is ≤ C_0Λ^{−1}Σ_i2^{−i/2}T_i = C_0Λ^{−1}𝒢_f^{sum} ≤ C_0Λ^{−1}𝒢 by (S4)(i).
*2. Points with f_y(x) < Λ^{−1}f∗(z).* As f∗(z) = Σ_i2^{−i/2}f_{2^iy}(x), there is an i ≥ 0 with f_y(x) ≤ C_0Λ^{−1}2^{−i/4}f_{2^iy}(x), and i ≥ 1 if Λ > 2C_0. Let m_1 = f_{τ_1}(x) be the maximum of f_τ(x) over y ≤ τ ≤ 2^iy. Then f_y(x) ≤ ½m_1; let τ_0 < τ_1 be the largest τ with f_τ(x) = ½m_1. On [τ_0,τ_1] ½m_1 ≤ f_τ ≤ m_1, and with |∂_τf_τ| ≤ f_τ|a|/τ and Cauchy–Schwarz
½m_1 ≤ ∫_{τ_0}^{τ_1}f_τ|a|dτ/τ ≤ (∫_{τ_0}^{τ_1}f_τ|a|²dτ/τ)^{1/2}(m_1 i log 2)^{1/2}, so f_{2^iy}(x) ≤ m_1 ≤ 4i∫_y^{2^iy}G_τ(x)dτ/τ, G_τ(x) = f_τ(x)|a(x,τ)|².
Hence this part of 𝒢_f^{loc} is at most
C_0Λ^{−1}Σ_{i≥1}i2^{−i/4}∫_0^∞(dτ/τ)∫_{2^{−i}τ}^τ(dy/y)∫_Rg_{(x,y)}G_τ(x)dx.
For y ≤ τ ∫g_{(x,y)}G_τ(x)dx = ∫g(x′)(mean of G_τ over |x−x′| < y/2)dx′ ≤ ∫g(x′)sup_{|x−x′|≤τ/2}G_τ(x)dx′. By subharmonicity of |∇f|² and Harnack the supremum is ≤ C_0τ^{−2}∬_{B((x′,τ),1)}f|a|²dA. Interchange the integrals: ∫(dτ/τ)∫g(x′)sup G_τdx′ ≤ C_0∬f|a|²(z″)g_{y″}(x″)dA(z″)/y″ = C_0𝒢_f. The integral over y gives the factor i log 2. So this part is ≤ C_0Λ^{−1}Σ_ii²2^{−i/4}𝒢_f ≤ C_0Λ^{−1}𝒢.
*3. Points near an end point of the grid,* y ≤ c_1. Fix z. 10y ≤ 10c_12^{−n(y)}, so by 4.4 the probability that the third condition is violated is ≤ C_0c_1. By Fubini's theorem the expectation of this part is ≤ C_0c_1𝒢_f^{loc} ≤ C_0c_1𝒢. ∎
The points in 1 and 2 do not depend on the grid, and no property of the stops is used. So there is no conflict between the average in 3 and the choice of the stops, which depends on the same grid.

## 8. The potential, the summation, and the end of the proof
*What is proved.* The potential V(Q) compares the two ways in which a period is paid for. Proposition 9: from the start of a period to its stops V|Q| decreases at least by the part 𝒢_Q of the area integral, up to A times the L¹-norm of D[f,g] on S and up to errors, and in addition a multiple of X∗_Q|Q| is gained that absorbs the errors. Adding up over all periods and all levels (Section 8.2, with Lemma 4 for the expectations) and using Lemma 8 and Proposition 3 we obtain Theorem 0.1 (Section 8.3).

**8.1. Definition and the inequality for one period.** For an interval Q of the grid put
V(Q) = C_1X∗_Q(1+ρ_Q)^{1−s}−A|D_Q|, C_1 = C_9A.
(D_Q belongs to the true interval Q, X∗_Q and ρ_Q to Q^♯.) Q is a NEAR start if ρ_Q ≤ r_1, a FAR start if ρ_Q > r_1. Let 𝒢_Q = 𝒢_f^{good}(Q), κ_Q = 1 for NEAR starts and 𝒢_Q = 𝒢(Q), κ_Q = ½ρ_Q^{1−s} for FAR starts; κ_Q ≥ 1 in both cases, because r_1^{1−s} ≥ 2.
The constants are those of 0.4: r_0 ≥ 8C; r_1 ≥ Cr_0 with C(r_0/r_1)^{s′−s} ≤ ⅛ and Cr_1^{−(1−s/s′)/2} ≤ ⅛; C_9 = 8C{(n_0+1)³+r_1}; r_2 = (8C_9)^{1/s}; v = sup_{ρ≥0}[C_9(1+ρ)^{1−s}−ρ/4]; K = 8CvΛ_wr_1; A = 8C(KΛ_w)²r_1. So C_9 ≥ 8C(r_1+1), r_1 ≥ 8 and v ≥ C_9.

> **Proposition 9.** For every start Q and every position of the points of the grid
> (PI) V(Q)|Q| ≥ 𝒢_Q+Σ_{Q′}V(Q′)|Q′|−A∫_S|D[f,g]|dz+½AC_9κ_QX∗_Q|Q|−CA Err(Q).

*Proof.* Terms ≤ CA Err(Q) are called errors. By Lemma 5(b) |D^♯_Q||Q| and |D_Q||Q| (also |D^♯_{Q′}||Q′| and |D_{Q′}||Q′|, summed over Q′) may be exchanged with an error, if they carry the factor A.
*NEAR.* At an exit ρ = ρ_{Q′} ≥ r_2 ≥ 1, so C_1X∗_{Q′}(1+ρ)^{1−s} ≤ 2C_9A X∗_{Q′}ρ·ρ^{−s} = 2C_9Aρ^{−s}|D^♯_{Q′}| ≤ ¼A|D^♯_{Q′}|. At a window C_9(1+ρ)^{1−s} ≤ v+ρ/4 gives C_1X∗_{Q′}(1+ρ)^{1−s} ≤ AvX∗_{Q′}+¼A|D^♯_{Q′}|. So
Σ_{Q′}V(Q′)|Q′| ≤ AvΣ_{windows}X∗_{Q′}|Q′|−¾AΣ_{Q′}|Q′||D_{Q′}|+errors.
Let 𝔅′ = ∫_S|D[f,g]|+Σ_{Q′}|Q′||D_{Q′}|, so 𝔅(Q) = 𝔅′+|Q||D_Q|. By (N1) and the choice of K the first term is ≤ (AvCΛ_w/K)(𝔅(Q)+Err(Q)) = (A/8r_1)(𝔅(Q)+Err(Q)), and by (N2) and the choice of A 𝒢_Q ≤ (A/8r_1)(𝔅(Q)+Err(Q)). Since A/4r_1 ≤ ¾A and |Q||D_Q| ≤ r_1X∗_Q|Q|+C(X∗_Q|Q|+ℰ_Q),
𝒢_Q+Σ_{Q′}V(Q′)|Q′|−A∫_S|D[f,g]| ≤ (A/4r_1)|Q||D_Q|+errors ≤ ¼AX∗_Q|Q|+errors.
On the other side V(Q)|Q| ≥ C_9AX∗_Q|Q|−A|D_Q||Q| ≥ A(C_9−r_1)X∗_Q|Q|−errors, and C_9−r_1−¼ ≥ ½C_9. This is (PI).
*FAR.* Let 𝔇 = |D^♯_Q| = ρ_QX∗_Q and Y = C_1ρ_Q^{1−s}X∗_Q|Q|.
– *Returns.* ρ_{Q′} ≤ r_0, so V(Q′) ≤ 2C_1r_0^{1−s}X∗_{Q′}−A|D_{Q′}|, and by (F2) the first terms add up to at most 2C_1r_0^{1−s}·C(ρ_Q/r_0)^{1−s′}X∗_Q|Q| = 2C(r_0/ρ_Q)^{s′−s}Y ≤ ¼Y.
– *Jumps.* X∗_{Q′}(1+ρ_{Q′})^{1−s} = (X∗_{Q′})^s(X∗_{Q′}+|D^♯_{Q′}|)^{1−s} ≤ 3(X∗_{Q′})^s𝔇^{1−s} by (F0). By (F3) and (X∗_Q)^s𝔇^{1−s} = ρ_Q^{1−s}X∗_Q these terms add up to at most Cp^{1−s/s′}Y ≤ Cr_1^{−(1−s/s′)/2}Y ≤ ⅛Y.
– By (F4) −A(Σ_{Q′}|Q′||D_{Q′}|+∫_S|D[f,g]|) ≤ −A|Q||D_Q|+A𝒢(Q)+errors.
– By (F1) (1+A)𝒢(Q) ≤ 2A·Cρ_Q^{1−s}X∗_Q|Q| = (2C/C_9)Y ≤ ⅛Y.
Together 𝒢_Q+Σ_{Q′}V(Q′)|Q′|−A∫_S|D[f,g]| ≤ −A|Q||D_Q|+½Y+errors, while V(Q)|Q| ≥ Y−A|Q||D_Q|. **The terms −A|Q||D_Q| cancel, since the constant in (F4) is 1.** The difference is ≥ ½Y−errors = AC_9κ_QX∗_Q|Q|−errors. ∎
*No error carries the factor C_1:* the terms with C_1 are estimated by the definition of the stops and by (F2), (F3) only, where no edge terms occur. This matters, because the gain ½AC_9κ_QX∗_Q|Q| must absorb the errors, which are ≤ C(n_0+1)³AX∗_Q|Q| in the mean.

**8.2. Summation over all periods.** Recall that f, g > 0 are smooth and bounded and lie in L¹∩L². Start with Q_0; every stop is the start of the next period. *Level 0* is {Q_0}; *level k+1* consists of the stops of the periods that start at level k. Whether an interval Q of generation n is a start, and of which level, is 𝓕_n-measurable, because all decisions about generations ≤ n are.
*An interval is never a stop of its own period.* Let Q be a start with its numbers from generation m. It could be a stop of its own period only as an interval of generation m or, if it is not cut, of generation m+1. In generation m+1 the numbers are formed with other cells: X∗ changes by a factor in [C^{−1},C] and D^♯ by ≤ CX∗_Q. FAR: |D^♯| changes by ≤ C𝔇/r_1 < ½𝔇, so there is no jump; |D^♯| ≥ ½𝔇 and r_0X∗ ≤ Cr_0𝔇/r_1 < ½𝔇, so there is no return (Cr_0/r_1 ≤ C(r_0/r_1)^{s′−s} ≤ ⅛). NEAR: ρ ≤ C(r_1+C) < r_2, so there is no exit; there are no earlier stops, so f^{[·]} = f1_{Q^♯}, and since the kernel of (H·)_y is ≤ 1/(2πy), |ĉ_Q| ≤ C⟨f⟩_{Q^♯} < Kf∗_{Q^♯}, so there is no window. (r_2 = (8C_9)^{1/s} ≥ C(r_1+C).)
Hence every stop is a proper piece of Q, and every interval occurs at most once as Q and at most once as Q′ in the sum of (PI) over all periods. If P of generation j−1 is cut, then L > 2·2^{−j} in 4.1, and its pieces have lengths ≤ ½L+2^{−j−2} ≤ ¾|P|. So the starts of level k have lengths ≤ C(¾)^k.
*Bounds for fixed f, g, Q_0.* There are c_{fg}, C_{fg} > 0, depending on f, g, Q_0 and on the constants of 0.4, such that for every interval Q of the grid
(8.1) X∗_Q ≥ c_{fg}, X∗_Q+|D^♯_Q|+|D_Q|+|Q|^{−1}ℰ_Q+|V(Q)| ≤ C_{fg}.
*Proof.* f and g are continuous and positive, so they have positive minima on a fixed compact interval that contains 2Q_0 for all positions of Q_0, and X∗_Q ≥ ⟨f⟩_{Q^♯}⟨g⟩_{Q^♯}. Next, f∗_Q ≤ C‖f‖_∞, φ_k(e) ≤ C(k+1)‖f‖_∞, m_f(B(e,t)) ≤ 2t‖f‖_∞, and the same for g; so ℰ_Q ≤ C|Q|‖f‖_∞‖g‖_∞. D^♯_Q is a value of N(x,y), x near Q_0. The part d ≥ 1 of the integral is ≤ C‖f‖_2‖g‖_2 (Section 1). For y < 1 the part with the factor θ(d/y)−θ(d), whose support is in y ≤ d ≤ 2, is estimated with the oddness of κ: f(u)g(x′) may be replaced by f(u)g(x′)−f(x)g(x) = O(d), and ∬_{d≤2}d·d^{−2}dudx′ < ∞. So N is bounded. Lemma 5(b) gives the bound for D_Q, and then V(Q) is bounded. ∎
*Adding up.* Add (PI) over all starts of the levels < k. By (8.1) all sums converge absolutely, since the intervals of one level are disjoint. The sets S of all periods are disjoint. The terms V(Q′)|Q′| of the levels 1,…,k−1 cancel, and so
Σ_{levels<k}(𝒢_Q+½AC_9κ_QX∗_Q|Q|) ≤ V(Q_0)|Q_0|−Σ_{level k}V(Q)|Q|+A‖D[f,g]‖_1+2CAΣ_{levels≤k}(X∗_Q|Q|+ℰ_Q).
Take the expectation (all sums are finite, by (8.1) and since 𝒢 < ∞, so terms may be subtracted) and apply Lemma 4 to 𝒯 = the starts of the levels ≤ k. The last term is in the mean ≤ C′A(n_0+1)³E Σ_{levels≤k}X∗_Q|Q|+C′A(n_0+1)²2^{−n_0}𝒢, where C′ comes from the constants in (PI) and in Lemma 4; they are known before C_9 is chosen, and we take C ≥ C′ in C_9 = 8C{(n_0+1)³+r_1}. So for the levels < k the first part is ≤ ⅛AC_9E Σ_{levels<k}X∗_Q|Q| and is absorbed, as κ_Q ≥ 1. The level k is estimated by (8.1). With λ_k = the total length of the intervals of level k, λ_k ≤ |Q_0|,
(8.2) E Σ_{levels<k}(𝒢_Q+¼AC_9X∗_Q|Q|) ≤ E V(Q_0)|Q_0|+A‖D[f,g]‖_1+CA(n_0+1)²2^{−n_0}𝒢+C_{fg}′E λ_k,
C_{fg}′ = C_{fg}+C′A(n_0+1)³C_{fg}.
*The levels die out.* The right side of (8.2) is bounded uniformly in k, because λ_k ≤ |Q_0|. By (8.1) the left side is ≥ ¼AC_9c_{fg}Σ_{j<k}E λ_j. So Σ_jE λ_j < ∞, and E λ_k → 0. Let k → ∞ in (8.2):
(8.3) E Σ_Q𝒢_Q ≤ E V(Q_0)|Q_0|+A‖D[f,g]‖_1+CA(n_0+1)²2^{−n_0}𝒢, the sum over all starts of all levels.
(This argument is qualitative; c_{fg}, C_{fg} do not enter in (8.3). It is not true that every point lies in finitely many periods: even for constant f, g there are windows at the ends of every NEAR start.)

**8.3. End of the proof of Theorem 0.1.**
*From the periods to 𝒢_f^{loc}.* Let z = (x,y) ∈ T_{Q_0}. The unions of the T_Q over the starts of level k decrease with k and do not contain z if C(¾)^k < y (after scaling); so z lies in exactly one R_Q. If Q is a FAR start, z is counted in 𝒢(Q), because g_{(z)} ≤ C_0g_y(x). If Q is a NEAR start and z is good, z is counted in 𝒢_f^{good}(Q). The points that are not good are estimated by Lemma 8. So
E∬_{T_{Q_0}}g_{(z)}f_y|a|²dxdy/y ≤ C_0E Σ_Q𝒢_Q+C_0(Λ^{−1}+c_1)𝒢.
*Q_0 → R.* Take the slots of the end points of Q_0 symmetric to 0, |Q_0| ~ L → ∞. The left side tends to 𝒢_f^{loc} (monotone convergence). Since f, g ∈ L¹, X∗_{Q_0} ≤ C‖f‖_1‖g‖_1L^{−2}, and |D^♯_{Q_0}| ≤ C‖f‖_1‖g‖_1L^{−2}, because only d ≥ |Q_0^♯| counts and |κ| ≤ Cd^{−2}. So V(Q_0)|Q_0| ≤ C_1(X∗_{Q_0}+|D^♯_{Q_0}|)|Q_0| ≤ CC_1‖f‖_1‖g‖_1L^{−1} → 0. The other constants do not depend on L. With (8.3)
(8.4) 𝒢_f^{loc} ≤ CA‖D[f,g]‖_1+C_0(Λ^{−1}+c_1)𝒢+CA(n_0+1)²2^{−n_0}𝒢.
*Choice of the constants.* By (S1) and Proposition 3
𝒢 ≤ C_0‖𝓜‖_1 ≤ C_0B_0(‖D[f,g]‖_1+𝒢_f^{loc}), and these quantities are finite, since ‖𝓜‖_1 ≤ C_0‖f‖_2‖g‖_2. Choose Λ and c_1 with
(8.5) C_0²B_0(Λ^{−1}+c_1) ≤ ¼,
and then n_0 so large that C_0B_0CA(n_0+1)²2^{−n_0} ≤ ¼. This is possible: r_0, r_1, Λ_w do not depend on n_0, C_9 ≤ C(n_0+1)³, v ≤ CC_9^{1/s} (the supremum is attained where (1+ρ)^s = 4(1−s)C_9), K = 8CvΛ_wr_1, and A = 8C(KΛ_w)²r_1; so A is at most a constant times a power of n_0+1. The last two terms in (8.4) are then ≤ ½(‖D[f,g]‖_1+𝒢_f^{loc}), and since 𝒢_f^{loc} < ∞,
𝒢_f^{loc} ≤ C‖D[f,g]‖_1.
Proposition 3 gives ‖𝓜‖_1 ≤ C‖D[f,g]‖_1 for all smooth bounded f, g > 0 in L¹∩L².
*General f, g ≥ 0 in L².* Let f, g ≢ 0. The functions f_j = P_{1/j}∗(min(f,j)1_{(−j,j)}) (convolution) are, for large j, positive, smooth, bounded and in L¹∩L², and f_j → f in L²; define g_j in the same way. By (Q1) D[f_j,g_j] → D[f,g] in L¹. For every interval Q the means of f_j, g_j over Q converge, so 𝓜[f,g] ≤ liminf 𝓜[f_j,g_j] at every point, and by Fatou's lemma ∫𝓜[f,g] ≤ C‖D[f,g]‖_1. This is Theorem 0.1. ∎

## 9. For the auditor
**9.1. Where an error would be most likely.**
1. *The edge term ℰ_Q and the opposite end point e′* (4.5, Lemma 4, (7.2), (7.5), (7.7)). Every error in Lemmas 5–7, (N1), (N2) must be ≤ C(X∗|Q|+ℰ) for the interval at whose end point it arises, with C independent of n_0, r_i, C_9, K, A. The masses of f in the end cell at e′ change the mean on the whole stop Q″, and this is seen near the other end point e with a logarithm. Test configuration: f concentrated at e′, g at e; without the third sum in ℰ_Q the estimate would be false.
2. *The averaging interval of g_{(z)}* ((S4)(ii), part A and (3.8); the good points; (N2)(β) and (γ)). g_{(z)} is the mean over |x′−x| < y/2, without tails. It is not stable under hyperbolic moves, and g_y ≤ Cg_{(z)} is false. The text uses only g_{(z)} ≤ C_0g_y, the definition of the good points, the inclusion of this interval in I^♭, and ½ < ¾ (Theorem E). In (N2) step (α) must come before (β), because (7.6) needs f̂_y ~ f_y.
3. *The stops.* All decisions about generation n must be 𝓕_n-measurable, also "cut or not cut" and ĉ_I (Sections 4.1, 4.2, 7.1), otherwise Lemma 4 cannot be applied to the random family of starts. An interval must never be a stop of its own period (Section 8.2). There are windows at the ends of every NEAR start, even for constant f and g; therefore the number of levels is infinite, and the argument "The levels die out" in 8.2 is needed.
4. *The constants.* No error may carry the factor C_1 = C_9A, and the constant in front of |Q||D_Q| in (F4) must be exactly 1 (Proposition 9, FAR). n_0 is chosen last, although C_9, r_2, K, A depend on it; this works because A grows like a power of n_0 and Lemma 4 gains 2^{−n_0} (Sections 0.4, 8.3). Λ and c_1 must not depend on C (Lemma 8 has an absolute C_0).
5. *Theorem E on the line and (S3).* ϑ does not decay (ϑ → ±π/2), Π(x) is a principal value, and the boundary terms at a → ±∞ in 2.4 must be right; f ≥ 0 enters only through (2.9). In (S3) the symbol of D−D^♭ must vanish on all three lines ξ = 0, η = 0, ζ = 0.

**9.2. Why n = 1.** Analytic functions of one variable are used in Theorem E (log(f+iHf), Schwarz–Pick), and the three circles theorem in (S4). Moreover D is one difference operator whose symbol on the line ζ = 0 is that of H. This text contains no substitute for n ≥ 2.

**9.3. Programs.** The proof does not use any computation. The programs in the folder code/ are illustrations in floating point arithmetic without error bounds (Python 3 with numpy, lp_ratio.py also with scipy). Each was run once from this folder, one thread, on 29 December 2026.
| program | what it shows | last line | time |
|---|---|---|---|
| check_theorem_E.py | (2.3); (2.6) and Π = ∫ω Re I on the line, for two functions f and three points x, against a direct computation of the principal value; the combination in (2.10) is ≥ 0 at the sampled angles | largest difference in (b): 1.3e-06 | 48 s |
| check_symbols.py | the symbol of D−D^♭ vanishes on the three lines and is ≤ 8·abs(ξηζ)/S³, S = sum of the three absolute values | largest abs(m) at distance 1e-9 from the three lines: 1.0e-09 | 7 s |
| check_other_end_point.py | the logarithm in (7.2) really occurs | d = 1e-06 … 4.079 … 14.82 | 9 s |
| check_constants.py | the order of choices in 0.4 is not circular; for generic constants C = 1, 2, 5, 20 one gets n_0 = 330 to 755 and log A = 215 to 500 | C = 20: … exits True windows True | 8 s |
| lp_ratio.py N seed | local maximization of ‖𝓜‖_1/(⟨f⟩⟨g⟩+‖D‖_1) on the circle with N points | N 32 seed 1 best 1.898; N 64 seed 1 best 1.824 | 12 s; 35 s |

*Numerical remark (not used):* earlier runs of the last program with 128 and 256 points gave 1.85 and 1.87. So in these experiments the quotient stays below 2 and does not grow with N, while the constant that comes out of the proof is larger than e^{200}.

**9.4. What has been read by whom.** Earlier, shorter forms of the proof were checked by four other readers; their corrections are contained in this text. This version was then read once from beginning to end by a reader who had not seen the shorter one; he derived every step from the text (29 December 2026) and ran the five programs, with the same last lines. His corrections were entered after this reading. They concern the domain of integration in the proof of Lemma 4, the passage to infinitely many stops in Lemmas 6 and 7, hypotheses, sources and notation; no theorem and no lemma had to be changed otherwise. The following parts were written for this version and have had only this one reader: Corollary 0.2; the proof of (1.1); the wording of Section 2 (its content was checked in another version); the longer proofs in Sections 3 to 7 (same steps as in the shorter version, with the intermediate computations). In 8.2 the paragraphs "Bounds for fixed f, g, Q_0", "Adding up" and "The levels die out", which replace a longer argument about the lengths of the windows, have had two readers.
