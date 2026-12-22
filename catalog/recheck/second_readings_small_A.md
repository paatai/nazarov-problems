Curated by Paata Ivanisvili

# Second independent readings of short results, part A

22 December 2026, Pacific time. Started 02:09 PT (interrupted 02:14–02:21 PT by another check). Each item had one check only. For each item: own derivation of the proof, verdict, and whether it deserves a line on the sheet, with that line. Third-party papers were read in /tmp only.

## 1. `paper/lp-boundary`, Problem 6.1 (N218): the single-scale bound

**Claim** (`paper_credit_updates_E.md`, Section 5, no. 1). For p > 2 there is C_p with S^±(δ; G, B, φ, p) ≤ C_p n^{β_p} for every graph as in Section 1.1 of the paper, every φ: B → [0,1] and every δ ∈ (0,1].

**Verdict: VALID.** It also holds with C_p n³D^{θ_p}, for p = 2, for every δ > 0 and for arbitrary real boundary values.

**Own derivation.** I derived Steps 1–5 of the proof on sheet N218 again, with the following points checked in particular.

- *Step 1.* An edge {v_a, v_b}, a ≤ i < b, with F(v_a) < F(v_b) crosses a level just below F(v_i) if F(v_a) < F(v_i), and a level just above it otherwise; so Σ|∇F_e|^{p−1}(b−a) ≤ 2nQ. The two uses of Hölder's inequality give 4·2^ϑ·nD^θQ^ϑ ≤ 8nD^θQ^ϑ, with (1−2ϑ)/(1−ϑ) = 3−p and Σ_a q_a ≤ nD.
- *Step 2.* For p ≥ 2 the estimate is linear in λ. No bound for h, F or δ is used; the range [0,1] and δ ≤ 1 matter only for p < 2. The neighbours in B contribute at most Cλ each time, because R_uΣ_{v∈B}a_{uv} ≤ 1. Inequality (d) needs ρ_e² ≤ ρ_y(x)²+ρ_y(z)² and Doob's inequality with the constant 4.
- *Step 3.* The minimum is never h+δ, because Step 2 gives F−h ≤ δ/4.
- *Step 4.* The weights q_z do not depend on X, so they may be used under the expectation.
- *Step 5.* With m_t = max e_t ≥ 1: m_{t+1} ≤ max{1, (1−1/(2n))m_t}, m_0 = e^{κδ/λ}; so m_t = 1 for t ≥ t_0 := ⌈2nκδ/λ⌉ = ⌈8Aκn³D^θ⌉, and P(max(f_{t_0}−F) > δ/4) ≤ ne^{−κAn²D^θ} < 1/4.

*The deduction.* Start from h+δ on the interior. As h ≤ F, this start lies below F+δ, so by the monotone coupling P(max_I(f_{t_0}−h) > δ/2) < 1/4. The start h+δ is a supersolution bound: f_t ≤ h+δ for all t. So at the times t_0, 2t_0, … one can restart from h+δ (strong Markov property, monotone coupling), and P(T > jt_0) ≤ 4^{−j} for the time T in the definition of S^+. Hence S^+(δ) ≤ (4/3)t_0 ≤ C_pn³D^{θ_p} ≤ C_pn^{3+θ_p} = C_pn^{β_p}. The same for the data 1−φ gives S^−.

*Two points that the short text in the paper does not mention.* (i) D in Section 5 of the paper is max{1, average degree of G[I]}, the same as on the sheet; without the maximum the bound would be false for n = 1. (ii) The paper allows disconnected graphs, the sheet assumes that G is connected. This costs nothing: edges between boundary vertices change neither the dynamics nor h nor D, and with them every graph of Section 1.1 becomes connected.

*Numerics (evidence only).* Clique with n/2 vertices joined to B by one or two paths, also with 20 random boundary neighbours at each path vertex; n = 8, 16, 24; p = 2.5 and 4; δ = 1, 2^{−6}, …, 2^{−24}; 12 runs each. S^+(δ)/(n³D^{θ_p}) lies between 0.01 and 0.67 and does not grow as δ → 0.

**On the sheet: yes, one line**, after item (1) of N218:

```latex
\item[(1$'$)] \emph{One scale.} Let $p\ge2$, $\delta>0$, and let the boundary values be arbitrary real numbers. If the dynamics start from
$h_p+\delta$ on $V$, or from $h_p-\delta$ on $V$, then the expected time until $\|f_t-h_p\|_\infty\le\frac\delta2$ is at most
$C_pn^3D^{\theta_p}\le C_pn^{\beta_p}$. (This is Step~5 below, repeated; it answers Problem~6.1 of \texttt{paper/lp-boundary}.)
```

The sentence in the note of `lp-boundary` 1.1 ("this bound gives S^±(δ) ≤ C_pn^{β_p} for all δ ∈ (0,1]; so the answer to Problem 6.1 is yes") is correct as printed.

## 2. `targets/packing-cantor-sums-2` (N191): remarks A1, A3 and Theorem 3

Notation of the target: s = d_a+d_b, K_λ = C_a+λC_b, F(λ) = λ^{−d_b}𝒫^s(K_λ), λ_{n,m} = λb^m/a^n.

### 2.1 Remark A1: the bad dilations form a meager set. **VALID**

- *Lower semicontinuity.* Let t < P^s_δ(K_{λ_0}). Finitely many disjoint closed balls B(x_i,r_i), x_i = Π_{λ_0}(p_i), 2r_i ≤ δ, have Σ(2r_i)^s > t. They have positive distances, and the centres Π_λ(p_i) move by at most |λ−λ_0|. So P^s_δ(K_λ) > t near λ_0.
- *G_δ.* 𝒫^s(K_λ) = P^s_0(K_λ) (Feng–Hua–Wen; K_λ is compact with finite premeasure by Lemma 1.1). So for every c > 0 the set {F ≥ c} = ⋂_j{λ : λ^{−d_b}P^s_{1/j}(K_λ) > c−1/j} is a G_δ.
- *Conclusion.* {F ≥ F*} has full measure by Theorem 4, so it is dense, hence comeager, and 𝓑 = {F = 0} lies in its complement.

*Remark of this reader (a stronger form with an even shorter proof; it needs one more check).* For an irrational ratio, F(λ_0) ≤ F(λ_{0;n,m}) and the orbit is dense; so {F ≥ F(λ_0)} is a dense G_δ for **every** λ_0. Hence F has a maximum, and F = max F for comeager many λ. In particular one λ_0 with 𝒫^s(C_a+λ_0C_b) > 0 forces positivity for comeager many λ, without Theorem 4. (Almost everywhere F = F* ≤ max F; I do not know whether F* = max F.)

### 2.2 Remark A3: 𝓗^s(C_a+λC_b) = 0 for every λ > 0 if log a/log b is irrational. **VALID**, but close to known

- *Covering.* K_λ is the union of 2^{n+m} translates of a^nK_{λ_{n,m}}, of diameter a^n+λb^m. So λ^{−d_b}𝓗^s_δ(K_λ) ≤ λ_{n,m}^{−d_b}𝓗^s_∞(K_{λ_{n,m}}) = φ_∞(λ_{n,m}) as soon as a^n+λb^m ≤ δ, because 2^{n+m}a^{ns}λ^{−d_b} = λ_{n,m}^{−d_b}. (An optimal covering for 𝓗^s_∞(K) uses sets of diameter at most diam K.)
- *Upper semicontinuity* of φ_∞: open coverings of the compact set K_λ also cover K_λ′ for λ′ near λ.
- For all λ, λ′ > 0 there are n, m → ∞ with λ_{n,m} → λ′. So φ(λ) ≤ φ_∞(λ′) ≤ φ(λ′) for φ(λ) = λ^{−d_b}𝓗^s(K_λ): φ is a finite constant c.
- At λ_* = (1−a)/(1−b) two of the four first-level pieces coincide, so φ(λ_*) ≤ 3a^sλ_*^{−d_b}(λ_*b/a)^{d_b}φ(λ_*b/a) = (3/4)φ(λ_*b/a), that is, c ≤ (3/4)c. So c = 0. No condition on s is used.

*Second proof, from the literature.* Eroğlu, Theorem 2.1: 𝓗^s of a sum of two affine Cantor sets vanishes if and only if for every ε there are two distinct ε-relatively close ε-squares. For C_a and λC_b: choose n′, m′ such that a^{n′}/b^{m′} is within e^{±ε/2} of (b/a)(λ_*/λ), then j, k with |λ_{j,k}/λ_*−1| much smaller than εa^{n′+1}. The two pieces with the words (w1u, w′0v) and (w0u, w′1v), |w| = j, |w′| = k, |u| = n′, |v| = m′, are ε-relatively close ε-squares. So A3 is a corollary of his Theorem 2.1; for λ = 1 it is his Theorem 2.13. I would not call it new.

*The warning of the auditor is right.* Theorem 2.15 in arXiv:math/0610891v1 (positive measure for almost every projection if s < 1/2) contradicts this for irrational ratios. In its proof the window of angles for two squares of side ρ^k at the mutual distance ρ^i has the size ερ^{k−i}, not ερ^k. The version in Nonlinearity 20 (2007) was not accessible. The sheet uses only Theorem 2.13.

### 2.3 Theorem 3 (zero–one law). **VALID**

Every step was derived again. Self-similarity: ν^{λ′} ≥ ½(f_i)_*ν^{λ′/a} and ν^{λ′} ≥ ½(τ)_*ν^{λ′b}, with ½a^{−s}a^{d_b} = 1 and λ′^{d_b} = 2(λ′b)^{d_b}; so h_{n,m}(p) is nonincreasing in n and in m at **every** p. The limit is an infimum over any cofinal set of (n,m), hence measurable with respect to the digits beyond every (n_0,m_0), and Kolmogorov's law gives a constant c* ∈ [4^{−1−s},∞]. The law of h_{n,m} under μ_a×μ_b is that of the normalised density of ν^{λ_{n,m}}, so by Theorem 1 ∫h_{n,m}^{−1} = F(λ_{n,m}), and bounded convergence gives F(λ_{n,m}) → 1/c*. If c* = ∞, then h_{0,0} = ∞ almost everywhere and 𝒫^s(K_λ) = 0; if c* < ∞, then some F(λ_{n,m}) > 0 and F(λ) ≥ 2^{−n−m}F(λ_{n,m}) > 0. The invariance under λ ↦ λa^ib^j is right with the correction R5. The theorem holds for all ratios, also rational ones (then c* = ∞ for λ = 1).

### 2.4 On the sheet

*Yes, in short form.* In item (9), at the end:

```latex
The exceptional set is also meager: $\lambda\mapsto\mathcal P^s_\delta(C_a+\lambda C_b)$ is lower semicontinuous and
$\mathcal P^s=\mathcal P^s_0$ on these sets \cite{FHW}, so $\{\lambda:\mathcal P^s(C_a+\lambda C_b)\ge F^*\lambda^{d_b}\}$ is a dense $G_\delta$.
```

New item after (9):

```latex
\item[(9$'$)] \emph{A zero--one law.} Let $s\le1$ and $\lambda>0$, with any ratio, and let $\lambda_{n,m}=\lambda b^m/a^n$. For
$\mu_a\times\mu_b$-almost every point the lower $s$-densities of the natural measures of the construction pieces of generation $(n,m)$ that
contain it, normalized by $\lambda_{n,m}^{d_b}$, decrease to one and the same constant $c^*\in(0,\infty]$ as $n,m\to\infty$; moreover
$\lambda_{n,m}^{-d_b}\mathcal P^s(C_a+\lambda_{n,m}C_b)\to1/c^*$, and $\mathcal P^s(C_a+\lambda C_b)>0$ if and only if $c^*<\infty$.
(Monotonicity under the two scalings and Kolmogorov's zero--one law.)
```

In "Previous results", *Hausdorff measure vanishes*, one sentence:

```latex
If $\log b/\log a\notin\mathbb Q$, then $\mathcal H^{d_a+d_b}(C_a+\lambda C_b)=0$ for every $\lambda>0$; this follows from
\cite[Theorem~2.1]{Ero}, because the scale ratio $\lambda b^m/a^n$ comes arbitrarily close to $\frac{1-a}{1-b}$, where two first-level pieces coincide.
```

## 3. N013, `targets/almost-intertwiners-rank-r`: singular W_1, W_2 for every compact commutator (`audit_hostile_A.md`, 4.1, statement (4′))

**Claim.** If U_1, U_2 are singular, then for every compact K = XU_1−U_2X the operators W_1, W_2 of Theorem 1 can be chosen singular, with (1), (2), (3) unchanged.

**Verdict: VALID.** No fix of the statement; two sentences for the text on the sheet, see below.

**Own derivation.** Let K ∉ S_1 (for K ∈ S_1 this is (4)), let W_i, J_i be as constructed, so that 𝒢 = J_1ℋ_1+J_2ℋ_2, and let T = W_1−W_2, a compact operator.
1. The absolutely continuous subspace 𝒜_i of W_i is orthogonal to J_iℋ_i, because J_iℋ_i reduces W_i to a copy of the singular operator U_i.
2. 𝒜_i is separable. Let 𝒩 be the closed span of W_1^n ran T*, n ∈ ℤ; it is separable since T is compact, and it reduces W_1. On 𝒩^⊥ we have T = 0, so W_2 = W_1 there; hence W_2𝒩^⊥ = 𝒩^⊥, and 𝒩 reduces W_2 as well. Let Q be the projection onto 𝒩^⊥. The contraction QJ_i intertwines U_i with W_i, so every vector QJ_ih has a spectral measure that is absolutely continuous with respect to one of U_i, hence singular. These vectors, i = 1, 2, span 𝒩^⊥, where W_1 = W_2. So W_i is singular on 𝒩^⊥, and 𝒜_i ⊂ 𝒩. (This step uses only the compactness of T; it therefore also applies to the operators V_1, V_2 of the proof printed on the sheet, where no factorization of V_1−V_2 is given. If ℋ_1 and ℋ_2 are separable, the step is not needed.)
3. Kuroda's theorem (Proc. Japan Acad. 34 (1958), 11–15; statement seen): for every unitarily invariant cross norm that is not equivalent to the trace norm, a self-adjoint operator on a separable space becomes diagonal after adding an operator that is small in this norm. With the norm sup_nΣ_{k≤n}s_k/Σ_{k≤n}k^{−1} the perturbation has s_n = O(log n/n), so it lies in S_p for all p > 1. For W = e^{iH} Duhamel's formula carries this over. So there are diagonal unitary D_i on 𝒜_i with D_i−W_i|_{𝒜_i} ∈ ⋂_{p>1}S_p.
4. Put Ŵ_i = D_i on 𝒜_i and Ŵ_i = W_i on 𝒜_i^⊥. These are singular; Ŵ_iJ_i = J_iU_i by step 1; (2) does not contain W_i. Ŵ_1−Ŵ_2 is compact and differs from W_1−W_2 by an element of ⋂_{p>1}S_p; so for p > 1 it is in S_p iff K is. For p ≤ 1 neither is, because K = cJ_2*(Ŵ_1−Ŵ_2)J_1 ∉ S_1. The rank is infinite and countable, as that of K. ∎

*Also checked:* the example that shows that (1)–(3) alone do not force singularity beyond S_1 (Xe_n = c sin t_n f_n, Ke_n = −2cδ_n sin t_n f_n with t_n = 1/(n+1); K and W_1−W_2 lie in S_p exactly for p > 1; W_1 = U_1⊕S contains the bilateral shift): correct. And the sentence for K ∈ S_1: if 𝒢 = J_1ℋ_1+J_2ℋ_2, then every pair with (1)–(3) is singular; correct, because V = W_1Π_1+W_2Π_2 with the bounded projections Π_i of the direct sum, so V−W_1 = (W_2−W_1)Π_2 ∈ S_1, and Pearson's theorem applies.

**On the sheet: yes.** It makes (i) an exact statement about the question of the source, which concerns singular operators and compact commutators. In (i), instead of "If $U_1,U_2$ are singular and $K\in S_1$, then $V_1,V_2$ are singular.":

```latex
If $U_1,U_2$ are singular, then $V_1$ and $V_2$ can be chosen singular.
```

In Comment (1), instead of its last sentence ("If $U_1,U_2$ are singular and $K$ is compact but not of trace class, …"):

```latex
So $X$ intertwines two singular unitary operators up to a compact operator if and only if it is a multiple of the overlap of reducing subspaces of
two singular unitary operators with a compact difference. If $K$ is not of trace class, not every pair $V_1,V_2$ as in (i) is singular.
```

At the end of the proof of (i):

```latex
Finally let $U_1,U_2$ be singular, $K$ compact and $K\notin S_1$. The absolutely continuous subspace $\mathcal A_i$ of $V_i$ is orthogonal to
$J_i\mathcal H_i$, and it is separable: $V_1=V_2$ on the orthogonal complement of the separable reducing subspace generated by
$\operatorname{ran}(V_1-V_2)^*$, and there both operators are singular, because the projections of $J_1\mathcal H_1$ and $J_2\mathcal H_2$ span it. By a
theorem of Weyl, von Neumann and Kuroda \cite{Ku58} there is a diagonal unitary operator on $\mathcal A_i$ that differs from $V_i|_{\mathcal A_i}$ by an
operator in $\bigcap_{p>1}S_p$. If we replace $V_i|_{\mathcal A_i}$ by it, all the relations remain true, and $V_1,V_2$ become singular.
```

New item in the bibliography: S. T. Kuroda, *On a theorem of Weyl–von Neumann*, Proc. Japan Acad. 34 (1958), 11–15.

## 4. N093, `targets/nodal-domain-bounded/audit_hostile_A.md`, Section 10, Remark 1: lower bound for G_0 itself

**Claim.** Let F be a centred stationary Gaussian field on ℝ² with (S): ∫|ω|⁸dρ < ∞, no atoms, ρ ≥ c dω near 0. For every ε > 0 there is c_ε > 0 with P{diam G_0 > R} ≥ c_εR^{−1−ε} and P{vol G_0 > t} ≥ c_εt^{−1−ε} for R, t ≥ 1.

**Verdict: VALID.** The event includes vol G_0 = ∞; under the hypothesis (∗) of the sheet this has probability 0. The absence of atoms is not used.

**Own derivation.** I wrote the proof of Proposition B(ii) of `nodal-domain-tail` again under (S).
1. *Non-degeneracy.* A relation Σ(c_iF(z_i)+⟨v_i,∇F(z_i)⟩) = 0 with distinct z_i means that E(ω) = Σ(c_i+i⟨v_i,ω⟩)e^{i⟨z_i,ω⟩} vanishes ρ-almost everywhere, hence on a disc, hence identically; so all coefficients are 0. By compactness and stationarity (F(z_i),∇F(z_i))_{i≤N} has a density ≤ C_N for all points z_i in one square 5q with mutual distances ≥ 1/(4N).
2. *Narrow places.* Let q be a closed unit square, C a nodal domain that meets q and leaves 3q, and |C∩3q| ≤ a. A path in C from q to ∂(2q) contains z_1,…,z_N with mutual distances ≥ 1/(2N) (levels of the distance to q). With S = 1+‖F‖_{C²(5q)}: the disc of radius |F(z_i)|/(2S) ≤ 1/2 about z_i, and the sector of radius |∇F(z_i)|/(2S) and opening 2π/3 around ±∇F(z_i), lie in C∩3q. So |F(z_i)|+|∇F(z_i)| ≤ CSa^{1/2}. If S ≤ a^{−1/16}, the same holds with Ca^{7/16} at points of a net of mesh a^{1/2}. There are ≤ C_Na^{−N} such N-tuples, each has probability ≤ C_Na^{21N/16}, and S has all moments (F ∈ C³ almost surely, Fernique). So the probability that q has such a domain is ≤ C_{N′}a^{N′} for every N′.
3. *Crossing.* (F,∇F) at a point is non-degenerate, so by Bulinskaya's lemma 0 is almost surely a regular value of F in the plane and on the sides of Q = [0,R]². By duality the probabilities that {F > 0} joins the left and right, or the bottom and top side of Q add up to 1, since F and −F have the same law. So one of them is ≥ 1/2. No isotropy is needed; the direction may depend on R.
4. *Conclusion.* On this event a component C of {F > 0} with diameter ≥ R meets a unit square in every fourth column (or row); the squares 3q are disjoint. By step 2 with a = R^{−ε} and N large, with probability ≥ 1/4 also |C∩3q| ≥ R^{−ε} for all of them, so |C∩{dist(·,Q) ≤ 3}| ≥ (1/5)R^{1−ε} for large R. Integrating P{diam G_x ≥ R, vol G_x ≥ (1/5)R^{1−ε}} over {dist(x,Q) ≤ 3}, a set of area ≤ CR², gives P{diam G_0 ≥ R, vol G_0 ≥ (1/5)R^{1−ε}} ≥ cR^{−1−ε}. For the volume put t = (1/5)R^{1−ε} and change ε; small R and t are covered by monotonicity. ∎

**On the sheet: yes**, because part (b) of the question asks for estimates of the tail, and the sheet has only upper bounds. In item (2), after the display:

```latex
Conversely, for every field with $\int|\lambda|^8d\rho<\infty$ and a spectral density bounded below near $0$ (condition $(*)$ and the additional
assumptions are not needed) and every $\varepsilon>0$ there is $c_\varepsilon>0$ with
\[
\P\{\operatorname{diam}(G_0)>R\}\ge c_\varepsilon R^{-1-\varepsilon},\qquad\P\{\operatorname{vol}(G_0)>t\}\ge c_\varepsilon t^{-1-\varepsilon}\qquad(R,t\ge1).
\]
```

Proof for the sheet:

```latex
\noindent\emph{Proof of the lower bounds in (2).} By duality $\{F>0\}$ joins two opposite sides of $[0,R]^2$ with probability at least $\frac12$. The
component that contains such a crossing meets at least $\frac R5$ unit squares $q$ whose threefold enlargements $3q$ are disjoint. With probability at
least $\frac34$ its area in each $3q$ is at least $R^{-\varepsilon}$: if a nodal domain meets $q$, leaves $3q$ and has an area of at most $a$ there, then
$|F|+|\nabla F|\le C\|F\|_{C^2}a^{1/2}$ at $N$ points of it at mutual distances of at least $\frac1{2N}$, and this has a probability of at most
$C_Na^{cN}$, because the vector of the values of $F$ and $\nabla F$ at distinct points is not degenerate. So the expected area of the points $x$ within
distance $3$ of $[0,R]^2$ for which the nodal domain of $x$ has a diameter of at least $R$ and an area of at least $\frac15R^{1-\varepsilon}$ is at least
$cR^{1-\varepsilon}$, and the assertion follows from stationarity. $\square$
```

With this line the sentence "polynomial bounds on both sides" (fix F2 of the audit) is correct for the fields in item (2).

