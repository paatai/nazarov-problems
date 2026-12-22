Curated by Paata Ivanisvili

# Hostile audit A of `union-two-spectra-2/constructor_A.md` (N132)

Audited file: `constructor_A.md`, md5 `0a53cba2602eeeda95ed7537b8cf1761`. Tuesday 22 December 2026, 08:01–08:34 PT. I did not open any `blind_*` file. (A search in the repository for two of the references below printed the name `blind_reconstruction_A.md` as a match, not its text.) Scripts with outputs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (no bounded clustering), (a), (b), (c) | **VALID** |
| Theorem 2 (dimension-free small-ball estimate) | **VALID**; the credit needs a fix (F1) |
| Theorem 3 (bounded digit sums, fixed level) | **VALID** |
| Theorem 4 (one sequence, all levels), Proposition 7 | **VALID** |
| Corollaries 5, 6 | **VALID** (F3 for the sheet text of Corollary 6) |
| Remark after Proposition 7 (Λ(p) property) | correct; a stronger statement holds (Section 6, S1) |
| Novelty | Theorem 1 and Theorems 3, 4, Proposition 7, Corollaries 5, 6: new as far as I can tell. Theorem 2: new as far as I can tell **with a power bound**; a weaker logarithmic bound follows in a few lines from the inequality of Carbery and Wright, and it is enough for the qualitative parts of Theorems 3 and 4. The analogue for Gaussian angles was stated in 2020 and restricted in 2021 to a bounded number of terms, because the proof had a gap (Section 4) |

No fatal or major error. The question of N132 for μ(E) ≤ 1/2 stays open, as the report says. **Status: partial.**

One of the questions that the report leaves open (Section 11, item 6: a fixed ratio Q and all levels m, for example Λ ⊂ Σ_{2,1}(10^j)) has a positive answer for sequences with N_j | N_{j+1}; proof in Section 6, S3. It is mine and has had no second check.

## 2. Required fixes (all minor)

**F1 (Section 12, item "Theorem 2"; credit).** The sentence "a uniform measure on a product of circles is not log-concave" is misleading: in the angles θ_j it is the uniform measure on the cube [0,1]^n, which is log-concave. What fails is that f is not a polynomial in the θ_j. Three facts are missing. Replace "a uniform measure on a product of
circles is not log-concave." by:
> in the angles θ_j the measure is log-concave, but f is not a polynomial of bounded degree. Approximation of e(kθ) by Taylor polynomials and the inequality of Carbery and Wright give P(|f| ≤ ε) ≤ C(log 1/ε)^{−c}, which is weaker than Theorem 2 but suffices for the qualitative parts of Theorems 3 and 4. For polynomials without negative exponents a bound of the same kind follows from the hypercontractive inequalities for Hardy spaces (Weissler 1980; Bayart 2002; Defant and Mastyło 2016). For trigonometric polynomials in Gaussian variables an analogue of Theorem 2 was stated by Zelenov (Izv. Irkutsk. Gos. Univ. Ser. Mat. 31 (2020), 78–95, Proposition 3); later he restricted it to sums with a bounded number of terms (ibid. 37 (2021), 77–92, Remarks 3 and 4), because the proof used Turán's lemma. For product measures with bounded densities on ℝⁿ see Kosov (arXiv:2608.03922, Corollary 3.4), with the largest leading coefficient in place of the L² norm.

**F2 (Theorem 1).** "finite graph" → "finite simple graph" (no loops: a loop would give the coefficient 2).

**F3 (sheet text, last sentence of (xi)).** The quantifiers are missing: the statement is for a fixed number n of digits and a fixed level. See Section 5.

**F4 (Corollary 5(i), optional remark).** The report treats anchorings only for the given pair (Λ_1, Λ_2). By (a) the same holds for every decomposition Λ = Λ′_1 ⊔ Λ′_2 with R(Λ′_i) ≤ R: an anchoring with multiplicity K gives clusters with R(C_α) ≤ R+2 and at most 2R+2K pairs per difference (proof of Theorem 1.3 of the paper), so A ≤ 5R+4K+2.

## 3. Line-by-line check

**Theorem 1.** (∗) with B = 1 needs only the ratio > 3. R(Λ_1) ≤ 1: the vector 1_a+1_b−1_c−1_e has entries in {−1,0,1}; if the edges share a vertex x, then x is a common neighbour of a ≠ c, and it is unique. (a): if both pairs of e = uv are internal, then a_e, r_u, r_v lie in one cluster, and for a given v this is the cluster of r_v; so at most R′ such edges at v and R′|V|/2 in all; external pairs are counted once per difference r_v. (b): pigeonhole, correct. (c): the difference r_v+s_l−s_j is nonzero, also for j = l. The bound in (a) is sharp for the incidence graphs: one cluster has R = q+1 = A, K = 0. Exact computations for q = 2, 3, 5 agree (`check_graphs.txt`).

**Lemma A.** Small t: E(Δ²) = 2, |Δ| ≤ 2(2D)^{1/2}, so E(Δ⁴) ≤ 16D; correct for t² ≤ 3/(4D). Large t: ‖u′‖ ≥ 2π, the spectrum of u′ is symmetric, so n ≤ 2D in (T1); v²−λ² has positive mean, at most 4D zeros; at most 6D+1 intervals; (T2) with L = |t|λ. The decay |t|^{−1/(2D)} is attained by u = (1−cos)^D. Compactness on the sphere and the combination with γ = 1/(8D): correct. (T1) agrees with [N93, Theorem 1.4] as quoted in the companion paper. (T3): h(1) = 0.9194.

**Lemmas A′, B, C.** Correct. In Lemma B the exponent 2β < 1 is used for the integral; here 2β = 1/(2D). In Lemma C the constant depends neither on the space H nor on the number of terms: the vector case is reduced to a scalar one by a Gaussian vector, and tr T = 1 gives P(A(g)² ≤ δ) ≤ eδ. The choice of ω depends on g only.

**Lemma D.** The coefficients Ψ_{j,κ} form a vector-valued form in d−1 blocks with E‖Ψ‖² = ½E‖Φ‖². The conditional mean square is 2‖Ψ‖². γ_d = γ_1/2^{d−1}. Correct.

**Lemma E.** The factors with 1 ∈ S are the same function of the second copy of the first block. Correct; it is the usual Cauchy–Schwarz decoupling.

**Theorem 2.** The proof is an induction on d by decoupling; no compactness in n. A frequency that meets all d blocks has exactly one active coordinate in each; all other frequencies cancel in Δ, also those of lower order. Both cases (τ ≥ ε^{1/2}, τ < ε^{1/2}) are right. C and c depend only on d and D; explicitly c_d = 4^{−(d+1)}/D. (No exponent larger than 1/(2D) is possible: d = 1, (1−cos)^D.) Multiplication by z^a does not change |f|. The vector version is right.

**Lemma F.** Correct for arbitrary N_j ∈ ℕ, without any growth or divisibility. Second proof by characters: in E e(k_0(x−η_J)+Σ_{j>J}k_jθ_j) the integral over x is 0 unless k_0+Σk_jN_j = 0, and then the integral over h_i, i the largest index with k_i ≠ 0, is ∫e(hk_iN_i) = 0 over a full period (`check_coupling.txt`: 490228 characters).

**Lemma G, Theorem 3.** Parseval in x for fixed h; |Σk_jN_jη_j| ≤ dD/(Q−1). ε = c·m^{1/c}, Q ≈ m^{−1/2}/ε and F = 2/(mε²) are powers of 1/m. Correct.

**Theorem 4.** ψ_k is bounded by dDρ_J, also for the low digits, because N_jη_j ≤ ρ_J for j ≥ J−1. The number of low digit patterns is at most (2DJ)^d, and (T1) gives the exponent 1/(4M). In Step 3 the number J depends only on N, d, D, m: log(1/ε) ≤ C(2DJ)^dlog(C/m), while log(1/ρ_J) ≥ ω(J−1)(J−1)^d−log 2 with ω → ∞. No circularity. Correct.

**Proposition 7.** With δ = ε = e^{−t} and J ≈ (t/κ_0)^{1/(d+κ)}: exponents t/(4M_J) ≥ ct^{κ/(d+κ)}; the third term is at most Ce^{−2t}. The passage to infinite spectra by Fatou's lemma and the bounds for C(E,Λ) and for the logarithmic integrals are right.

**Corollaries 5, 6.** 3·4^j log 2 ≥ κ_0(κ)j^{2+κ}; ratios ≥ 2^{12}; restriction to one graph does not increase R′, K, J. Correct. Corollary 6 is Theorem 2 with D = n−1; a centre outside the cube can be replaced by a point of the spectrum with radius 2d.

**Statements about other files.** NOTE_below_half.md, 3(e), asks exactly for the clustering that Theorem 1(a) excludes. Theorems 1.1–1.3 and Lemma 5.1 of the paper are as quoted. (b)_p and (c)_p of sheet N127 follow from the remark and from Proposition 7.

**Numerics (evidence only).** `check_smallball.txt`: products Π(1−z_i)^D, quadratic chaos with n ≤ 128, sums of a small chaos and a product with a double zero: no growth of P(|f| ≤ ε) with n.

## 4. Novelty

*Sources opened.* Carbery–Wright (original, Theorems 1, 2, 8 and corollaries); Nazarov–Sodin–Volberg, arXiv:math/0108213; Glazer–Mikulincer; Bally–Caramellino, arXiv:1705.05194; Kosov, arXiv:2608.03922; Zelenov 2020 and 2021; Defant–Mastyło, arXiv:1508.05556; Grebennikov, arXiv:2610.08708; Slote–Volberg–Zhang (abstract); Hare, Colloq. Math. 56 (1988). Eight web searches.

1. *Zelenov.* The paper of 2020 states for f = P(cos x_1, sin x_1, …, cos x_n, sin x_n), deg P ≤ d, and the Gaussian measure γ_n: γ_n(|f| ≤ t)‖f‖_1^{1/(2d)} ≤ c(d)t^{1/(2d)}, with c(d) independent of n. The proof applies Turán's lemma on lines, where the number of frequencies is not bounded. The paper of 2021 says so and restricts the result to sums of at most d terms. Theorem 2 is the analogue for uniform angles, with a smaller exponent, and its proof also covers Gaussian angles (Section 6, S1). So Theorem 2 together with S1 closes a gap that is documented in the literature, up to the value of the exponent.
2. *Carbery–Wright gives a logarithmic bound.* Let f be as in Theorem 2. Let τ_{κ,L} be the Taylor polynomial of e(κθ) at θ = ½ of degree L minus its mean over [0,1]; the error is at most 2δ_L, δ_L = (πD)^{L+1}/(L+1)!. Put f_L = Σc_kΠ_{k_j≠0}τ_{k_j,L}(θ_j), a polynomial of degree ≤ dL on the cube. All factors have mean zero, so the parts with different active sets stay orthogonal and ‖f−f_L‖ ≤ C(d,D)δ_L. By hypercontractivity |f_L| ≥ ¼ on a set of measure ≥ c(d,D) for L ≥ L_0. The corollary of [CW, Theorem 2] with q = 1, P(|p| ≤ s) ≤ Cs^{1/deg p}/E|p|^{1/deg p} (no factor deg p), gives P(|f| ≤ ε) ≤ C(8ε)^{1/(dL)}+Cδ_L²/ε². With L ≈ log(1/ε)/log log(1/ε) this is at most C(log 1/ε)^{−c} for every c < 1/d.
3. *Hardy spaces.* If all k_j ≥ 0 and the degree is at most M, then ‖f‖_2 ≤ (2/p)^{M/2}‖f‖_p for 0 < p < 2 (Weissler, Bayart; [Defant–Mastyło, Theorem 2.1]). Hence ∫(1−|f|^p)_+ ≤ (Mp/2)log(2/p)+p, and P(|f| ≤ e^{−t}) ≤ C(1+M log(2+t))/t. This covers the pairs of Theorem 1.
4. By 2 (or 3) a uniform estimate for these spectra could have been obtained before, with worse functions F. I found no paper that states it. For d ≥ 2 the known results are Mikheev's theorem and its extensions by Fournier and Hare, for each fixed E. For d = D = 1 (Steinhaus sums) much more is known, even sharp negative moments (arXiv:2512.09077 and the papers quoted there).
5. *Theorem 1.* The link between C₄-free graphs and Sidon sets is well known; the use for clusters is new as far as I can tell.

## 5. Wording that I accept for the sheets

**N132, "Our progress"** (replaces the proposal in Section 14):
```
(x) \emph{No bounded clustering.} In general a union cannot be split into clusters as in the proofs of (ii) and (iii). Let $\Gamma$ be a finite simple graph without
$4$-cycles, of average degree $A$, and let $r_v$ be integers that grow by factors $\ge10$. Then $\Lambda_2=\{r_v\}$ and $\Lambda_1=\{r_u+r_v:uv\in\Gamma\}$ satisfy
$R(\Lambda_i)\le1$. If $\Lambda_1\cup\Lambda_2$ is a disjoint union of sets $C_\alpha$ with $R(C_\alpha)\le R'$, and every $r\ne0$ has at most $K$ representations as a
difference of elements of different $C_\alpha$, then $A\le R'+2K$; and there are such graphs with arbitrarily large $A$.
(xi) \emph{Uniform estimate for bounded digit sums.} Let $d,D\in\N$, and for a sequence $N_1<N_2<\dots$ of positive integers let
$\Sigma_{d,D}(N)=\{\sum k_jN_j:|k_j|\le D,\ \#\{j:k_j\ne0\}\le d\}$. For every $m\in(0,1]$ there are $Q$ and $F$, which depend only on $d,D,m$, such that
$C(E,\Lambda)\le F$ if $\mu(E)\ge m$, $N_{j+1}\ge QN_j$ and $\Lambda\subset\Sigma_{d,D}(N)$; there is no hypothesis on $R(\Lambda)$. If $N_{j+1}\ge(2D+2)N_j$ and
$\log(N_{j+1}/N_j)\ge\kappa_0j^{d+\kappa}$ with $\kappa_0,\kappa>0$, then
$C(E,\Lambda)\le\frac2{\mu(E)}\exp\bigl(C\log^{(d+\kappa)/\kappa}(C/\mu(E))\bigr)$ for all $E$ of positive measure, with $C=C(d,D,\kappa_0,\kappa)$.
In particular there is a pair with $R(\Lambda_1)=R(\Lambda_2)=1$, $\Lambda_2$ lacunary, for which no bounds $R'$, $K$ as in (x) exist, but
$\sup\{C(E,\Lambda_1\cup\Lambda_2):\mu(E)\ge m\}<\infty$ for every $m>0$. The proof uses a small-ball estimate that does not depend on the dimension: if
$f=\sum c_kz^k$ on $\mathbb T^n$ has $\|f\|_2=1$ and every $k$ has at most $d$ nonzero coordinates, all of modulus at most $D$, then $\P(|f|\le\varepsilon)\le C\varepsilon^c$
with $C,c>0$ depending only on $d$ and $D$. So in the cube model, for fixed $n$ and a fixed level of $\P(E)$, a family of unions with unbounded constants must contain
frequencies that differ from any given point in an unbounded number of coordinates.
```
*Credit sentence for the sheet:*
```
New as far as we can tell. With $C\log^{-c}(1/\varepsilon)$ in place of $C\varepsilon^c$ the small-ball estimate follows from the inequality of Carbery and Wright \cite{CW}, and this
would be enough for a uniform estimate with other functions $F$. For Gaussian angles an estimate of this kind was stated in 2020 and restricted in 2021 to sums with a bounded number of terms \cite{Zel}.

\bibitem{CW} A.~Carbery, J.~Wright, \emph{Distributional and $L^q$ norm inequalities for polynomials over convex bodies in $\R^n$}, Math.\ Res.\ Lett.\ \textbf{8} (2001), no.~3, 233--248.
\bibitem{Zel} G.~I.~Zelenov, \emph{On distributions of trigonometric polynomials in Gaussian random variables}, Izv.\ Irkutsk.\ Gos.\ Univ.\ Ser.\ Mat.\ \textbf{37} (2021), 77--92,
DOI 10.26516/1997-7670.2021.37.77 (with a correction of his paper ibid.\ \textbf{31} (2020), 78--95).
```
**N127, item (8):** the proposed text is correct and can be used as it is.

## 6. Supplements (mine; not checked by anybody else)

**S1 (two extensions of the proofs).** (a) *Other laws.* Theorem 2 holds for independent angles θ_j whose laws have densities ρ_j ≥ a > 0 of total variation ≤ B, with the L² norm of the product measure and constants that depend on d, D, a, B. In Lemma A use Var u ≥ a∫u², the amplitude ρ_j in (T2), and |ψ_ρ| ≤ 1−a+a|ψ_1| in the middle range; in Lemma D replace the vector (Ψ_{j,κ})_κ by its image under C_j^{1/2}, where C_j is the covariance matrix of (w_{j,κ})_κ; in the last step let f_d be the top part of the Hoeffding decomposition. For e(κx_j) with standard Gaussian x_j this gives the inequality of Zelenov's Proposition 3 with a smaller exponent.
(b) *Λ(p) property.* If N_{j+1} ≥ (2D+2)N_j, then ‖f‖_p ≤ K‖f‖_2 for all f with spectrum in Σ_{d,D}(N), 2 < p < ∞, K = (2D)^d(p−1)^{dD/2}; the ratios need not tend to infinity. Proof: P(t) = 1+D^{−1}Σ_{κ≤D}cos 2πκt ≥ 0. For ω ∈ 𝕋^J the product ν_ω = ΠP(N_jx−ω_j) is a probability density with ν̂_ω(k·N) = (2D)^{−#supp k}e(−k·ω) for |k_j| ≤ D, by (∗). Let g_ω = Σc_k(2D)^{#supp k}e(k·ω)e((k·N)x). Then f = g_ω∗ν_ω, so ‖f‖_p ≤ ‖g_ω‖_p for every ω. Take the mean of the p-th powers over ω and use hypercontractivity in ω for fixed x.

**S2.** See Section 4, items 2 and 3.

**S3 (fixed ratio, all levels).** *Theorem S. For d, D ∈ ℕ and m ∈ (0,1] there is F(d,D,m) < ∞ such that C(E,Λ) ≤ F(d,D,m) whenever μ(E) ≥ m, s ∈ ℤ, Λ ⊂ s+Σ_{d,D}(N), N_j | N_{j+1} and N_{j+1} ≥ (2D+2)N_j for all j.* For example N_j = 10^j for D ≤ 4. In particular the pairs of Theorem 1 with distinct powers of 10 as r_v satisfy the uniform estimate at every level, with a bound that does not depend on the graph. The proof is by compactness and gives no explicit F.

*Notation.* Q_0 = 2D+2. A *chain* is a sequence 𝐍 with N_j | N_{j+1}, N_{j+1} ≥ Q_0N_j. For a chain and p ∈ ℕ, (N_i/N_p)_{i≥p} is a chain. 𝒫_d is the set of all finite sums f = Σ_kc_ke((k·N)x) over a chain 𝐍 with |k_j| ≤ D and at most d nonzero k_j. By (∗) the frequencies k·N are different, so ‖f‖² = Σ|c_k|². If f ∈ 𝒫_d, |ω| = 1 and w ∈ ℝ, then Re(ω̄f)−w ∈ 𝒫_d. Let ψ_d(u) = sup{μ{|f| ≤ u‖f‖} : 0 ≠ f ∈ 𝒫_d}. We show T(d): ψ_d(u) → 0 as u → 0. Then ψ_d(ε) ≤ m/2 for some ε = ε(d,D,m), and C(E,Λ) ≤ 2/(mε²) as in the proof of Theorem 3. T(0) is trivial. For real random variables put 𝖰(X;λ) = sup_wP(|X−w| ≤ λ).

(1) *Fourth moments.* ‖f‖_4 ≤ K‖f‖_2 on 𝒫_d with K = K(d,D), by S1(b). Hence, if v ∈ 𝒫_d is real with mean zero, the Paley–Zygmund inequality for |v−w|² and ‖v−w‖ ≥ ‖v‖ give 𝖰(v;‖v‖/2) ≤ 1−K^{−4}/4.

(2) *Rogozin's inequality* (Theory Probab. Appl. 6 (1961), 97–99): for independent S_a and 0 < λ_a ≤ λ, 𝖰(ΣS_a;λ) ≤ C_0λ(Σλ_a²(1−𝖰(S_a;λ_a)))^{−1/2}. So for independent variables S_a = v_a(θ_a) with v_a as in (1), σ² = Σ‖v_a‖² and λ ≥ ½max‖v_a‖: 𝖰(ΣS_a;λ) ≤ C_1λ/σ with C_1 = 4C_0K².

(3) *Block coupling.* Let 1 = p_1 < … < p_M, J_a = [p_a,p_{a+1}), p_{M+1} = ∞, g ≥ 1, and let f = Σc_ke((k·N)x) ∈ 𝒫_d be such that no k has a nonzero digit in the last g positions of any J_a, a < M. Put P_a = N_{p_a} and q_a(k) = Σ_{i∈J_a}k_iN_i/P_a ∈ ℤ. Then there are x uniform and θ_1,…,θ_M independent and uniform with E|f(x)−F(θ)|² ≤ (CQ_0^{−g})²‖f‖², F(θ) = Σ_kc_ke(Σ_aq_a(k)θ_a), C = C(d,D). *Proof.* Lemma F for P_1,…,P_M gives θ_a = P_a(x−η_a). As N_i/P_a is an integer for i ∈ J_a, N_ix ≡ (N_i/P_a)θ_a+N_iη_a, and 0 ≤ N_iη_a ≤ 2N_i/P_{a+1} ≤ 2Q_0^{−g} if k_i ≠ 0 for some k. Now use Parseval's formula as in Lemma G. (This is the only place where divisibility is used.) The map k ↦ (q_a(k))_a is injective, and for fixed a the numbers q_a(k) lie in Σ_{d,D} of the chain (N_i/P_a)_{i∈J_a}.

(4) *Decoupled forms.* Assume T(d′). Let B_1,…,B_s be disjoint finite sets of indices, and Φ = Σ_ka_kΠ_{i≤s}(e(q_i(k)θ_{α_i(k)})−e(q_i(k)θ′_{α_i(k)})) with α_i(k) ∈ B_i, different (α_i(k),q_i(k))_i for different k, coefficients a_k in a finite-dimensional Hilbert space, and all q that occur with the index α in Σ_{d′,D}(𝐍^{(α)})∖{0} for a chain 𝐍^{(α)}. Then P(‖Φ‖ ≤ u(E‖Φ‖²)^{1/2}) ≤ Ψ_{d′,s}(u) with a function Ψ_{d′,s}(u) → 0 (u → 0) that depends only on d′, s, D. *Proof.* As Lemmas C and D, with the following scalar estimate in place of Lemmas A, B: let S = Σ_αv_α(θ_α), v_α ∈ 𝒫_{d′} real with mean zero, σ² = Σ‖v_α‖², 0 < u ≤ 1. If ‖v_α‖ ≥ u^{1/2}σ for some α, then 𝖰(S;uσ) ≤ 𝖰(v_α(θ_α);u^{1/2}‖v_α‖) ≤ ψ_{d′}(u^{1/2}), because v_α−w ∈ 𝒫_{d′} and ‖v_α−w‖ ≥ ‖v_α‖. Otherwise 𝖰(S;uσ) ≤ 𝖰(S;u^{1/2}σ) ≤ C_1u^{1/2} by (2). So 𝖰(S;uσ) ≤ χ(u) := ψ_{d′}(u^{1/2})+C_1u^{1/2}; for u > 1 put χ(u) = 1. For s = 1 the Gaussian argument of Lemma C, for fixed θ′, gives P(‖Φ‖ ≤ u(E‖Φ‖²)^{1/2}) ≤ 2eu+2χ(4u^{1/2}). The induction of Lemma D gives the case s ≥ 2.

(5) *Induction.* Let d ≥ 1, assume T(d−1), and suppose that T(d) fails. Then there are m > 0 and f_n ∈ 𝒫_d, over chains 𝐍^{(n)}, with ‖f_n‖ = 1 and μ{|f_n| ≤ 1/n} ≥ m. For a set A of digit vectors let M_n(A) = Σ_{k∈A}|c_k^{(n)}|². The *gaps* of k are the differences of consecutive positions of nonzero digits. We pass to subsequences without mention; o(1) is meant in L², and ω_n denotes numbers that tend to 0. A change of f_n by o(1) changes P(|f_n| ≤ ω_n) ≥ m only to P(|·| ≤ ω_n′) ≥ m−o(1).

*Case I: lim_{r→∞}limsup_nM_n{k has a gap > r} = L > 0* (so d ≥ 2). For t ∈ ℕ consider the scales r_1 = t, r_{i+1} = 2^{r_i}, i ≤ t. Each k has gaps in at most d−1 of the t windows (r_i,r_{i+1}]. There are infinitely many n with M_n{gap > r_{t+1}} ≥ L/2. So for suitable n = n(t) → ∞ there are r_n ≥ t and R_n = 2^{r_n} ≤ r_{t+1} with M_n{gap in (r_n,R_n]} ≤ (d−1)/t → 0 and M_n{gap > R_n} ≥ L/2. We drop the k with a gap in (r_n,R_n]. For the other k the nonzero digits form clusters of diameter ≤ (d−1)r_n, and different clusters have a distance > R_n. Cut ℕ into intervals of length ⌊R_n/2⌋. For a random offset a given cluster lies in one interval, and not in its last r_n positions, with probability 1−O(dr_n/R_n). So for some offset we lose only o(1) if we drop all k with another behaviour. Different clusters of k lie in different intervals. By (3) f_n is close to F_n(θ), and F_n = Σ_sF_n^{(s)}, where F_n^{(s)} contains the k with exactly s clusters. Let s be the largest number with limsup‖F_n^{(s)}‖ > 0. Then s ≥ 2, and every cluster of a k in F_n^{(s)} has at most d−1 digits. We drop the terms with more than s clusters and decouple as in the proof of Theorem 2, with the intervals as coordinates, s groups and all 2^s copies: P(|Δ_n| ≤ ω_n) ≥ (m/2)^{2^s}, where Δ_n is a form as in (4) with d′ = d−1 and E|Δ_n|² ≥ c > 0. This contradicts (4).

*Case II: L = 0.* Then M_n{gap > r_n} → 0 for every sequence r_n → ∞. Let p_n(i) = M_n{k ≠ 0 : the first nonzero digit of k is at i}.

*Case IIa: sup_ip_n(i) → 0.* If Σ_ip_n(i) → 0, then f_n is close to a constant of modulus 1, a contradiction. So let Σ_ip_n(i) ≥ c > 0. Choose W_n → ∞ with W_n sup_ip_n(i) → 0 and r_n = ⌊W_n^{1/2}⌋. Drop the k with a gap > r_n; every other k is one cluster. Intervals of length W_n with a good offset and (3) give f_n ≈ c_0^{(n)}+Σ_aφ_a(θ_a) with φ_a ∈ 𝒫_d of mean zero, Σ‖φ_a‖² ≥ c/2 and max_a‖φ_a‖² ≤ W_n sup_ip_n(i) → 0. For some ω of modulus 1 the functions v_a = Re(ω̄φ_a) have Σ‖v_a‖² ≥ c/4, and (2) with λ = max(ω_n,½max‖v_a‖) → 0 gives P(|f_n| ≤ ω_n) → 0, a contradiction.

*Case IIb: p_n(i_n) ≥ p_0 > 0 for some i_n.* Write k = κ(·−i_n) with patterns κ on ℤ, c_κ^{(n)} for the coefficients and ζ_l^{(n)} = N_{i_n+l}x mod 1. By a diagonal argument, for all κ the c_κ^{(n)} converge to numbers c_κ, for all finitely supported m on ℤ the truth value of Σ_lm_lN_{i_n+l} = 0 is constant for large n, and i_n converges in ℕ ∪ {∞}. (Positions i_n+l < 1 do not occur.) So the laws of (ζ_l^{(n)})_l converge weakly to the Haar measure of a closed subgroup 𝔾 of a torus 𝕋^I, I ⊂ ℤ. Its dual group is Γ = ℤ^{(I)}/𝓡 with 𝓡 = {m : Σm_lN_{i_n+l} = 0 for large n}. If jm ∈ 𝓡 with j ≥ 1, then m ∈ 𝓡; so Γ is torsion free. By (∗) different patterns give different elements χ_κ of Γ. By (1) and weak convergence the set of all χ_κ is a Λ(4)-set. Let G = Σ_{κ≠0}c_κχ_κ ∈ L²(𝔾). For each r there are only finitely many patterns with gaps ≤ r and first nonzero digit at 0, and these have in f_n a total mass of at least p_n(i_n)−M_n{gap > r}. So ‖G‖² ≥ p_0−limsup_nM_n{gap > r} for every r, that is, ‖G‖² ≥ p_0, and G is not constant.
By a theorem of Hare (Colloq. Math. 56 (1988), 367–381, Theorem B; for ℤ it is due to Mikheev), if Γ has no nontrivial finite subgroup and E_0 ⊂ Γ is a Λ(p)-set with p > 2 (such sets are uniformizable Λ(2)-sets, p. 368 there), then a function in L²(𝔾) with spectrum in E_0 that vanishes on a set of positive measure is 0. We apply this to G−w, w ∈ ℂ: P(G = w) = 0 for all w.
For fixed A let G_n^A be the sum of c_κ^{(n)}e(κ·ζ^{(n)}) over 0 ≠ κ with support in [−A,A]; its law converges to that of G^A = Σ_{κ≠0, supp κ⊂[−A,A]}c_κχ_κ, and G^A → G in L². If κ ≠ 0 has gaps ≤ r, meets [−3A,3A] and is not contained in [−A,A], then its first nonzero digit l satisfies A−dr < |l| ≤ 3A+dr; so the limsup of the mass of all κ ≠ 0 that meet [−3A,3A] and are not contained in [−A,A] is at most Σ_{first digit |l|>A−dr}|c_κ|²+limsup_nM_n{gap > r}, which is small if first r and then A is large. So there are A_n → ∞ (slowly) such that the law of G_n := G_n^{A_n} converges to that of G and f_n = c_0^{(n)}+G_n+H_n+o(1), where the k in H_n have no nonzero digit in i_n+[−3A_n,3A_n]. We use (3) with the cuts i_n−2A_n and i_n+2A_n (the first one only if it is > 1) and g = A_n−1. So f_n is close to c_0^{(n)}+G̃_n(θ_2)+H̃_n(θ_1,θ_3), where G̃_n(θ_2) has the law of G_n. By independence there are w_n ∈ ℂ with P(|G_n−w_n| ≤ ω_n) ≥ m/2. As ‖G_n‖ ≤ 1, the w_n are bounded; let w_n → w. For every δ > 0 we get P(|G−w| ≤ δ) ≥ limsup P(|G_n−w| ≤ δ) ≥ m/2, hence P(G = w) ≥ m/2 > 0, a contradiction. ∎

*Remarks.* (i) For d = 1 this is a qualitative form of Nazarov's theorem for these spectra. (ii) I do not know whether divisibility can be dropped, and the proof gives no bound for F. (iii) `check_fixed_ratio.txt`: for N_j = 4^j and 10^j, spectra {N_i} ∪ {N_i+N_j} with at most 9 digits, a numerical search finds P(|f| ≤ 0.1) ≤ 0.07, without growth in the number of digits (evidence only).
(iv) If S3 passes a second check, the sheet could say: "If in addition N_j | N_{j+1}, then for every m > 0 a bound that depends only on d, D and m holds as soon as N_{j+1} ≥ (2D+2)N_j, for example for N_j = 10^j and D ≤ 4; it is not explicit."
