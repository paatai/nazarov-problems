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
