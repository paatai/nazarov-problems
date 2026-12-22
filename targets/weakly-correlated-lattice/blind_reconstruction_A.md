Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `weakly-correlated-lattice`, problem N073

Read: the brief, the two rule files for blind reconstructions, the message with the strengthened forms of the claims (statements only), `targets/ROLES.md`, `problems/N073-*/problem.tex`, and the literature in /tmp. Nothing else in the target folder was opened or listed; no git history was read.

## 0. Verdict table

The claims were strengthened during the work (new forms of P1(c), P2, P3, and a new claim P3'). The table says which form is proved.

| Claim | Verdict | Form proved here |
|---|---|---|
| P1 (a), (b) | **VALID** | as stated, tail e^{−cR⁴} (Sections 1–4) |
| P1 (c) | **VALID** | new form, rate e^{−cr} (hence also the old form e^{−cr^{4/5}}) (Section 5) |
| P2 (i), (ii) | **VALID** | new form: B may be infinite, bound C\|A\|e^{−cd}; (ii) with e^{−c\|λ−μ\|} (Section 6) |
| P3 | **VALID** | new form: all finite A, B, bound C(\|A\|+\|B\|)e^{−cd}; it contains the old form (Section 7.2) |
| P3' | **VALID** | as stated, C large in "CR ≤ s" (Section 7.1) |
| P4 | **answered in full (Section 2.1 of the source), in part (Section 1.4.2)** | (c), P2, P3: new as far as I can tell. Known: (a)+(b) as an invariant law (unrefereed preprint, 15 December 2026) and P3' as an estimate (2008 and earlier) (Section 8) |

**Route in one paragraph.** Let σ be the Weierstrass sigma function of Λ. Because the cell of Λ has area π, F can be written as a sum of magnetic translates of i.i.d. random entire functions, one for each lattice site, in such a way
that the meromorphic function G = F/σ is *exactly* equivariant under the shifts of Λ. Zeros of G are the points of 𝒵 and poles of G are the points of Λ. So arg G is a local function of the labels, and for any partition of the plane into polygons the numbers
"(change of arg G along a side)/2π minus the difference of the values of arg G/2π ∈ [0,1) at the end points" are integers, are local, and form a flow whose divergence in each polygon is #zeros − #lattice points. A random scale s(λ) with P(s>R) ≤ Ce^{−cR⁴}, built from "bad pairs" (site, scale) that depend on finitely many labels each,
a greedy net with separation s(·) and its Voronoi cells give a partition in which the flow through the boundary of a cell is smaller than the number of lattice points in the cell. Hence the matching only has to move points between neighbouring cells. A lattice-animal estimate (Lemma 5) shows that the greedy net depends on labels at distance r with probability ≤ Ce^{−cr} only. P3 follows from a one-sided comparison of Kac–Rice densities, in which F itself supplies the interpolating functions. P3' follows because distinct bad discs are independent and each costs e^{−c·radius⁴}.

## Conventions

c, C > 0 are absolute constants that may change from line to line. f*(z) = e^{−|z|²/2}f(z) for entire f. m is the area measure. B(w,ρ) is a closed disc. Q = [−√π/2, √π/2)², so Λ+Q is a partition of ℂ into cells of area π, and |u| ≤ √(π/2) < 1.26 for u ∈ Q.
n_f is the counting measure of zeros of f and n_Λ is the counting measure of Λ. For λ = √π(a+ib) ∈ Λ put ε(λ) = (−1)^{ab+a+b}. So ε(λ) = 1 if λ ∈ 2Λ and ε(λ) = −1 otherwise.

## 1. The equivariant model

**Labels.** X_λ = ((X_{λ,j})_{j≥0}, U_λ, (T_{λ,k})_{k≥0}): X_{λ,j} standard complex Gaussian, U_λ uniform on [0,1], T_{λ,k} uniform on [1,2], everything independent. So 𝒳 = ℂ^ℕ×[0,1]×[1,2]^ℕ is Polish.

Fix an orthonormal basis (e_j) of L²(Q,m;ℂ) and let ∫_Q h dW_λ := Σ_j X_{λ,j}∫_Q h e_j dm. This is a complex linear isometry of L²(Q) into L²(P). Put

 f_λ(w) = π^{−1/2}∫_Q e^{w ū − |u|²/2} dW_λ(u) (i.i.d. random entire functions),  **F(z) = Σ_{μ∈Λ} ε(μ) e^{z μ̄ − |μ|²/2} f_μ(z−μ).**  (1.1)

The exponent is z μ̄ − |μ|²/2 + (z−μ)ū − |u|²/2 = z\overline{(μ+u)} − |μ+u|²/2 − i Im(μ ū). Hence, the phases being independent of z,

 𝔼F(z)\overline{F(z')} = π^{−1}∫_ℂ e^{z w̄ + z̄' w − |w|²}dm(w) = e^{z z̄'}, 𝔼F(z)F(z') = 0.

The terms of (1.1) are independent and centred and Σ_μ 𝔼∫_{|z|≤R}|term_μ|²dm < ∞, so the series converges a.s. in the Bergman space of every disc, i.e. locally uniformly. So F is an entire function which is a centred complex Gaussian process with covariance e^{z z̄'}. This is the law of the GEF, and ζ_n := F^{(n)}(0)/√(n!) are i.i.d. standard complex Gaussian. F is a function of X.

**Sigma function.** σ is the Weierstrass function of Λ (simple zeros exactly at Λ). Classical facts: σ(z+λ) = ε(λ)e^{η(λ)(z+λ/2)}σ(z), η additive, and Legendre's relation η(ω₁)ω₂ − η(ω₂)ω₁ = 2πi if Im(ω₂/ω₁) > 0. Since iΛ = Λ, σ(iz) = iσ(z), so η(iλ) = −iη(λ). With ω₁ = √π, ω₂ = i√π Legendre gives 2i√π η(√π) = 2πi, so η(√π) = √π, η(i√π) = −i√π, i.e. η(λ) = λ̄. Therefore

 σ(z+λ) = ε(λ)e^{λ̄ z + |λ|²/2}σ(z), and |σ*| is Λ-periodic.  (1.2)

**Lemma 1 (equivariance).** For λ ∈ Λ: F[θ_λX](z) = ε(λ)e^{−λ̄ z − |λ|²/2}F[X](z+λ). Hence G := F/σ satisfies **G[θ_λX](z) = G[X](z+λ)**, and |F*[θ_λX](z)| = |F*[X](z+λ)|.

*Proof.* With ν = μ+λ, F[θ_λX](z) = Σ_ν ε(ν−λ)e^{z(ν̄−λ̄) − |ν−λ|²/2}f_ν(z+λ−ν), while F[X](z+λ) = Σ_ν ε(ν)e^{(z+λ)ν̄ − |ν|²/2}f_ν(z+λ−ν). The quotient of the coefficients of f_ν is
ε(ν−λ)ε(ν)exp(−zλ̄ − |λ|²/2 + Re(λν̄) − λν̄) = ε(ν−λ)ε(ν)e^{−i Im(λν̄)}·e^{−zλ̄−|λ|²/2}. Write ν = √π(a+ib), λ = √π(p+iq). Then Im(λν̄) = π(qa − pb), so e^{−i Im(λν̄)} = (−1)^{aq+bp}. Modulo 2, the exponent of ε(ν−λ)ε(ν) is (a−p)(b−q)+(a−p)+(b−q)+ab+a+b ≡ aq+bp+pq+p+q. The product is (−1)^{pq+p+q} = ε(λ). The rest is (1.2). ∎

So 𝒵_X (zero set of F[X]), arg G and |F*| are all equivariant: 𝒵_{θ_λX} = 𝒵_X − λ. This works because Λ has the density of 𝒵: then the magnetic translations along Λ commute.

**Lemma 2 (locality of F).** Let X, X' be two label fields, each with the law of the i.i.d. labels, such that X_μ = X'_μ for |μ| ≤ r (any joint law). Let F = F[X], F' = F[X']. Then P(sup_{|z|≤r/2}|F*−F'*| > e^{−r²/16}/2) ≤ Ce^{−r²/10}.

*Proof.* The part of (1.1) with |μ| > r has at z the variance (after multiplication by e^{−|z|²}) at most π^{−1}∫_{|w|>r−1.26}e^{−|z−w|²}dm(w) ≤ e^{−(r−1.26−|z|)²} if |z| ≤ r−1.26. So 𝔼|F*−F'*|²(z) ≤ 4e^{−(r/2−2.26)²} for |z| ≤ r/2+1 (r ≥ 5). For h entire, |h*(z)|² ≤ (e/π)∫_{B(z,1)}|h*|²dm: for z = 0 this is the mean value property, and in general apply it to
h_z(w) := h(z+w)e^{−w z̄−|z|²/2}, for which |h_z*(w)| = |h*(z+w)|. Hence 𝔼sup_{|z|≤r/2}|F*−F'*|² ≤ Cr²e^{−(r/2−2.26)²}, and Markov's inequality gives the claim (1/4−1/8 > 1/10). ∎

We use the notation **F_z(w) := F(z+w)e^{−w z̄−|z|²/2}** again. For each fixed z, F_z has the law of the GEF, and |F_z*(w)| = |F*(z+w)|. Put |DF*|(z) := |F_z'(0)|. So for fixed z, |F*(z)| and |DF*|(z) are independent and distributed as |ζ_0|, |ζ_1|.

## 2. Arguments along segments: a deterministic lemma

For an oriented segment I = [a,b] without zeros of f and without points of Λ put **φ_f(I) := (1/2π)∫_I d arg(f/σ)**.

**Lemma 3.** For every ε ∈ (0,1) there are β, η ∈ (0,1/4) and s_* such that for s ≥ s_*, w ∈ ℂ and f entire the following holds. If
 (α) |f*| ≤ e^{3βs²} on B(w,10s), and (β) max_{B(w+q,ηs)}|f*| ≥ e^{−3βs²} for every q ∈ ηs(ℤ+iℤ) with |q| ≤ 8s,
then |φ_f(I)| ≤ εs² for every segment I ⊂ B(w,3s) that contains no zero of f and no point of Λ.

*Proof.* *L¹ bound.* Let z_q ∈ B(w+q,ηs) with log|f*(z_q)| ≥ −3βs². The mean of |z|²/2 over B(z_q,2ηs) is |z_q|²/2+η²s². As log|f| is subharmonic, the mean of log|f*| over B(z_q,2ηs) is ≥ −3βs²−η²s². This disc lies in B(w,10s), where log|f*| ≤ 3βs². So the mean of |log|f*|| over it is ≤ 9βs²+η²s². The discs with |q| ≤ 8s cover B(w,7s) and there are at most C/η² of them. Summing (each has area Cη²s²), ∫_{B(w,7s)}|log|f*||dm ≤ C(β+η²)s⁴. As log|σ*| is periodic and locally integrable, ∫_{B(w,7s)}|log|σ*||dm ≤ Cs². So for u := log|f|−log|σ| = log|f*|−log|σ*|,
 ∫_{B(w,7s)}(|u|+|log|f*||)dm ≤ κs⁴, κ := C(β+η²+s_*^{−2}).
*Zeros near I.* Let 0 < t ≤ 1, ρ = ts, and let N_ρ(I) be the ρ-neighbourhood of I. Take a smooth cut-off ψ, 1_{N_ρ(I)} ≤ ψ ≤ 1_{N_{2ρ}(I)}, |Δψ| ≤ Cρ^{−2}. As Δlog|f| = 2πn_f and Δ(|z|²/2) = 2, n_f(N_ρ(I)) ≤ ∫ψdn_f = (1/2π)∫Δψ log|f*|dm+(1/π)∫ψdm ≤ C(κt^{−2}+t)s². Directly, n_Λ(N_ρ(I)) ≤ C(t+1/s)s².
*Splitting.* Let χ ≥ 0 be smooth, radial, supported in the unit disc, ∫χ = 1, χ_ρ = ρ^{−2}χ(·/ρ). On B(w,6s) f is a polynomial times a zero-free analytic function, and radial averages reproduce harmonic functions. So on B(w,4s), u−u∗χ_ρ = Σ_{f(ζ)=0}L_ρ(·−ζ)−Σ_{λ∈Λ}L_ρ(·−λ), L_ρ = log|·|−log|·|∗χ_ρ. L_ρ is radial, vanishes outside B(0,ρ), and by Gauss' theorem ∇L_ρ(z) = (z/|z|²)·γ(|z|) with 0 ≤ γ ≤ 1.
By the Cauchy–Riemann equations φ_f(I) = (1/2π)∫_I∂_n u ds. The part of u∗χ_ρ contributes at most |I|·sup_I|∇(u∗χ_ρ)| ≤ 6s·Cρ^{−3}κs⁴ = Ct^{−3}κs². The flux of ∇L_ρ(·−ζ)/2π through I is at most (1/2π)·(angle under which I is seen from ζ) ≤ 1/2, and it vanishes if dist(ζ,I) ≥ ρ. Altogether |φ_f(I)| ≤ C_*(t^{−3}κ+t+1/s)s². Take t = ε/(4C_*), then β, η small and s_* large. ∎

**Constants.** Fix ε = 1/400 and β, η from Lemma 3. Then fix s_0 = 2^{k_0} ≥ max(s_*,100), large enough for the finitely many conditions met below. From then on s_0 is an absolute constant.

## 3. Bad pairs, the scale, the net, the cells

**Bad pairs.** Let Y_ν := sup_{w∈ℂ}|f_ν(w)|e^{−2|w|}. For μ ∈ Λ, k ≥ k_0, s = 2^k, let F^{(μ,k)} be the finite sum of the terms of (1.1) with sites ν, |ν−μ| ≤ 20s. With T = T_{μ,k} ∈ [1,2] call the pair (μ,k) *good* if
 (G1) max_{B(μ,10s)}|F^{(μ,k)}*| ≤ e^{Tβs²}; (G2) max_{B(μ+q,ηs)}|F^{(μ,k)}*| ≥ e^{−Tβs²} for all q ∈ ηs(ℤ+iℤ), |q| ≤ 8s; (G3) Y_μ ≤ e^{Tβs²};
and *bad* otherwise. The event {(μ,k) is bad} depends only on the labels in B(μ,20·2^k). (The random thresholds T matter only for the shifts ω ≠ 0 in Proposition 6, i.e. for P3. For P1, P2, P3' one can take T = 1.)

**Lemma 4.** p_k := P((μ,k) is bad) ≤ C_1e^{−c_116^k}, k ≥ k_0.

*Proof.* s = 2^k. *(i)* f_ν(w) = Σ_n(w^n/n!)π^{−1/2}∫_Qū^ne^{−|u|²/2}dW_ν = Σ_n((1.26w)^n/n!)Z_n with complex Gaussian Z_n of variance ≤ 1. Since sup_{x≥0}(1.26x)^ne^{−2x}/n! = (0.63n/e)^n/n! ≤ 0.63^n, Y_ν ≤ Σ0.63^n|Z_n|. By Cauchy–Schwarz and Hölder 𝔼exp(cY_ν²) < ∞ for a small c > 0. So P(Y_ν > x) ≤ Ce^{−cx²}, and P(Y_μ > e^{βs²}) ≤ Ce^{−s⁴}.
*(ii)* Let g be a centred Gaussian entire function with 𝔼|g*|² ≤ v² on B(w,2). As in Lemma 2, sup_{B(w,1)}|g*|² ≤ C∫_{B(w,2)}|g*|²dm, and by Jensen's inequality P(sup_{B(w,1)}|g*| > x) ≤ Ce^{−cx²/v²}. For g = F: P(max_{B(μ,10s)}|F*| > e^{βs²/2}) ≤ Cs²exp(−ce^{βs²}) ≤ Ce^{−s⁴}. For g = F−F^{(μ,k)}: on B(μ,10s+2) the variance is ≤ e^{−(10s−4)²} ≤ e^{−80s²}, so P(max_{B(μ,10s)}|F*−F^{(μ,k)}*| > e^{−s²}) ≤ Ce^{−s⁴}.
*(iii)* By stationarity of |F*| consider P(max_{B(0,ηs)}|F*| < e^{−βs²/2}). On this event Cauchy's estimate on |z| = √n, 1 ≤ n ≤ η²s², gives |ζ_n| ≤ √(n!)n^{−n/2}e^{n/2}e^{−βs²/2} ≤ (e√n)^{1/2}e^{−βs²/2}, because n! ≤ e√n(n/e)^n. As P(|ζ_n| ≤ x) ≤ x², the probability is at most Π_{n≤η²s²}(e√n e^{−βs²}) ≤ e^{−cs⁴} for large s. There are C/η² discs.
Outside the events in (i)–(iii), (G1)–(G3) hold (T ≥ 1, s_0 large). ∎

**Scale.** b(μ) := max{2^k : k ≥ k_0, (μ,k) bad} (0 if there is none; finite a.s. by Borel–Cantelli) and

 s(λ) := max(s_0, sup_{μ∈Λ}(2b(μ)−|λ−μ|/100)).

(3.1) s is 1/100-Lipschitz and s ≥ max(s_0,2b).
(3.2) P(s(λ) > R) ≤ Σ_μP(b(μ) > (R+|λ−μ|/100)/2) ≤ Σ_μCe^{−c(R+|λ−μ|/100)⁴} ≤ Ce^{−cR⁴} for R ≥ s_0, hence (larger C) for R ≥ 0. In particular a.s. only finitely many μ contribute a value > s_0 to the supremum, and it is attained.
(3.3) **If I ⊂ B(λ,1.5s(λ)) is a segment free of zeros of F and of points of Λ, then |φ_F(I)| ≤ εs(λ)².** *Proof.* Let 2^k ≤ s(λ) < 2^{k+1}, k ≥ k_0. (λ,k) is good, since otherwise s(λ) ≥ 2b(λ) ≥ 2^{k+1}. For ν ∈ Λ let j ≥ k_0 be minimal with 2^{j+1} > s(λ)+|λ−ν|/100. Then 2^j ≤ s(λ)+|λ−ν|/100 and 2b(ν) ≤ s(λ)+|λ−ν|/100 < 2^{j+1}, so (ν,j) is good and Y_ν ≤ exp(2β(s(λ)+|λ−ν|/100)²). The modulus of the ν-th term of (1.1) times e^{−|z|²/2} is
e^{−|z−ν|²/2}|f_ν(z−ν)| ≤ e^{−|z−ν|²/2+2|z−ν|}Y_ν. For |z−λ| ≤ 10·2^k and |ν−λ| > 20·2^k we have |z−ν| ≥ |ν−λ|/2, s(λ) ≤ |ν−λ|/10, and the term is ≤ exp(−|ν−λ|²/8+|ν−λ|+0.0121|ν−λ|²) ≤ e^{−|ν−λ|²/10}. The sum over these ν is ≤ e^{−20·4^k}. So |F*−F^{(λ,k)}*| ≤ e^{−20·4^k} on B(λ,10·2^k), and (G1), (G2) with T ≤ 2 show that F satisfies (α), (β) of Lemma 3 with w = λ, s = 2^k. As 1.5s(λ) ≤ 3·2^k, |φ_F(I)| ≤ ε4^k ≤ εs(λ)². ∎
(3.4) s[θ_λX](μ) = s[X](μ+λ). (As in Lemma 1, |F^{(μ,k)}[θ_λX]*(z)| = |F^{(μ+λ,k)}[X]*(z+λ)|; the other ingredients are clearly equivariant.)

**Net.** Join λ ≠ μ in Λ by an edge (λ∼μ) if |λ−μ| < max(s(λ),s(μ)). By (3.1), λ∼μ implies |λ−μ| ≤ 1.02s(λ). So the graph is locally finite. A *decreasing path* is a path λ_0∼λ_1∼…∼λ_m with U_{λ_0} > U_{λ_1} > … > U_{λ_m}.

**Lemma 5 (exponential decay of the dependence).** For λ_0 ∈ Λ and ρ ≥ 1, P(some decreasing path from λ_0 leaves B(λ_0,ρ)) ≤ Ce^{−cρ}.

*Proof.* Let λ_0 = 0 and ρ ≥ Cs_0. Let λ_0,…,λ_m be a decreasing path with |λ_m| > ρ. Call i < m *regular* if s(λ_i) = s_0; then |λ_{i+1}−λ_i| ≤ 1.02s_0. If i is not regular, there is a bad pair (μ,k) with s(λ_i) = 2^{k+1}−|λ_i−μ|/100. So |λ_i−μ| < 200·2^k, |λ_{i+1}−λ_i| ≤ 2.1·2^k, and λ_i, λ_{i+1} ∈ B_{μ,k} := B(μ,203·2^k). Let 𝒥 be the (finite) set of the pairs chosen in this way. By Vitali's covering argument there is 𝒥' ⊂ 𝒥 such that the discs B_{μ,k}, (μ,k) ∈ 𝒥', are disjoint and each B_{μ',k'}, (μ',k') ∈ 𝒥, is contained in some B(μ,609·2^k), (μ,k) ∈ 𝒥'.
Divide ℂ into a grid of squares ("boxes") of side 1.02s_0. For large s_0 a box contains at most s_0² points of Λ. Let 𝒜_b be the set of boxes that meet ∪_{𝒥'}B(μ,609·2^k), and let 𝒜 be the union of 𝒜_b and the boxes that contain λ_m or some λ_i with i regular. Then 𝒜 is ∗-connected (for regular i the boxes of λ_i and λ_{i+1} are equal or ∗-adjacent; for the other i both points lie in one disc B(μ,609·2^k), and the boxes meeting a disc are ∗-connected), and it contains the boxes of 0 and λ_m. So n := |𝒜| ≥ ρ/(2s_0). The number of ∗-connected sets of n boxes that contain the box of 0 is at most C_a^n. Moreover |𝒜_b| ≤ Σ_{𝒥'}C_3(2^k/s_0)². Put η_0 = 1/(16s_0²).

*Case 1: |𝒜_b| ≥ η_0n.* Given 𝒜, there is a set 𝒥' of bad pairs (μ,k), μ ∈ 𝒜, with disjoint discs B_{μ,k} and Σ_{𝒥'}C_3(2^k/s_0)² ≥ η_0n. For a fixed 𝒥' these events are independent, because (μ,k) being bad depends only on the labels in B(μ,20·2^k) ⊂ B_{μ,k}. Let t := (log C_a+2)/η_0. The probability of Case 1 with |𝒜| = n is at most
 C_a^n e^{−tη_0n}Σ_{𝒥'}Π_{(μ,k)∈𝒥'}p_ke^{tC_3(2^k/s_0)²} ≤ C_a^ne^{−tη_0n}(1+Σ_{k≥k_0}p_ke^{tC_3(2^k/s_0)²})^{s_0²n}.
Here tC_3(2^k/s_0)² = C_44^k ≤ (c_1/2)16^k for k ≥ k_0 if s_0 is large. So the last bracket is ≤ 1+Ce^{−(c_1/2)s_0⁴} ≤ exp(s_0^{−2}) for large s_0, and the bound is ≤ e^{−2n}e^{n} = e^{−n}.

*Case 2: |𝒜_b| < η_0n.* Let g_1,…,g_K be the λ_i with regular i < m, in their order on the path. Each box of 𝒜∖𝒜_b contains some g_i or λ_m, so K ≥ (1−η_0)n−1 ≥ n/2. The g_i are distinct and U_{g_1} > … > U_{g_K}. For each i, either |g_{i+1}−g_i| ≤ 1.02s_0, or the path visits a non-regular site just before g_{i+1}, and then g_{i+1} lies in a box of 𝒜_b; similarly g_1 = 0 or g_1 lies in a box of 𝒜_b. The boxes of 𝒜_b contain at most s_0²η_0n = n/16 points of Λ. So for given 𝒜 ⊃ 𝒜_b (at most (2C_a)^n choices) and K there are at most 2^K(Cs_0²)^K(n/16)^{n/16} such sequences (g_i), and each is decreasing with probability 1/K! ≤ (e/K)^K. As (n/16)^{n/16} ≤ K^{K/8}, the probability of Case 2 with |𝒜| = n is at most (2C_a)^nΣ_{K≥n/2}(C s_0²K^{−7/8})^K ≤ Ce^{−n}. (This is a union bound over deterministic sequences; no independence of U and s is needed.)

Sum over n ≥ ρ/(2s_0). ∎

By Lemma 5, a.s. for each λ all decreasing paths from λ stay in some disc, so there are finitely many of them. Hence the rule

 λ ∈ N ⟺ no μ∼λ with U_μ < U_λ belongs to N

defines a unique set N ⊂ Λ by recursion (a.s. the U_λ are distinct). It is a maximal independent set: two neighbours are never both in N, and each λ ∉ N has a neighbour in N.

**Cells.** Let bis(ν,ν') be the bisector of ν ≠ ν' ∈ Λ. Fix once and for all a vector τ, |τ| ≤ 1/10, such that no point of Λ lies on a line of the countable family 𝓛 := {τ+bis(ν,ν')}. (Almost every τ is good.) Let V(ν) be the Voronoi cell of ν in N, and P_ν := τ+V(ν), ν ∈ N. Then for ν ∈ N:

(3.5) B(ν,s(ν)/2) ⊂ V(ν), as |ν−ν'| ≥ max(s(ν),s(ν')) for ν ≠ ν' ∈ N.
(3.6) V(ν) ⊂ B(ν,1.05s(ν)), hence P_ν ⊂ B(ν,1.1s(ν)). Indeed let z ∈ V(ν), λ ∈ Λ with |z−λ| ≤ 1.26. There is μ ∈ N with |λ−μ| ≤ 1.02s(λ), so |z−ν| ≤ |z−μ| ≤ 1.26+1.02s(λ) and s(λ) ≤ s(ν)+0.01(|z−ν|+1.26). So 0.9898|z−ν| ≤ 1.02s(ν)+1.28 and the claim follows as s(ν) ≥ s_0 ≥ 100.
(3.7) So V(ν) is a convex polygon. If P_ν ∩ P_μ ≠ ∅, μ ≠ ν, then |ν−μ| ≤ 1.1(s(ν)+s(μ)), so by (3.1) s(ν)/1.03 ≤ s(μ) ≤ 1.03s(ν) and |ν−μ| ≤ 2.24s(ν). The discs B(μ,0.48s(ν)) for these μ and for ν have disjoint interiors and lie in B(ν,2.72s(ν)). So P_ν meets at most 32 other cells, and it has at most 32 sides. Each side is P_ν∩P_μ for one neighbour μ (Voronoi tessellations are face to face).
(3.8) The sides lie on lines of 𝓛 and in B(ν,1.1s(ν)). Every line has area 0, so 𝔼n_F(ℓ) = 0, and a.s. no zero of F lies on any line of the countable family 𝓛. No lattice point lies on such a line. By (3.3), |φ_F(I)| ≤ εs(ν)² for every side I of P_ν.
(3.9) n_Λ(P_ν) ≥ #Λ∩B(ν,s(ν)/2−0.1) ≥ (s(ν)/2−1.36)² ≥ s(ν)²/5.

## 4. The integer flow and the matching: proof of P1 (a), (b)

For a vertex a of the tessellation (G(a) ≠ 0,∞ by (3.8)) let H(a) ∈ [0,1) be defined by G(a) = |G(a)|e^{2πiH(a)}. For a side I_{νμ} = P_ν∩P_μ, oriented as [a,b] such that P_ν is on its left, put

 **g_{νμ} := φ_F([a,b])−H(b)+H(a).**

Then g_{νμ} ∈ ℤ, because e^{2πiφ_F([a,b])} is the quotient of the phases of G at b and a. g_{μν} = −g_{νμ}. |g_{νμ}| ≤ |φ_F([a,b])|+1. The differences of H cancel around ∂P_ν, and the argument principle for G = F/σ gives

 Σ_μ g_{νμ} = (1/2π)∮_{∂P_ν}d arg G = n_F(P_ν)−n_Λ(P_ν).  (4.1)

By (3.7)–(3.9), Σ_μ|g_{νμ}| ≤ 32(s(ν)²/400+1) < s(ν)²/5 ≤ n_Λ(P_ν).  (4.2)

**Rule.** If g_{νμ} < 0, the cell P_ν sends |g_{νμ}| of its lattice points to P_μ. By (4.2) this is possible for all μ simultaneously with disjoint sets. To be definite: list Λ∩P_ν in lexicographic order, list the μ with g_{νμ} < 0 in lexicographic order, and give consecutive blocks to them; the remaining points stay in P_ν. Let A_ν be the set of lattice points assigned to P_ν after this. The sets A_ν form a partition of Λ, and by (4.1)
 #A_ν = n_Λ(P_ν)+Σ_μg_{νμ} = n_F(P_ν).
List A_ν in lexicographic order and the zeros of F in P_ν in the order of their real parts (a.s. all zeros of F are simple and have distinct real parts: see the Remark at the end of Section 5), and match them in this order. The result is a bijection λ ↦ z(λ) of Λ onto the zero set of F. Put ξ_λ := z(λ)−λ and Ψ(X) := ξ_0. All objects used (s, N by the recursion, P_ν, G, H, g, the lexicographic order) are equivariant under Λ-shifts by Lemma 1 and (3.4), so ξ_λ[X] = ξ_0[θ_λX] = Ψ(θ_λX).

Let Ω_0 be the Λ-invariant set of label fields for which everything above is defined: (1.1) converges locally uniformly, all b(μ), s(λ) are finite and the suprema are attained, the U_λ are distinct, all sets of decreasing paths from a site are finite, no zero of F is on a line of 𝓛, the zeros are simple and have distinct real parts. Then P(X ∈ Ω_0) = 1; off Ω_0 put Ψ = 0. Measurability is clear, since only countably many measurable operations are used. *On Ω_0 all statements (3.1), (3.3)–(3.9), (4.1), (4.2) hold; this is a deterministic fact.* This proves **(a)**.

**(b).** Let λ ∈ P_ν. Then z(λ) ∈ P_ν or z(λ) ∈ P_μ for a neighbour μ, so by (3.6), (3.7) |ξ_λ| ≤ 1.1s(ν)+2.24s(ν)+1.1·1.03s(ν) ≤ 4.5s(ν), and s(ν) ≤ s(λ)+0.011s(ν). So **|ξ_λ| ≤ 4.6s(λ)** (4.3), and (3.2) gives P(|ξ_λ| > R) ≤ Ce^{−cR⁴}. ∎

## 5. Locality: proof of P1 (c) with the rate e^{−cr}

**White noise on ℂ and small shifts.** For h ∈ L²(ℂ) let ∫h dW̃ := Σ_με(μ)∫_Qh(μ+u)e^{−i Im(μū)}dW_μ(u). W̃ is a complex white noise on ℂ and (1.1) reads F(z) = π^{−1/2}∫e^{zw̄−|w|²/2}dW̃(w), i.e. F*(z) = ∫\overline{κ_z}dW̃, κ_z(w) := π^{−1/2}e^{z̄w−|z|²/2−|w|²/2}, ‖κ_z‖_{L²} = 1. For ω ∈ L²(ℂ) let X+ω be the label field with W̃ replaced by W̃+ω dm and the same (U,T). By Cauchy–Schwarz, for all z, μ, k, ν
 |F[X+ω]*(z)−F[X]*(z)| ≤ ‖ω‖, |F^{(μ,k)}[X+ω]*(z)−F^{(μ,k)}[X]*(z)| ≤ ‖ω‖, |Y_ν[X+ω]−Y_ν[X]| ≤ ‖ω‖.  (5.0)

**Proposition 6.** Let r ≥ r_0, δ := e^{−r²/160}. Let X, X' be label fields, both with the law of the i.i.d. labels, which agree on {|μ| ≤ r} (any joint law). There is an event 𝒬 = 𝒬_r(X,X') with P(𝒬^c) ≤ Ce^{−cr} such that on 𝒬∩{X ∈ Ω_0} the following holds for *every* ω ∈ L²(ℂ) with ‖ω‖ ≤ δ^{10}/2 and X'+ω ∈ Ω_0: F[X'+ω] has exactly one zero in B(z(0)[X],δ³), and this zero is z(0)[X'+ω].

*Proposition 6 implies (c).* Take ω = 0: P(|Ψ(X)−Ψ(X')| > δ³) ≤ Ce^{−cr}. Let X'_μ = X_μ for |μ| ≤ r and X'_μ = Y_μ for |μ| > r, Y an independent copy of X. By Fubini there is a value y of (Y_μ)_{|μ|>r} such that Ψ_r((X_μ)_{|μ|≤r}) := Ψ((X_μ)_{|μ|≤r},y) is measurable and P(|Ψ(X)−Ψ_r(X)| > e^{−cr²}) ≤ Ce^{−cr}. For 1 ≤ r ≤ r_0 take Ψ_r = 0 and C large. For λ ≠ 0 use that (ξ_λ,ξ^{(r)}_λ) has the law of (ξ_0,ξ_0^{(r)}). This is **(c) in the stronger form** P(|ξ_λ−ξ_λ^{(r)}| > e^{−cr²}) ≤ Ce^{−cr}. ∎

*Proof of Proposition 6.* Put **S = r^{1/4}**. Write F = F[X], F'' = F[X'+ω]; double primes denote the objects of X'+ω. 𝒬 is the intersection of the events named in Steps 1–5; each depends only on (X,X') and not on ω.

*Step 0.* sup_{B(0,r/2)}|F[X]*−F[X']*| ≤ δ^{10}/2, outside probability Ce^{−r²/10} (Lemma 2; the factor 1/2 is harmless). Then by (5.0) **|F*−F''*| ≤ δ^{10} on B(0,r/2)**.  (5.1)

*Step 1: s'' = s on B(0,r/4).* Call (μ,k) *strongly good* for a field if, with s = 2^k, max_{B(μ,10s)}|F^{(μ,k)}*| ≤ e^{βs²}−1, Y_μ ≤ e^{βs²}−1 and max_{B(μ+q,ηs)}|F^{(μ,k)}*| ≥ 1/3 for the q in (G2). Then (μ,k) is good for the field and for all its shifts by ω, ‖ω‖ ≤ 1/6 (k ≥ k_0). We have P((μ,k) not strongly good) ≤ Ce^{−c4^k}. For the first two conditions this is in the proof of Lemma 4. For the third, by the same proof it is enough to show P(max_{B(0,ηs)}|F*| < 1/2) ≤ Ce^{−cs²}. Take m ≥ cs² points x_i ∈ B(0,ηs) with mutual distances ≥ D, D a constant so large that the covariance matrix of (F*(x_i)) (entries of modulus e^{−|x_i−x_j|²/2}) differs from I by a matrix of norm ≤ 1/2. The density of (F*(x_i))_i is ≤ (2/π)^m, so P(|F*(x_i)| < 1/2 ∀i) ≤ 2^{−m}.
 (1a) Let |μ| ≤ r/3 and 2^k ≤ r/40. Then the labels which determine whether (μ,k) is bad are in B(0,r), so they are the same for X and X'. By (5.0) the status of (μ,k) can differ for X and X'+ω only if one of the at most C maxima M in (G1)–(G3), computed from X, satisfies |M−e^{±Tβ4^k}| ≤ δ^{10}/2, T = T_{μ,k}. T is independent of W and uniform on [1,2], and |d/dT e^{±Tβ4^k}| ≥ β4^ke^{−2β4^k} ≥ ce^{−r²/3000}. So the probability is ≤ Ce^{−r²/16+r²/3000}, and the sum over the ≤ Cr²log r pairs (μ,k) is ≤ Ce^{−cr²}. We exclude this event.
 (1b) Let |μ| ≤ r/3, 2^k > r/40. All these pairs are strongly good for X and X', outside probability Cr²Σe^{−c4^k} ≤ Ce^{−cr²}.
 (1c) Let |μ| > r/3. All (μ,k) with 2^k > |μ|/800 are strongly good for X and X', outside probability Σ_{|μ|>r/3}Ce^{−c|μ|²} ≤ Ce^{−cr²}.
 By (1a), (1b), b'' = b on B(0,r/3). By (1c), b(μ), b''(μ) ≤ |μ|/800 for |μ| > r/3. If |λ| ≤ r/4 < r/3 < |μ|, then |λ−μ| ≥ |μ|/4 and 2b(μ)−|λ−μ|/100 ≤ 0. So such μ do not contribute to s(λ), s''(λ), and s'' = s on B(0,r/4).
 (1d) By (3.2), s ≤ r/100 on B(0,r/4) outside probability Cr²e^{−cr⁴}, and s ≤ S on B(0,30S) outside probability CS²e^{−cS⁴} ≤ Ce^{−cr}.

*Step 2: N''∩B(0,30S) = N∩B(0,30S).* By Lemma 5 for X and the CS² starting points in B(0,30S), outside probability CS²e^{−cr} no decreasing path (for X) from B(0,30S) leaves B(0,r/5). At every site λ ∈ B(0,r/5) the graphs of X and of X'+ω have the same neighbours, because neighbours are within 1.02s(λ) ≤ r/90 of λ and s'' = s in B(0,r/4). Also U'' = U in B(0,r). So the recursion that decides whether a site of B(0,30S) belongs to the net uses the same finite graph and the same labels for both fields.

*Step 3: the cells agree near 0.* Let ν ∈ N∩B(0,12S). V(ν) is the intersection W_ν of the half-planes {|z−ν| ≤ |z−μ|}, μ ∈ N∩B(0,30S): if W_ν were larger than V(ν), then by convexity there would be a point z ∈ W_ν∖V(ν) with |z−ν| ≤ 1.06s(ν), and a μ ∈ N with |z−μ| < |z−ν|, so |μ| ≤ |ν|+2.12s(ν) < 30S, a contradiction. The same holds for N'' (X'+ω ∈ Ω_0). So V''(ν) = V(ν) for these ν.
Let 0 ∈ P_ν. Then |ν| ≤ 1.1s(ν) and s(ν) ≤ 1.02s(0) ≤ 1.02S. The value z(0) is determined by: the g's of the sides of P_ν (they decide to which cell P_κ the point 0 is assigned; κ = ν or κ is a neighbour of ν); the g's of the sides of P_κ and of the neighbours of P_κ (they determine A_κ); and the zeros of F in P_κ. All these cells are within three neighbour steps from P_ν. By (3.7) their centres are in B(0,9S) and the cells are in B(0,12S).

*Step 4: the g's agree.* Let 𝓛_S be the set of the ≤ CS⁴ lines τ+bis(ν,ν'), ν ≠ ν' ∈ Λ∩B(0,30S), and 𝒱_S the set of the ≤ CS⁸ intersection points of two of them. These sets are deterministic; all sides of the cells of Step 3 lie on lines of 𝓛_S and all their vertices are in 𝒱_S. Let
 L := sup_{|z|≤22S}sup_{|w|≤1}(|F_z(w)|+|F_z'(w)|+|F_z''(w)|) (derivatives in w).
By Cauchy's estimates L ≤ C sup_{B(0,25S)}|F*|, so 𝔼L² ≤ CS² (as in Lemma 2) and P(L > δ^{−1/8}) ≤ CS²δ^{1/4}. Consider the events
 (A) L ≤ δ^{−1/8}; (B) |F*| ≥ δ on ℓ∩B(0,20S) for all ℓ ∈ 𝓛_S; (C) dist(arg G(a),2πℤ) ≥ δ for all a ∈ 𝒱_S∩B(0,20S).
P((C) fails) ≤ CS⁸δ, because arg F(a) is uniform for fixed a (and a ∉ Λ). For (B): if (A) holds, then |F*| is Lipschitz with constant ≤ Cδ^{−1/8} on B(0,20S). If |F*(z)| < δ at some z ∈ ℓ∩B(0,20S), then |F*(x)| ≤ Cδ^{7/8} at the nearest point x of a fixed δ-net of this chord. The net has CS/δ points, so the probability is ≤ CS⁴·(CS/δ)·Cδ^{7/4} = CS⁵δ^{3/4}.
On (A)–(C) and (5.1): on each side I we have |F''/F−1| = |F''*−F*|/|F*| ≤ δ⁹. So F'' has no zero on I, and |φ_{F''}(I)−φ_F(I)| = (1/2π)|∫_Id arg(F''/F)| ≤ δ⁹ (σ cancels). At a vertex a, arg G''(a)−arg G(a) = arg(F''/F)(a) is ≤ 2δ⁹ in absolute value mod 2π, and by (C) the cut is not crossed. So |H''(a)−H(a)| ≤ δ⁹. Hence |g''−g| ≤ 3δ⁹ < 1, and g'' = g as both are integers. So the point 0 is assigned to the same cell P_κ and A''_κ = A_κ.

*Step 5: the zeros.* Consider the events
 (D) every zero z ∈ B(0,20S) of F has |DF*|(z) ≥ δ^{1/2}; (E) any two distinct zeros z, w ∈ B(0,20S) of F have |Re(z−w)| ≥ 4δ³.
*Probability of (D).* If (A) holds and (D) fails at z, then at the nearest point x of the net δ(ℤ+iℤ) we have |F*(x)| ≤ Cδ^{7/8} and |DF*|(x) ≤ δ^{1/2}+Cδ^{7/8} ≤ 2δ^{1/2}. For fixed x this has probability ≤ Cδ^{7/4}·δ. There are CS²δ^{−2} points x. Total ≤ CS²δ^{3/4}.
*Consequence.* Let (A), (D) hold and F(z) = 0, |z| ≤ 20S. By Taylor's formula |F_z(w)| ≥ |w|δ^{1/2}−|w|²δ^{−1/8} ≥ |w|δ^{1/2}/2 for |w| ≤ δ^{5/8}/2. So z is a simple zero, and other zeros have distance > δ^{5/8}/2 from z.
*Probability of (E).* If (A), (D) hold and (E) fails for z, w, let x, y be the nearest points of the net δ³(ℤ+iℤ). Then |F*(x)|, |F*(y)| ≤ Cδ^{23/8}, |Re(x−y)| ≤ 6δ³ and |x−y| ≥ δ^{5/8}/3. The number of such pairs is ≤ CS²δ^{−6}·CSδ^{−3}. The joint density of (F*(x),F*(y)) is at most π^{−2}(1−e^{−|x−y|²})^{−1} ≤ Cδ^{−5/4}. So the probability is ≤ CS³δ^{−9}·Cδ^{−5/4}·Cδ^{23/2} = CS³δ^{5/4}.
*Conclusion.* On (5.1), (A), (B), (D), (E) let z be a zero of F in the cell P_κ. On |w| = δ³, |F*(z+w)| ≥ δ^{7/2}/4 > δ^{10}, so by Rouché's theorem F'' has exactly one zero z'' in B(z,δ³). In B(z,δ³) we have |F*| ≤ Cδ^{3−1/8} < δ, so by (B) this disc does not meet ∂P_κ, and z'' ∈ P_κ. By (B) and Rouché on ∂P_κ, F and F'' have the same number of zeros in P_κ. By (E) the discs are disjoint and z ↦ z'' preserves the order of the real parts. As A_κ = A''_κ, z''(0) = (z(0))''. All exceptional probabilities are ≤ Ce^{−cr}. ∎

*Remark (used in Section 4).* The estimates for (A), (D), (E) with S fixed and δ → 0 show that a.s. all zeros of F are simple and have distinct real parts.

*Remark (where the rate comes from).* Only Lemma 5 and the bound s ≤ S give e^{−cr}; every other step fails with probability ≤ Ce^{−cr²}. With the cruder estimate "s ≤ r^{1/5} on B(0,r) and a chain of r^{4/5} steps" in place of Lemma 5 one gets the original rate e^{−cr^{4/5}}.

## 6. Proof of P2 (new and old form)

Only (b) and (c) are used. *(i)* Let A be finite, B ⊂ Λ finite or infinite, d = dist(A,B). For d < 4 the bound is trivial. Let d ≥ 4 and let Y be an independent copy of X. Let X¹ = X on 𝒩 := {μ : dist(μ,A) ≤ d/2}, X¹ = Y elsewhere, and X² = Y on 𝒩, X² = X elsewhere. X¹ and X² are independent and both have the law of X.
X and X¹ agree on B(λ,d/2) for λ ∈ A. By (c), applied to X and to X¹ with r = d/2, |ξ_λ[X]−ξ_λ[X¹]| ≤ 2e^{−cd²} outside probability Ce^{−cd}. So 𝔼|φ(ξ_A)−φ(ξ_A[X¹])| ≤ C|A|e^{−cd}.
For λ ∈ B let D_λ = dist(λ,A) ≥ d. X and X² agree on B(λ,D_λ/2−) because 𝒩 has distance ≥ D_λ−d/2 ≥ D_λ/2 from λ. By (c) with r = D_λ/2−1 ≥ 1, |ξ_λ[X]−ξ_λ[X²]| ≤ 2e^{−cd²} outside probability Ce^{−cD_λ}. The sum of these probabilities is ≤ Σ_{a∈A}Σ_{|λ−a|≥d}Ce^{−c|λ−a|} ≤ C|A|e^{−cd}. So 𝔼|ψ(ξ_B)−ψ(ξ_B[X²])| ≤ C|A|e^{−cd}.
As φ(ξ_A[X¹]) and ψ(ξ_B[X²]) are independent with the same laws as φ(ξ_A), ψ(ξ_B), and |φ|,|ψ| ≤ 1, |cov(φ(ξ_A),ψ(ξ_B))| ≤ 2𝔼|φ(ξ_A)−φ(ξ_A[X¹])|+2𝔼|ψ(ξ_B)−ψ(ξ_B[X²])| ≤ **C|A|e^{−cd}**. ∎(i)

*(ii)* Let d = |λ−μ| ≥ √π, M = d^{1/4} ≥ 1, and t_M(x) = max(−M,min(M,x)). Let x ∈ {Re ξ_λ,Im ξ_λ}, y ∈ {Re ξ_μ,Im ξ_μ}. t_M(·)/M is 1-Lipschitz with values in [−1,1]. So by (i) |cov(t_M(x),t_M(y))| ≤ CM²e^{−cd}. By Cauchy–Schwarz and (b), |cov(x,y)−cov(t_M(x),t_M(y))| ≤ C(𝔼|ξ_0|²1_{|ξ_0|>M})^{1/2}(𝔼|ξ_0|²)^{1/2} ≤ Ce^{−cM⁴} = Ce^{−cd}. Both quantities in (ii) are combinations of four such covariances. So they are ≤ **Ce^{−c|λ−μ|}**. ∎

## 7. P3' and P3

### 7.1. P3' (fluctuations of the number of points)

**Claim.** For R ≥ 1: P(|N(R)−R²| > s) ≤ Ce^{−cs³/R²} for CR ≤ s ≤ R², and P(|N(R)−R²| > s) ≤ Ce^{−cs²} for s ≥ R².

*Proof.* *Range CR ≤ s ≤ R².* If exactly one of λ, λ+ξ_λ is in B(0,R), then ||λ|−R| ≤ |ξ_λ| ≤ 4.6s(λ) by (4.3). As |#(Λ∩B(0,R))−R²| ≤ CR, |N(R)−R²| ≤ CR+#{λ : ||λ|−R| ≤ 4.6s(λ)}. The λ with s(λ) = s_0 contribute at most CR. If s(λ) > s_0, there is a bad pair (μ,k) with s(λ) = 2^{k+1}−|λ−μ|/100, so |λ−μ| < 200·2^k and ||μ|−R| ≤ 210·2^k. Let 𝒥_R be the set of all bad pairs with ||μ|−R| ≤ 210·2^k. It is a.s. finite, because Σ_kΣ_{μ}p_k over ||μ|−R| ≤ 210·2^k converges.
As in Lemma 5 choose 𝒥' ⊂ 𝒥_R such that the discs B_{μ,k} = B(μ,203·2^k), (μ,k) ∈ 𝒥', are disjoint and the discs B(μ,609·2^k), (μ,k) ∈ 𝒥', cover all the B_{μ,k}, (μ,k) ∈ 𝒥_R. Then |N(R)−R²| ≤ C_9R+C_8Σ_{𝒥'}4^k.
Let s ≥ 2C_9R and |N(R)−R²| > s. Then Σ_{𝒥'}4^k ≥ c_8s with c_8 = 1/(2C_8). Let N_k be the number of pairs of 𝒥' at level k. Their discs are disjoint and lie in an annulus of area ≤ C2^k(R+2^k), so N_k ≤ C_{10}(R+2^k)/2^k. Choose the integer k_* with 2^{k_*} ≤ c's/R < 2^{k_*+1}. As s ≤ R², 2^{k_*} ≤ R, and Σ_{k<k_*}N_k4^k ≤ 2C_{10}RΣ_{k<k_*}2^k ≤ 2C_{10}c's ≤ c_8s/2 if c' is small. So Σ_{k≥k_*}N_k4^k ≥ c_8s/2 and **Σ_{𝒥'}16^k ≥ 4^{k_*}c_8s/2 ≥ c_{11}s³/R²**.
For disjoint discs B_{μ,k} the events "(μ,k) is bad" are independent. So by Lemma 4
 P(|N(R)−R²| > s) ≤ Σ_{𝒥'}Πp_k·1{Σ16^k ≥ c_{11}s³/R²} ≤ e^{−(c_1/2)c_{11}s³/R²}Π_{k≥k_0}(1+C_1e^{−(c_1/2)16^k})^{C2^k(R+2^k)} ≤ exp(−c_{12}s³/R²+C_{13}R).
If s ≥ C_{14}R, then s³/R² ≥ C_{14}³R, and for large C_{14} the last term is ≤ (c_{12}/2)s³/R².
*Range s ≥ R².* N(R) ≥ 0 excludes N(R)−R² < −s. If N(R) > R²+s then, since a disc B(0,ρ) contains at most (ρ+1.26)² points of Λ, some λ with |λ| ≥ ρ := √(R²+s)−1.26 has |λ+ξ_λ| ≤ R. √(R²+s)−R ≥ √s/(1+√2). So |ξ_λ| ≥ |λ|−R ≥ c(|λ|+√s) for s ≥ C, and by (b) the probability is ≤ Σ_{|λ|≥ρ}Ce^{−c(|λ|+√s)⁴} ≤ Ce^{−cs²}. ∎

*Remark.* The proof uses only (4.3) and the independence of bad pairs with disjoint discs. It shows the mechanism of the JLM exponents 3α−2 (1 ≤ α ≤ 2) and 2α (α ≥ 2): about R/a bad discs of radius a along the circle, each at the price e^{−ca⁴}, with (R/a)a² = s. The range ½ < α < 1 (moderate deviations below the scale CR) is not covered.

### 7.2. P3 (mixing in total variation), new form

**Claim.** The field ξ constructed above satisfies ‖P_{(ξ_A,ξ_B)}−P_{ξ_A}⊗P_{ξ_B}‖_TV ≤ C(|A|+|B|)e^{−cd} for all finite non-empty A, B with d = dist(A,B) ≥ 1.

**Setting.** Let J = A∪B, M = |J|. We may assume d ≥ d_0 and M ≤ e^{c_2d}, c_2 small; otherwise the bound is trivial. Put r = d/3, δ = e^{−r²/160} = e^{−d²/1440}, N_A = {μ : dist(μ,A) ≤ r}, N_B similarly. N_A∩N_B = ∅. z_J[X] := (z(λ)[X])_{λ∈J}. Let Y, Y' be independent copies of X (all independent), and let
 X^A = X on N_A, X^A = Y elsewhere; X^B = X on N_B, X^B = Y' elsewhere.
X^A and X^B are independent and have the law of X. So P_{ξ_A}⊗P_{ξ_B} is the law of (ξ_A[X^A],ξ_B[X^B]), and it is enough to compare the laws of z_J[X] and (z_A[X^A],z_B[X^B]).

**Conditioned fields.** Let z = (z_λ)_{λ∈J} have distinct entries. Let Π_zW̃ = Σ_λa_λκ_{z_λ} be the orthogonal projection of the white noise W̃ onto span{κ_{z_λ}} ⊂ L²(ℂ), and X^{|z} := X−Π_zW̃. Then X^{|z} is independent of Π_zW̃, and F[X^{|z}](z_λ) = 0 for λ ∈ J. Let K(z) = (K_{λμ}), K_{λμ} = 𝔼F*(z_λ)\overline{F*(z_μ)} = ∫\overline{κ_{z_λ}}κ_{z_μ}dm. |K_{λμ}| = e^{−|z_λ−z_μ|²/2}, det K(z) > 0, and a = K(z)^{−1}(F*(z_λ))_λ, ‖Π_zW̃‖² = ⟨K(z)a,a⟩.

**Lemma 7 (Kac–Rice formula with marks).** For measurable Θ ≥ 0 on ℂ^J×{label fields},
 𝔼Σ_zΘ(z,X) = ∫_{ℂ^J}π^{−M}(det K(z))^{−1}𝔼[Π_{λ∈J}|DF[X^{|z}]*|²(z_λ)·Θ(z,X^{|z})]dm(z),
where the sum is over all J-tuples z of distinct zeros of F[X].

*Proof.* It suffices to take Θ supported in z ∈ D, D a small polydisc about a point z⁰ with distinct entries. Put X⁰ = X^{|z⁰} and v = (F[X](z⁰_λ))_λ. v is independent of X⁰ and has a density p_0. F[X] = F[X⁰]+Σv_λℓ_λ with ℓ_λ in the span of the functions e^{z\overline{z⁰_μ}}, ℓ_λ(z⁰_μ) = δ_{λμ}. For z ∈ D the matrix ℓ(z) = (ℓ_λ(z_μ)) is invertible (D small). So given X⁰, all z_μ are zeros of F[X] iff v = V(z) := −ℓ(z)^{−1}(F[X⁰](z_μ))_μ, and V is holomorphic on D.
Differentiating F[X⁰](z_μ)+ΣV_λ(z)ℓ_λ(z_μ) = 0 we get ∂V = −ℓ(z)^{−1}diag(F_{(z)}'(z_μ)), F_{(z)} := F[X⁰]+ΣV_λ(z)ℓ_λ. By the area formula for V, 𝔼Σ_zΘ(z,X) = ∫_D𝔼[Θ(z,X)p_0(V(z))|det ℓ(z)|^{−2}Π|F_{(z)}'(z_μ)|²]dm(z), with v = V(z) inserted in X. On the other hand, for fixed z ∈ D and bounded continuous cylinder functions Θ̃ of X, the change of variables y = F[X⁰](z)+ℓ(z)v in 𝔼[Θ̃(X)h(F(z))] and Gaussian regression
give two continuous densities in y, whose equality at y = 0 reads p_{F(z)}(0)𝔼Θ̃(X^{|z}) = 𝔼[Θ̃(X)|_{v=V(z)}p_0(V(z))|det ℓ(z)|^{−2}]. By a monotone class argument this holds for all measurable Θ̃ ≥ 0. Finally p_{F(z)}(0) = π^{−M}(det K(z))^{−1}Πe^{−|z_λ|²} and |F'(z_λ)|² = e^{|z_λ|²}|DF*|²(z_λ) at a zero. ∎

**Regular fields.** 𝒬_r of Proposition 6 is a set of pairs of configurations, and the implication in Proposition 6 is deterministic. Let 𝒬^A(X,X^A) be the event that (θ_λX,θ_λX^A) ∈ 𝒬_r for all λ ∈ A, and 𝒬^B similarly. Let F^{out,A}[X] be the sum of the terms of (1.1) with μ ∉ N_A. Let ℛ be the set of label fields X with
 (R1) P(𝒬^A(X,X^A)∩𝒬^B(X,X^B) | X) ≥ 1−e^{−c_6d};
 (R2) |z(λ)−λ| ≤ d/100 and |DF*|(z(λ)) ≥ δ^{1/2} for λ ∈ J, and ‖K(z_J[X])^{−1}‖ ≤ δ^{−3};
 (R3) |F^{out,A}[X]*| ≤ e^{−0.04d²} on B(λ,d/50) for λ ∈ A, and the same for B; (R4) X ∈ Ω_0.

**Lemma 8.** P(X ∉ ℛ) ≤ CMe^{−cd}.

*Proof.* (R1): the expected conditional probability of the complement is ≤ CMe^{−cd/3} by Proposition 6; use Markov's inequality with a small c_6. (R3): on B(λ,d/50+1) the variance of F^{out,A}* is ≤ e^{−(0.31d)²}, so, as in Lemma 2, the probability that it fails is ≤ CMd²e^{−0.096d²+0.08d²}. (R2): the first condition fails with probability ≤ CMe^{−cd⁴} by (b), the second with probability ≤ CMd^Cδ^{1/4} (as for (A), (D) in Section 5, with d in place of S).
For the third condition choose for each λ ∈ J a site λ* ∈ Λ∖J with d/10 ≤ |λ−λ*| ≤ C(√M+d); this is possible because J has only M points. Outside probability CMe^{−cd²} we have |ξ_{λ*}| ≤ d/100 and |F*(z)| ≤ d(1+|z−λ|)^{1/4} for all z ∈ ℂ, λ ∈ J (Gaussian tails of sup over unit discs, see (ii) in the proof of Lemma 4, and Σ_x e^{−cd²(1+|x|)^{1/2}} ≤ Ce^{−cd²}). Write z_λ = z(λ). The function
 **h_λ(z) = F(z)(z_λ−z_{λ*})/((z−z_λ)(z−z_{λ*}))**
is entire, h_λ(z_λ) = F'(z_λ), and it vanishes at z_μ for all μ ∈ J∖{λ}: these are zeros of F different from z_λ and from z_{λ*} (λ* ∉ J). Moreover ‖h_λ‖² := π^{−1}∫|h_λ*|²dm ≤ (M+d)^C: in the unit discs about z_λ and z_{λ*} (whose distance is ≥ 2) use the maximum principle for F_{z_λ}(w)/w and F_{z_{λ*}}(w)/w; elsewhere the integrand is ≤ d²(1+|z−λ|)^{1/2}|z_λ−z_{λ*}|²|z−z_λ|^{−2}|z−z_{λ*}|^{−2}, which is integrable at infinity.
In the Fock space h*(w) = ⟨h,k_w⟩ with k_w(z) = e^{zw̄−|w|²/2}. For a ∈ ℂ^J, ‖Σa_μk_{z_μ}‖² = ⟨Ka,a⟩ and ⟨h_λ,Σa_μk_{z_μ}⟩ = ā_λh_λ*(z_λ). So |a_λ|δ^{1/2} ≤ ‖h_λ‖⟨Ka,a⟩^{1/2}, and |a|² ≤ δ^{−1}M(M+d)^C⟨Ka,a⟩ ≤ δ^{−3}⟨Ka,a⟩. ∎

(The restriction |A|+|B| ≤ max(2,c_1d) of the old form is not needed because F itself provides the interpolating functions h_λ.) For the principal submatrices K_A, K_B of K = K(z) the same bound ‖K_A^{−1}‖, ‖K_B^{−1}‖ ≤ δ^{−3} follows.

**Comparison for fixed z.** Fix z (outside a null set) and realize X = X^{|z}+Π_zW̃, Y, Y'. Suppose X^{|z} ∈ ℛ and z_J[X^{|z}] = z. Let H^A = X^{|z} on N_A, H^A = Y elsewhere (this is (X^{|z})^A). Then
 (X^A)^{|z_A} = X^A−Π_{z_A}W̃^A = H^A+ω^A, ω^A := Π_zW̃−Π_{z_A}W̃^A on the cells of N_A, ω^A := −Π_{z_A}W̃^A on the other cells.  (7.1)
Let 𝒟 be the event that (D1) ‖Π_zW̃‖² ≤ Md²; (D2) |F^{out,A}[Y]*| ≤ e^{−0.04d²} on B(λ,d/50), λ ∈ A; (D3) 𝒬^A(X^{|z},H^A) holds; (D4) (X^A)^{|z_A} ∈ Ω_0; and that the same holds for B, with Y' and H^B. Π_zW̃, Y, Y' are independent of X^{|z}. So for X^{|z} ∈ ℛ
 **P(𝒟^c | X^{|z}) ≤ e^{−c_6d}+CMe^{−cd²}**  (7.2)
by (R1) for (D3), by the proof of (R3) for (D2), by ‖Π_zW̃‖² = sum of M independent squares |ζ|² for (D1) (P ≤ 2^Me^{−Md²/2}), while (D4) holds a.s. for a.e. z: apply Lemma 7 to X^A, the index set A and Θ = 1{X ∉ Ω_0}, and note that Π|DF[(X^A)^{|z_A}]*|²(z_λ) > 0 a.s.

*On 𝒟, ‖ω^A‖ ≤ e^{−0.02d²} ≤ δ^{10}/2.* Proof: |a|² ≤ ‖K^{−1}‖‖Π_zW̃‖² ≤ δ^{−3}Md². For λ ∈ A put v_λ = F[X]*(z_λ), v^A_λ = F[X^A]*(z_λ). As X = X^A on N_A, v_λ−v^A_λ = F^{out,A}[X^{|z}]*(z_λ)+∫_{out}\overline{κ_{z_λ}}Π_zW̃ dm−F^{out,A}[Y]*(z_λ). ‖κ_{z_λ}1_{out}‖ ≤ e^{−0.048d²}, because |z_λ−λ| ≤ d/100. So |v_λ−v_λ^A| ≤ 2e^{−0.04d²}+e^{−0.048d²}√M d ≤ e^{−0.039d²}. The entries of K_{AB} are ≤ e^{−(0.98d)²/2} ≤ e^{−0.48d²}.
With Π_{z_A}W̃^A = Σ_{λ∈A}a^A_λκ_{z_λ}, a^A = K_A^{−1}v^A, and K_Aa_A+K_{AB}a_B = v_A we get |a_A−a^A| = |K_A^{−1}(v_A−v^A−K_{AB}a_B)| ≤ δ^{−3}(√M e^{−0.039d²}+Me^{−0.48d²}|a|) ≤ e^{−0.03d²}, as δ^{−3} = e^{d²/480}. On the cells of N_A, ω^A = Σ_{λ∈A}(a_λ−a^A_λ)κ_{z_λ}+Σ_{λ∈B}a_λκ_{z_λ}, and there ‖κ_{z_λ}1_{N_A}‖ ≤ e^{−0.2d²} for λ ∈ B. On the other cells ω^A = −Σ_{λ∈A}a^A_λκ_{z_λ} with ‖κ_{z_λ}1_{out}‖ ≤ e^{−0.048d²}. Since |a|, |a^A| ≤ δ^{−2}Md and M ≤ e^{c_2d}, the claim follows. □

*Consequences on 𝒟 (with X^{|z} ∈ ℛ, z_J[X^{|z}] = z).* (1) By Proposition 6 centred at λ ∈ A (with X^{|z}, H^A, ω^A for X, X', ω), F[(X^A)^{|z_A}] has exactly one zero in B(z_λ,δ³), and it is z(λ)[(X^A)^{|z_A}]. But z_λ is a zero of F[(X^A)^{|z_A}]. **So z(λ)[(X^A)^{|z_A}] = z_λ exactly**, for all λ ∈ A. The same holds for B.
(2) On B(z_λ,1), λ ∈ A, |F[(X^A)^{|z_A}]*−F[X^{|z}]*| ≤ 2e^{−0.04d²}+‖ω^A‖ ≤ 2e^{−0.02d²} by (R3), (D2), (5.0). With |DF[X^{|z}]*|(z_λ) ≥ δ^{1/2} we get |DF[X^{|z}]*|(z_λ) ≤ (1+e^{−0.01d²})|DF[(X^A)^{|z_A}]*|(z_λ). The same for B. The product over J gives a factor ≤ (1+e^{−0.01d²})^{2M} ≤ 1+e^{−0.005d²}.
(3) det K = det K_A det K_B det(I−E), E = K_B^{−1}K_{BA}K_A^{−1}K_{AB}, ‖E‖ ≤ δ^{−6}M²e^{−0.96d²} ≤ e^{−0.9d²}. So (det K)^{−1} ≤ (1+e^{−0.5d²})(det K_A)^{−1}(det K_B)^{−1}.

**Conclusion.** Let ϑ : ℂ^J → [0,1] be measurable. By Lemma 7 with Θ(z,X) = ϑ(z)1{z_J[X] = z}1_ℛ(X),
 𝔼[ϑ(z_J[X])1_ℛ(X)] = ∫π^{−M}(det K(z))^{−1}ϑ(z)𝔼[Π_J|DF[X^{|z}]*|²(z_λ)1{z_J[X^{|z}] = z}1_ℛ(X^{|z})(1_𝒟+1_{𝒟^c})]dm(z).
By (7.2) the part with 1_{𝒟^c} is at most (e^{−c_6d}+CMe^{−cd²})·P(X ∈ ℛ). By (1)–(3) the part with 1_𝒟 is at most
 (1+2e^{−0.005d²})∫π^{−M}(det K_A det K_B)^{−1}ϑ(z)𝔼[Π_{λ∈A}|DF[(X^A)^{|z_A}]*|²(z_λ)1{z_A[(X^A)^{|z_A}] = z_A}·Π_{λ∈B}|DF[(X^B)^{|z_B}]*|²(z_λ)1{z_B[(X^B)^{|z_B}] = z_B}]dm(z),
and this integral is 𝔼ϑ(z_A[X^A],z_B[X^B]), by Lemma 7 for the independent fields X^A (index set A) and X^B (index set B). With Lemma 8,
 𝔼ϑ(z_J[X]) ≤ 𝔼ϑ(z_A[X^A],z_B[X^B])+CMe^{−cd}.
Apply this to ϑ and to 1−ϑ. **So the total variation distance is ≤ C(|A|+|B|)e^{−cd}.** ∎

*Consequence.* |cov(φ(ξ_A),ψ(ξ_B))| ≤ C(|A|+|B|)e^{−cd} for all Borel φ, ψ with values in [−1,1].

*Remark (mixing of 𝒵 itself; not a claim of the brief).* Let U, V ⊂ ℂ be bounded Borel sets with distance D ≥ 1, and let U₊, V₊ be their 1-neighbourhoods. Then ‖P_{(𝒵∩U,𝒵∩V)}−P_{𝒵∩U}⊗P_{𝒵∩V}‖_TV ≤ C(m(U₊)+m(V₊))e^{−cD}. Indeed let A = {λ : dist(λ,U) ≤ D/4} and B = {λ : dist(λ,V) ≤ D/4}. Then dist(A,B) ≥ D/2, |A| ≤ C(1+D)²m(U₊),
and 𝒵∩U = {λ+ξ_λ : λ ∈ A}∩U unless |ξ_λ| ≥ dist(λ,U) for some λ ∉ A, which by (b) has probability ≤ C(1+D)²m(U₊)e^{−cD⁴}. The same holds for V. For D ≥ D_0 apply P3; for D < D_0 the bound is trivial, because m(U₊) ≥ π if U ≠ ∅.

## 8. P4 (does it answer the question, and is it new?)

### 8.1. The question

* Nazarov–Sodin, ICM 2010 (arXiv:1003.4237v1), Section 2.1, after Theorem 2.1: "It would be interesting to find a version of Theorem 2.1 with weakly correlated perturbations ξ_{k,l} at large distances. This could shed some light to the reasons hidden behind the Jancovici-Lebowitz-Manificat Law." "Weakly correlated" is not quantified there.
* Same paper, Section 1.4.2: "we do not know how to represent random complex zeroes as independent, or weakly correlated, Gaussian perturbations of the lattice points, so we cannot use the heuristics given above."
* Sodin–Tsirelson II (arXiv:math/0309449), introduction: "the main theorem gives no information about correlations between ξ_{k,l} [...] Probably, ξ_{k,l} can be chosen as to be nearly independent on large distances." They also ask for an explicit matching.

**Verdict.** *Section 2.1 and Sodin–Tsirelson II: answered in full,* with the natural quantifications (exponentially small covariances of Lipschitz functionals, exponentially small mixing in total variation for finite sets, exponentially local coding by i.i.d. labels). In addition the tail in Theorem 2.1 is improved from e^{−cR⁴/log R} to e^{−cR⁴}, which is optimal because P(|ξ_0| > R) ≥ P(no zeros in B(0,R)) ≥ e^{−CR⁴}. This is the other question of the same paragraph, for 𝒵 (not for the i.i.d. perturbations 𝒮 and not for the Ginibre process).
*Section 1.4.2: answered in part.* The perturbations are weakly correlated, but they are not Gaussian and they are not close to independent at short distances. One should not say that the heuristic of Section 1.4.1 applies as it stands: with independent perturbations and the tail exponent ν = 4 of ξ it would give the wrong exponents 5α−4 (1 ≤ α ≤ 2) and 3α (α ≥ 2). What replaces it is the cluster structure: displacements of size a come in clusters of about a² sites which cost e^{−ca⁴} together. P3' makes this precise and gives the upper bounds of the JLM law with the right exponents 3α−2 and 2α for α ≥ 1. Not derived here from the structure: the lower bounds, and the range ½ < α < 1.

### 8.2. The literature

*In print, implies part of P1.* Z. He, *Signed flux and invariant matchings at the scale of holes*, unrefereed preprint of 15 December 2026, DOI 10.5281/zenodo.25225186, Theorem 1.1: there is an invariant perfect matching of ℤ² to the (rescaled) zeros of the GEF, and one for the Ginibre process, with P(|M(0)| ≥ r) ≤ Ce^{−cr⁴}. **So P1 (a) (as an invariant law) with (b) is in print and must be credited; it should not be claimed as new.**
That matching is obtained from Hall's theorem, averaging over translations and a weak limit. The preprint says "Our conclusions concern invariant joint laws" and contains nothing on codings, factors or correlations. Common ground with the proof above: exact fluxes with bounds εs² at scale s and transport between neighbouring cells. Not there: the equivariant function F/σ, the integer flow, the net, (c), P2, P3, P3'.

*To be checked before publication.* G. Pete, joint work with Á. Timár, *Optimal factor matchings between point processes and ℤ^d*: a talk at the University of Washington on 26 October 2026. I found only title and date, no text and no abstract. According to the preprint above it announces a discrepancy criterion and optimal factor matchings for i.i.d. perturbed lattices. If it covers 𝒵, it would give (a), (b) as a factor of 𝒵 itself. I see no sign that it treats rates of locality or correlations.

*Related, does not contain the claims.*
- Sodin–Tsirelson II, Main Theorem: 𝔼e^{ε|ξ|²} < ∞. Nazarov–Sodin 2010, Theorem 2.1: tail e^{−cR⁴/log R}. Existence only (marriage lemma), no information on correlations.
- Nazarov–Sodin–Volberg 2007 (gradient flow): an explicit equivariant allocation of *area* with tail e^{−cR^{8/5}}; no lattice, no decay of correlations. 
- **P3' as an estimate is known.** Nazarov–Sodin–Volberg 2008 (arXiv:0707.3863), Theorem 1, states the JLM law for all α > ½ with R^{±ε} in the exponents, but the proof of the upper bound for 1 < α < 2 (Section 3.2 there) ends with P(|n(R)−R²| > R^α) < e^{−cR^{3α−2}}, without ε. According to the introduction there: the case α = 2 is due to Sodin–Tsirelson (part III), and Krishnapur proved the lower bound e^{−CR^{3α−2}} for 1 < α < 2 and, for α > 2, P(n(R) > R^α) = exp(−(α/2−1)(1+o(1))R^{2α}log R), which is sharper than P3' for s ≫ R². What P3' adds is the derivation from the displacement field, uniformly in s.
- Almost independence: Nazarov–Sodin 2010, Theorem 3.1 (F* on separated compact sets is a small perturbation of independent copies), and Nazarov–Sodin, arXiv:1005.4113, Theorems 1.2 and 1.4 (clustering of k-point functions, constants depending on k). These concern F* and 𝒵, not a displacement field. Neither is a bound in total variation.
- Elboim–Spinka–Yakir (arXiv:2506.16873): i.i.d. perturbed lattices, invariant matching at the hole probability, not a factor. Section 4.2: "We do not know whether the logarithmic correction can be removed for the GEF zeros". Spinka–Yakir (arXiv:2601.08983): factor matchings on non-amenable graphs.
- Holroyd–Pemantle–Peres–Schramm, Chatterjee–Peled–Peres–Romik, Timár (e.g. arXiv:2106.04524): Poisson processes or coin flips. No GEF, no decorrelation of the displacements.
- Lachièze-Rey–Yogeshwaran (arXiv:2402.13705, Theorem 2), Butez–Dallaporta–García-Zelada (arXiv:2404.09549), Huesmann–Leblé (arXiv:2404.18588), Dereudre–Flimmel–Huesmann–Leblé (arXiv:2405.19881): existence of invariant perturbed-lattice representations with finite moments, and hyperuniformity of perturbed lattices. No decay of correlations of the displacements.
- D. Flimmel (arXiv:2610.24650, October 2026): void probabilities of perturbed lattices *assuming* α-mixing displacements. It does not construct such fields for 𝒵. Its results use the coefficient α_{1,∞} (one site against an infinite set). P3 bounds α_{k,l}(r) by C(k+l)e^{−cr} for finite k, l only, so they do not apply to ξ directly.
- Borichev–Sodin (arXiv:2612.20299, December 2026): uses quotients of the type (canonical product)/σ for lattices with independent perturbations; no matching.

**Verdict on novelty.** (c), P2 and P3 (a displacement field for 𝒵 with any decorrelation at all): NEW AS FAR AS I CAN TELL. (a)+(b) as an invariant law: KNOWN (unrefereed preprint, a week old). P3': KNOWN as an estimate (see above); only its derivation from ξ is new.

*Searches.* arXiv listings up to 16 December 2026 for "Gaussian entire function", "perturbed lattice(s)", "invariant/factor matching(s)", "random complex zeroes/zeros"; eight web searches on matchings of 𝒵, mixing and total variation for 𝒵, hyperuniform transport to the lattice, finitary codings. The lists of works citing Sodin–Tsirelson II (44 works) and the ICM paper (48 works), and the lists since 2018 in a second database (16 and 22), were checked by title on 21 December 2026: the only item that bears on the claims is the preprint of 15 December 2026. *Limits:* citing works were judged by their titles, and the papers above were read only at the places quoted.

## 9. Checks, corrections, remarks

**Corrections to the statements.** None is needed for P1, P2, P3 in the new forms. In P3' "CR ≤ s" must be read with a sufficiently large absolute C. In P4 the wording should follow 8.1 (weakly correlated, not Gaussian) and 8.2 (credit for the tail).

**The claims are not trivial and not degenerate.** (i) Equality of densities is used: Lemma 1 fails for a lattice of another density, and then no shift-invariant bijection exists at all (mass transport). (ii) A small number variance of 𝒵 is needed: for two independent Poisson processes in the plane every invariant matching has a typical distance with infinite mean (Holroyd–Pemantle–Peres–Schramm, arXiv:0712.1867). In the proof this enters through Lemma 3 and through the locality of arg G. (iii) The factor |A|+|B| in P3 (or some growth in the sizes) cannot be dropped for fixed d: if the law of (ξ_A,ξ_B) is not exactly a product for one pair A, B at distance d, take the unions of n translates of A and of B which are far from each other. These give almost independent copies of the pair, so the total variation distance tends to 1 as n → ∞.

**Imported results.** Weierstrass σ-function: quasi-periodicity and Legendre's relation (classical; also checked numerically). Vitali's covering lemma, the exponential bound for the number of lattice animals, the area formula, Rouché's theorem. The Kac–Rice formula with marks is proved here (Lemma 7). No theorem from the recent literature is used in the proofs.

**Numerics (evidence only), `code_blind_A/`.** `check_equivariance.py`: (1.2) and G[θ_λX](z) = G[X](z+λ) hold with relative error ≤ 2·10^{−14} in 40 random samples.
`simulate_matching.py`: F from (1.1) with point-mass noise, a greedy net with *constant* separation s_0 (so the random scale is not tested), Voronoi cells, g, matching. Runs: s_0 = 7 (seed 0) and s_0 = 4.5 (seeds 1–8), 94 cells in total. The g's are integers up to 5·10^{−16}; (4.1) holds in all 94 cells;
|g| ≤ 3; a cell never has to send more than 30% of its lattice points. Locality for s_0 = 4.5: labels beyond r were resampled and z(λ), |λ| < 1.8, was compared. In the 6 seeds with complete cells near 0 (23 points) nothing changed for r = 14, 18, 22; for r = 8, 11 some of the points changed by O(1), as expected when r is about 2s_0; two seeds gave no data.
For s_0 = 7 (one seed) there were still changes at r = 13 and 16. The simulation cuts the kernel at distance 7 (neglected amplitude about 10^{−11}), so "nothing changed" means that the net and the noise near the cells were the same. These runs test the identities and the feasibility, not the rates.
