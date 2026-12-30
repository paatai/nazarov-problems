Curated by Paata Ivanisvili

**VERDICT: ACCEPT WITH FIXES.** All theorems, lemmas, rates and constants of the paper and of the sheet are correct as printed; the answer to Nazarov's question is complete. No fatal issue, no major issue; minor: 1, 2, 7; cosmetic: 3, 4, 5, 6. Issue 1 is a false sentence in the informal Section 1.3; no proof uses it. Issue 2: the case F = {0, ½}, which the paper calls open, has a positive answer (Appendix, own proof on the basis of the project's work log; it needs an audit before it is used).
md5 of the main.tex that was read: `b478be5ad78bf0424b4457f4b9b4b961`; problem.tex: `8429ae705ba3a59d7693b222c8c17564`. Started 29 December 2026, 18:14 PT; finished 19:10 PT.

# N138 — hostile audit no. 2 of the paper mps-critical-length-counterexample and of the sheet

## 1. Table of statements

| Statement (paper) | Verdict | Remark |
|---|---|---|
| Lemma 2.1 (a), (b), (c) | VALID | also n = 1 |
| Lemma 2.2 (a), (b), formulas (2.1)–(2.3) | VALID | all constants recomputed; tight places b = ½, L = 2 are right |
| Lemma 3.1 (a), (b), (c), (3.3) | VALID | constants 2, 16, 8, 128 right |
| Theorem 1.1 (counterexample at Δ = 1; rational frequencies, gaps in [1, 2), real coefficients) | VALID | exact negation of Nazarov's question |
| Theorem 1.2 (a) N ≥ 3, (b) m ≥ 2, (c) 1 < Δ ≤ 21/20, all with the exponent ¼ | VALID | second reader of the exponent ¼: confirmed, 154.51 ≤ 160 |
| Theorem 1.3 (one sequence) | VALID | |
| Lower bounds after Theorem 1.2; scaling remark γT > 1; reading with arcs of length 1/q | VALID | |
| Section 1.1, 1.2, 1.4 (question, quotes, earlier results) | VALID | one inexact sentence (issue 3) |
| Section 1.3 (informal) | **one FALSE statement**: ∫_I\|h\|² ≲ n | issue 1; not used in the proofs |
| Section 3.5 (sketch of the second example) | VALID as a sketch | wording, issue 4 |
| Section 4, (1)–(8), and the answers to Questions 9.1 (first part), 9.4(b) for G ≥ 2, 9.5 of [Iv] | VALID | all quoted theorems and numbers compared with the PDF files |
| Section 5: display, remark on the exponent < ⅓, remark on log log N | VALID | derived again |
| Section 5: "The first open cases are F = {0, ½} and …" | VALID WITH FIX | the case {0, ½} is not open: issue 2 and Appendix |
| Sheet: Main Theorem with proof, Rates, One sequence, A second example, Theorems A–F, (B1)–(B4), (G1)–(G4), (i)–(vi), comparison, open problems | VALID | wording: issues 2 and 6 |
| Pointer files | VALID WITH FIX | they apply and compile; issue 7 |

**The ten points of STATUS.md.** 1: right on all of (0, ½], and the U_m cover because (L+1)/(2P) > ½. 2: right, exactly because b ≤ ½. 3: right. 4: right. 5: right, the mean is taken for fixed t. 6: right. 7: right. 8: yes, see Section 6. 9: yes, see Section 4. 10: no, not for F = {0, ½}; see issue 2 and the Appendix. The other questions: no answer found, by me or in the older papers.

## 2. Issues

No fatal and no major issue. Line numbers: main.tex with the md5 above. I compiled the paper with all fixes 1–5 in a local copy: 9 pages, no warnings.

**Issue 1 (minor, must be corrected). Section 1.3, lines 93 and 95.** "What remains is a function h on I …, with ∫_I|h| ≲ 1 and ∫_I|h|² ≲ n" and "By orthogonality the L¹ norm of the sum is at most of the order …". The L² bound is false for h. It holds only for the part u. On the first peak inside (τ ≈ 1/P) one has |D_n| ≥ cn and |E| ≥ cP/n on a set of measure c/(nP), so ∫_I|h|² ≥ cL/n. For the parameters of the proof (α = ½, L = 2^k, b = 1/(2k), n = 4k) I find ∫_I|h_k|²/n_k = 1.8, 9.6, 86, 276 for k = 10, 14, 18, 20, asymptotically 0.105·2^k/k², while ∫_I|u_k|²/n_k stays below 0.65. So the orthogonality argument does not apply to the h_k; this is the reason for the decomposition h = u + v, and the informal text hides it. Replace

(line 93, last sentence)
```latex
What remains on $I$ is, up to a function $v$ with a small $L^1$ norm, a function $u$ that is spread evenly, with $\int_I|u|\lesssim1$ and $\int_I|u|^2\lesssim n$, although $h=u+v$ is a sum of about $nL$ exponentials with coefficients of order $1$. (For $h$ itself the $L^2$ bound is false if $L$ is much larger than $n^2$.)
```
(line 95, from the beginning up to "… to $\int_I|h_k|$.")
```latex
Thus $n^{-1}u$ behaves like a function that has the size $1$ on a set of measure $\frac1n$ and is small elsewhere. We take one such function $h_k=u_k+v_k$ for each scale $L_k=2^k$, $k\le K$, and add the functions $n_k^{-1}h_k$ with random signs, with frequencies in disjoint blocks. By the orthogonality of the signs the $L^1$ norm of the sum of the parts $\pm n_k^{-1}e(R_kt)u_k$ is at most of the order $(\sum_k\frac1{n_k})^{1/2}$, while the right-hand side of \eqref{eq:mps} is of the order $\sum_k\frac1{n_k}$. The parts $v_k$ are the price: near the end points of $I$ the other peaks of the periodic factor are not quite harmless, and they contribute $(b_k+\frac1{n_k})\log L_k$ to $\int_I|v_k|$.
```
(The rest of line 95 stays.)

**Issue 2 (minor, should be corrected). Section 5, line 318, "The first open cases are F = {0, ½} and F = {0, ⅓, ⅔}. In both cases the question is open already for …".** For F = {0, ½} this is not tenable. The work log `constructor_A2.md` (N2) has the two key lemmas; I checked them, they are right, and from them I get a complete proof of the inequality for all 1-separated subsets of ½ℤ with λ_j − λ_1 ≤ Qj, constant c/(Q+2). It is in the Appendix. It has one reader and must be audited before it is quoted as a result; but the paper must not call this case open. Neutral text for now (it stays right in both cases): replace everything from "The first open cases" to the end of the paragraph by
```latex
We do not decide the cases $F=\{0,\frac12\}$ and $F=\{0,\frac13,\frac23\}$ here, not even for sequences that consist of $n$ runs of $L$ consecutive elements, where $n$ and $L$ tend to infinity and the gaps between consecutive runs are $\frac32$ and $\frac53$, respectively; compare \cite[Section~10]{Iv2}.
```
The same change on the sheet. Status part, line 44, last sentence:
```latex
Open: the order of the loss for $N$ frequencies, and which sets of frequencies have the inequality at $\Delta=1$.
```
"What remains open", second item: replace the two sentences "The first undecided case is …" and "We also cannot decide the case of …" by
```latex
We do not decide here the case of $n$ runs of $L$ consecutive elements each, where $n$ and $L$ tend to infinity and either the runs lie alternately in $\mathbb Z$ and in $\frac12+\mathbb Z$, or all gaps between consecutive runs are equal to $\frac53$.
```
The same phrase stands in `our_status` and in the openness line (INTEGRATION.md, Sections 2 and 3). If the Appendix passes an audit, the case {0, ½} should be stated as a result instead (INTEGRATION.md, Section 5, lists the places).

**Issue 3 (cosmetic). Section 1.4, "Methods", line 106.** "The lower bounds quoted above are proved by duality, with test functions of the kind introduced by McGehee, Pigno and Smith" is not true for (1.3) (Ingham), for [HL] (perturbation) and for [JKSW] (compactness). Replace this sentence by
```latex
The weighted lower bounds in \cite{Na}, \cite{JKS}, \cite{JS}, \cite{Iv} and \cite{Iv2} are proved by duality, with test functions of the kind introduced by McGehee, Pigno and Smith.
```

**Issue 4 (cosmetic). Section 3.5, line 272, last two sentences.** "So the quotient is small if β is large" needs R large in terms of β (the bound contains C(β)); and the stationary point lies in the variable y, not "in I". Replace by
```latex
So the quotient is small if first $\beta$ and then $R$ are chosen large enough. If the frequencies are $n+\frac\beta\pi\log n$ instead, then the phase has a stationary point near $y=\frac\beta{2\pi u}$, and the quotient is not small.
```

**Issue 5 (cosmetic). Line 23.** The macro `\rk` is defined and never used; delete the line.

**Issue 6 (cosmetic, sheet). problem.tex, line 156 and "What remains open".** (a) "All proofs use duality and the test function …" is not true for (i)–(iii), (G1), (G2). Replace the sentence by
```latex
The proofs of the lower bounds use duality and the test function of McGehee, Pigno and Smith in Nazarov's form.
```
(b) "The case of finitely many cosets is open." Theorem F decides ℤ ∪ (θ+ℤ), θ ∉ ½+ℤ, with λ_j − λ_1 ≤ Qj. Replace by
```latex
The case of finitely many cosets is not decided in general (for $\mathbb Z\cup(\theta+\mathbb Z)$, $\theta\notin\frac12+\mathbb Z$, see Theorem~F).
```
(c) The two environments `equation` with `\tag{2}` and `\tag{3}` (lines 104 and 116) get the same link target (pdfTeX warning "destination with the same identifier"), so a click on (3) goes to (2). With `equation*` in both places the warning disappears and nothing else changes (tested).

**Issue 7 (minor, pointer files and INTEGRATION.md, Section 4).** Both notes say that certain questions "remain open", among them Question 10.2 of [Iv2] and Question 9.4(a) of [Iv] for θ = ½. By the Appendix (not audited) both have a positive answer, the second one under the condition λ_j−λ_1 ≤ Qj; see issue 2. For Question 9.4(a) the list is also incomplete: for θ ≠ ½ the case without a bound for (λ_j−λ_1)/j is also undecided (text after Question 9.4 there). Better say only what the example does not decide:

`pointer_mps-critical-length.diff`, last sentence of the new paragraph:
```latex
The example does not decide Question~\ref{q:chains}.
```
`pointer_mps-inequality.diff`, last sentence of the paragraph in Section 9:
```latex
The example does not decide the second part of Question~\ref{q:runs}, Question~\ref{q:interleaved}(a), and Question~\ref{q:interleaved}(b) for $1<G<2$.
```

## 3. Statement against the source

Opened: the Russian original (Math-Net.Ru, aa550, full text through a text service; the direct download was refused). On p. 107 it says, after inequality (1) of McGehee, Pigno and Smith for ∫_{−1/2}^{1/2}|Σ a_j e^{2πiλ_j t}|dt (λ_j integers): the inequality (1) stays true for any real exponents λ_j if λ_{j+1} − λ_j ≥ 1 and if the integral over [−1/2, 1/2] is replaced by the integral over I = [−Δ/2, Δ/2] with arbitrary Δ > 1, where the constant depends only on Δ. "(К сожалению, нам неизвестно, можно ли взять Δ = 1)."
- Normalisation: characters e^{2πiλt}, gaps ≥ 1, interval [−1/2, 1/2], weights 1/j with j = 1, …, N the rank. The paper uses exactly this. The translation in Section 1.1 is right, the page number is right.
- What is asked: an absolute constant at Δ = 1, uniform in the frequencies. Theorem 1.1 refutes this. The weaker reading (a constant that may depend on the infinite sequence) is refuted by Theorem 1.3. So the answer is complete in both readings.
- [JKS]: "the question of the validity of this result when T = 1 is open" – confirmed. [JKSW]: "Also its validity for T = 1/γ is an open question" – confirmed. [JS], Section 5, Question 2: "Is the condition T > 1 necessary in Nazarov's Theorem" – literal. [In2] with the constant 2 at length 1: confirmed from [JKSW, text after Theorem 1.4].
- Scaling remark (γT > 1) and the reading with arcs of length 1/q: correct.

## 4. Compatibility with the positive theorems of the older papers (statements read in the present PDF files; all theorem numbers used in the paper are right)

| Theorem | Tested how | Result |
|---|---|---|
| [Iv2] 1.7 (arguments in an arc of length 2β < π, no separation), in particular a_j ≥ 0 and a_j = 1 | coefficients σ_k(−1)^{i+l}c_i/n_k: in every run both signs occur, moduli equal, so for every ω the hypothesis Re(ω̄a_j) ≥ 0 holds only for ω = ±i, and then the right side of 1.7 is 0. A change of the centre by ½ gives the phases e(ib_k/2), i ≤ 4n_k − 4, total rotation ≥ 3 turns. | no contradiction; the arc cannot be closed to length π, as the paper says |
| [Iv2] 1.5, 1.6 (one coset θ + ℤ, short or sparse blocks outside, q′ further runs) | gaps 2 − b_k ∉ ℤ, so of two neighbouring runs one avoids θ + ℤ and has L_k consecutive elements of span L_k − 1. With q = 2^{K+1}, q′ = 0, η = ½ the hypothesis holds: at a joint of two blocks the last run of block k and the first run of block k + 1 form one run of 3·2^k ≤ 1.5·2^K < 2^{K+1} elements. | consistent; c(q, 0, ½) ≤ C(log log q)^{−1/4} → 0 |
| [Iv2] 1.9 (ranks growing by 1 + γ) | last two runs of block k: r′/r = 1 + L_k/(r_0 + (4n_k−5)L_k) with r_0 ≥ 1 | consistent; c(2, γ) → 0 |
| [Iv2] 1.11, 1.12 (residues in an arc η < ½) | residues R_k − ib_k, total way (4n_k−4)b_k ≥ 8 − 2 = 6 for α ≤ ½. If one shortens a block so that the way is < ½, then n_kb_k is less than about 1/8 and the peaks are visible in I; the term (nb)^{−3} of Lemma 2.2 is then large. | consistent |
| [Iv2] 1.1–1.4 (L² bound on a shorter interval, density < 1, Δ > 1) | the L² constant of the example is exponentially small in K; density of the infinite sequence is 1; c_1(Δ−1)³ ≤ C(log log)^{−1/4} | consistent |
| [Iv] A, D, E, (1.3) (two runs, one run, m runs, Ingham) | the part of Σ\|a_j\|/j from one run is at most about c_i/(n_k i) ≤ 1/n_k; number of runs → ∞; max\|a_j\| ≤ 1/n_1 ≤ α², and the bound for ∫_I\|f\| is of order α(log K)^{1/2} | consistent |
| [Iv] G, H, I (slow twist) | ‖2 − b_k‖ = α/k against 10^{−3}·2^{−k} | consistent |
| sheet (G2), (G4) (centre τ ≠ 0; one centre τ, end points included) | in the example the centre of block k is ±(½ + b_k/(2P_k)), just outside the closed interval that (G4) allows, and it depends on k | consistent, and sharp in this sense |

Nazarov's theorem itself: for fixed Δ > 1 the missing mass sits at ±(½ + b_k/(2P_k)) (width 1/(n_kP_k), mass of order 1 in |h_k|), so ∫ over [−Δ/2, Δ/2] is of order M.

## 5. Proofs, from the end to the beginning (everything derived again by hand)

**Theorem 1.3: VALID.** N_{ν−1} + j ≤ (N_{ν−1} + 1)j for j ≥ 1, so Σ|b_j|/j ≤ (N_{ν−1}+1)Σ|b_j|/(N_{ν−1}+j), and ∫_I|g| ≤ 2^{−ν}Σ|b_j|/(N_{ν−1}+j). The translation is by a rational number, so the frequencies stay rational; the gap at the joint is 1. Σ_{j≤N_ν}|a_j|/j = ν, Σ_ν∫_I|f_ν| ≤ 1. The last conclusion c ≤ 2^{−ν} is right (coefficients 0 outside f_ν are allowed). N ≥ 1 for every ν, so N_1 < N_2 < ….

**Theorem 1.2: VALID, with all ranges.**
- (3.3) → (3.4): 16M^{−1/2} ≤ 16√2/(α(log K)^{1/2}) ≤ 64√2 (log K)^{−1/4} = 90.51(log K)^{−1/4}, 128α ≤ 64(log K)^{−1/4}; sum 154.51 ≤ 160. K ≥ 3 gives log K > 1, so α ≤ ½ is allowed.
- (a) 8n_KL_K ≤ 16Kα^{−2}2^K ≤ 256K(log K)^{1/2}2^K ≤ 2^{C_1K}. For N ≥ 2^{3C_1} the largest K is ≥ 3 and K + 1 > log_2N/C_1. Zero coefficients with larger frequencies: κ_N is non-increasing. For 3 ≤ N < 2^{3C_1}: log log 3 = 0.094 > 0, κ_N ≤ 1. Right.
- (b) Σ_{k≤K}4n_k ≤ 8α^{−2}·K(K+1)/2 ≤ 8α^{−2}K² ≤ 128K²(log K)^{1/2}. Right; m ≥ 2 is right because log 2 > 0.
- (c) 1/20 < 1/16 gives K ≥ 3; |f| ≤ Σ_kL_k = 2^{K+1} − 2 on ℝ; (Δ−1)2^{K+1} ≤ 1; M/8 ≥ α²log K/16 ≥ (log K)^{1/2}/256. K + 2 > log_2(1/(Δ−1)). Right. log log 20 = 1.097 > 0.

**Theorem 1.1: VALID.** First α (rational), then K; M ≥ ½α²log K → ∞ for fixed α.

**Lemma 3.1: VALID.** (a) k/α² ≥ 4, so ⌈k/α²⌉ ≤ 2k/α². (b) Σ_{i≤k}(4n_i−3)L_i < 4n_k(2^{k+1} − 2) < 8n_kL_k; all frequencies of the blocks 1, …, k lie below the (k+1)-st block. (c) 9(3/2 + 1/4)αM = 15.75αM ≤ 16αM; the mean over the signs is taken pointwise in t, so it does not matter that the u_k are not trigonometric sums (point 5 of STATUS). The signs are chosen for the u-part only; the bound for the v-part holds for all signs. (3.3) is right.

**Lemma 2.2: VALID.**
- (2.2): e(−½(i(L+1)+l)) = (−1)^{i(L+1)+l} = (−1)^{i+l} because L + 1 is odd; P + b = L + 1. Right.
- u: (L+1)/P ≤ (L+1)/(L+½) ≤ 6/5 for L ≥ 2; (π²/4)(6/5)(4/3) = 2π²/5 = 3.948 < 4.
- v, symmetry: y(1−τ) = (L+1) − y(τ), L + 1 is an integer, |D_n| even and 1-periodic, E(1−τ) = conj E(τ). Right.
- v, 0 ≤ τ ≤ 1/(2P): b/2 ≤ y ≤ b/2 + ½ ≤ 1 − b/2 exactly because b ≤ ½; L ≤ P because b ≤ 1. Bound 1/(3(nb)³) right.
- v, 1/(2P) ≤ τ ≤ ½: P − L = 1 − b, |sin(A−B)| ≤ |sin A| + |B|, |E| ≤ (|sin πy| + πb/2)/(2τ) + π/2. So |E″| ≤ (|sin πy| + πb/2)/(2τ) on all of (0, ½] (point 1 of STATUS). U_{L/2} ends at (L+1)/(2P) > ½. Σ_{m≤L/2}1/(2m−1) ≤ 1 + ½log(L−1) and 1 + ½log L ≤ 2log L for L ≥ e^{2/3} = 1.95. Constants 2/3 ≤ 9, 8π/3 = 8.38 < 9. Right.

**Lemma 2.1: VALID**, also for n = 1 (D_1 = 1). ∫μ = 4/3, ∫sμ = 1/n, tail 1/(24(nη)³). Right.

Degenerate cases tried: n = 1; L = 2; b = ½; η near ½; K = 2, 3; N = 3; m = 2; Δ = 21/20. No problem.

*Numerical attack* (own programs, direct sums over explicit rational frequency lists for the algebraic part): product formula (2.2) and Lemma 2.2(a) exact for six triples (L, n, b); Lemma 2.1: largest quotients left/right 0.75, 0.75, 0.41, 0.31; Lemma 2.2(b) for 14 triples up to L = 262144: ∫|u|²/(4n) ≤ 0.40, ∫|v|/bound ≤ 0.051.

## 6. Section 3.5 (sketch) against the blind reconstruction

I read the blind reconstruction (Sections 0–8) line by line first, since the sheet calls it "a second, independent proof": all steps are right by my reading (parameters x_0, D_x, L_x; Lemma 1 with (π²/4)(|J|+1/δ); Lemma 2 with the constant 10; Gamma bound √π(1+2πb)^{1/2}e^{−πb}; holes; the splitting at y_i and the summation by parts for the phase steps; the four terms of Theorem B). Then sentence by sentence:

| Sentence of 3.5 | Source / own check | Result |
|---|---|---|
| n-th term at t = ½ − u is A(n)n^{−iβ(1−2u)}e(−nu) | Section 2 there; own computation | right |
| "for small u the sum is close to ∫A(y)y^{−iβ}e(−uy)dy", no stationary phase | 6.2 with β_u ≈ β | right (informal) |
| Gamma formula, modulus ≤ Cβ^{1/2}e^{−πβ}u^{σ−1}, 0 < σ ≤ ½ | Lemma 3(i), (ii); \|Γ(1−σ−iβ)\|e^{−πβ/2} ≈ √(2π)β^{1/2−σ}e^{−πβ}; numerically exact to 10^{−12} for three triples | right |
| integral of the modulus ≤ Cβ^{1/2}e^{−πβ}log R + C(β); Σ A(n)/n of order log R | Lemma 6; (1.5) | right; "small if β is large" needs R large after β (issue 4) |
| frequencies n + (β/π)log n: quotient not small | not in the blind text; own check: factor e^{−πβ} is replaced by 1, main term about √(2π)β^{1/2−σ}(2πu)^{σ−1} with a phase that does not depend on σ. Direct sums with 2^14 terms: quotient 0.78 (β = 1), 0.97 (β = 2), against 0.23 and 0.21 for the other sign | right |
| about Kx runs per block, gaps 1 or ≥ 2 − β/(πKx) ≥ 1 | (1.1), (1.2), Section 1 | right |
| omitted terms C(K log R)^{1/2}; phase steps CβK^{−1/2}log R | Lemmas 4 and 5 | right |
| order β, K, R; rate up to a power of log log log N | Theorems A and B | right |
| residues go around the circle in small steps, in one direction | −(β/π)log p mod 1 | right |

The removal of the integers n < 2^{x_0} costs at most C(K); the sketch does not say it (optional).

## 7. Open questions, literature, introduction

- Question 5.1: the display follows from Theorem 1.2, (1.3), [Iv, E], [Iv2, 1.2]. **Remark on the exponent < 1/3 (writer only): VALID.** With D_n = n^{1−2p}(Σe(jy))^{2p}, p ≥ 2, one gets ∫|D_n| ≤ 1 + 1/(2p−1), ∫|D_n||sin πy| ≤ C/n, tail C(nη)^{−(2p−1)}; for b_k = α/k, n_k = ⌈kα^{−1−s}⌉ and 2p − 1 ≥ 1/s all v-terms are ≤ C_pα, M ≥ ½α^{1+s}log K, and α = (log K)^{−1/(3+s)} gives the exponent 1/(3+s). "Not more than a power of log log N" is right for L_k = 2^k.
- Question 5.2: for F = {0, ½} the answer is yes by the Appendix, so "The first open cases are F = {0, ½} …" has to be changed (issue 2). The rest is right; [Iv2, Question 10.2] has gaps 3/2 and 5/2 in turn, the paper has all gaps 3/2; "compare" is adequate.
- Question 5.3: right (all gaps of the example are < 2). I tried to get gaps ≤ G < 2 or residues in an arc η < 1 by splitting each jump 1 − b into two half jumps: near τ = 0 the block is then good, near τ = 1 it is bad (a term of order 1/(1−τ) at every second lattice point). So the example does not decide 5.3.
- Questions 5.4, 5.5: right. c_0/n = n^{−4}, max c_i ≤ 1: the range n_k^{−4} … n_k^{−1} is right.
- Section 1.3: one false statement (issue 1). Everything else in 1.1–1.4 follows from the theorems or from the quoted papers.
- Literature opened: Nazarov (Russian original, full text), [JS] in the arXiv version and in the published version (the two remarks before Question 2 are there; Theorem 4.2, Section 2.2: gap 1 + α, α → ½), [JKS] (introduction, Theorem 1.1), [JKSW] (Theorems 1.4, 1.5 and text), [BR] (Theorem 5; the scaling to I and [−1, 1] is right). Not opened: [HL], [In1], [In2], [Ko], [MPS]; their statements were compared with [JS], [JKS], [JKSW] only. Web search of today: no earlier answer for Δ = 1.

## 8. Sheet, pointer files, target folder

- **Sheet.** Compiled (11 pages; warnings: one double link target, five underfull boxes in the list of papers). The proof of the Main Theorem is the proof of the paper; every line and constant checked again there. Main Theorem, last sentence (continuity in Δ): right. "Rates", "One sequence": right. "A second example": right; the limit C(β^{1/2}e^{−πβ} + βK^{−1/2}) is (7.1) of the blind reconstruction for R → ∞. Verbatim Russian text: agrees with the print, as far as the scanned text can be read. All theorems that were kept (A–F, (B1)–(B4), criterion, (G1)–(G4), (i)–(vi)) were compared with the old sheet: same hypotheses and conclusions; the places of the complete proofs are named correctly. (G2): with |g| even the constant ½c(1+2|τ|) is right, and τ = 0 is false now. Section "Why the example does not contradict these results": right ("at least six times" = 8 − 2).
- **Pointer files.** Both patches apply to the present files (md5 7d7b6b08…, b7797638…) and compile: 23 and 26 pages, one vertical overfull box of 2.2 pt, as announced. Contents right up to issue 7. C(1) = 0 < C(Δ_0) answers Question 9.5 by Nazarov's theorem: right.
- **AUDIT.md, INTEGRATION.md, short_proof_integrator.md.** md5 sums and descriptions right; the two longer programs of `code_integrator/` were run again: same output as described (largest ∫|v_k|/α = 0.299). The yaml block parses. The proof of the corollary "one sequence" in the short proof is another one than in the paper and is right, too (N_0 ≤ 2^{k_0} ≤ n_kL_k).
- **Formal points (rule 6).** First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is there; no other names of products, no e-mail addresses; no undefined references; abstract 1115 characters.
- Side remark (old, not from this integration): the field `source` of N138 in problems.yaml mixes the journal of the translation with the pages 106–120 of the Russian original (translation: 7 (1996), no. 2, 265–275).

## 9. Optional improvements

1. Section 4, last paragraph: say how far the example is from numbers. For α = ½ the quotient of ∫_I(Σ_k|h_k|²/n_k²)^{1/2} (an upper bound for the best choice of signs) and Σ|a_j|/j is 1.46, 1.87, 2.01, 2.13, 2.11 for K = 8, 64, 256, 1024, 4096 (own program); for b_k = 0 (integers) it is 2.38, 2.52, 2.67, 2.71 for K = 64, …, 4096. So the effect is purely asymptotic. One sentence is enough.
2. After Theorem 1.2: the proof gives (a)–(c) with rational frequencies, gaps in [1, 2) and real coefficients.
3. Since the exponent 1/(3+s) costs only a change of the power of the kernel, one could print it as a remark with this one-line reason (power 2p, 2p − 1 ≥ 1/s, α = (log K)^{−1/(3+s)}).
4. Section 3.5: "the terms with n < 2^{x_0} contribute at most C(K)".
5. Section 1.1: add the author's own English words, which [Iv] quotes from his TeX file ("unfortunately I don't know whether it is possible to take Δ = 1").
6. [Iv], abstract, after the patch: "So a negative answer would require unboundedly many gaps …" → "So the frequency sets of counterexamples have unboundedly many gaps …".

Not done: the report n138_AUDIT_paper_1.md was not read. The older papers were not audited again; I only read the statements that are quoted.

## Appendix. The case F = {0, ½} of Question 5.2 has a positive answer (own proof, one reader, NOT audited; not to be quoted before an audit)

Notation: Ŝ(y) = ∫_0^1 S(τ)e(yτ)dτ; J_k = Λ ∩ [2^k, 2^{k+1}), D = 2^k; C absolute. By translation Λ ⊂ ½ℤ, λ_1 ∈ {1, 3/2}; then #J_k ≤ 2^k.

**Theorem T.** For all finite 1-separated Λ ⊂ ½ℤ with λ_1 ∈ {1, 3/2} and all a: Σ_k 2^{−k/2}(Σ_{λ∈J_k}|a_λ|²)^{1/2} ≤ C∫_0^1|Σa_λe(λτ)|dτ. Hence Σ|a_λ|/λ ≤ C∫, and, if λ_j − λ_1 ≤ Qj, then Σ|a_j|/j ≤ C(Q+2)∫ (the interval may be translated to I).

*Step 1 (Lemmas A, B of `constructor_A2.md`, N2; checked line by line).* For 1-separated Λ′ ⊂ ½ℤ and finitely supported a: ‖a‖_{ℓ⁴} ≤ C‖φ_a‖_{ℓ⁴(ℤ)}, φ_a(n) = ∫_0^1Σa_λe((λ−n)τ)dτ. (Reason: a_ξa_{ξ+½} = 0 on ½ℤ, and Σ_{½ℤ}|E(ξ)|⁴ ≤ CΣ_{½ℤ}|E(ξ)E(ξ+½)|² for transforms E of functions on (0,1).)

*Step 2 (duality).* For b ∈ ℓ^{4/3}(Λ′) the functional φ_a ↦ Σa_λb_λ is bounded on {φ_a} ⊂ ℓ⁴(ℤ). By Hahn–Banach there is s ∈ ℓ^{4/3}(ℤ), ‖s‖ ≤ C‖b‖, with Σs_nφ_a(n) = Σa_λb_λ. Put S = Σs_ne(−nτ). Then Ŝ(n) = s_n and Ŝ(λ) = b_λ on Λ′.

*Step 3 (block functions).* Let (Σ_{J_k}|b_λ|²)^{1/2} ≤ 2^{−k/2}. Let V_k(y) = Σ_{|m|<D}w_m/(y+2D+m) · Σ_{|m|<D}w_m/(y+5D+m), w_m = 1−|m|/D (the multiplier of Theorem F of the old sheet): 1/64 ≤ V_k on [0, 2D], V_k(y) ≤ (D/(y+D))² for y ≥ 0; the poles are simple, at integers −p with D < p < 6D, with residues of modulus ≤ 1. Take S from Step 2 for Λ′ = Λ ∪ {0, −1, −2, …}, with the data b_λ/V_k(λ) on J_k and 0 elsewhere. By Hölder ‖s‖_{4/3} ≤ C2^{k/4}2^{−k/2} = C2^{−k/4}. As Ŝ(−p) = 0, V_kŜ is entire, of the type of (0,1), in L²(ℝ): V_kŜ = T̂_k with T_k on (0,1); T̂_k = b on J_k, 0 on Λ∖J_k. For n ≥ 1: |T̂_k(n)| ≤ (D/(n+D))²|s_n|; at the poles |T̂_k(−p)| ≤ |Ŝ′(−p)| = |Σ_{n≥1}s_n/(n+p)|, a Hilbert matrix, bounded in ℓ^{4/3}; T̂_k(n) = 0 for the other n ≤ 0. So ‖(1+|n|/D)²T̂_k(n)‖_{ℓ^{4/3}} ≤ C2^{−k/4}; by Hölder Σ_n|T̂_k(n)| ≤ C, that is |T_k| ≤ B; by Hausdorff–Young ‖T_k‖_{L⁴} ≤ C2^{−k/4}. The numbers Ŝ(n+½) are a discrete Hilbert transform of s. So for m > k and i ∈ {0, 1} the values T̂_k(ξ), ξ ∈ i/2+ℤ, ξ ≥ 2^m, have ℓ^{4/3} norm ≤ C4^{k−m}2^{−k/4}. (∗)

*Step 4 (damping).* Re h_l = |T_l|/B, h_l analytic in e(τ); ‖h_l‖_4 ≤ C2^{−l/4} (M. Riesz). G_k = exp(−εΣ_{l>k}h_l), F = ΣT_kG_k. Then |F| ≤ 2B/ε, |G_k−1| ≤ εΣ_{l>k}|h_l|. Let e_k(λ) = ∫T_k(G_k−1)e(λτ)dτ, so F̂ = b + Σe_k on Λ. For k ≥ m: ‖T_k(G_k−1)‖_2 ≤ εΣ_{l>k}‖T_k‖_4‖h_l‖_4 ≤ Cε2^{−k/2}, so ‖e_k‖_{ℓ²(J_m)} ≤ Cε2^{−k/2}. For k < m and λ ∈ J_m ∩ (i/2+ℤ) only the values T̂_k(λ+s), s ≥ 0, enter; so T_k may be replaced by the function R with the coefficients T̂_k(ξ), ξ ≥ 2^m, ξ ∈ i/2+ℤ, and by (∗) ‖e_k‖_{ℓ²} ≤ ‖R‖_4‖G_k−1‖_4 ≤ Cε4^{k−m}2^{−k/2} = Cε2^{−m/2}2^{−3(m−k)/2}. Summation: (Σ_{J_m}|F̂(λ)−b_λ|²)^{1/2} ≤ C′ε2^{−m/2} for every m.

*Step 5.* With ε = 1/(2C′) the error is again admissible data, with half the size. Iteration gives a bounded F with F̂ = b on Λ. So |Σa_λb_λ| ≤ C∫|Σa_λe(λτ)| for all admissible b; choose b optimally on every J_k. ∎

*Consequences.* Question 10.2 of [Iv2] (the sets Λ_{n,L}; λ_j−λ_1 ≤ 2j) and the chains with all gaps 3/2: yes. Question 9.4(a) of [Iv] for θ = ½: yes, if λ_j−λ_1 ≤ Qj. There is no conflict with Theorem 1.1 (jumps α/k, unboundedly many cosets; for b = ½ the term b log L of Lemma 2.2 destroys the example). The trick a_ξa_{ξ+½} = 0 has no direct analogue for {0, ⅓, ⅔}; that case stays undecided.

*Numerics (evidence only).* Smallest values found for ‖φ_a‖_{ℓ⁴}/‖a‖_{ℓ⁴}: two runs of 8, 16, 32, 64, 128 elements with the gap 3/2: 0.62, 0.61, 0.56, 0.55, 0.53 (in ℓ² the numbers fall from 0.74 to 0.57, and they tend to 0 as the runs grow, by Ingham's example); 8 runs of 16: 0.58; 16 runs of 8: 0.60; 32 runs of 4: 0.64. Smallest values of ∫_0^1|f| / Σ|a_j|/j for 32 frequencies with gaps 3/2 between n runs: 0.498, 0.470, 0.452 for n = 2, 4, 8; for 32 consecutive integers 0.520; for 64 frequencies 0.448 (4 runs of 16), 0.438 (8 runs of 8), integers 0.487. So there is no sign of a collapse.
