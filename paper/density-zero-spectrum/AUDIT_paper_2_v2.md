# Paper audit 2 of version 2 — `paper/density-zero-spectrum/` (N161)

Auditor: paper auditor 2 for version 2, working independently of paper auditor 1 (I did not read auditor 1's report on
version 2). Date: 2026-12-09.

Audited files: `main.tex` md5 272b4fc32c86bab6d20d69ea63afeba3 (identical to the blob in commit beb27351 and HEAD) and the
working-tree `main.pdf` md5 a66f7de8295b1210e58e91811517fa01 (22 pp.). Version 1: `main.tex` at a6147e05. I read
`targets/ROLES.md`, `STATUS.md`, `targets/density-zero-spectrum/AUDIT.md`, `constructor_B.md`, `audit_hostile_B.md`,
`blind_reconstruction_B.md`, `blind_statements_B.md` and `NOTE.md` §1. Their md5 sums agree with those recorded in STATUS. I also
read the text diff `git diff a6147e05 beb27351 -- paper/density-zero-spectrum/main.tex`, all of §8, and every passage of
§1, §3 and §9 that changed. For flagged item 1 I downloaded Berend's paper (Canad. J. Math. 42 (1990), 575–589) to `/tmp` only
(not to the repository) and compared it with the paper's text.

## Verdict: **PASS WITH FIXES**

All new proofs (Propositions 8.1, 8.8, 8.10, 8.12, 8.13; Lemmas 8.3, 8.4; Corollaries 8.6, 8.11; Remarks 8.2, 8.7, 8.9) are
correct and complete as written. I found no mathematical error, and every constant I checked is right. The four required fixes
are wording-level: summary sentences in the abstract, §1.3, the paragraph after Proposition 8.13, and §9 state slightly more
than the propositions they summarize. Each fix is exact and local; no proof changes. I applied all four fixes together to a
copy of `main.tex` in `/tmp`, and it compiles cleanly: three passes, no warnings, 22 pages.

## Required fixes (exact)

**R1. Paragraph after Proposition 8.13** (main.tex l. 789, p. 20). Almost-everywhere limits need the L² bound. Proposition 8.13
assumes sup_J‖F_J‖₂ < ∞, and without that bound nothing is proved about a.e. limits. (An L² limit is automatically bounded, so
the L² case is fine.)
- Old: `It shows that no example is the limit, in $L^2(\R)$ or almost everywhere, of the partial products of one product of this form, just as Theorem~\ref{thm:B} shows that no example is an indicator function.`
- New: `It shows that no example is the limit in $L^2(\R)$, or the almost everywhere limit with $\sup_J\|F_J\|_2<\infty$, of the partial products of one product of this form, just as Theorem~\ref{thm:B} shows that no example is an indicator function.`

**R2. §1.3, after Corollary 1.3** (l. 139, p. 3). "The same" includes (S1). For random ratios, (S1) at J = 1 is exactly
k_1 > 4W, which Proposition 8.8 assumes but this sentence omits. (This is the paper-level analogue of hostile m2.)
- Old: `The same holds almost surely for independent random ratios $k_{j+1}/k_j$ with bounded densities on an interval $[a,a+\kappa]$ with $a>4A+1$ (Proposition~\ref{prop:random}),`
- New: `The same holds almost surely for independent random ratios $k_{j+1}/k_j$ with bounded densities on an interval $[a,a+\kappa]$ with $a>4A+1$, when $k_1>4W$ (Proposition~\ref{prop:random}),`

**R3. F_0 must be nonzero** (abstract l. 52, and §1.3 l. 139). With F_0 = 0 the limit is 0. Proposition 8.13 assumes F_0 ≠ 0.
- Abstract. Old: `with band-limited $F_0$ and real band-limited $a_j$` — New: `with nonzero band-limited $F_0$ and real band-limited $a_j$`
- §1.3. Old: `If $F_0$ and the real functions $a_j$ are band-limited and the partial products` — New: `If $F_0\ne0$ and the real functions $a_j$ are band-limited and the partial products`

**R4. Fibres of an example** (abstract l. 52, and §9 fourth bullet l. 802). Proposition 8.12 is a statement about the sets
K(α) = {n : α + nc ∈ Λ + [−W, W]}, which contain the spectra of the fibres g_α. For the actual spectra of the fibres of an
example (subsets of K(α)), only the upper bound transfers. Neither the lower bound of order N^s nor two-sidedness for every α is
proved. Two-sidedness for almost every α is available only when c|S| < 1, from the argument of Proposition 3.3(A2), not from
Proposition 8.12. The bullet says "the fibres of the periodization of an example", and the abstract says "for general
functions … the fibres", so both attribute the properties of K(α) to the fibres themselves.
- Abstract. Old: `For general functions with spectra in the geometric skeletons we show that the fibres of the periodization are unbounded in both directions and grow polynomially.`
  New: `For general functions with spectra in the geometric skeletons we show that the spectra of the fibres of the periodization lie in sets that are unbounded in both directions and grow polynomially.`
- §9, fourth bullet. Old: `For the skeletons of Corollary~\ref{cor:dioph}, the fibres of the periodization of an example are unbounded in both directions and have of the order of $N^s$ elements in $[-N,N]$ (Proposition~\ref{prop:fibres}).`
  New: `For the skeletons of Corollary~\ref{cor:dioph}, the Fourier coefficients of the fibres of the periodization of an example vanish outside sets $K(\alpha)$ that are unbounded in both directions and have of the order of $N^s$ elements in $[-N,N]$ (Proposition~\ref{prop:fibres}).`

## Optional suggestions

- **O1 (l. 765, after Proposition 8.12).** For consistency with R4: `So every fibre has density zero,` → `So every set $K(\alpha)$ has density zero,`.
  The sentence is correct only for K(α), and the paragraph before Proposition 8.12 uses "fibre" for the function g_α.
- **O2 (l. 534).** `For the skeletons of Section~\ref{sec:dioph} the possible fibres are described in Proposition~\ref{prop:fibres}.`
  → `For the skeletons of Corollary~\ref{cor:dioph} the sets that contain the spectra of the fibres are described in Proposition~\ref{prop:fibres}.`
- **O3 (§9, third bullet).** `This applies in particular to the skeletons of Section~\ref{sec:dioph}, on which` → `This applies in particular to the skeletons of Corollary~\ref{cor:class}, on which`.
  §8 also contains the skeletons of Proposition 8.10, on which the second item does give information.
- **O4 (§9, second bullet).** `with an integer ratio` → `with an integer ratio $\theta\ge3$`.
  Proposition 8.10(b) needs θ ≥ 3. For θ = 2 one has Λ = 2Wℤ and Λ + [−W, W] = ℝ.
- **O5 (§1.4).** `the remaining case of Question~\ref{q:NO} for Riesz skeletons,` → `the remaining case of Question~\ref{q:NO} for Riesz skeletons satisfying (S1) and (S2),`.
  Riesz skeletons without (S1) are not analysed at all.
- **O6 (Remark 8.9, second sentence).** `The proof of Proposition~\ref{prop:random} only uses that` → `The proof of (H) in Proposition~\ref{prop:random} uses the laws of the $\rho_j$ only through the bounds $a\le\rho_j\le a+\kappa$ and the property that`.
  The (S1)/(S2) part uses the support, and linear independence uses the existence of densities.
- **O7 (Proposition 8.8).** `Then every realization` → `Then every realization with all $\rho_j\in[a,a+\kappa]$ (so almost every realization)`.
  This is pedantic: a variable with a density vanishing off [a, a+κ] lies there only almost surely.
- **O8 (abstract; §9, fourth bullet).** `whose spectra lie in Riesz skeletons with $A_j=1$` and `have their spectra in Riesz skeletons with $A_j=1$ that satisfy (S1)`.
  The partial products have spectra in the smeared set Λ₁ + [−W′, W′], with (S1) holding for W′. Suggest "smeared Riesz skeletons" in both places.
- **O9 (§1.5).** Consider citing [Brd, Example 6.3] as the integer-sequence forerunner for rational ratios. It shows that bounded
  perturbations of ([ϑu^n]) with rational u > 1 generate UDD sequences. It concerns integer sequences and irrational α, so it
  does not cover real k_j = Wθ^j with all α ≠ 0 and does not replace Corollary 8.6.
  Also, the Pisot computation in Berend is in Example 5.2 and the proof of Proposition 5.1(2); Example 5.3 states no computation.
  `\cite[Example~5.2 and the proof of Proposition~5.1(2)]{Brd}` would be more precise.
- **O10 (§1.6).** Some statements were written for version 2 and checked by neither second-pass check:
  - the bound in the paragraph after Corollary 8.11;
  - κ_A in Corollary 8.6(iii);
  - the recomputed constants c_1, c_2 of Proposition 8.12;
  - the Lemma 3.5 route in Proposition 8.10(c);
  - Remark 3.7(5).
  After the paper audits, §1.6 could say that these were checked by the two paper audits of this version, as was done for
  version 1.
- **O11 (bookkeeping, not the paper).** The `main.pdf` in commit beb27351 and in HEAD is still the version-1 PDF (md5 da3d1bc7…,
  15 pp.; pdfinfo metadata only). The 22-page PDF named in the task (a66f7de8…) exists only in the working tree. The rebuilt PDF
  should be committed together with the fixes.

## 1. Own mathematical check (focus list)

**(S1), (S2) for k_j = Wθ^j, A_j = A, θ > 4A + 1 (Corollary 8.6(i)).**
- r_J = AW(θ^J − θ)/(θ − 1). Since 4A < θ − 1, we get 4r_J ≤ W(θ^J − θ), with equality only at J = 1, where r_1 = 0. Then
  4(r_J + W) ≤ Wθ^J − W(θ − 4) < Wθ^J because θ > 4. This is (S1).
- The exact margin is (k_J − 4(r_J + W))/k_J = 1 − 4A/(θ − 1) + 4θ^{−J}((A − 1)θ + 1)/(θ − 1). Its infimum is 1 − 4A/(θ − 1),
  which is 1/9 for θ = 11/2 and A = 1, as stated in Remark 8.14.
- (S2): C_J/k_J = (2A + 1)^{J−1}/(Wθ^J) → 0, since θ > 2A + 1.
- Scratch section A verifies the closed form and the chain of inequalities in exact rationals for J ≤ 200 and five pairs (θ, A).
  It also verifies Remark 8.7(2), (r_J + W)/k_J = (1 − θ^{−J})/(θ − 1), and the claim after Corollary 8.11 that
  k_J/(r_J + W) = θ^J(θ − 1)/(θ^J − 1) ∈ (θ − 1, θ]. Hence k_J ≥ 32(r_J + W) for all J iff θ ≥ 33.
- The bound in the paragraph after Corollary 8.11 also holds: (7.6) together with C_J ≥ 1 and exp(·) ≥ 1 gives
  8CC_0C_NW|S| < k_J/W_J ≤ θ.

**Density criterion and its use (Proposition 8.1, Remark 8.2), compared with Berend's text.**
- The paper's argument is Berend's proof of [Brd, Prop. 2.1(1)] (p. 577): limit points, the closed group they generate, 2d
  classes, block sums of d consecutive terms. It is correctly labelled as his.
- Differences from Berend, none affecting correctness:
  - The paper selects the class by divergence for h = q only. Berend arranges divergence for every h via h = ∏h(j); only h = q
    is used later, so the simplification is valid.
  - The paper justifies that the closed subsemigroup generated by L is a group (−y is a limit of ny). Berend writes "clearly".
  - The paper treats both signs and the case x_j = e. This occurs only at the left endpoint, because the classes are half-open.
  - The paper's blocks are correctly indexed. In the scanned text, Berend's block index reads (d−1)n + i, presumably for
    d(n−1) + i.
  - The paper writes out the greedy sum. Berend says "evident".
- I checked every step:
  - Exactly one endpoint e of the class lies in q⁻¹ℤ, and x_j → e also in ℝ (including the class [(2q−1)/2q, 1) with e = 1).
  - ‖qx_j‖ = q|x_j − e|.
  - Σ_{n∈F} β_n ≡ (an element of E) mod 1, because qe ∈ ℤ.
  - The greedy sum lands in (t − δ, t], including the empty sum.
- Use of A_j ≥ 1: every finite sum Σ_{j∈F} αk_j lies in αΛ_{≥N}. Remark 8.2(2) shows the hypothesis is needed.
- Remark 8.2(1): ‖βξ‖ < 1/4 + βε < 1/2. It is the tail form of [Brd, Prop. 2.1(2)], which has threshold 1 for {0,1} digits.
  The "iff" for bounded A_j is correct.
- Lemma 8.3 is correct: U_M = ℝ by compactness; λ = ±k_J + λ′ ∈ Λ; nc > k_J − r_J − ξ − ε → ∞ by (S1).

**Pisot's theorem for non-Pisot θ, real θ included (Theorem 8.5, Corollary 8.6(ii), Lemma 8.4).**
- Theorem 8.5 is stated for every real θ > 1, with no algebraicity assumed. This is the content of Pisot 1938 (Salem's
  Theorem A); Hardy's theorem is only mentioned.
- In Corollary 8.6(ii), Σ‖βk_j‖ < ∞ with λ = βW ≠ 0 and ‖x‖² ≤ ‖x‖/2 gives Σ_{n≥0}‖λθ^n‖² < ∞, including the finite n = 0
  term. So θ would be Pisot, a contradiction. This covers transcendental θ.
- The rational case is also handled directly by Lemma 8.4. Its proof is correct: q a_{n+1} − p a_n = pδ_n − qδ_{n+1} → 0;
  q^m | a_{n_0}; contradiction.
- √30 is not Pisot (conjugate −√30). Non-integer rationals are not algebraic integers. Pisot numbers are countable.

**The Pisot counterexample θ = (5 + √29)/2 (Proposition 8.10(a)) and the size of the uncovered set.**
- x² − 5x − 1 is irreducible, θ′ = −1/θ, and L_n = θ^n + θ′^n ∈ ℤ by L_{n+1} = 5L_n + L_{n−1}.
- ξ/(Wθ) ≡ −Σ_{j≥2} ε_jθ′^{j−1} + w/(Wθ) (mod 1), so ‖ξ/(Wθ)‖ ≤ 1/(θ − 1) + 1/θ
  = 0.238516481 + 0.192582404 = 0.431098884. "0.43109…" is correct.
- The uncovered set is exactly 1 − 2·0.431098884 = 0.137802 of each period:
  - The closure of {λ/(Wθ)} mod 1 is the Cantor set {Σ_{m≥1} ε_mθ^{−m} : ε_m ∈ {−1, 0, 1}}.
  - Its first-level gaps are 1/θ − 2/(θ(θ − 1)) = 0.1007 < 2/θ = 0.3852, so the covered part of a period is one arc of relative
    length 0.862198.
  - "More than 13%" is therefore correct.
- Scratch section B: for Λ_{<15} (4,782,969 points), max ‖λ/(Wθ)‖ = 0.238516481 and the uncovered fraction is 0.137802, in one
  arc.
- Scratch section E illustrates the dichotomy:
  - For θ = 11/2 the Weyl products ∏|D_1(hk_j/c)|/3 tend to 0 (below 10⁻³¹ at J = 60).
  - For the Pisot ratio at c = Wθ they stay at 0.558 (h = 1) and 0.155 (h = 2).

**The periodization gap when Σ A_jk_j/k_{j+1} < ∞ (Proposition 8.10(c)).**
- k_j/k_{j+1} ≤ a_j → 0, using A_j ≥ 1.
- r_{j+1}/k_{j+1} = a_j + (r_j/k_j)(k_j/k_{j+1}) → 0.
- N with Σ_{j≥N} a_j ≤ 1/16 and k_N ≥ 17 max{W, r_N} exists.
- Hypotheses of Lemma 3.5 with η_j = k_j/k_{j+1} ≤ 1/16 and P_0 = (1 + η_N)/k_N:
  - k_N = (1 + η_N)/P_0;
  - (1 + 2η_{j+1})k_j/(2η_j) = (1 + 2η_{j+1})k_{j+1}/2 ≤ (9/16)k_{j+1}.
- P_0 max{W, r_N} ≤ (17/16)(1/17) = 1/16, and the three terms give 3/16 < 1/4.
- No growth condition is used, so "contains Corollary 3.6(b)" holds, since Σ 1/(9j²) < ∞.
- Scratch section G runs the proof's construction on k_j = e^{j²/2}(1 + 1/(j + 1)) with A_j = 1 + (j mod 3):
  - N = 4, and the hypotheses of Lemma 3.5 hold;
  - P = 2.7789·10⁻⁴ ≤ P_0 = 2.8275·10⁻⁴;
  - ‖Pk_j‖ ≤ k_j/k_{j+1} for 4 ≤ j ≤ 22;
  - max over Λ_{<9} (385,875 points) of ‖Pλ‖ + PW is 0.0639 ≤ 3/16.

**Random ratios (Proposition 8.8, Remark 8.9).**
- (S1): from Σ_{j<J} k_j ≤ (k_J − k_1)/(a − 1), k_J − 4r_J ≥ (1 − b)k_J + bk_1 ≥ k_1 > 4W.
- (S2): C_J/k_J ≤ (2A + 1)^{J−1}/(k_1a^{J−1}).
- Linear independence: V_j is countable and ρ_j has a density.
- Non-concentration:
  - Dκ ≥ 1, so c_* = 1/(4D(κ + 2)) < 1/4.
  - The relevant n range over an open interval of length κ|m| + 2c_*, so there are at most κ|m| + 2 of them.
  - P ≤ D(κ|m| + 2)·2c_*/|m| ≤ 2c_*D(κ + 2) = 1/2.
- (H):
  - n_{j+1} − ρ_jn_j = ρ_jδ_j − δ_{j+1}, so n_{j+1} is the nearest integer to ρ_jn_j for large j.
  - The reduction to the countably many events ℰ(j_1, n) is correct.
  - m_j is a function of ρ_{j_1}, …, ρ_{j−1}; the conditional bound 1/2 and the induction give 2^{−L−1}.
- Scratch section F computes P(‖ρm‖ < c_*) exactly for |m| ≤ 400. Laws: uniform and triangular on four intervals [a, a+κ].
  The maxima are 0.008–0.30, all ≤ 1/2.
- Remark 8.9's two-point example is correct. Λ ⊂ 6Wℤ, and Λ + [−W, W] + 6Wℤ misses (W, 5W) + 6Wℤ by Corollary 3.4(a), even
  though (S1) and (S2) hold. On its second sentence see O6.

**The Zak-fibre growth exponent (Proposition 8.12).**
- (i) is Lemma 8.3 with ε = W.
- (ii):
  - Injectivity n ↦ λ holds because c > 2W, and the λ lie in an interval of length 2(Nc + W).
  - Take J minimal with k_{J+1} ≥ 4(Nc + W). The translates μ + Λ_{<J+1} have centres more than k_{J+1}/2 apart and
    half-length r_{J+1} < k_{J+1}/4, so an interval of length ≤ k_{J+1}/2 meets at most two of them.
  - (2A + 1)^J = θ^{Js} < (4N(c + W)/W)^s, also for J = 0.
  - c_2 = 2(4(c + W)/W)^s is correct.
- (iii):
  - Corollary 8.6(iii) on intervals of length 2W/c < 1 gives at least C_JW/c points, uniformly in α.
  - Distinct λ give distinct n by 4W-separation, and |n|c < r_J + W + c.
  - Take J maximal with r_J + W + c ≤ Nc. Then Wθ^{J+1}/4 > r_{J+1} > Nc − W − c ≥ Nc/2 for N ≥ 2(W + c)/c, and
    C_J = θ^{(J−1)s} > (2Nc/(Wθ²))^s.
  - c_1 = (W/c)(2c/(Wθ²))^s is correct.
- s = log 3/log 5.5 = 0.6444 is correct.
- Scratch section H (θ = 11/2; c ∈ {2.5, 3, 7.3}; α/c ∈ {0, 0.3, 0.77}; N ≤ 10⁶):
  - count/(c_1N^s) ≥ 4.46 for N ≥ 100;
  - count/(c_2N^s) ≤ 0.133;
  - the maximum over 400 random windows [M − N, M + N] is ≤ 0.124·c_2N^s;
  - K(α) has between 2,169 and 2,705 positive elements in [−10⁶, 10⁶], and similarly many negative ones.

**Almost-everywhere convergence and non-vanishing of product limits, in L² (Proposition 8.13).**
- The multiplication fact holds: h ∈ PW_C is bounded with ĥ ∈ L¹, and the identity extends by continuity.
- Step 1:
  - spec F_j ⊂ [−(r_{j+1} + W′_j), r_{j+1} + W′_j], and spec D_j lies in the shell k_j − r_j − W′ ≤ |ξ| ≤ k_j + r_j + W′.
  - The shells and [−W′, W′] are disjoint, because k_j − r_j − W′ > 3(r_j + W′) and the earlier shells end at r_j + W′.
  - Pythagoras and L² convergence follow.
- Step 2: the phases only multiply the coefficients by constants e^{±iφ_j}. Monotone convergence gives Σ∫|F_0|²a_j² < ∞, and
  F_0 ≠ 0 almost everywhere.
- Step 3:
  - spec v_j ⊂ ±k_j + [−W′, W′], and these sets are disjoint.
  - k_{J+1} − W′ > 4k_J + 3W′ ≥ 2R_J, so ψ̂_{R_J} = 1 on the first J shells and 0 on the rest, and Σ_{j≤J} v_j = V∗ψ_{R_J}.
  - The approximate identity with a radially decreasing integrable majorant converges a.e. [St, Ch. III, §2].
- Step 4:
  - 1 + u_j is entire and equals 1 at the zeros of the cosine, so its real zeros are isolated.
  - Σu_j(t)² ≤ Σa_j(t)² < ∞, and |log(1 + x) − x| ≤ x² for |x| ≤ 1/2 (the constant is 4(log 2 − 1/2) = 0.77).
  - The product converges to a nonzero limit, and the subsequence argument identifies it with the L² limit.
- Scratch section I verifies the identity of Propositions 7.4/8.13 with phases, and Pythagoras, by exact band-limited sampling
  (relative error 10⁻¹⁵, amplitudes 1.5, so the factors change sign). It also shows pointwise convergence to nonzero values for
  amplitudes 1.5·2^{−j}.

**Other new items.**
- Corollary 8.6(iii):
  - 2A + 1 − D_A ≥ 4 sin²(πx) ≥ 16‖x‖².
  - κ_A exists by compactness. Numerically κ_A = 8A/(2A + 1), attained at x = 1/2; κ_1 = 8/3.
  - Weyl's criterion, weak-* convergence and uniformity over arcs are correct.
- Remark 8.7(1): the identity 11W/2^j = k_j − ((11^{j−1} − 1)/2)(11W/2^{j−1}) has an integer coefficient. Checked exactly for
  j ≤ 60.
- Remark 8.7(2): Corollary 5.5 needs θ ≥ 4d − 3 and Corollary 5.6 needs θ ≥ 8r + 1; θ = 19/2 works for d = 3 and r = 1.
- Corollary 8.11 (i)–(iv) follow from the cited results. Remark 3.7(5) agrees with §8.

## 2. Flagged items (STATUS, "Flagged for the two paper audits")

1. **Proposition 8.1 against Berend's text: OK** (see §1).
   - The paper's write-up is a faithful and slightly streamlined version of Berend's proof.
   - The signs and the case x_j = e are handled correctly.
2. **Proposition 8.10(c): OK.** N, the hypotheses of Lemma 3.5 and 3/16 were checked, and the construction was tested
   numerically.
3. **Proposition 8.12: OK.** c_2, c_1 and the choices of J in (ii) and (iii) were checked; the numerics stay well inside
   [c_1N^s, c_2N^s].
4. **Proposition 8.13, Steps 3–4: OK.** The cut-off with k_{J+1} − W′ > 2R_J, the null sets, and the isolated real zeros of
   1 + u_j were checked.
5. **Corollary 8.6(iii): OK.** κ_A > 0 by compactness, and the uniformity over arcs follows by squeezing between finite unions.
6. **Paragraph after Corollary 8.11: OK** (see §1, first item).
7. **§1.6: accurate** against `AUDIT.md`, `audit_hostile_B.md` and `blind_reconstruction_B.md`.
   - "Both" in the second pass: Proposition 8.1, Lemma 8.4, Corollary 8.6(i), (ii), and Propositions 8.8, 8.10, 8.13.
   - Audit only: Remark 8.2(1), Lemma 8.3, Corollary 8.6(iii), Remark 8.7, linear independence, Corollary 8.11, Proposition 8.12.
   - Reconstruction only: Remarks 8.2(2) and 8.9.
   - The forms used for Propositions 8.8, 8.10(c) and 8.13 follow the reconstruction, as stated.
   - The first-pass account matches the version-1 record.
   - On the new paper-only items see O10.
8. **Locators.**
   - [Brd, Prop. 2.1(1)], [Brd, Prop. 2.1(2)], [Brd, Prop. 2.2], [Brd, Thm 3.2(1)] and [Brd, Examples 5.2, 5.3] are all
     confirmed in Berend's text.
   - [ET, Th. 5] is Berend's own comparison. Below Theorem 3.2 (p. 581) he writes "The first part of the theorem should be
     compared with [2, Th. 5]", where [2] is Erdős–Taylor, Proc. LMS (3) 7 (1957). So the pointer is corroborated second-hand.
     I could not open the Erdős–Taylor paper itself (the publisher page was blocked).
   - [Bu, Thm 2.1, 2.5, Cor. 2.6], [Sa, Ch. I, §3, Thm A] and [St, Ch. III, §2] were not re-checked against printed texts. The
     statements attributed to them are the standard ones, and [St] is the usual approximate-identity theorem.
9. **Remark 8.14: OK.** Every quoted number is in the reproduced outputs:
   - J ≤ 80 and the margin +0.11111 (= 1/9);
   - 171/171 and 160/160 periods covered for θ = 11/2 and for random ratios;
   - failures at c = Wθ (Pisot) and c = 6W (θ = 6);
   - 0.238516 over Λ_{≤14} = Λ_{<15}, against 1/(θ − 1) = 0.2385164…;
   - the fibre counts and the identity with phases.
   One tested period, c = 11⁵W in `audit_B_checks.py` part C, is "not covered within the computed levels". That is a
   computational limit, and "for many periods c" remains accurate.
10. Noted. This is a STATUS-internal history sentence, not part of the paper.

## 3. Consistency

- **Abstract.** It correctly says that the question remains open, that Berend and Pisot are the source of the Diophantine part,
  and gives the examples (non-Pisot θ > 4A + 1, e.g. 11/2; random ratios; not Pisot, integer ratios, or Σ A_jk_j/k_{j+1} < ∞).
  It is consistent with §1.3–§1.5 and §8 apart from R3 and R4. "Some of them" refers to skeletons satisfying the growth
  conditions, so k_1 > 4W is implicit there.
- **Introduction.**
  - Corollary 1.3 equals part of Corollary 8.6, and the Pisot definition is correct.
  - §1.4 places the new examples correctly (but see O5).
  - §1.5 credits agree with `AUDIT.md`, the coordinator's verdict and hostile S1. "Short corollary of known results" is the
    agreed wording, and "only … Corollary 8.11, Remark 8.7(2), Propositions 8.12 and 8.13 are new" is consistent.
- **Remark 3.7 (rem:fast).** Item (5) is new and consistent with Propositions 8.10(a)–(c) and Corollary 8.6. "Integer ratios"
  there means θ > 4A + 1. Items (1)–(4) are unchanged.
- **Open problems.**
  - The old Problem prob:dioph is removed, and both "answers a question raised in the first version" (§9) and "which was asked
    in the first version" (§1.5) are present.
  - Problem 1′ (θ = 11/2, A = 1) is a genuine instance of Problem 1 by Corollary 8.6, and the dilation remark is correct.
  - Problem 2 is the old Problem 3.
  - Bullets 1–2 are correct (but see O4), and bullet 3 is correct up to O3. For bullet 4 see R4.
- **Numbering and cross-references.** The fresh `.aux` gives:
  - Corollary 1.3; §§1.4–1.6; Proposition 3.3, Corollary 3.4, Lemma 3.5, Corollary 3.6, Remark 3.7; Lemma 4.1;
    Propositions 7.4, 7.5;
  - in §8: Proposition 8.1, Remark 8.2, Lemma 8.3, Lemma 8.4, Theorem 8.5, Corollary 8.6, Remark 8.7, Proposition 8.8,
    Remark 8.9, Proposition 8.10, Corollary 8.11, Propositions 8.12, 8.13, Remark 8.14;
  - §9 with Problems 1, 1′, 2.
  These agree with all textual references, with STATUS and with the label map of the scripts. There are no undefined or
  multiply defined references and no hand-written stale numbers. The "Theorem 1", "Proposition 2…" in the source are external
  citation locators.
- **Bibliography.** It has 24 items. [Brd] (Canad. J. Math. 42 (1990), no. 4, 575–589) matches the downloaded paper.

## 4. Code

- I reran all three scripts in a copy under `/tmp`, with `nice -n 10 timeout 600 python3 -B` on one thread (Python 3.12.3,
  numpy 2.5.5, mpmath 1.3.0). Run times were 4 s, 8 s and 2 s; all exited with code 0 and empty stderr.
- All three outputs are byte-identical to the committed files:
  - `dioph_numerics_out.txt`, md5 b2988b95…;
  - `audit_B_checks_out.txt`, md5 1287362f…;
  - `checks_out.txt`, md5 80f963a5….
- Remark 8.14 against these outputs: see flagged item 9. The note that "the labels in the scripts refer to an earlier
  numbering" is accurate, and the map in STATUS is correct.

## 5. Author line, acknowledgment, names

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 46) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 5) are
  exact, and pdfinfo of the fresh build reports "Author: Curated by Paata Ivanisvili". pdfcreator and pdfproducer are empty.
- The acknowledgment (l. 823) matches the prescribed one-sentence text character for character (string comparison). It is the
  only line of `main.tex` naming either of the two product names it contains.
- There is no at-sign, `\email`, `\address`, `\thanks` or affiliation. The only occurrences of "University" are publishers in the
  bibliography (Cambridge, Princeton, AMS).
- A search of `main.tex`, `code/` and `code_audit2_v2/` found no company, lab or product names other than in the
  acknowledgment.

## 6. Fresh build

- I built `main.tex` (md5 272b4fc3…) in `/tmp/audit2_v2_build` with three pdflatex passes (pdfTeX 1.40.25, TeX Live 2023).
- The final log is clean: no warnings, no undefined references or citations, no multiply defined labels, and no overfull or
  underfull boxes. The output is 22 pages, letter size, 518,012 bytes.
- Its md5 (b55073f1…) differs from that of the working-tree PDF, which has the same byte size. This is expected for a rebuild
  with new timestamps; per the instructions, the PDFs were not compared further.

## 7. Scratch code

`code_audit2_v2/audit2_v2_checks.py` → `code_audit2_v2/audit2_v2_checks_out.txt` runs in about 2 s on one core. It contains:
- A: exact (S1)/(S2) margins and closed forms, and Remark 8.7;
- B: the Pisot bound and the exact uncovered fraction 0.137802;
- C: coverage for θ = 11/2 at rational and irrational periods;
- D: κ_A;
- E: Weyl products, 11/2 against Pisot;
- F: non-concentration probabilities;
- G: the construction of Proposition 8.10(c);
- H: the fibre counts of Proposition 8.12 against c_1, c_2;
- I: the identity of Propositions 7.4/8.13 with phases, Pythagoras, and pointwise limits.
All of it is evidence only.

## Confirmation round (version 2, revision 1)

Date: 2026-12-09. Checked: `main.tex` md5 a914b02886554f56c05322b42e1ea463, identical to the blob in commit 2cbf5f20, and the
working-tree `main.pdf` md5 c2b268214be7f5774583962003be8d57 (22 pp.; pdfinfo only). I read the entry "Version 2, revision 1"
of `REVISIONS.md` and the text diff `git diff beb27351 2cbf5f20 -- paper/density-zero-spectrum/main.tex`. I still have not read
auditor 1's report; the texts taken from it are judged as they now stand in `main.tex`.

### Verdict: **PASS**

All four of my required fixes are resolved, the other changes are correct, and nothing else in `main.tex` changed.

### My required fixes

- **R1** (paragraph after Proposition 8.13, l. 789). Resolved with auditor 1's wording: "It shows that no example is the limit
  in $L^2(\R)$ of the partial products of one product of this form, nor their limit almost everywhere when they are bounded in
  $L^2(\R)$, …". "They" refers to the partial products, so the condition is sup_J‖F_J‖₂ < ∞. That is exactly the hypothesis
  under which Proposition 8.13 proves almost-everywhere convergence to a limit that is nonzero almost everywhere. The L² case
  needs no extra condition, because an L² limit is automatically bounded. The content is the same as my wording, and the
  sentence reads correctly. Acceptable.
- **R2** (§1.3, l. 139). Applied verbatim: ", when $k_1>4W$".
- **R3** (abstract l. 52; §1.3 l. 139). Applied verbatim in both places ("nonzero band-limited $F_0$"; "If $F_0\ne0$").
- **R4** (abstract l. 52; §9 fourth bullet l. 802). Applied verbatim in both places. Both passages now say that the spectra
  of the fibres lie in sets (the sets K(α) of Proposition 8.12) that are unbounded in both directions and grow polynomially,
  with of the order of N^s elements in [−N, N]. They no longer attribute these properties to the spectra themselves.

### The other changes

- **Proposition 8.8** (l. 677). The ρ_j now take values in [a, a+κ] and have a density bounded by D. Since the values lie in
  [a, a+κ] for every outcome, "every realization of the Riesz skeleton Λ satisfies (S1) and (S2)" is now literally true; this
  resolves my O7. The proof is unchanged and still valid:
  - the non-concentration bound uses the density bound D on [a, a+κ];
  - Dκ ≥ 1 still holds, because the density integrates to 1 over [a, a+κ];
  - linear independence still uses the densities.
- **Remark 8.9** (l. 694). Accurate. Besides ρ_j ∈ [a, a+κ], which gives ‖ρ_j n_j‖ ≤ (a+κ)|δ_j| + |δ_{j+1}| and k_j → ∞, the
  proof of (H) uses only independence and the non-concentration bound. With 1 − p_* in place of 1/2, the probability of the
  event in that proof is at most (1 − p_*)^{L+1}, which tends to 0. Linear independence uses the densities. This resolves my O6.
- **§1.5** (l. 147). I checked the new attribution against the text of Bugeaud's book, read outside the repository and not
  saved in it. Corollary 2.6 there states that ({ξ(p/q)^n}) has infinitely many limit points for every real ξ ≠ 0 and all
  coprime p > q ≥ 2. The book adds that the case ξ = 1 was established independently by Pisot, Vijayaraghavan and Rédei.
  - So "Lemma 8.4 is a special case of [Bu, Corollary 2.6], which is due to Pisot, Vijayaraghavan and Rédei for λ = 1" is
    accurate.
  - The general λ that Lemma 8.4 needs is covered by Corollary 2.6 itself, and so is the description of it in the proof of
    Lemma 8.4 (l. 636).
  - The same text confirms the other two locators. [Bu, Theorem 2.1] is Pisot's ℓ² theorem with the summation over n ≥ 0, as
    in Theorem 8.5. [Bu, Theorem 2.5] is Hardy's theorem for algebraic θ (l. 643).

### Nothing else changed

- The diff consists of exactly seven one-line hunks, at lines 52, 139, 147, 677, 694, 789 and 802. Each hunk is one of the
  items above, and `REVISIONS.md` lists the same items.
- The author line (l. 46) and pdfauthor (l. 5) are unchanged.
- The acknowledgment still matches the prescribed sentence (exact string comparison) and is still the only line naming
  products.
- There is no at-sign.

### Rebuild

- I built the committed `main.tex` (md5 a914b028…) in `/tmp/a2v2_conf_build` with three pdflatex passes.
- The final log is clean: no warnings, no undefined or multiply defined references, and no overfull or underfull boxes.
- The output has 22 pages. pdfinfo reports the paper title as Title, Author "Curated by Paata Ivanisvili", and empty Creator
  and Producer.
- pdfinfo of the working-tree PDF also reports 22 pages and the same author. The PDFs were not compared further.

### Remaining notes (not required)

- My other optional suggestions (O1–O5 and O8–O10) were not applied. None of them affects correctness.
- Bookkeeping (O11): the 22-page `main.pdf` (md5 c2b26821…) is still only in the working tree. It should be committed with the
  revision.

## Confirmation round 2 (version 2, revision 2)

Date: 2026-12-09. Checked: `main.tex` md5 f0247df9a185fdb32bfcf7a8914ef97f, identical to the blob in commit 5a6e5f66, and the
working-tree `main.pdf` md5 3d983cee8acf618512a1d0a4e21d076e (22 pp.; pdfinfo only). I read the entry "Version 2, revision 2"
of `REVISIONS.md` and the text diff `git diff 2cbf5f20 5a6e5f66 -- paper/density-zero-spectrum/main.tex`.

### Verdict: **PASS**

The new wording of §1.3 is correct, and nothing else in `main.tex` changed.

### The phrase in §1.3 (l. 139)

- **The other auditor's objection is right, and my PASS of revision 1 missed it.** My R3 wording, "If $F_0\ne0$ and the real
  functions $a_j$ are band-limited", attaches "band-limited" only to the a_j. Read that way, the claim is false. For example,
  F_0 = 1_{[0,1]} with all a_j = 0 gives partial products that are bounded in L², but their limit F_0 vanishes off [0, 1].
  Proposition 8.13 assumes F_0 ∈ PW_{W_0}.
- **The new sentence is correct.** It reads: "If $F_0$ is nonzero and band-limited, the real functions $a_j$ are band-limited
  and the partial products of $F_0\prod_j(1+a_j\cos(2\pi k_jt+\varphi_j))$ are bounded in $L^2(\R)$, then they converge to a
  function that is nonzero almost everywhere (Proposition 8.13, which only uses a growth condition of the type (S1))."
  - It is a clean list of three hypotheses, and each matches Proposition 8.13: F_0 ∈ PW_{W_0} is nonzero, the a_j ∈ PW_{W_j}
    are real-valued, and sup_J‖F_J‖₂ < ∞.
  - The summability of the bandwidths and the condition k_J > 4(r_J + W′) are covered by the pointer to Proposition 8.13 and
    its growth condition, as in the versions audited before.
  - The conclusion matches as well: the partial products converge, in L² and almost everywhere, to a function F with F ≠ 0
    almost everywhere.
- The abstract (l. 52) is unchanged. It already reads "with nonzero band-limited $F_0$ and real band-limited $a_j$", which
  states both properties of F_0.

### Nothing else changed

- The diff consists of a single one-line hunk at l. 139. The only change is "If $F_0\ne0$ and the real functions" →
  "If $F_0$ is nonzero and band-limited, the real functions", which is the change listed in `REVISIONS.md`.
- The author line (l. 46), pdfauthor (l. 5) and the acknowledgment are unchanged; the acknowledgment still matches the
  prescribed sentence (exact string comparison).
- There is no at-sign.

### Rebuild

- I built the committed `main.tex` (md5 f0247df9…) in `/tmp/a2v2_conf2_build` with three pdflatex passes.
- The final log is clean: no warnings, no undefined or multiply defined references, and no overfull or underfull boxes.
- The output has 22 pages. pdfinfo reports the paper title as Title, Author "Curated by Paata Ivanisvili", and empty Creator
  and Producer.
- pdfinfo of the working-tree PDF also reports 22 pages and the same author. The PDFs were not compared further.

### Bookkeeping (not required)

- O11 still applies: the 22-page `main.pdf` (md5 3d983cee…) is only in the working tree and should be committed with the
  revision.
