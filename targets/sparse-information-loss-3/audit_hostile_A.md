Curated by Paata Ivanisvili

# Hostile audit A of `sparse-information-loss-3/constructor_A.md` (N028)

Audited file: md5 268f051afd9d04e3d3f6b3cb46162950 (06:27 PT). Tuesday 22 December 2026, work from 06:32 PT, first version 06:55 PT, final version 07:00 PT.
No `blind_*` file of the target was opened. Own programs: `code_audit_A/`. Notation as in the audited file: N = N_p(w), K = [w]_{A_p}, Z, (J), λ_p < μ_p < θ_p, (S1)–(S9). "Part 2" is `targets/sparse-information-loss-2/`, "the draft" is `paper/sparse-loss-one-weight/main.tex`.

## 0. Verdicts

| Claim | Validity | Novelty (as far as I can tell) |
|---|---|---|
| Theorem 1: every family, ‖A_𝒮‖ ≤ CK^{θ_p}N; sharp if and only if (J) fails | VALID | new: families that see in one direction only, and "only if"; the rest is part 2 |
| Theorem 2(a): Z ≠ ∅ ⇒ no exponent below μ_p, no power of N below 2 | VALID | new; found independently as A4 in the audit of part 2 |
| Theorem 2(b): (J) and \|Z\| = 0 ⇒ ‖A_𝒮‖ ≤ CK^{μ_p}N | VALID | new; for real-analytic kernels also A5 |
| Corollary 3: the power of K for \|Z\| = 0, in particular for real-analytic kernels | VALID | new |
| Theorem 4: ‖M‖ ≤ CN², ‖A_𝒮‖ ≤ CN²log(e+N) for (J), \|Z\| = 0, and for real-analytic kernels in the plane | VALID | new |
| Proposition 5: \|Z\| > 0, larger exponents for n ≥ 3 | VALID | new |

**No gap, no required fix.** All statements depend on lemmas of part 2 (S1)–(S9); I had checked these line by line in the second paper audit of the draft, and I checked again that they are used with their hypotheses. What I recommend for the paper and the sheet is in Section 4.

## 1. Line by line

**1.1–1.3.** The quoted lemmas are quoted correctly. (S5) is Steps 2–4 of the main lemma of part 2 with two changes: the sets q′(R) lie in P_R ⊃ R, and σ1_Q replaces σ. This is correct because σ1_Q(P_R) ≤ Cσ(R) and the maximal function with respect to σ1_Q is bounded on L^{r′}(σ1_Q). The three consequences (1.3) of "seeing" are right; the third one uses the transposed operator, so it is about the same pair of cubes.

**Lemma 2.** dist(P,∁Q) ≥ (2^{(i+r_0)/2}−2^{r_0})ℓ(R) ≥ t·2^{r_0}ℓ(R) for i ≥ r_0+2log₂(t+1). The family itself does not depend on t. Right.

**Lemma 3 (the new point of Theorem 1).** One visible direction u_0 is enough, because the cube that sees R is outside R but inside tR ⊂ Q̄. The cubes R̂ form a Carleson family in one of the lattices 𝒟^α; the disjoint sets E(R̂) do not depend on Q; a cube is R̂ for boundedly many R. For p ≥ 2 the random sum is bounded by 1_{Q̄} and Hölder needs only p/2 ≥ 1. The dual statement uses −u_0 and the same family 𝒮′. Right.

**Lemma 4.** The compactness argument is right: if x_k → x and the bad sets have measure ≥ ½, then F(x_k,·) → F(x,·) > 0 almost everywhere gives a contradiction. The map q ↦ q\* need not be injective; this costs γ^{−n}.

**Section 2.** p ≥ 2: 1/p+(1/p′−½) = ½ and N^{p′/p} ≤ CN. Lemma 5: if 0 ∉ conv O, then O lies in {u·e > 0} for some e, so ∫_{u·e>0}Ω_j = ∫Ω_j = 0 and (J) fails at e. The number of steps is at most n by Carathéodory's theorem for cones, with uniform constants by openness and compactness. Each step costs N^p, the first one also changes σ into w. The exponents after Lemma 5: 1/p−1/(p²n) < ½ for p ≥ 2 and 1/p−1/(pp′n) < 1/(2(p−1)) for p ≤ 2. Right.

**Section 3 (Proposition 6).** I recomputed everything. (3.1): w(B_i) ≈ N^{2q−1}2^{−inq}. 3.2(ii): the exponents of 2^k cancel in the sum "from inside"; "from outside" converges because α > n; the bound Θ = N^q is the mass of g. 3.3: the critical cubes are those with side ≈ 2^{−i} that contain the core and B_i. 3.4: |I| ≈ N equal contributions. 3.5: the only place where Ω(u) = 0 is used is |K(x−y)| ≤ C2^{in}(v_i(x)+2^i|y|); the first term is summed over N peaks and gives exactly N·N^{q−1}, which needs α < n+q; the mass of the core is harmless because the last L_0 levels have no peaks; the background annuli contribute N^{2q−1}·N^{−(q−1)}. The duality for p ≥ 2: (2p′−1)(p−1) = p+1. Right.

**Lemma 7.** Step 1: (4.1) with x′ = x_0 gives boundedness of T_j(ν1_{B_ϱ}) off Γ near 0; the cut-off costs only ∫|x−y|^{1−n}dν. Step 2: the weak type inequality for a measure on a closed null set follows by mollification and Fatou's lemma off the support; the two exceptional sets have at most half of the ball, and Γ is null, so x\* exists. The integral over x of the last kernel is bounded uniformly in r. Step 3: g_r ∈ C_c^∞ has mean zero, so it belongs to H¹ and Uchiyama's inequality may be used with a constant that does not depend on r; Fatou's lemma, and μ(V) ≤ liminf∫_Vφ_s∗μ for open V because μ ≥ 0. So μ is absolutely continuous. Right. (J) is used only here.

**Lemma 8.** The negation gives a counterexample for every choice of the five parameters, so the coupled choice θ = 2^{−2mn}/m is allowed: the grid has 2^{2mn} cubes, hence ν_m(W) ≤ 1/m. The additive constants b_{j,m,ϱ} may diverge; only the oscillation of T_j(ν1_{B_ϱ}) on W is used, and it is O(ϱ^{−1/2}). ν ≠ 0 because ν(R_∞) ≥ 18^{−n}. The case (3) is needed only if limit configurations exist. Right.

**Section 5.** σ1_Q(P_R\*) ≤ C(K_0)σ(R) for cubes that are not bad. Type 1: ϑ = p/(3p−2) cancels the powers of N. Type 2: (5.2) and (5.3) hold for each h; with the weights 2^h the sum is N^{2p}Σ_h2^hmin(1,bη^h) ≤ CN^{2p}b^κ for b ≤ 1 (since κ < 1 and 2η ≤ ½) and for b > 1 (since log2/log(1/η) ≤ ½ < κ). N^{2p}b^κ = 2^{−iκ}(K^{1/(2p−1)}N)^p. C_1 does not depend on K_0, because the bad cubes are removed before the families are thinned. Right.
*Remark.* The set G_h is not needed: (5.2) with σ1_Q in place of σ1_{G_h} is enough for the argument.

**Section 6.** Proposition 9: Sawyer's theorem for the dyadic maximal functions; along principal cubes sums and suprema are comparable, so M itself absorbs the bad cubes (factor 1/K_0) and the cubes of type 3 (factor 1/M_0); C_3 does not depend on K_0, M_0, because the passage from F to e(F) uses only w(e(F)) ≥ ½w(F). Lemma 10: as in part 2, with m_σ ≤ CK^{1/(p−1)} in place of a power of N. Right.
Lemma 11. Step 1: the expansion of Â in powers of |ξ_2| has the coefficients c^±_{j,l}(ψ_1D^lh)^; comparison with a polynomial gives D^lh = 0 for the first l ≥ 1 with c_{j,l} ≠ 0, which exists because m_j is real-analytic and not constant. l depends only on the ray, so h_k is one polynomial. Step 2: the growth ϱ^{5/2} allows only degree ≤ 1. Step 3: a functional on functions of mean zero that is supported at 0 and has the homogeneity λ² vanishes. Step 4: the transform of ρdρ on a ray is −(ξ·v−i0)^{−2}. Step 5: identity (6.3) is right with its sign (checked by hand for e^{ilφ}, and numerically in Section 6 below); the maximum principle for the graph Laplacian with positive weights gives b_{jl} = b_{jk}. Right.

**Section 7.** (7.1) holds because C_\* is an open cone and W_a+C_\* = W_{a+1}. On {k = a}, a ≥ 2, the direction of x is invisible, so K(x) = 0; this gives the decay 2^{−(l−i)}. The powers of N cancel to N^q in all three ranges of l−i. In 7.4 the family satisfies (J) for small ϱ, and s = n. p ≥ 2: (p′s−1)(p−1) = p(s−1)+1. Right.

**Corollary 3 and the examples.** Right. For a one-sided family (all Ω_j supported in one closed half-sphere) (J) fails, by the argument in Lemma 5.

## 2. Degenerate and critical cases that I tried

n = 1; one Ω_j ≡ 0; Ω_j complex; Z a finite set, a hyperplane, a set with interior; p near 1; b = 1 in 5.3; the weight of two half-lines of part 2 (K ≈ N⁴ for p = 2, one cube with norm N²: consistent with Theorem 2(b), since K^{1/3}N = N^{7/3}); one Riesz transform: it has *no* limit configuration, because T(ν)(x)−T(ν)(x̃) > 0 for a point x and its mirror image x̃; so Theorem 4 holds for R_1 in every dimension with the same proof, in accordance with part 2. In the same way for every Ω ∈ C^∞ with Ω(u)u_1 > 0 for u_1 ≠ 0.

## 3. Comparison with the additions A1–A5 of the audit of part 2

I checked A4 and A5 line by line; this is their second check. (A2, A3 and, in the form of Remark 9.4 of the draft, A1 were checked in the paper audit.) **A4: VALID. A5, with Lemma C′: VALID.**

*Points of A5 that I tried to break.* The set on which all functions U_j vanish has positive measure in one component of int P∖supp μ. A stratification with the frontier condition exists for real-analytic subsets of the sphere (Łojasiewicz). Only strata of larger dimension can accumulate at a point of a stratum, so near a point of ∂G in a stratum of the largest possible dimension h the support of μ lies in this stratum. For h ≤ n−2 the complement of the stratum is connected, for h = n−1 one side is enough. (J) gives a non-constant m_j on the normal space, hence a kernel k_j ≢ 0 there. The factor s^{h−n} in the asymptotics tends to infinity because h < n. All right.

*Two independent proofs?* Yes.
- **Lower bound** (exponent μ_p, power 2 of N). Same idea (Buckley's weight and additional masses of w in an invisible direction), two different constructions: peaks at points with a power α ∈ (n,n+q) here, tubes around segments with the power n there. Both are for all C^∞ families with a common zero. The one here is shorter (no lemma on shells).
- **Upper bound.** Different mechanisms. Here: F. and M. Riesz theorem from Uchiyama's inequality, then return from F(R) to R with the norm and a sum over the generations. It needs only C^∞ and |Z| = 0, and gives CK^{μ_p}N directly. A5: bilinear form, unique continuation, stratification. It needs real-analytic kernels, but gives CN² without a logarithm, and CK^{μ_p}N follows by interpolation with CK^{1/p}N^{1/p′}.
- So part 3 is stronger in the class of kernels and for the plane without (J); A5 is stronger for the power of the norm. Neither contains the other. A5 also contains one Riesz transform (its property (R)), hence A3.
- A1 (Banach function spaces) remains and can use all bounds for p = 2. A2 becomes part of the statement on [w]_{A_p} (Section 5, B2).

## 4. Recommended form

**4.1 The final result** is one theorem with two parts, for a finite family of homogeneous kernels, C^∞, not all zero.

| | power γ of [w]_{A_p} (times N) | power β of N alone |
|---|---|---|
| (J), Z = ∅ | λ_p, sharp (part 2) | 3/2, sharp (part 2) |
| (J), Z ≠ ∅, \|Z\| = 0 | μ_p, sharp (part 3; real-analytic also A4+A5) | 2, sharp; without logarithm if real-analytic (A5), with log(e+N) if only C^∞ (part 3) |
| (J), \|Z\| > 0 | μ_p ≤ γ < θ_p; γ > μ_p possible for n ≥ 3 (part 3) | ≥ 2; can be ≥ n (part 3) |
| not (J), Z = ∅ | θ_p, sharp (part 2) | 2, sharp (part 2) |
| not (J), Z ≠ ∅ | θ_p, sharp (parts 2, 3) | ≥ 2; = 2 for one Riesz transform (A3, A5); = 2 with log(e+N) for n = 2, real-analytic (part 3); no bound at all for one-sided kernels |

**4.2 The paper.** Part 3 should be merged into the draft, not published separately: it settles the main open point of the draft (its Section 10, item 1), and three theorems of the draft change. I recommend a new draft of about 35 pages:
1. *Theorem 1(a) of the draft* → Theorem 1 here (every family). Lemmas 2 and 3 here replace Lemmas 3.1, 3.2 and Section 3.1 (rotation) of the draft; the good cubes (Lemma 5.2 there) have to come first. Condition (ND) is then needed only for [w]_{A_p} ≤ CN^{2p} and for the remark on Banach function spaces.
2. *Theorem 1(b), (c), Theorem 2* stay. New: the upper bound of Theorem 2(b), and Proposition 6 as part (c) of the theorem on sharpness.
3. *Corollary 3 of the draft* → the table above for |Z| = 0. The sentence "we do not know the best exponent" and Section 10, item 1 disappear.
4. *Theorem 5 of the draft* → "‖A_𝒮‖ ≤ CN² if the Ω_j are real-analytic and (J) holds, and for one Riesz transform", with the proof of A5. This replaces both Section 9 of the draft and the version in `code_audit2/optional_A.diff` (which stays usable if A5 is not wanted: it is the case of one Riesz transform).
5. *Theorem 4 of the draft* → B2 below for all p; part (c) there is contained in Proposition 6.
6. New sections: Theorem 4 (plane) and Proposition 5.
If a shorter paper is preferred: items 1, 2 (only Proposition 6), 3 for real-analytic kernels, 4 and 5 give the complete power of [w]_{A_p} for real-analytic kernels with one compactness lemma (A5); the C^∞ case, the plane and |Z| > 0 can follow in a second paper.
**The new parts need two new paper audits.** A1–A5 have one proof and one independent check each, and no blind reconstruction.

**4.3 The sheet: accepted text** (it replaces Theorem t:dich and Proposition p:four of part 2 and Theorem t:class3 of part 3).

```latex
\begin{theorem}[one weight, a finite family of homogeneous singular integrals]\label{t:class3}
Let $1<p<\infty$, and let $T_1,\dots,T_M$ have the kernels $\Omega_j(x/|x|)|x|^{-n}$, where $\Omega_j\in C^\infty(\mathbb S^{n-1})$ has mean zero and not all $\Omega_j$ vanish identically. Let $m_j$ be the multipliers, $N_p(w)=\max_j\|T_j\|_{L^p(w)}$, and let $Z$
be the set of the common zeros of the $\Omega_j$ on the sphere. Let \textup{(J)} be the condition that for every $\xi\ne0$ there is $j$ with $m_j(\xi)\ne m_j(-\xi)$; by theorems of Janson and Uchiyama it means that $1,T_1,\dots,T_M$ characterize $H^1(\R^n)$. Put
$\lambda_p=\frac1{p+2}$, $\mu_p=\frac1{p+1}$, $\theta_p=\frac12$ for $p\ge2$ and $\lambda_p=\frac1{3p-2}$, $\mu_p=\frac1{2p-1}$, $\theta_p=\frac1{2(p-1)}$ for $p\le2$.

$($a$)$ The power of the characteristic. Let $\gamma$ be the best exponent in $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,[w]_{A_p}^\gamma N_p(w)$, for all $w\in A_p$ and all $\Lambda$-Carleson families $\mathcal S$. Then $\gamma=\theta_p$ if \textup{(J)} fails;
$\gamma=\lambda_p$ if \textup{(J)} holds and $Z=\emptyset$; $\gamma=\mu_p$ if \textup{(J)} holds and $Z\ne\emptyset$ has surface measure zero. These are all cases if the $\Omega_j$ are real-analytic. If \textup{(J)} holds and $Z$ has positive measure, then $\mu_p\le\gamma<\theta_p$, and
$\gamma>\mu_p$ occurs for every $n\ge3$.

$($b$)$ The power of the norm. Suppose that $Z=\emptyset$. Then $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,N_p(w)^\beta$ with $\beta=\frac32$ if \textup{(J)} holds and $\beta=2$ if it fails, and $\beta$ cannot be lowered. If $Z\ne\emptyset$, no $\beta<2$ is possible. In this case
$\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,N_p(w)^2\log(e+N_p(w))$ holds if \textup{(J)} holds and $Z$ has measure zero, and for all real-analytic $\Omega_j$ if $n=2$. The logarithm can be omitted if the $\Omega_j$ are real-analytic and \textup{(J)} holds, and for one Riesz transform.
\end{theorem}

\noindent For $p=2$ the three exponents in (a) are $\frac14$, $\frac13$, $\frac12$. Examples: the Hilbert transform and all Riesz transforms together ($\lambda_p$); $\Omega_j(u)=u_1^2u_j$, $j\le n$, $n\ge2$, or the single kernel with $\Omega=\cos^2\!\varphi\,e^{i\varphi}$ in the plane
($\mu_p$); one Riesz transform for $n\ge2$, every other single operator with a real kernel for $n\ge2$, and every single operator for $n\ge3$ ($\theta_p$).

\noindent\emph{Credit.} The condition \textup{(J)}: Janson \cite{Jan77}, Uchiyama \cite{Uch82}. That Uchiyama's theorem implies theorems of F.\ and M.~Riesz type: Brummelhuis \cite{Bru89}. For $X=L^p(w)$ the bound with $\beta=2$ is stated by Nieraeth \cite[Theorem~A]{Nie} for every
non-degenerate linear operator; the proof in the arXiv version covers one operator with $Z=\emptyset$, but not one Riesz transform. New as far as we can tell: (a), and (b) except $\beta=2$ for one operator with $Z=\emptyset$.
\emph{Open:} the exponent $\gamma$ if \textup{(J)} holds and $Z$ has positive measure; the power of the norm for $n\ge3$ if \textup{(J)} fails and $Z\ne\emptyset$ (except for one Riesz transform and similar operators); the logarithm in (b); kernels that are not smooth or not homogeneous.
```

The last sentence of (b) rests on A3, A5 (one proof, one check); the sheet should say so, or leave the sentence out until there is a blind reconstruction. *Not to be written:* that the results hold for all Calderón–Zygmund kernels; that Theorem A of Nieraeth is false; that the power of N is known in all cases.

**4.4 Comments on Section 12 of the audited file.** Its text is correct. I prefer the text above, because it contains part 2, separates the two powers, and does not claim a sharp power of N where a logarithm is left.

## 5. Two additions (mine; they need a second check)

**B1 (when is A_p necessary?).** *Let C(𝒯) = {ru: r > 0, u ∈ S^{n−1}∖Z}. Every weight w with N_p(w) < ∞ belongs to A_p if and only if C(𝒯) is not contained in a closed half-space. In this case [w]_{A_p} ≤ CN_p(w)^{pk}, where k ≤ n+1 is the smallest number of vectors of C(𝒯) with sum 0.*
Proof. Let C(𝒯) not be contained in a closed half-space. By separation 0 ∈ conv(S^{n−1}∖Z), so 0 = Σ_{t≤k}α_tu_t with α_t > 0, u_t ∉ Z, k ≤ n+1. Let q be a cube with centre z_0 and side ℓ, z_t = z_{t−1}+Aℓα_tu_t, so z_k = z_0, and let q_t be the cube with centre z_t and side ℓ. For large A the cube q_{t−1} sees q_t. With f = min(σ,s)1_q, for which f^pw ≤ f, and s → ∞:
⟨σ⟩_q^{p−1}⟨w⟩_{q_1} ≤ CN^p. By (1.3) w(q_t) ≤ CN^pw(q_{t−1}). So ⟨w⟩_q⟨σ⟩_q^{p−1} ≤ CN^{pk}. Conversely let u·e ≥ 0 on S^{n−1}∖Z. This set is open, so u·e > 0 there, and K_j(x−y) = 0 for (x−y)·e ≤ 0. Take w(x) = e^{−x·e}. The norm of T_j on L^p(w) is the norm on L^p(dx) of the convolution with K_j(z)e^{−z·e/p}. This kernel differs from K_j1_{|z|<1} by a function that is
O(|z|^{1−n}) for |z| < 1, and its L¹ norm on |z| > 1 is at most C∫_{S^{n−1}}|Ω_j(u)|(1+log⁺(p/|u·e|))du < ∞. So N_p(w) < ∞, but w ∉ A_p. ∎
For one operator with Ω(u_0)Ω(−u_0) ≠ 0 this is Stein's theorem (k = 2). It shows that (J) implies the necessity of A_p (by the first step of Lemma 5). For one-sided kernels no function of N_p(w) alone bounds the sparse operators, not even for w ∈ A_p: take w = A on {x·e < 0} and w = 1 on {x·e ≥ 0}; then N_p(w) ≤ 2N_p(1), and the average over a cube with centre 0 has a norm ≥ ½A^{1/p}.

**B2 (the characteristic against the norm, all p).** *(i) [w]_{A_p} ≤ CN^p if Z = ∅ and [w]_{A_p} ≤ CN^{2p} if |Z| = 0. (ii) If Z ≠ ∅, there are w_i with N_p(w_i) → ∞ and [w_i]_{A_p} ≥ cN_p(w_i)^{2p}, for every 1 < p < ∞.* (i) is part 2 and Lemma 4. Proof of (ii). Let e_n ∈ Z, let d_−, d_+ be the distances to the half-lines {x′ = 0, x_n ≤ 0}, {x′ = 0, x_n ≥ 4}, and
w = min(1,N^{−p′}+d_−)^{n(p−1)}·min(1,N^{−p}+d_+)^{−n}. By Lemma S of A2 (for q = p, and for q = p′ and the dual weight) the two factors give operators with norms ≤ CN. The interaction from the first half-line to the second one is estimated as in the proof for p = 2, with |K_j(x−y)| ≤ C(|x′|+|y′|)(x_n−y_n)^{−n−1}, Hölder's inequality and ∫_{|x′|<1}|x′|^p(δ+|x′|)^{−n}dx′ ≤ C,
which holds because p > 1; the other direction is bounded by the size of the kernel. So N_p(w) ≤ CN, while on a cube of side 10 the averages of w and σ are ≥ cN^p and ≥ cN^{p′}, and p+p′(p−1) = 2p. Finally N_p(w) ≥ cN: there is a visible direction that is not parallel to e_n, so some |T_jf| ≥ c on a ball around a point of the second half-line, where f is the indicator of a ball on which w = 1. ∎

## 6. Own numerical tests (not used in the proofs)

*Test 1, `prop6_norm.py`* (n = 2, p = 2; the weight of 3.1 with N peaks, radius of the peaks 0.3·2^{−i}, polar cells around 0 and around each peak, **with** the interaction of neighbouring cells, which the test of the constructor leaves out; ‖A_𝒮‖ from below by one function):

| N | ‖T‖/N, R_1 | ‖T‖/N, cos²φe^{iφ} | ‖T‖/N, x_1x_2\|x\|^{−4} | ‖T‖/N, e^{iφ} (no zero) | ‖A_𝒮‖/N² ≥ | K/N³ ≥ |
|---|---|---|---|---|---|---|
| 6 | 6.57 | 5.59 | 3.11 | 13.4 | 0.714 | 0.524 |
| 12 | 5.17 | 4.33 | 2.65 | 18.3 | 0.625 | 0.401 |
| 24 | 5.17 | 3.61 | 2.69 | 30.4 | 0.576 | 0.346 |

So ‖T‖ ≈ N, ‖A_𝒮‖ ≈ N², K ≈ N³ if the kernel vanishes in the direction of the peaks; without the zero ‖T‖/N grows, as it must by part 2.
*Test 2, `lemma11_check.py`*: the identity of Lemma 11, Step 5, for random lines, weights and complex numbers b_k, with the multiplier constants from Bochner's formula: relative error below 4·10^{−13}, all g_{kl} > 0; the matrix of the graph Laplacian has corank one.

## 7. Literature

Read: Brummelhuis 1989, Section 1: Theorem 1.2 there (a measure whose transform lives in a closed cone F with F∩(−F) = {0} is in H¹) is derived from Uchiyama's theorem by Poisson regularization; the credit in the audited file is right. Uchiyama, Janson, Nieraeth, Lerner, Treil: read for the paper audit.
Searched (22 December 2026, 06:52 PT): one homogeneous operator and lower bounds by the characteristic; zeros of Ω and weights; sparse operators against maximal functions with a logarithm; m-linear operators and multiple weights. Related, not containing the claims: Watson and Wheeden (Trans. Amer. Math. Soc. 351 (1999), 4127–4171) and Ojanen, arXiv:math/9807085 (sufficient conditions on rectangles attached to the set where a rough Ω is large);
Lerner and Moen, arXiv:1212.0571 (one-supremum bounds with a logarithm; the proof of Lemma 10 is of this kind); Karagulyan and Lacey, arXiv:1802.00954 (maximal sparse operators); arXiv:2612.32143 (19 December 2026; upper bounds for rough homogeneous kernels). *Verdict:* as in Section 0; Lemma 10 should be called standard.

## 8. The question of the source

*Text.* "… we can (at least, as a first approximation) forget about the Calderón–Zygmund theory altogether and just consider sparse operators A_{𝒮,m} instead. How much information will be lost on this way?" It is asked for weighted norm inequalities and for m-linear operators; it has no single formal version.

**Linear operators, scalar weights: yes, in a fair reading it is now answered.** (1) All operators together: nothing is lost (known in substance). (2) All operators with T1 = T\*1 = 0, two weights: the loss can be infinite, and its size is known in terms of the ratio of consecutive scales. (3) The same class, one weight: exactly one logarithm. (4) One operator or a finite family with smooth homogeneous kernels, one weight: a power of the characteristic is lost,
one of three, and which one is decided by H¹ and by the common zeros of the kernels; complete for real-analytic kernels. This names the lost information: cancellation in (2), (3), and in (4) the directions that the operators do not see and the control of the A_∞ constants.
*What a critical reader may still miss:* single operators that are not of convolution type or not smooth; |Z| > 0; endpoint estimates (p = 1) for one operator; matrix weights, where only one case is known; and the comparison is with the supremum over all sparse families, not with the family that depends on f.
So I would write: "answered for linear operators and scalar weights in the precise versions listed below", and keep the status **partial**, because the question is a programme and is asked for all m.

**m-linear operators, m ≥ 2.** Only version (1) is known (Theorem t:class of the sheet, for all m). Missing:
1. *Classes with cancellation* (T(1,…,1) = 0 and the same for all transposes), m+1 weights: analogues of (2) and (3). With f_2 = … = f_m = 1 the sparse operator becomes the linear one, so the sparse side of the examples transfers; the upper bound for all T and all f_2,…,f_m is not written down.
2. *One operator or a finite family.* It is known only qualitatively that the boundedness of all m-linear Riesz transforms implies the condition A_{P⃗} (Lerner, Ombrosi, Pérez, Torres and Trujillo-González, Adv. Math. 220 (2009), Theorem 3.11). Missing are quantitative bounds [w⃗]_{A_{P⃗}} ≤ CN^s, the packing constants of the m+1 weights in terms of N, and the examples.
3. *What replaces (J).* For each i the operator f_i ↦ T(1,…,f_i,…,1) is linear with the multiplier m(0,…,ξ_i,…,0), so (J) for these m families is the natural first candidate; whether it is sufficient is not clear.
4. *Tools.* Duality is not available if the target exponent is ≤ 1, and testing theorems for m-linear positive dyadic operators are more complicated than for m = 1.
A reasonable next target is m = 2, both exponents of the factors in (1,∞), target exponent > 1, and all bilinear Riesz transforms.

## 9. Minor remarks (optional)

1. 5.3: G_h can be omitted (Section 1). 2. Theorem 4: say that by Lemma 7 the case (J) needs no property (D), and add R_1 for all n (Section 2). 3. Section 10: Theorem A of Nieraeth follows for X = L^p(w) without a logarithm for real-analytic families with (J) and for R_1 (A3, A5). 4. Definition of "sharp": the families 𝒮_i are 2- or C_n-Carleson, so the statement is for Λ ≥ C_n; the same holds in Corollary 3 ("for every Λ" is meant for the upper bound).
