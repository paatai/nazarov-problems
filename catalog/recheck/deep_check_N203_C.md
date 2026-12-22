Curated by Paata Ivanisvili

# N203 (worst-case trace reconstruction): second independent reading of "Uniform quasipolynomial-time trace reconstruction" (reader C)

- Task: coordinator, 07:15 PT, 22 December 2026; rules `/tmp/coord/RULES_DEEP2.md`. Read before this verdict: the sheet N203 and the two instruction files. Not opened before this verdict: the first report (`deep_check_N203_B.md`; only its first headings were listed, no text of Part 2), the working files of its author, sweep files, files in `targets/`. The task itself quoted the first reader's remark that the estimates give C(1−q)^{−1}(log n)³; so this claim was known to me before the reading. Its proof in Section 3 was written before the first report was opened.
- Source: *Uniform quasipolynomial-time trace reconstruction*, manuscript without named human authors, dated 5 October 2026 (released 6 October 2026), 29 pages, DOI 10.83295/wutv-gb4e; on the sheet it is [UB2]. PDF md5 f69078be61b3b9ab551ffb272f3d2bdb. The TeX (md5 of `main.tex` 253cf5c95144df273db9e88cf65bd1ce, `separation.tex` 5d4743c7b067099e0a424caeecc9a486, `multiscale.tex` 6267be780b8f4df6b7eb3630ee5bcc21, `contour.tex` 350e52a7b62255c0806dcbf0e3f0fb87, `decoding.tex` 58c08b283487c875eeb7af04645f223c, `setup.tex` d9319478cab788f13fd217f4188f7cbb) was compiled and compared with the PDF: same text. Numbers below are those of the PDF. Only one version exists: the folder of the manuscript in the public repository has a single commit (6 October 2026); checked 22 December 2026.
- Times: Pacific time. Start 07:15, verdict on file 07:40 (first version of this file, md5 3a9c389535260ac8936e32ccafa41988), first report opened after that, final version 07:42.

## 0. Verdict

**VALID.** Theorem 1.1 (reconstruction with at most exp(C·B(n,p)) traces, for rational p) and Theorem 2.2 (separation from a wrong prefix) are proved completely. I found no gap and no step that needs a repair. No external theorem beyond textbook facts is used; the generating identity that is taken from the literature is proved again in the text.

Answers to the three questions of the task (q fixed, p = 1−q):
1. **What the text gives.** As stated, B(n,p) = p^{−1}(log n)X²(1+log X)^6 in (1.1), that is log T(n) ≤ C_q(log n)³(log log n)^6. The printed proof already gives less: the left side of (4.23) is (C/p)(log n)Y²(1+log Y), hence (log n)³ log log n. The factor 1+log Y there can also be dropped (Section 3.1). So the method of the text gives **log T(n) ≤ C(1−q)^{−1}(log n)X² ≤ C(1−q)^{−1}(log n)³**, with an absolute constant C.
2. **What has to be changed.** No lemma and no proposition. Only: (a) the comparison at the end of the proof of Theorem 2.2 (Section 4.4, from "It remains to compare the exponent with the budget" to (4.23)); (b) the budget (1.1), and with it the statements of Theorems 1.1 and 2.2 and the remark after Theorem 1.1 ("For fixed p, the budget … is O_p((log n)³(1+log log n)^6)"); (c) in Section 5 the choice of b_ζ in (5.8) with its comparison (5.7), and the letter B in (5.1), (5.10), (5.11) and in the proof of Theorem 1.1. The sixth power enters the text only at (4.23).
3. **Routine?** Yes. It is written out completely in Section 3. For the number of traces rationality of p is not needed; so the bound holds for every real q in [0,1) (Section 3.4).

## 1. Match with the question

The question (Nazarov and Peres, Section 1): "Given δ>0, how many samples are needed so that there is a choice of X̂ that satisfies P_x[X̂ = x] ≥ 1−δ for every x ∈ {0,1}^n?" On the sheet: the growth of T(n,q,δ) for fixed q and δ; is it polynomial?

Theorem 1.1, verbatim (essential part): "There exist absolute constants C,c ≥ 1 and one randomized multitape Turing machine 𝒜 with the following property. For every n ≥ 2, every rational p ∈ (0,1], and every x ∈ {0,1}^n, given n,p in binary and access to independent ordinary deletion traces of x, the machine requests at most M_C(n,p) = ⌈exp(CB(n,p))⌉ traces, outputs an element of {0,1}^n, and returns x with probability at least 2/3."

| Item | Question | Theorem | Comment |
|---|---|---|---|
| inputs | every x ∈ {0,1}^n | every x ∈ {0,1}^n | same (worst case) |
| channel | deletion probability q fixed | p = 1−q rational, uniform in p | for real q see Section 3.4 |
| success | ≥ 1−δ, δ fixed | ≥ 2/3 | O(log(1/δ)) repetitions and plurality vote |
| estimator | any function of the traces | a randomized algorithm | the bound for T(n) does not use the running time |
| conclusion | growth of T(n) | upper bound | the order of growth stays open |

This manuscript gives an upper bound and does not answer the question. The polynomial part is answered (no) by the lower bound T(n) ≥ n^{c log log n} on the sheet; the order of log T(n), between c(log n) log log n and C_q(log n)³, stays open. Literature status stays PARTIALLY SOLVED.

## 2. Line-by-line check

"VALID" means: every step derived again, including constants, quantifiers and boundary cases.

| Statement | Verdict | What was checked |
|---|---|---|
| 2.1, trace polynomials T_I | VALID | for fixed ranks the events are disjoint over the input tuples, so the coefficients are ≥ 0 with sum ≤ 1; degree ≤ \|I\|; T_I(x) is the mean of the observable |
| Lemma 2.1 | VALID | X_i² = X_i and Y_i² = 1 are compatible, also for fixed bits; \|m_J\| ≤ 1 from a 2×2 minor (J = I ⊔ K, \|I\|,\|K\| ≤ D); the form is semidefinite on degree ≤ D |
| (2.2), (2.3) | VALID | \|Δ[P]\| ≤ 2Σ\|c_A\|, Δ = 0 on polynomials in positions < d, Δ[X_d] = ±1; X ≤ Y ≤ 2X and QY = Q + log n ≤ C log n, also for q < 1/n |
| Features (2.4), signal (2.5) | VALID | coefficient sum ≤ H_f, from 1/(1−e^{−a}) ≤ 1+1/a; terms with j < d vanish |
| (3.7)–(3.9), window | VALID | W(l)·E e^{Vl} = 1; exponential tilting; the split at l = δsσ²/2 gives (3.9) with c = 1/8; the order K, β, η_0, C_0 is consistent, since s²σ² ≥ β²K²E/η_0² |
| (3.10), Poisson bound | VALID | the periodized Cauchy density is the Poisson kernel at e^{−s_1+iω}; log\|P\| ≤ its Poisson integral, factor by factor, zeros on the circle by a radial limit; log(2U) ≤ 0.001E |
| Lemma 3.2, Cauchy matching | VALID | alternating tails are ≥ 0, every vertex j ≠ 0 is used exactly, the residual at j = 0 is R(v) ≥ 0 (Fourier series recomputed); mass 1 − (4/π)arctan e^{−π/r}, 0.73904 at r = 2 |
| Lemma 3.3 | VALID | the Cauchy mass of [−2s_1,2s_1] is smallest at \|ω\| = 2.003s_1: 0.42112 > 0.418; pairs: 2·1.001/0.733 = 2.7312 < 2.74, if the discarded tail is < 0.002 (C_2 = 400 suffices); case y = 0 with the diagonal |
| Lemma 3.4, Gram chaining | VALID | ‖h_i‖² ≤ 4ξ; the sum is (2J + 2J(J−1))ξ = 2J²ξ; Cauchy–Schwarz holds for the semi-inner product |
| Lemma 3.5, balanced product | VALID | positivity is used only for degree ≤ 2k ≤ D, products have degree ≤ 4k ≤ 2D; every norm and every neighbouring inner product is a balanced product (also for i = 1, i = J, J = 1); denominators ≥ e^{−5.50E}; 2.44 − 0.04 = 2.40 closes the contradiction |
| 3.4, contour (3.19)–(3.27) | VALID | for fixed u_1,…,u_{m−1} only the last contour is bent (slope ρ < 1, entire integrand, no residues); (3.23) with 4ρ² < 1; σ²b² = K²β²E; telescoping; on 𝒰: βS' ≤ s' ≤ S' and \|Ω\| ≤ 2.002s'; added parameters: damping ≥ βS', angle ≤ C_1S |
| Lemma 3.6, (3.28)–(3.30) | VALID | the incidence matrix of a spanning tree is invertible, so there is a transversal; the height is charged to distinct edges; ties by X² = X; loops have weight 1; the identity (3.29) was also tested numerically as a whole (Section 6) |
| Proposition 3.1 | VALID | if every signal on 𝒰 were < e^{−7.98E}, then \|Δ[G]\| ≤ e^{−7.965E} + e^{−19.98E} < e^{−7.94E}; order ≤ 4k, height (3.3), factor structure |
| (4.2)–(4.5), schedule | VALID | t_{J*} ≤ 1, then t_j = ϑt_{j−1}², S_h ≤ 1/n; log(1/S_j) ≤ C2^jA_0; with the constants of the text this was also run numerically |
| (4.6)–(4.8), induction | VALID | initial signal ≥ 1 − 2/(e⁴−1) > 1/2; 4k_{j−1} ≤ D_* ≤ D; the bracket of (3.1) is ≤ C(1 + j4^{j−1} + 4^{j−1}A_0 + 2^jA_0) and is dominated by μ^{j−1}, since μ > 4; E_h = C_5A_0μ^h |
| (4.9), number of factors | VALID | u ↦ u·min{1,D_*u} changes by at most max{C_1,C_1²} under u → C_1u; N_j ≤ 4N_{j−1}+1, so at most (4^h+2)/3 ≤ D_* factors in every coordinate of Z* |
| Lemma 4.1 | VALID | T ≥ ½γ·min{1,ψ²} from the split of the angles at 1/N; Re((1+z)/(1−z)) = (1−\|z\|²)/\|1−z\|² ≥ cγ, also for T > 1 |
| (4.10)–(4.14) | VALID | F(Z*) = z_0^dS_f(s,ω), with s·d ≤ 1; every input position before i_1 gives the factor q+pu_0, every one in the r-th gap q+pu_r, every one after i_k the factor 1; multiplication by ∏Z_r also covers Z_r = 0 |
| (4.15)–(4.21), strip | VALID | (4.17) recomputed: 4q ≤ 4p Re w; on Re v = R all coordinates lie in the trace disks; (4.20) with constant 4; g is bounded and analytic; the strip estimate is proved in the text; the weight of the right side at 0 is 1/(2R+1) |
| (4.22), Theorem 2.2 | VALID | log(1/ε) ≤ k log(n/p) + C(1+R)(E_h + 4^hA_0), so ε = e^{−C_sep·B} is impossible |
| (4.23) | VALID, not sharp | see Section 3.1 |
| Lemma 5.1 | VALID | wrong prefix: contradiction with Theorem 2.2, as \|E_m[T_I]−T_I(x)\| ≤ 9ζ/8 < 4ζ; correct prefix: mixture with independent uniform signs, M(m*) ≥ (ζ/8)Id |
| Lemma 5.2 | VALID | both kinds of violated constraints give a direction a with ‖a‖_2 ≤ 1 and ⟨m*−m,a⟩ ≥ λ; one step lowers ‖m−m*‖² by ≥ λ²/2 after clipping and rounding; the elimination finds a negative vector or proves semidefiniteness; bit lengths by minors (standard facts on exact elimination) |
| 5.3, (5.7)–(5.11) | VALID | comparisons for u, v, y, w, a_p; formula (5.9); D log n = O(B); sizes and cap exp(O(B)); Chebyshev and union bound give failure probability ≤ 1/32 |
| Theorem 1.1 | VALID | induction on the prefix on the event 𝒢; case p = 1 separately; for the sheet only the number of traces is used |

## 3. The better exponent, written out

All constants C are absolute. Put t = log_2 7.98, α = 0.001 and κ = 3 − t − α = 0.00261….

### 3.1 Replacement for the end of Section 4.4 (after (4.22))

For every κ' > 0 we have sup_{Y≥1} Y^{−κ'} log Y = 1/(eκ'). Since Q ≥ 1 and n ≥ 2,
  Y ≤ QY = Q + log n ≤ 1 + 2 log n ≤ (2 + 1/log 2) log n.   (A)
Recall 1+R ≤ CY^α/p (4.19), 4^h ≤ CY², E_h ≤ CA_0Y^t and A_0 = Q + log Y. By (A),
  A_0·Y^{t+α−2} = QY·Y^{−κ} + Y·Y^{−κ} log Y ≤ (1 + 1/(eκ))·QY ≤ C log n,
  A_0·Y^α = QY·Y^{α−1} + Y·Y^{α−1} log Y ≤ (1 + 1/(e(1−α)))·QY ≤ C log n.
Hence
  (1+R)E_h ≤ (C/p)·Y²·A_0Y^{t+α−2} ≤ (C/p)(log n)Y²,
  (1+R)4^hA_0 ≤ (C/p)·Y²·A_0Y^α ≤ (C/p)(log n)Y².
Since log(1/p) ≤ 1/p ≤ (1/p)(log n)/log 2, also k log(n/p) ≤ CY²(log n + log(1/p)) ≤ (C/p)(log n)Y². So the right side of (4.22) is at most
  (C/p)(log n)Y² ≤ C_6·p^{−1}(log n)X(n,p)² = C_6·B_0(n,p),   B_0(n,p) := p^{−1}(log n)X(n,p)²,   (B)
because Y ≤ 2X. This replaces (4.23). The only property of the exponents that is used is t + α < 3 (and α < 1).

### 3.2 Theorem 2.2 with B_0
With (B) the last lines of Section 4.4 give Theorem 2.2 with B_0 in place of B: there are absolute constants C_sep and H such that under the hypotheses of Theorem 2.2 some nonempty I with |I| ≤ D_* satisfies |E[T_I] − T_I(x)| > exp(−C_sep·B_0(n,p)). Nothing else in Sections 2–4 changes. The proof never uses that p is rational.

### 3.3 Section 5 with B_0
Replace (5.7) and (5.8) by
  B_0(n,p) ≤ a_p·u·y² ≤ C·B_0(n,p),   D = K_D·y², b_ζ = K_m·a_p·u·y², ζ = 2^{−b_ζ}.
The first inequality follows from a_p ≥ 1/p, u ≥ log n/log 2 and y ≥ Y ≥ X; the second one from a_p ≤ 2/p, u ≤ C log n and y ≤ CY ≤ 2CX. The requirements (5.1), with B_0 in place of B, hold if K_D ≥ 4^{H+1} and K_m ≥ C_sep + 3: b_ζ log 2 ≥ K_m·B_0 > C_sep·B_0 + log 4, since B_0 ≥ log 2. Moreover D log n ≤ CX² log n ≤ C·B_0, since p ≤ 1. So all sizes, the number T = 512(1+N)ζ^{−2} of traces and the cap of the iteration are exp(O(B_0)), and the proof of Theorem 1.1 holds without further changes. Result:

> **Theorem 1.1'.** Theorem 1.1 holds with M_C(n,p) = ⌈exp(C·B_0(n,p))⌉, where B_0(n,p) = p^{−1}(log n)X(n,p)².

For fixed p this is exp(O_p((log n)³)), because X ≤ 1 + log n ≤ (1 + 1/log 2) log n. In general the exponent is at most C·p^{−1}(log n)³, and it is O_κ(log n) for q ≤ n^{−κ} as before.

### 3.4 All real q
Let 0 < p < 1 be real. Theorem 2.2 (with B_0) holds for p. Choose D = D_*, a real ζ ≤ 1/4 with 4ζ = e^{−(C_sep+1)B_0}/2, and an integer T ≥ 512(1+N)ζ^{−2}. From T traces compute the empirical means of Section 5.1, and extend the prefix bit by bit: append the bit b if (5.4) has a solution for the extension by b and no solution for the extension by 1−b; otherwise append 0. This is a function of the traces; no computation is claimed. It is Borel, because the set of data for which (5.4) is solvable is closed (the moment vectors form a compact set). The proof of Lemma 5.1 does not use rationality, and on 𝒢 the correct extension is solvable and the wrong one is not. So for every n ≥ 2, 0 ≤ q < 1 and x ∈ {0,1}^n (q = 0 is trivial), x is recovered with probability ≥ 31/32 from at most exp(C(1−q)^{−1}(log n)X²) traces, X = 1 + log n/(1+log(1/q)) (X = 1 for q = 0). With repetition: log T(n,q,δ) ≤ C(1−q)^{−1}(log n)³ + log(C log(1/δ)) for δ ≤ 1/3.

## 4. The weakest points, and why they hold
1. **The loss factor of one scale.** The exponent of log n is governed by log_2 7.98 = 2.9964 < 3; a loss of 8 or more would give a power of log n larger than 3. The factor is 2·2.75 + 2.44, and the numbers come from two Cauchy masses. I recomputed both (0.73904 and 0.42112); the margins are small but strict.
2. **A truncated moment functional instead of a distribution.** The argument needs only Cauchy–Schwarz for polynomials of degree ≤ 2k ≤ D and the values of the functional on products of degree ≤ 4k ≤ 2D. Both are covered by 4k ≤ D, and D_* contains all orders of the induction.
3. **The bent contour.** The decay of the Gaussian weight in the sum direction is only 1 − 4ρ² ≈ 0.002, and the last contour depends on all variables. The bending is done for fixed other variables, and the strict inequality 4ρ² < 1 is exactly what (3.23) needs. The complete conversion (3.29) was tested numerically with an actual moment functional.
4. **Parameters of the last feature.** Every gap parameter is a product of at most (4^h+2)/3 ≤ D_* elementary factors, and all of them satisfy (4.9) with one γ. This is where the schedule S_j ≈ S_{j−1}·min{1,D_*S_{j−1}} is needed. Without the count, Lemma 4.1 would not give a uniform distance from the unit circle.
5. **Uniformity in p.** For p → 1 the cut-off q_* = max(q,1/n) keeps Y < 2, and q/q_* ≤ 1 keeps the strip bounded; for p → 0 the only loss is the factor p^{−1} from the width of the strip.

## 5. Attempts to refute
- Lower bounds: the bound exp(C_q(log n)³) is larger than the lower bound n^{c log log n} on the sheet.
- Small retention probability: part (3) of the sheet's theorem with α = 1, β = 3 gives κ(n) ≤ C√n(log 2n)^{3/2} for the deck problem, which does not contradict the known bound κ(n) = O(√n). The lower bounds in parts (1) and (2) of that theorem, for p = n^{−a}, are at most exp(C√n log n) (used for a > 1/2) and exp(n^{o(1)}), respectively; both are below exp(C·n^a(log n)³).
- p → 1: X → 1, the exponent becomes C log n, in agreement with the polynomial regime q ≤ n^{−κ}.
- Pairs of words: for the positive functional "evaluation at y" (y first differs from x at the place d) Theorem 2.2 says that some T_I with |I| ≤ D_* separates x and y by more than exp(−C·B_0), so the total variation distance of the two trace laws is larger than this. This is consistent with the pairs of words from the lower bound.
- Boundary cases: d = n (no free bits, the functional is evaluation at a word), D larger than the number of free positions, n = 2, q < 1/n, p = 1: all covered.

## 6. Numerical checks (confirmations only)
`code_deep_check_N203_C/constants.py`: Lemma 3.2 by brute force; the masses and the loss; (3.23) in 200,000 random cases; Lemma 4.1 in 300,000 extremal cases (smallest ratio Re((1+z)/(1−z))/γ = 0.867); the schedule with α = 0.001, J_* = 3000 for 42 pairs (n,q); the three terms of (4.22) divided by p^{−1}(log n)Y² for all q and n up to exp(10^{15}): at most 32.5, 2.94 and 1.07.
`identities.py`: channel coefficients and (4.14) to 10^{−15}; products of features as sums over interleavings to 10^{−16}; Lemma 3.6 for 3000 random multigraphs; the contour representation for m = 1, 2 to 3·10^{−10}; and (3.29) for m = 2, k = 1, 2, with Δ from an actual distribution with a wrong bit: direct expansion and contour integral over all interleavings agree to 4·10^{−13}.

## 7. Provenance and reception
Manuscript without named human authors, 5 October 2026 (version 1; released 6 October 2026), not refereed; automated assistance is disclosed. No later version, no erratum, no withdrawal. Searches on 22 December 2026 (web, by title, DOI and topic) found no objection and no published human check of this proof. A public machine-checked formalization covers only the lower bound of a companion manuscript, not this one; it was not used. The manuscript states Theorem 1.1 for rational p.

## 8. Proposed wording for the sheet N203 (three lines)
To replace the paragraph "An algorithm". The entry [UB2] is already in the bibliography.

```latex
\smallskip
\noindent\emph{An algorithm, and the power three.} In a third manuscript of the same family, \cite{UB2}, the bound of \cite{UB1} is proved by a different argument for rational $q$, together with a decoding algorithm whose running time is polynomial in $n$, in the number of traces and in the binary length of $q$; two readers of this project read the complete proof line by line, independently of each other, and found no gap (records: \texttt{catalog/\allowbreak recheck/\allowbreak deep\_check\_N203\_B.md}, Section~18, and \texttt{deep\_check\_N203\_C.md}).
This proof gives more than the manuscript states: the sixth power is inserted only in its last comparison, and there a remaining factor of order $1+\log\mathcal X$ can be absorbed as well (this was noted by the first reader; the second reader checked it and wrote the short change out in \texttt{deep\_check\_N203\_C.md}, Section~3).
So for every $0<q<1$ at most $\exp\bigl(C(1-q)^{-1}(\log n)\,\mathcal X^2\bigr)$ traces suffice, for rational $q$ also with the algorithm, and hence $\log T(n)\le C(1-q)^{-1}(\log n)^3$ for fixed $q$ and large $n$.
```

If the recorder accepts it, two other places need the same bound: the line "Literature status" (\(\log T(n)\le C_q(\log n)^3\), with \cite{UB2} and the records) and the display in "What remains open" (\(c\,(\log n)\log\log n\le\log T(n)\le C_q(\log n)^3\)).

## 9. Comparison with the first report (opened after the verdict, 07:42 PT)
The first complete reading of this manuscript is Section 18 of `deep_check_N203_B.md` (03:09 PT); Part 2 of that file (Sections 10–17) is about the other upper bound manuscript [UB1].
- **Verdict: the same.** VALID, no gap, no repair. The numbers agree: masses 0.4211 and 0.739, 2.7313 < 2.74, 7.94 − 5.50 = 2.44 > 2.40, 4ρ² = 0.998, weight 1/(2R+1), D_* ≤ CY².
- **The exponent: the same.** The first report states as its own remark that the factor 1+log Y is absorbed because log_2 7.98 + 0.001 < 3, so that C·p^{−1}(log n)X² suffices, and asks for a second reader. This report confirms it and writes the change out, including the parameters of Section 5 (Section 3.3).
- **Added here:** the first report says "for fixed q", while the manuscript has only rational q. Section 3.4 gives the number of traces for every real q. Also new: the numerical test of the complete conversion (3.29), of Lemma 3.6 on random multigraphs, and of the schedule with the constants of the text.
- **Agreed:** with the evaluation at a second word y as functional, Theorem 2.2 is a second proof of the upper bound for T(n), independent of [UB1].

**Consequence for the sheet:** the proof of [UB2] has now been read completely by two readers without a gap, and the improvement to (log n)³, noted by the first reader, has been checked and written out by the second. So, under the rule for unrefereed manuscripts, [UB2] and the bound log T(n) ≤ C(1−q)^{−1}(log n)³ may be used on the sheet.
