Curated by Paata Ivanisvili

# Deep check A (first independent check): N203, sample complexity of worst-case trace reconstruction

Independent check of the literature claims, done Dec 21–22, 2026 (Pacific time), read-only for git. Papers, sources and scripts were kept in `/tmp`. No earlier check of N203 (sweep or openness file) was read. No formalization was used.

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
| **Lemma 4.2** (‖A_r‖₂² ≤ (C/δ)^r(u/m)^{r/2}r^{−r/2}) | VALID | sup over the longest gap costs O(r+1) against 1/f(l)²; binomial convolution bound by tilting; sum over tuples by the exponential trick with τ = r/u. Numerically the ratio of the two sides is 0.6–1.3 |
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
 (iii) *Branching terms.* All factors are ≤ χ, so |c(S)| is at most the probability that all the selected motifs are hit. Two selected windows u₁, u₂ under one vertex have displacements V+H_{u₁}, V+H_{u₂}. The probability that both hit given places is ≤ N^{o(ε)}(T_{j+1}t_j)^{−1/2}t_j^{−1/2}, and the sum over the places is N^{o(ε)}. Hence the sum of squares over the forced labels is ≤ N^{o(ε)}J^{−1/2}∏_{j=1}^{b−1}[T_{j+1}^{−1/2}t_j^{−1}]^{2^{b−1−j}}. Every extra leaf costs at most N^{−a₀d+Σ_{j≥2}κ_j+o(ε)} ≤ 1.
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
