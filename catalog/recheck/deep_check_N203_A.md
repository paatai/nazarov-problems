Curated by Paata Ivanisvili

# Deep check A (first independent check): N203, sample complexity of worst-case trace reconstruction

Independent check of the literature claims, done Dec 21–22, 2026 (Pacific time), read-only for git. Papers, sources and scripts were kept in `/tmp`. No other check of N203 was used: the sweep and openness files were not read, and the parallel report B was unfinished (I saw only its header, after the verdict below had been written). No formalization was used.

## 1. Verdict

- **N203: PARTIALLY SOLVED.** This is the right status even if all claims are correct (Section 2).
- **Lower bound, "T(n) is not polynomial": the proof is complete and correct.** For every fixed deletion probability q ∈ (0,1), T(n) ≥ n^{c log log n}. I read the whole human-readable proof line by line, re-derived every estimate, and found no gap. The source is an unrefereed manuscript without named human authors. A second independent check is needed before the sheet may use it.
- **Quasipolynomial upper bound (Burudgunte–Valiant–Wang): the proof is complete and correct** up to small fixes, all supplied in Section 9. Unrefereed preprint.
- **Open:** the order of growth of T(n) between n^{c log log n} and exp((log n)^C).

## 2. What the sheet asks, and which statements would answer it

The verbatim question of the source (Nazarov–Peres, p. 1) is: "Given δ > 0, **how many samples are needed** so that there is a choice of X̂ that satisfies P_x[X̂ = x] ≥ 1−δ for every x ∈ {0,1}ⁿ?" The sheet restates it as "Determine the growth of T(n) … for fixed q and δ. In particular, is T(n) bounded by a polynomial in n?" So there are two questions.

| Question | What would answer it | State after this check |
| --- | --- | --- |
| Q1: the growth of T(n) | upper and lower bounds of the same order, at least for log T(n) | open: c log n·log log n ≤ log T(n) ≤ (log n)^C |
| Q2: is T(n) polynomial? | a superpolynomial lower bound, or a polynomial upper bound | answered: **no** (lower bound below) |

The lower bound answers Q2. The upper bound does not answer Q2, but it shows that T(n) is quasipolynomial, so the two bounds together fix log T(n) up to a power of log n. Q1 remains open.

## 3. Sources and provenance

- **[LB]** *Quantitative lower bounds for trace reconstruction*, manuscript without named human authors, dated Sept 24, 2026, released Oct 6, 2026, 42 pages, DOI 10.83295/x4x9-capg (version 1). Unrefereed. The TeX source was read; it has not changed since its release.
- **[BVW]** A. Burudgunte, P. Valiant, H. Wang, *Quasipolynomial trace reconstruction*, arXiv:2607.04073, v1 (only version), July 5, 2026, 46 pages. Unrefereed preprint; no automated assistance is mentioned. TeX source read.
- **[UB2]** Two companion manuscripts of [LB], both dated Oct 5, 2026, also without named human authors, claim the better upper bound exp(O(log³n (log log n)⁶)) for fixed q. The sheet speaks of two manuscripts in total; there are three.

## 4. Lower bound: statement and match

**Quoted ([LB], Theorem 1.1).** "Fix s ∈ (0,1] and 0 < c < 1/(4 log 2). Along every sequence of instances (n,q) with n → ∞, q ∈ (0,1), and q³ log n → ∞, T_{q,s}(n) ≥ n^{c log(q³ log n)} eventually. All logarithms are natural. In particular, for each fixed deletion probability q ∈ (0,1) and fixed positive success probability s, the required sample number is n^{Ω(log log n)}." Theorem 1.2: for fixed q, n^A · min_{x≠y∈{0,1}ⁿ} TV(𝒟_q(x), 𝒟_q(y)) → 0 for every A > 0.

| Item of the sheet | [LB] | Match |
| --- | --- | --- |
| deletion channel, bits deleted independently with probability q, surviving bits concatenated | the same; complete traces | yes |
| T(n) = T(n,q,δ), success ≥ 1−δ for every x ∈ {0,1}ⁿ | T_{q,s}(n) with s = 1−δ; estimator may be randomized, unlimited computation | yes |
| fixed q ∈ (0,1), fixed δ ∈ (0,1) | every fixed q and every fixed s ∈ (0,1] | yes |
| "bounded by a polynomial in n?" | T_{q,s}(n)/n^A → ∞ for every A | answered: no |

The bound holds for all large n, not only for a subsequence.

## 5. Lower bound: table of the whole proof

Notation: δ = min(q,1/2), Λ = δ^{−3}, Tr = trace law at deletion rate δ, ov = 1−TV, N_i = target lengths, "o(ε)" is uniform over the blocks.

| Item of [LB] | Verdict | What was checked |
| --- | --- | --- |
| Section 1: TV ≤ H ≤ √(2TV), tensorization, H² ≤ χ², reduction q → δ | VALID | re-derived; 1−q = (1−δ)(1−(q−δ)/(1−δ)); log(δ³log n) = log(q³log n)+O(1) since q/2 ≤ δ ≤ q |
| Parameters of Section 2 (B, ζ, D, ε, b_i, N_i, d_i, Δ, r_i) | VALID | (1−ζ)((B−1)/4−.05)/(B log 2) → 1/(4 log 2) as B → ∞, ζ → 0. After the 5·2^B blocks of depth 2 the exponent is 2.20+2^B |
| **Lemma 2.1** (scale margins) | VALID | a₀(b) = 2^{−b}(1−(2^b−1)ε) ≥ a₀(B), and Dε ≤ 2^{−4B−100}, so log N₀ ≥ c_B(log n)2^{−BD} ≥ c_BΛH^ζ with H = δ³log n. Hence (D+1)^hΛ = o(ε log N₀) for each fixed h. This one estimate pays for all later losses |
| **Definition 2.2** (level invariant) | consistent | three parts: projection to genuine traces with error E_i ≤ ℓ_i(i+1)Δ; score ‖dν/dμ−1‖²_{r_i} ≤ N_i^{−d_i}; overlap ≥ ω of the traces of x_i^{k}, x_i^{k+1} for some k with ℓ_i ≤ k ≤ C^{2Bi+M_B}ℓ_i |
| **Proposition 2.3** (construction at every scale) | VALID | induction from 4.1 and 5.1 |
| **Lemma 3.1** (multilinear moments) | VALID | ‖b+vZ‖_t² ≤ b²+2.5t v² for even t (both cases computed); iteration gives (2.5t)^{r/2}h^r‖A‖₂, which is better than the stated (C₁th)^r |
| **Lemma 3.2** (overlap 2/3 for w^{FP}, w^{FP+P}) | VALID | g(k+½) ≤ FP and P ≤ g/2 hold; the number of visible long chunks is hypergeometric with sup O((ωg)^{−1/2}); p_{m+1}−p_m is the difference of a unimodal sequence, so each step costs at most max p_m; total O(P/√(ωg)) = O((ωC)^{−1/2}) |
| Paired hiding | VALID | ω²U⊗U lies below both product laws; given a hidden flag and both outputs the orientation is a fair bit |
| **Lemma 3.3** (clipping) | VALID | P(G_x < ½) ≤ (2N^{−ρ})^{r_i}; with r_i ≥ 2·10⁸2^{10B}(d_D+B+1)log n/log N_i and ρ ≥ 2^{−4B−10} the bad mass is o(Δ); ratio c′G_y/G_x with c′ = 1+o(Δ) |
| Section 4.1–4.2: words, marks, density of the mark list, kernel (4.1)–(4.4) | VALID | re-derived; also verified exactly in rational arithmetic for seven small words (all lists), including the projection to the genuine trace law |
| **Lemma 4.2** (‖A_r‖₂² ≤ (C/δ)^r(u/m)^{r/2}r^{−r/2}) | VALID | sup over the longest gap costs O(r+1) against 1/f(l)²; binomial convolution bound by tilting; sum over tuples by the exponential trick with τ = r/u. Numerically the ratio of the two sides without the constant C is 0.5–1.3 (δ = .5, .3; r = 1, 2) |
| Common mass of W₀^k, W₀^{k+1} | VALID | second moment ≤ exp(CΛ) because δ^{−4}·k/m = δ^{−3}; Paley–Zygmund, positive association, and the overlap of the two counts give ω = exp(−C₉Λ) |
| Section 4.4: preliminary law, exact projection, typical metadata, high degrees (4.12) | VALID | X = ⌊(J+K)/2⌋−ΣE_i; factor per degree N^{−η/4+o(1)} = N^{−.001+o(1)}; degrees ≥ 3000 give N^{−2.3} |
| **Lemma 4.3** (finite differences of the kernel) | VALID | T_h^{±1} = 1+V_h±D_h; Fourier side θ^b(e^{it}−1)^b(1−θ+θe^{it})^g; Parseval and inversion. Numerically the ratio of the two sides converges to a constant as m → ∞ (7 patterns, v′ ≤ 3) |
| Localization to disjoint regions, tail τ_r | VALID | centres differ by ≥ ¾m, radii m/8; Hoeffding tail exp(−cm/K) = exp(−N^{η+o(1)}) |
| **Lemma 4.4** (gap sums) | VALID | two longest gaps cost (Km)^{−1}, each free gap λ = √(K/m); a bounded internal gap costs m^{−1/2} instead of λ |
| (4.17)–(4.20): coefficient differences | VALID | exponents recomputed: worst nonlinear term J^{−1/2}(Km)^{−1/2}m^{−7/2} = N^{−9/4+4η} = N^{−2.234}; singleton term N^{−3.394}; comparison with the pure word N^{−3/2+5η/2} = N^{−1.49} |
| **Proposition 4.1** (initial pair, exponent 2.20) | VALID | clipping with 2.22 > 2.21; overlap of x₀^{k₀}, x₀^{k₀+1}: Lemma 3.2 for the pure word, replacement cost √(3N^{−1.4}·N^{1+o(1)}) = N^{−.2+o(1)}; ℓ₀ ≤ k₀ < Cℓ₀ |
| **Proposition 5.1** (one amplification block) | VALID | assembled from 5.2, 5.3, 6.1, 7.1, 3.3 |
| Section 5.1–5.2: nested words, exponents a_j, κ_j, counts P_j, h_j, t_j, J | VALID | a_j = 2a_{j−1}+ε, a_b = 1, 2κ_j−κ_{j+1} = 2ε, Σκ_j < 1, t_j and J equal N^ε up to e^{O(DΛ)}, h_j/S_j ≤ C²h_{j−1}/S_{j−1}; identities checked symbolically for b = 2,…,8 |
| **Lemma 5.2** (signed binomial smoothing) | VALID | \|σ̂(t)\| ≤ 2^{s(s−1)/2}\|t\|^s, \|π̂(t)\| ≤ e^{−gt²/8} |
| **Lemma 5.3** (overlap of nested words) | VALID | Lemma 3.2 for the pure word, then replacement of at most L^j old atoms. Margins: a₀d−a₁ > .03 and 2a₀d > 1.06 for b = 2, d ≥ 2.20; a₀d > 1+2^{−B} in the main phase. The refined comparison (5.13) for b = 2 was re-derived |
| Section 6.1–6.2: tree of windows, local and global pairs, prefix formula | VALID | re-derived; also tested by program for b = 2, 3 (all windows, random bits): prefix formula, total length, common global offset in the middle half |
| **Lemma 6.1** (projection to the genuine trace) | VALID | on the fit event every motif lies in its own window, so all side pieces are pure; test program: the pieces give back the word atom by atom; P(no fit) ≤ exp(−N^{ε/2}) from T_j²/(T_{j+1}t_j) ≥ N^ε |
| Section 6.4: law of the hidden bits given the report | VALID | the report is generated from pure runs under both hypotheses and for every orientation; Markov for the third condition |
| (7.1)–(7.3): conditional densities, high degrees | VALID | at most L∏_{j≥2}T_j negative leaves for fixed bits; margin a₀d−Σ_{j≥2}κ_j > 2^{−4B−7}(d+1), which needs d > 2 for b = 2 |
| Section 7.2, (7.4)–(7.7): coefficient recursion, parity terms, central labels | VALID | the difference of the two root values keeps exactly the odd terms, with factor 2 |
| Section 7.3: odd vertex with one active child | VALID | this child is signed; the local sum H_I occurs in no other argument, so Lemma 5.2 applies; exponent ε(s_*+1) ≥ 100(d_D+r_*+B+10) beats all counts |
| Section 7.4: forced binary subtree, sums over extra labels | VALID | every odd vertex has ≥ 2 active children, so ≥ 2^b leaves; extra leaves cost L each, extra inner vertices T_{j+1} each, in total N^{−λ_d} per extra leaf |
| Section 7.5, (7.9)–(7.15): factorization over groups, joint kernel bound, recursion | VALID | sup ≤ CL²ω^{−2}(T_{j+1}t_j)^{−1/2}t_j^{−1/2} with the shared global offset kept; ℓ¹ ≤ L²; exponents 2^{b−j−1} |
| Section 7.6: exponent (b−1)/4 | VALID | 2^{b−j−1}·κ_{j+1}/2 = 1/4 + O(ε) for each j; bookkeeping checked symbolically (b ≤ 8) and numerically for every block (B = 2, 3, 5, 8) |
| **Lemma 7.1** (score of the new pair) and closure of the induction | VALID | margin .03 against the required .01; E_i ≤ Δ+(ℓ_i/ℓ_{i−1})E_{i−1} |
| **Lemma 8.1** (genuine traces, padding, product law) | VALID | TV of m traces ≤ √(m n^{−d_D})+2mn(D+1)Δ |
| **Theorem 1.2** | VALID | B = 2, ζ = ½: d_D = 2.20+.2D → ∞ |
| **Theorem 1.1**, including every s > 0 | VALID | two-point test gives success ≤ 2/3 for m ≤ a n^{d_D}; g independent gadgets give (2/3)^g < s by factorization of the posterior |

Cited facts (Hoeffding's inequality, positive association of increasing functions of independent variables, the factorization ∏(1−z^{2^v}) of the Thue–Morse polynomial) are elementary and were re-derived, not quoted.

## 6. Lower bound: the proof in my own words

Fix q and put δ = min(q,½). A trace at rate q is a further random deletion of a trace at rate δ, so it is enough to work at rate δ. Λ = δ^{−3}, H = δ³log n → ∞. Fix B ≥ 2 and small ζ > 0; D = ⌊(1−ζ)log H/(B log 2)⌋ is the number of steps, ε = 2^{−4B−100}/(D+1). All constants to the power (D+1)^h, all powers of L = 2^{s}, s = O_B((D+1)²), of ω^{−1} = e^{O(Λ)} and of the moment orders are N^{o(ε)} at every scale N ≥ N₀, because log N₀ ≥ cΛH^ζ.

**What is carried along.** At length N there are two different words x, y of the same length ℓ ∈ [N/2, N] with

1. laws μ, ν on some auxiliary space, ν ≪ μ, and one kernel 𝒦 with 𝒦μ ≈ Tr(x), 𝒦ν ≈ Tr(y) up to n^{−50d_D}, and with small score Z = dν/dμ−1: ‖Z‖²_{L^r(μ)} ≤ N^{−d} for a large even r (r ~ log n/log N times a constant);
2. an integer k, ℓ ≤ k ≤ ℓN^{o(ε)}, such that the traces of x^k and x^{k+1} have common mass ≥ ω = ω(δ) > 0.

By tensorization of the Hellinger distance, (1) gives TV(m traces of x, m traces of y) ≤ √(mN^{−d}) + negligible. So one needs about N^{d} traces. (An auxiliary space is needed because the genuine laws never dominate each other: each word has a full-length trace that the other one cannot produce.)

**6.1 Tools.**

- *Moments.* For independent centred Z_v with ‖Z_v‖_t ≤ h, t even: ‖Σ_{|S|=r}A(S)∏_{v∈S}Z_v‖_t ≤ (2.5t)^{r/2}h^r‖A‖_{ℓ²}. Proof: ‖b+vZ‖_t² ≤ b²+2.5t v² (expand if |v| ≤ |b|/t, triangle inequality otherwise), then condition on all but one variable and use Minkowski in L^{t/2}.
- *Lifting.* If ov(Tr(w^k),Tr(w^{k+1})) ≥ ω and F ≥ CkP with Cω large, P large, then ov(Tr(w^{FP}),Tr(w^{FP+P})) ≥ 2/3. Proof: cut both words into g ≈ 2FP/(2k+1) chunks of k or k+1 copies, with g/2 or g/2+P long ones in random order, and hide each label with probability ω by the common part. Among the visible chunks the number of long ones is hypergeometric with point masses O((ωg)^{−1/2}). Changing the total by one costs at most the largest point mass; P changes cost O(P/√(ωg)) = O((ωC)^{−1/2}).
- *Hidden orientation.* Put w^{k+E} on one side and w^{k+1−E} on the other side of a segment, E a fair bit. Both orders have the common part ω²U⊗U. So with probability ω² the two side traces are reported and E is still a fair bit. Many pairs give a hidden binomial displacement of the segment, and the side traces are reported completely.
- *Clipping.* If the two laws have densities G_x, G_y relative to a common law, with ‖G_x−1‖_r, ‖G_y−1‖_r ≤ N^{−ρ} and ‖G_x−G_y‖_r² ≤ N^{−d−.01}, then conditioning both on {G_x ≥ ½} costs P(|G_x−1| ≥ ½)^{1/2}, which is negligible as rρ log N ≫ d_D log n, and gives domination and score N^{−d}.

**6.2 One amplification step (depth b).** Let a₀ = (1+ε)2^{−b}−ε and suppose (x,y) is a pair at length N^{a₀} with exponent d, where d ≥ 2.20 if b = 2, and d ≥ 2^B+2.20 if b = B. The step produces a pair at length N with exponent d′ = d+(b−1)/4−.05.

*Words.* Let σ₀,…,σ_{L−1} = ±1 be the coefficients of ∏_{v<s}(1−z^{2^v}). U₀^+ = x, U₀^− = y. U_j^τ (τ = ±) consists of P_j words of level j−1, all of type + except those at the places ⌊P_j/2⌋+a, 0 ≤ a < L, which have type τσ_a. The lengths are S_j ≈ N^{a_j} with a_j = 2a_{j−1}+ε, a_b = 1. The new pair is U_b^+, U_b^−.

*Overlap for U_j^+.* Lifting applied to the pure word of P_j copies of U_{j−1}^+ gives overlap 2/3 for h_j and h_j+1 repetitions, h_j ≈ C h_{j−1}P_j. Replacing the pure units by U_j^+ costs at most h_jL·H²(U_{j−1}^+,U_{j−1}^−). In the main phase H² ≤ L^{j−1}N^{−a₀d+o(ε)} and a₀d > 1+2^{−B}, so the cost is o(1). For b = 2 the last step needs H²(U₁^+,U₁^−) ≤ N^{−2a₀d+o(ε)}: with one random window the terms of degree one cancel (Lemma 5.2), and only degree ≥ 2 remains; 2a₀d > 1.06.

*Observation.* The word U_b^± is cut by a tree. At the root, a central run of T_b words of level b−1 lies between J ≈ N^ε hidden-orientation pairs of pure runs; so the motif sits at a random place X in the central run. A vertex of level j+1 has T_{j+1} children; each child is a window of T_j words of level j−1 around the motif of one word of level j. The start of the u-th window is moved by Y_u = V_u+H_u: H_u comes from t_j ≈ N^ε pairs whose two members lie before and after the same window; V_u comes from pairs whose first member lies in part a ≤ T_{j+1}/4 and the second one in part T_{j+1}+1−a. For the windows in the middle half, V_u = V is the same sum of T_{j+1}t_j/4 bits, and the H_u are independent. The sizes T_j = N^{κ_j}, κ_j = a_{j−1}−3(2^j−1)ε, satisfy T_j² ≥ N^{ε}T_{j+1}t_j. So, except with probability exp(−N^{ε/2}), every motif stays in its window, all material outside the windows is pure, and the pieces are really pieces of the fixed word. One reports all side traces, and for each leaf (an old word of type ±) one sample of μ or ν. The kernel "apply 𝒦 at the leaves and concatenate" then reproduces the genuine trace law.

*Score.* The side report D₀ has the same law for both words, and given D₀ the unrevealed bits are independent and fair. With Q = μ^{⊗leaves} and leaf types τ_v^±, the conditional densities are G_± = E[∏_v(1+½(1−τ_v^±)Z_v) | D₀]. So G_+−G_− = Σ_S c(S)∏_{v∈S}Z_v and, by the moment bound, the part of degree r has square norm ≤ N^{o(ε)}N^{−a₀dr}Σ_{|S|=r}|c(S)|².
 (i) *High degrees.* For fixed bits at most L∏_{j≥2}T_j leaves are negative. Since a₀d−Σ_{j≥2}κ_j ≥ c_B(d+1) > 0, degrees above a constant r_*(B) contribute less than N^{−d′−1}.
 (ii) *Parity.* If a vertex has type t, a selected leaf below it has negativity ½(χ−σt) and an inner child has type 1−χ+σt, where χ, σ are evaluated at (label + random displacement). Expand everything into products of χ's and σ's and powers of t (t² = 1). In the difference of the two root types only terms odd in the root type survive. An odd vertex has an odd number of factors σ. If it has only one active child, the single factor σ(·+Y) is averaged over the hidden bits of H_u (or X), which occur nowhere else; the high-order zero of σ̂ makes the average ≤ N^{−ε(s+1)/2+o(1)}, smaller than any bound needed. If every odd vertex has at least two active children, then going down from the root one finds a complete binary subtree with **2^b leaves**. So r ≥ 2^b.
 (iii) *Branching terms.* All factors are ≤ χ, so |c(S)| is at most the probability that all the selected motifs are hit. Two selected windows u₁, u₂ under one vertex have displacements V+H_{u₁}, V+H_{u₂}. The probability that both hit given places is ≤ N^{o(ε)}(T_{j+1}t_j)^{−1/2}t_j^{−1/2}, and for fixed bits only L² pairs of places are hit, so the probabilities add up to at most L². Hence the sum of squares over the forced labels is ≤ N^{o(ε)}J^{−1/2}∏_{j=1}^{b−1}[T_{j+1}^{−1/2}t_j^{−1}]^{2^{b−1−j}}. Every extra leaf costs at most N^{−a₀d+Σ_{j≥2}κ_j+o(ε)} ≤ 1.
 (iv) *Exponent.* The 2^b old scores give N^{−2^b a₀d} = N^{−d+O(ε d)}. Level j gives 2^{b−1−j}·κ_{j+1}/2 = 1/4+O(ε), since κ_{j+1} = 2^{j−b}+O(ε). In total d+(b−1)/4−O(ε(d+1)) > d′+.03. Clipping finishes the step.

*Why this gains.* The old score is used 2^b times, which only compensates the change of scale. The extra factor N^{−1/4} per level comes from the uncertainty of the common displacement of two motifs that must be seen together.

**6.3 The initial pair.** The step with b = 2 needs d > 2, and the known pair of Chase gives only d = 3/2. So a new pair with d₀ = 2.20 is built. Let N = N₀, η = .004, m = N^{1/2−η}. The period W_b consists of m blocks 01, except one block 1 at place ⌊m/2⌋+b, b ∈ {−1,0,1}. The words are P ≈ N^{1/2+η}/2 periods W₀, except for 2^{300} consecutive ones in the middle, which are W_{β_i} in x and W_{−β_i} in y, with Thue–Morse signs β.
- *Marks.* Each block is erased silently with probability δ²/2 (possible for 01 and for 1), otherwise its trace is reported as a mark. The list of marks contains more information than the trace. The mark of a block 1 has likelihood ratio 1+Z against that of 01, ‖Z‖_∞ = O(1/δ). Given the number l of marks, the list has density 1+Σ_rΣ_v A_r(v)∏Z(Y_{v_h}), where A_r(v) is the sum over r-tuples of defects of the probability that they survive with ranks v₁ < … < v_r. This is a ratio of binomial coefficients, and ‖A_r‖² ≤ (C/δ)^r(u/m)^{r/2}r^{−r/2} for u ≤ m periods.
- *Common mass.* For u = k, k+1 with k = δm the second moment of the density is ≤ e^{CΛ}. With Paley–Zygmund and positive association the lists of W₀^k and W₀^{k+1} have common mass ≥ ω = e^{−C₉Λ}.
- *Score.* Take a central run of K = N^{1/2−2η} periods between J ≈ N^{2η}/δ hidden pairs of runs of k, k+1 periods. Moving a defect by ±1 is 1+V±D with a first difference D and a second difference V. Each difference costs a factor m^{−1} in the squared ℓ² norm. The term with a single D is averaged against β and disappears. All other odd terms have at least three differences and two exceptional defects at bounded distance: squared norm J^{−1/2}(Km)^{−1/2}m^{−7/2} = N^{−9/4+4η} = N^{−2.234}. Degrees ≥ 3000 are ≤ N^{−2.3}. Clipping gives d₀ = 2.20.
- *Overlap for x₀.* H²(Tr x₀, Tr W₀^P) ≤ 3N^{−1.4} and lifting with base word W₀, F = CkP = N^{1+o(1)}.

**6.4 Iteration.** First 5·2^B steps with b = 2 raise d from 2.20 to 2^B+2.20. The other steps have b = B and gain (B−1)/4−.05 each, while log N is multiplied by about 2^B. D steps are possible, because log N₀ ≥ c(log n)2^{−BD} is still large. So

d_D = [(1−ζ)((B−1)/4−.05)/(B log 2)]·log(δ³log n) + O_B(1), and the coefficient tends to 1/(4 log 2).

The projection errors add up to at most n(D+1)n^{−100(d_D+B+1)}. Common padding gives every length n. Two hypotheses give success ≤ ½(1+TV) < 2/3 for m ≤ a n^{d_D} traces. For success s > 0 take g gadgets of length n/g with (2/3)^g < s; for a product prior and separated data the optimal success is the product of the single ones. ∎

## 7. Lower bound: gaps and repairs

**No gap.** No repair is needed. Remarks for a reader:

1. The condition d > 2 at the start is essential (6.2 with b = 2 uses a₀d−a₁ > 0, 2a₀d > 1 and a₀d > κ₂, and all three mean d > 2). Known pairs (n^{5/4}, n^{3/2}) do not suffice; everything rests on the new initial pair of Section 4 of [LB]. This is the part I checked most carefully (also numerically).
2. The depth parameter s and the number of steps grow with n. The proof is uniform only because of log N₀ ≥ cΛH^ζ; I checked every place where a loss depends on D, Λ, s or r_i (the largest is exp(O_B((D+1)⁴+(D+1)³Λ))).
3. The bits are never conditioned on the fit event; failed layouts are kept in the score and are paid once in the projection. This avoids a dependence that would have been a gap.
4. The theorem is asymptotic. No n₀ is given, and the constant is small: for q = ½ the bound n^{c log(q³ log n)} exceeds n^{3/2} only for n with more than 200 digits.

## 8. Lower bound: attacks and numerical tests

**Attempts to refute.**
- *Against known upper bounds.* n^{c log log n} = exp(c log n·log log n) is far below exp(Cn^{1/5}) and below exp((log n)^C); no contradiction. Two words at edit distance k can be distinguished with n^{O(k)} traces (Sima–Bruck, arXiv:2102.05372); here the two words differ in exp(O((log log n)³)) places, so this gives no contradiction. The polynomial-time results for deletion rate q ≤ n^{−1/3−ε}, for long gaps between ones, for smoothed or random words do not apply to these words or rates.
- *t-fold products.* The bound is for the law of m traces, not for one trace: TV(μ^{⊗m},ν^{⊗m}) ≤ H ≤ √m·‖dν/dμ−1‖_{L²}, plus 2m times the projection error, which is n^{−100(d_D+…)}·n(D+1) and stays negligible for m ≤ n^{d_D}.
- *Deletion probability.* All constants depend on q only through δ^{−1} ≤ Λ and ω^{−1} = e^{O(Λ)}; they enter with powers that Lemma 2.1 absorbs when q³ log n → ∞. For q close to 1 one uses δ = ½. For small q the overlap ω really is tiny (see below), which explains the condition.
- *Quasi-independence.* The two places where a hidden dependence could break the proof are the shared displacement V of sibling windows and the fit event. Both are treated correctly (Section 6.2 (iii) and remark 3 of Section 7).
- *The depth-one case.* The exponent gain is (b−1)/4, so b = 1 gives nothing: consistent, since then there is no sibling pair.

**Exact or Monte Carlo tests (programs in `/tmp`, δ = ½ unless stated).**

| Test | Result |
| --- | --- |
| All pairs of words, n ≤ 13: minimal H² of one trace | 5.0·10^{−2} at n = 13, attained by a single 1 among zeros (or the complement) shifted by one place; local exponents between 1.2 and 1.8 for 7 ≤ n ≤ 13 |
| Pair of Chase, (01)^k1(01)^{k+1} and (01)^{k+1}1(01)^k, n = 35,…,1027 | n^{3/2}H² = 1.81, 1.61, 1.53, 1.49, 1.51, 1.49: exponent exactly 3/2, and n^{5/4}H² → 0. So this pair needs about n^{3/2} traces and no more |
| Pair of Holden and Lyons, (01)^{k−1}10(01)^k and (01)^k10(01)^{k−1}, n = 32,…,512 | n^{3/2}H² = 2.22, 1.35, 1.00, .80, .73 and n^{5/4}H² = .94, .48, .30, .20, .15: again exponent 3/2, so their bound n^{5/4} was not sharp for their own pair |
| Seed mechanism, genuine traces: background with one defect per m = 8 blocks; one displaced defect against a signed pattern of order 2; n = 990, 3990, 7995 | displaced defect: H² = 2.7·10^{−4}, 3.5·10^{−5}, 1.2·10^{−5}; signed pattern: 9.2·10^{−4}, 2.9·10^{−5}, 0.9·10^{−5}. The signed pattern starts worse, decays faster, and is harder from n ≈ 4000 on |
| Exact ℓ² norm of the non-singleton second-order coefficient of the seed, K = 16, m = 16,…,128 | ratio to J^{−1/2}(Km)^{−1/2}m^{−7/2} converges (successive quotients .077, .069, .066 → 1/16). This is the term that decides the exponent 9/4−4η > 2 |
| Overlap of the traces of W₀^k, W₀^{k+1}, k = δm, m = 8, 16, 32, 48 | δ = .5: .324, .305, .298, .294; δ = .3: .006, .010, .012, .010. Bounded below in m, very small for small δ, as claimed |
| Mark-list density and projection, exact rational arithmetic | identities hold for all lists of seven small words |
| Tree of windows, b = 2 and b = 3 (words with 5280 and 64800 atoms) | prefix formula, total length and common displacement always; the pieces give back U_b^± whenever the layout fits |
| One block with b = 2, exact coefficient sums, all bits hidden, T₂ ≤ 1024, t₁, J ≤ 256 | leading (2,2)-term = const·J^{−1/2}(T₂t₁)^{−1/2}t₁^{−1/2} (normalized 1.98–2.03 for s = 2); all terms with fewer than 4 = 2^b leaves decay with the order s, as predicted |

## 9. The quasipolynomial upper bound of Burudgunte, Valiant and Wang

**Quoted (Theorem 43).** "There exists a constant c > 0 such that for any retention probability p > 0, trace reconstruction on n > 1 bit strings can be done from e^{p^{−7/3}(log₂ n)^c} traces." Success probability 2/3; other fixed success probabilities 1−δ cost a constant factor (repeat the pairwise tests). For fixed q this is T(n) ≤ exp((log n)^{C}).

**Idea in my own words.** Let d be the first place where x and y differ, and let x_{[d−R:n]} be the word that starts R places earlier. A statistic s of order k is the expectation of a product of k bits of a trace at places s₁,…,s_k. By induction one has a statistic of polylogarithmic order that separates the words started at d−2R by τ, near the expected place 2Rp. Longer words only blur the statistic by a binomial shift, so one needs a statistic that survives summation over shifts. The sequences f(j), g(j) of all shifts of s (with a smooth cut-off) start abruptly, so |F−G| is not small on 90% of the relevant frequencies. Then either a sum Σ_j f(j)f(j+ℓ₁)f(j+ℓ₂) (or a double product) differs from that of g, or the phase of F/G passes a three-point linearity test, F(ξ) ≈ G(ξ)e^{iαξ}, and then one low Fourier mode separates f and g. A product of three independent statistics at retention p is a mixture of single statistics of order ≤ 3k at retention P = 1−(1−p)³ ≤ 3p. Its weights are smooth, so they can be deconvolved by Bin(R′,P) with R′ ≈ R²p/log(1/τ), and this moves the starting point back to d−R−R′. One step: R → R′ ≥ 3R^{1.1}, τ → τ^{C}, k → 3k, p → at most 3p. After O(log log n) steps the window is the whole word. Since only constants are raised to the power O(log log n), log(1/τ) is (log n)^{O(1)}p^{−7/3}.

| Item of [BVW] | Verdict | What was checked |
| --- | --- | --- |
| Lemma 5 (binomial shift) | VALID | conditioning on the number of retained bits of the first R; in the definition of bin(n,j,p) the exponent must be n−j (misprint) |
| Lemma 6 | VALID, not needed | Jensen's formula |
| Lemma 7 | not needed | stated as motivation, without proof; not used later |
| Lemma 8 (quoted) | not needed | known linearity test on groups; not used |
| **Lemma 9** (three-point linearity test on an interval) | VALID | all counting steps (each needs that at most γ/4−1 integers are missing); total error 12(\|x\|+2σ)δ ≤ 12γδ. Needs γ ≥ 4 |
| Lemma 10 (autocorrelation) | VALID | direct |
| Lemma 11 (bispectrum) | VALID | direct |
| **Lemma 12** (either a 2nd/3rd order sum differs, or f ≈ shift of g) | VALID WITH FIX | constants: .603τ+.25τ < τ. For frequencies outside S the text gives no argument; there \|F\|,\|G\| < τ/2, so the claim is trivial |
| **Lemma 13** (abrupt start ⇒ Fourier transform mostly not small) | VALID | Cauchy on \|z\| = e^{−u}, location of the large value, Poisson kernel of the annulus at the middle radius (mass ½ on each circle, checked via the strip), final averaging |
| Lemma 14 (continuous to discrete frequencies) | VALID | at most 2(W−1) roots, so at most W intervals |
| **Lemma 15** (combination for blurred f, g) | VALID | \|1−p+pe^{iξ}\| ≤ e^{−pξ²/5} for p ≤ ¼ verified on a grid; N = R² ≥ 20πW/γ holds with room for the O(1) rounding; cyclic sums agree with ordinary sums since 9R < R² |
| Corollary 16 (one Fourier mode if f ≈ shift of g) | VALID | \|1−e^{iξα}\| ≤ \|ξ\|\|1−e^{iα}\|, and \|G(1)\| ≥ .9G(0) by the short support |
| Lemma 17 (three traces from one) | VALID | a bit is kept by at least one channel with probability 1−(1−p)³ |
| Lemma 18 (weights α) | VALID | α(S) is the law of the union of the used places in an infinite allocation; places beyond the trace give 0 on both sides |
| Lemma 19 (α through β) | VALID | condition on the allocation of the first j bits; the first used bit forces min ℓ_m = 0 and all ℓ_m ≥ 0 |
| Lemma 20 (support) | VALID | min j_m ≤ j ≤ j₁+j₂+j₃ |
| Lemma 21 (generating function of β) | VALID | re-derived |
| Lemma 22 (slice formula) | VALID | summation along the diagonal restricts to ξ₁+ξ₂+ξ₃ ≡ ξ; factor (2π)^{−2} |
| Lemma 23 (close angles) | VALID | \|ξ−sin ξ\| ≤ (1−cos ξ)/3 for \|ξ\| ≤ .8 |
| **Lemma 24** (low frequency or decay) | VALID | the three terms lie in a sector of opening ≤ 2π/3+1/12 < π, which is needed for the claim on the angle; wrap-around case: angle ≥ π/3−1/6, constant .36·.72 > ¼. 8·10⁶ random tests, no violation |
| Lemma 25 (inside the disk) | VALID | harmonic measure ≤ ½ by reflection for ε ≤ π/2 |
| **Lemma 26** (Fourier decay after the mixing by β) | VALID WITH FIX | the shift by I_−/3 must be the integer ⌈I_−/3⌉ |
| Lemma 27 (Fourier decay of the new weights) | VALID | at most 3 max(S)² triples (ℓ₁,ℓ₂,ℓ₃) contribute |
| **Lemma 28** (derivatives of the inverse binomial transform) | VALID | Cauchy with r = min(.4, √(m/Np), m/(Np\|x\|)); 120 numerical tests, ratio ≤ .92 |
| Lemma 29 (spline cut-off) | VALID | m-fold convolution of uniform densities; derivatives ≤ m(2m)^{r−1} |
| Lemma 30 (cut-off kernel H) | VALID | Leibniz rule; r!e^r/r^r ≤ e√m |
| Lemma 31 (tails from derivatives) | VALID | partial integration; the m-th derivative exists almost everywhere and the (m−1)-st is Lipschitz, which is enough |
| **Lemma 32** (deconvolution) | VALID | error on the Fourier side F(1−B_m), truncation by Lemma 31; shift by pN correct |
| **Corollary 33** (local deconvolution) | VALID | (300/(4+e³))^m ≥ e^{2.5m} and √⌈t⌉e^{−t/2} ≤ 1; error (1+e²)δ ≤ 9δ. Tested on one example (R′P = 3000, δ = 10^{−6}) |
| Lemma 34 | VALID | direct |
| **Lemma 35** (from a triple product to one statistic) | VALID WITH FIX | tail 3·2^{−I_+}: Bin(10M,1/3) ≤ M has probability ≤ e^{−.81M}. The case of two factors is only sketched; it is supplied below |
| **Lemma 37** (conditions for Lemma 15) | VALID | ℓ ∈ [1.95Rp, 2.05Rp]; loss factor 1/(Rp); left tail ≤ τ^{−O(1)} by completing the square, with a constant that does not depend on the cut-off |
| **Lemma 38** (smooth combination of shifts) | VALID WITH FIX | (15Rp)^{3k} ≤ R^{4k} ≤ 1/τ up to constants; sign in Conclusion 2, see below |
| **Lemma 39** (deconvolution by Bin(R′,P)) | VALID | all numerical conditions recomputed: .075c′ ≥ 3+c, c′c″ ≤ 4·10^{−6}, radius ≤ .3Rp, Chernoff term τ^{.01/c″} |
| **Proposition 36** (induction step) | VALID WITH FIX | output conditions recomputed (c_f ≥ 450/c″ and c_f ≥ 6). The constant c of Lemma 15 does not depend on c′, c″, so the order of the choices is legitimate. Rounding: see below |
| Fact 40 (polynomials on short arcs) | VALID | Borwein–Erdélyi; also used in the source paper of N203. Short proof: harmonic measure at 0 in the subdomain r < 1−κ(\|t\|−θ)₊² of the disk, where the arc has mass ≥ cθ and log\|F\| ≤ log(1/(1−\|z\|)) is integrable on the rest of the boundary |
| Lemma 41 | VALID | direct |
| **Lemma 42** (base case, one-bit statistics) | VALID | \|w₀\|² recomputed; both tails; the exponents of d^{2/3}p^{1/3} cancel; uses p ≥ 8d^{−1/2} |
| **Theorem 43** | VALID | trajectory of (R,k,τ,p); conditions for the next step; p_base = 3^{−b}min(p,¼), d_base = max(p_base^{−6}, const); 4τ^{−2} traces by Chebyshev; zero padding if the window starts before the word |
| Lemma 44 | VALID | \|cos(ξ/2)\|^α ≤ e^{−αξ²/8}; Hoeffding tail |
| Lemma 45 | VALID | α = ⌊2m/ε⌋, e^{π²/8} < 4 |
| Lemma 46 (cut-off function) | VALID | geometric series, 1/\|sin(ξ/2)\| ≤ π/\|ξ\| |

**Fixes.**
- *Two factors in Lemma 35.* With P = 1−(1−p)² one needs Lemma 24 for two traces: if ξ₁+ξ₂ ≡ ξ ∈ [−π,π] and z = ((1−p)(e^{iξ₁}+e^{iξ₂})+pe^{iξ})/(2−p), write e^{iξ₁}+e^{iξ₂} = 2γe^{iξ/2}, −1 ≤ γ ≤ 1. If γ ≥ 0, the angle of z lies between ξ/2 and ξ. If γ < 0, |z|² ≤ (4(1−p)²+p²)/(2−p)² = 1−4p(1−p)/(2−p)² ≤ 1−¾p, so |z| ≤ 1−p/4. The rest of the proof is unchanged (and tested numerically together with Lemma 24).
- *Rounding.* Rp, .6Rp, .3Rp, 1.4Rp and R′ must be replaced by integers. Since Rp → ∞ and all inequalities have constant-factor room, this changes nothing. For the next step (R+R′)/2 must be an integer; choose R′ with the parity of R.
- *Lemma 38, Conclusion 2:* the exponent in the definition of A has the wrong sign; the absolute value is the same.

So T(n) ≤ exp((log n)^C) for fixed q. The power C obtained from the text is large (more than 26 from the retention parameter alone).

## 10. The better upper bound claimed in a companion manuscript

*A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction* (Oct 5, 2026, 15 pages, no named human authors, unrefereed) states: worst-case reconstruction is possible with exp(O(p^{−1}(log n)³(1+log log(2n))⁶)) traces. For fixed q this is log T(n) = O((log n)³(log log n)⁶). The task did not ask for a line-by-line check of this text. Time permitted one complete reading, in which I re-derived every estimate and **found no gap**. Since the sheet mentions this bound, the main points are recorded here.

| Part | Verdict | What was checked |
| --- | --- | --- |
| Parameters a_h, t_h, R_h, B_h, ℓ_* = 1+log(1/q) | VALID | v_{h+1} = v_h²/2; a_b n < 10^{−4}; log Z_j+log(1/a_j) ≤ 10^{−60}B_j |
| Base: contiguous pattern of length 2P₀ ending at the first mismatch | VALID | one of the two last bits gives a word without period < P₀ (Fine–Wilf, positions 2P₀−p₁, 2P₀−p₂); the difference series is ±(1−ηz^u+Σ_{m≥P₀}…); harmonic measure of the arc ≥ c·a₀/v |
| Smooth cut-off, positivity, truncation | VALID | 1−v(m) is a Poisson tail; losses e^{−2E}, e^{−200E} |
| Phase test with 2, 3 or 4 factors | VALID | vertex-cover bound: the optimal cover of a chain with weights decreasing from the centre is a parity class, and its mass is ½−(2/π)arctan e^{−π/d′}; the quadratic minimization; all five rows of the parameter table recomputed (they hold with the stated margins) |
| Merging of the copies into one tuple | VALID | every loose edge of the merged tuple is covered by an old or by the new mask; k′ ≤ 4k, at most 4^{j+1} blocks, log(number of cases) = o(B) |
| Gaussian expansion (1)–(3) | VALID | exact Fourier transform recomputed; 𝒬(g) ≥ r ḡ²/(r−1); total constant ≤ 1.2002B < 1.203B |
| Next pivot | VALID | min(7.8e^{−x}+6x) = 7.574, so 1.203−7.4 < −6; tail 7.47 > 6+1.2031 |
| Compactification (4)–(6) | VALID | contour shift y = τ²λ/(2C₅); R²τ² = RW |
| Last step: choice of frequencies, interpolation in the strip ½ ≤ Re ς ≤ 4/(pc₀), test function of modulus ≤ 1 | VALID | κ(z) = Re((1+z)/(1−z)); product inequality for κ (also 10⁶ random tests); p²−\|y−q\|² = p(1−\|y\|²)−q\|1−y\|²; three-lines theorem; expectation of the test function recomputed |

A second reading is needed before the sheet uses this bound. The other companion (a decoder with quasipolynomial running time) was not checked; it is not needed for T(n).

## 11. Reception (as of Dec 21, 2026)

- [LB]: released on Oct 6, 2026; unchanged since; no erratum, no withdrawal, no published objection found. No review by a named expert was found either. A machine-checked formal proof of Theorems 1.1 and 1.2 is public and is reported by third parties to pass the standard checks; it was **not** used here. Three public web pages compare the statement with the question and confirm the match, without checking the proof.
- [BVW]: one version (July 5, 2026), no objection and no comment about errors found. The later manuscripts named in Section 3 cite it without objection.
- arXiv search for "trace reconstruction" (newest first): no paper after July 2026 on the worst-case problem; nobody has claimed a polynomial upper bound.
- The best refereed bounds are still Ω̃(n^{3/2}) ≤ T(n) ≤ exp(Õ(n^{1/5})) (Chase).

## 12. What stays open

1. The order of growth of log T(n), between c log n·log log n and (log n)^C ((log n)^{3+o(1)} if Section 10 is confirmed).
2. In particular, whether log T(n) = (log n)^{1+o(1)}.
3. The dependence on q for q → 0: polynomially many traces suffice for q ≤ n^{−1/3−ε} (refereed; for q ≤ n^{−ε} by Section 10), and [LB] gives superpolynomial bounds only for q³ log n → ∞. Also the dependence on p = 1−q for p → 0.

## 13. Status under the policy, and proposed text for the sheet

[LB] is an undisputed unrefereed manuscript with a complete human-readable proof. By the clarification of Dec 21, 2026 the sheet may use it once a second independent checker has also read the whole proof without finding a gap. [BVW] is an undisputed preprint by named researchers in the area and falls under the first rule of the policy; this check adds a line-by-line confirmation.

*Literature status: PARTIALLY SOLVED.* T(n) is **not** polynomial, but quasipolynomial. For every fixed q ∈ (0,1) and success probability s ∈ (0,1], T(n) ≥ n^{c log(q³ log n)} for every c < 1/(4 log 2) and large n [LB, Theorem 1.1] (manuscript without named human authors, version of Sept 24, 2026, unrefereed; complete human-readable proof, checked independently in this project — *first check done, second check pending*). The proof builds two words from an older pair by a tree of windows whose positions are hidden by paired runs with common trace mass; Thue–Morse signs cancel all likelihood terms with fewer than 2^b factors, and each step from length N^{2^{−b}} to N raises the exponent by (b−1)/4−.05. Conversely T(n) ≤ exp(p^{−7/3}(log₂n)^C), p = 1−q [BVW, Theorem 43] (preprint; proof checked in this project). Refereed bounds: Ω̃(n^{3/2}) ≤ T(n) ≤ exp(Õ(n^{1/5})). *Open:* the growth of log T(n) between log n·log log n and a power of log n (the power 3+o(1) is claimed in a further unrefereed manuscript).

- [LB] *Quantitative lower bounds for trace reconstruction*, manuscript without named human authors (Sept 24, 2026), DOI 10.83295/x4x9-capg.
- [BVW] A. Burudgunte, P. Valiant, H. Wang, *Quasipolynomial trace reconstruction*, arXiv:2607.04073 (July 5, 2026).
