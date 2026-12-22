Curated by Paata Ivanisvili

# Paper audit 1 of `paper/log-integrability-spectra/main.tex`

"Small values of functions with lacunary spectrum: two counterexamples" (problems N128 and N127), draft 1, 18 pages, 881 lines.
Audited version: md5 `cc30534e47b2cc6d2845da69d6061de0`, the same at the start (16:26 PT) and at the end (16:53 PT, Monday 21 December 2026). The file of the other auditor was not opened.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 20.**

Every numbered statement is correct as printed, and every proof is complete. None of the fixes changes a statement or an argument. Twelve of them make a sentence precise or add a small step (M2, M5–M12, M15, M16, M19); eight concern citations and credit (M1, M3, M4, M13, M14, M17, M18, M20).

| statement | verdict |
|---|---|
| Theorem 1 (B_s-set for every s ≥ 2, f smooth, ∫φ(1/\|f\|) = ∞ if φ ≥ c(log x)^{s−1}/log log log x) | correct, proof complete |
| Corollary 2 (rapidly decreasing cyclic vectors on a B₂-set) | correct, proof complete |
| Theorem 3 (every real p > 2), Theorem A, Lemma 3.1 | correct, proof complete; Theorem A is Talagrand's (2.7) with exactly the same hypotheses |
| Theorem 4 (a), (b), (c) | correct, proof complete |
| Theorem 5, Corollary 6 | correct, proof complete |
| Lemmas 2.1, 2.2, 2.3, Remark 2.4 | correct |
| Lemmas 4.1, 4.2, 5.1, 5.2, formulas (5.1), (5.2) | correct |
| Lemmas 6.1, 6.2, 6.3 | correct |
| Remark 7.1 (1), (2) | correct; (1) is short, but all steps are there |
| Section 8 | correct |
| Abstract and introduction against the theorems | no overclaim |

Section 6 below contains an optional strengthening of Theorem 4. It is not in `fixes.diff`.

## 2. Sections 2 and 3, step by step

**Lemma 2.1.** Taylor remainder of e^{iu} for real u and m! ≥ (m/e)^m. Correct for all real x.

**Blocks (2.2), (2.3).** b is divisible by 8, so h is an integer. ρ_a ≤ (p−1)(b^{s−1}−1)/(b−1) ≤ p b^{s−2} is equivalent to 0 ≤ b^{s−2}(b−p)+(p−1). With s ≥ 2 this gives h+ρ_a ≤ (1/4+1/16)b^{s−1} ≤ (5/32)L. Correct.

**Lemma 2.2 (the union is a B_s-set), all cases.** Let i and i′ be the numbers of new elements on the two sides.
* *Disjointness.* For a ≥ 0: ν_a ≥ h ≥ b/4 = 2sp > D. For a ≤ −1: ν_a < −b^{s−1} < −D. Correct.
* *Size of the old part.* |w| ≤ (2s−i−i′)D ≤ 2sD < sp = b/8, strictly, because p > 2D.
* *i ≠ i′.* The number (i−i′)h+(Σρ−Σρ)−w has absolute value > (1/4−1/8−1/8)b^{s−1} = 0 and ≤ L/4+b^{s−1}/4 < L, but it is a multiple of L. Contradiction. Here the shift h is essential. Without h the lemma is false: 80 of 80 random tests with s = 2 failed.
* *i = i′ = 0.* All terms are in Λ′.
* *i = i′ = s.* Then w = 0, and the digits Δ_s, …, Δ_2 vanish one after another, since |Δ_j| < b/8.
* *1 ≤ i = i′ ≤ s−1, s ≥ 3.* b divides w−Δ_s and |w−Δ_s| < b/4, so w = Δ_s, and the other digits vanish. This gives the power sums of order 1, …, s−1, and i ≤ s−1 of them are needed.
* *s = 2, i = 1.* a₁ = c₁ follows from the first coordinate alone.
* *End.* Newton's identities need i < p; |a_l|, |c_l| ≤ (p−1)/2 lifts the permutation from F_p to Z; the remaining s−i old terms have equal sums, and Λ′ is a B_t-set for t ≤ s.

Exact tests with the least admissible prime p > max(s,2D), s = 2, …, 6: 381 random pairs, no failure.

**Lemma 2.3 (interpolation).** (2.7) is right for both signs of k (for k < 0, |n_k| ∈ (Q(|k|−½), Q|k|]).
* S ≤ (1/Q)Σ1/(j−3/4) ≤ (5+log M)/Q, also for M = 1.
* The Gamma function bookkeeping for |ℓ_n(0)|: numerators 4^M Γ(M+3/4)²/((k+½)Γ(3/4)²), denominators 2^{2M−1}Γ(α+3/4)Γ(β+3/4)/Γ(3/4)², α+β = 2M−1. Convexity of log Γ is used twice in the right direction. The result (4/3)(M+1/4) ≤ 2M holds for M ≥ 1.
* ℓ_n(t) = ℓ_n(0)Π(1−t/ν) is allowed since 0 ∉ F. |a_j| ≤ S^j/j!, and exactly the powers t^j with j < m are removed by the zero of v. The tail is ≤ (DS)^m e^{DS}. Summation over 2M nodes gives 4M².
* The function g does not depend on m, and v+g has a zero of order ≥ 2M because interpolation at 2M nodes is exact up to degree 2M−1.

Exact rational tests (160 random cases, extreme r_k included): max |ℓ_n(0)|/(2M) = 0.37. For one-sided nodes the values are 6·10², 5·10⁶, 7·10¹⁴ for M = 7, 14, 28, as Section 1.6 says.

**Order of the choices in 2.4.** Only p₁ is free, and all conditions on it depend on s alone: p₁ > max(s,2C_s); C_s(6+(s+1)log p)/p ≤ p^{−1/2}; p ≥ 9; 32e p^{2s+2−p/6} ≤ e^{−p}; Σe^{−p_j} ≤ 1; M₁ ≥ 2. The last one is used in (2.11) but not mentioned (M12). There is no circle: (2.10) for g_i uses D_{i−1}, m_{i−1}, L_i and M_i, all of which are fixed by p₁. The estimate m_{i−1} ≥ p_{i−1}/3 needs p ≥ 9 and covers m₁ = 2M₁−1. The bound ‖f_{i−1}‖_A ≤ 2 uses only the bounds already proved.

**Convergence, smoothness, spectrum.** ‖g_i‖_A ≤ e^{−p_{i−1}} while |n| ≤ D_i ≤ C_s2^s p_{i−1}^{s(s+1)} on F_i. So Σ|n|^K|f̂(n)| < ∞ for every K. The blocks are disjoint, so f̂ = f̂₁ on F₁ and f ≢ 0. spec f ⊂ Λ.

**Divergence.** On J_i Lemma 2.1 with N = D_i = 2M_iL_i, m = 2M_i gives |f_i| ≤ 2(eL_i|x|)^{2M_i} ≤ 2e^{−2M_i}. Later corrections add at most 2e^{−p_i} ≤ 2e^{−2M_i}. μ(J_i) = 1/(πe²L_i), L_i ≤ C M_i^{s−1}, the sets J_i∖J_{i+1} are disjoint and have at least half of the measure of J_i. log log M_i ≤ Ci, so the sum dominates Σ1/i. One f serves all φ. Correct.

High-precision runs of one step (s = 2 with p₁ = 7, p₂ = 347 and p₁ = 11, p₂ = 1361; s = 3 with p₁ = 7, p₂ = 401): the zeros have the claimed orders, (2.6) holds, and log max|f₂| on J₂ is −363, −1389, −428; the proof needs −173, −679, −199.

**Corollary 2.** h = f ḡ has ĥ(−n) = 0 for n ≥ 0, so h ∈ H¹. If h ≢ 0, then log|f| ≥ log|h| − log⁺|g| is integrable from below, a contradiction. f ≠ 0 a.e. by Zygmund's theorem. The inverse shift is handled by conjugation. Correct. The argument is classical, and this should be said (M13).

**Section 3.2.** Correct. The passage to ‖f‖₂ = 1 keeps the integral infinite by concavity (M15).

**Theorem A.** Talagrand 1995, pp. 274 and 279–281, was read in the original. Setting: p > 2 arbitrary; (φ_i)_{i≤n} orthogonal in L²[0,1], ‖φ_i‖_∞ ≤ 1; (δ_i) i.i.d., δ_i ∈ {0,1}, Eδ_i = n^{2/p−1}. (2.7) says E sup{‖Σδ_iα_iφ_i‖_{p,1} : Σα_i² ≤ 1} ≤ K(p). Since ‖·‖_p ≤ ‖·‖_{p,1}, this is Theorem A. No restriction on p (even, p > 4, …) is hidden. The proof of (2.7) was not re-derived.

**Lemma 3.1.**
* L < (2M)^τ+1 ≤ 2(2M)^τ gives the bounds for Q; δL ≥ (2M)^{2/p−1+2τ/p} = 1; (1−δ)^L ≤ e^{−1} < ½.
* A₊ and A₋ have N/2 = ML elements each, 0 ∉ A. The theorem is applied to N/2 functions with the smaller mean δ = N^{2/p−1} ≤ (N/2)^{2/p−1}; the supremum is monotone in the ξ_i (take a_i = 0), so this is allowed.
* Four systems, real and imaginary parts: at most eight real sums, each with coefficient norm ≤ ‖f‖₂. So E λ_p(S) ≤ 8B_p.
* *Independence.* Given e_k = 1 or e_k = 0, n_k is uniform on I_k by permutation invariance, so n_k and e_k are independent. η_k is independent of (n_k,e_k), and 1/(2ϑ) ≤ 1 since ϑ ≥ ½. The pairs for different k are independent, since the I_k are disjoint. So (n_k)_k and 𝒦′ are independent, and 𝒦′ is uniform on all subsets.
* *Complement.* (𝒦∖𝒦′,(n_k)) has the same joint law as (𝒦′,(n_k)). Hence the same bound, although {n_k : k ∉ 𝒦′} need not lie in S. Subadditivity of λ_p over disjoint sets gives 16B_p. Correct.

**Section 3.4.** M₁ is chosen first (τ(2M₁−1) > 2). At step i the function f_{i−1} and m_{i−1}, hence t_i, are fixed, and only M_i → ∞. The exponent of M_i in D_i^{t_i}‖g_i‖_A is t_i(1+τ)+2−τm_{i−1} < 0. So (3.1) can be satisfied, t_i → ∞, and f ∈ C^∞. The lower bound 1/(8πe²2^τ) per scale is right. Every dyadic block meets at most one F_i, since |n′| > Q_{i′}/2 ≥ 4D_i > 2^{j+1}. Littlewood–Paley, Minkowski in L^{p/2} and Fatou finish the proof. Correct.

## 3. The other sections

* **Section 4.** All constants were recomputed. Lemma 4.1: ∫|z−1|^{−1/2} ≤ √2, total factor 2^{3dβ} ≤ 2^{3/2} < 3. Lemma 4.2: Jensen with weights σ_a²/σ². Theorem 5: V_J is the exact conditional mean of |f|², |supp h| ≥ κr for every frequency h ≠ 0 of |f|², the average over J costs e^{−κk}, and the final constant is 2e+2 < 8. The case k₀ > r is treated. Nothing depends on r. Corollary 6: correct for σ < 1 and σ ≥ 1, since u₀ ≥ γ^{−1}log 8.
* **Section 5.** ∫|D_n|^{q′} ≤ q n^{q′−1}; |F_r| ≥ n^{r/2}(2n^κ)^{−r}; the exponent ¼−κ/2−1/q equals κ/2. (5.1) counts the pairs m = m′ correctly. Exact tests for n^l ≤ 49.
* **Section 6.** The E_j, T_j, δ_j are fixed before the q_l. (6.4) is a condition on q_{l_j−1} only. Lemma 6.1: x̂ and all ẑ_l, l ≥ l_j, depend on disjoint groups of variables; t_l ∈ [0,1]. Lemma 6.2: the two errors are ≤ δ_j/4 each. Lemma 6.3: both cases, the arc argument, and the Gaussian integral were recomputed; inf(1−|J₀(t)|)/min(1,t²) = 0.23 > 0.
* **Section 7.** (b): the digit at place l_j counts the summands in block j. (c): correct with δ_j ≤ ½. (a), Case I: 2e^{−u} ≤ σ. Case II: (T_{j−1}+j−1)² < u−log 2, so N < √u; exponent N−1 in Theorem B; 14·2^{3/(2√8)} = 20.2… ≤ 21. General f: correct. Remark 7.1 (1): u > u_{j−1} in Case II, so 4T_{j−1}ψ(u) ≤ u; subadditivity of ψ in the last step. (2): correct.
* **Section 8.** (8.1), the Λ(2) statement, the conditional statement (Bourgain's Theorem 1 is for all bounded orthogonal systems and all scalar sequences), the lower bound and the remarks on σ < 1 are correct.
* **Open problems (Section 1.7).** I tried item (4) for a short time. For fixed n the lower bound in the proof of Lemma 5.2 is below 1 when q is close to 4, and if n → ∞ as q → 4, then γ → 0 and the bound for K_p from Corollary 6 is lost. I found no quick way around this; the item is rightly listed as open.

## 4. Citations

| source | opened | result |
|---|---|---|
| [N92] | pp. 118, 121, 122 (page images), whole text | question, exponent 1/4−ε, Mandelbrojt's theorem, conjecture and "no implication known": quoted correctly |
| [N93] | p. 14, introduction, Sections 3.4, 4.3 | Theorem 1.4 contains the constant 14 itself (M17); Theorem 3.6, Corollary 3.7, the remark on the exponent 1: correct |
| [N95] | TeX source | Theorem 2, Corollary 3: correct; see M18 |
| [Tal], [Bou] | pp. 274, 279–281; pp. 227–229 | correct |
| [Rud] | pp. 213, 218–221 | 3.5 (constant 4B²), 4.5(b), 4.7, 4.8: correct |
| [LL] | pp. 693–700 | correct; "regular density" should be made precise (M3) |
| [Haj], [Hare], [Sar], [Nis] | relevant pages | Remark 2.1.3, Proposition 3.1, Section 5; Theorem 1.2; Theorem 4.3 (integers p); "every power less than 2": correct |
| [Ast] | introduction | states that the Λ(2)-set problem is open: correct |
| [Bel], [NNS], [NSV] | introduction or abstract | correct (for [NSV] two versions of the title are in the databases; the printed data are right) |
| [Dur] | passages of Chapters 2 and 3 | the statements needed are Theorems 2.2 and 3.4 (M14) |
| [Man] | library catalogues, footnote in [LL] | publisher is ONTI, Leningrad–Moscow (M20) |

Bibliographic data (volume, year, pages) agree with the databases or with the scans, as far as they could be found ([MW], [Man], [N93] through the scans of [LL], [Bel], [N93]). All 25 entries are cited, all references are defined.

**Earlier work.** Web searches (log-integrability for lacunary, Sidon, B₂ and Λ(p) spectra; Havin's question; Kislyakov's conjecture; quantitative forms of Zygmund's and Mikheev's theorems; cyclic vectors of the bilateral shift with sparse support; small-ball estimates on tori) and six arXiv listings up to December 2026: no paper with Theorem 1, 3, 4 or 5 was found. The introduction of [N93] and the whole of [N95] contain no counterexample to log-integrability.

## 5. Issues (all MINOR) with replacement texts

The file `code_audit1/fixes.diff` contains all twenty. Every old text occurs exactly once. The patched copy compiles in three runs without warnings and without overfull or underfull boxes (18 pages).

**M1** (l. 61). The pointer to a two-volume book is too vague. Two later papers that use the theorem locate it, with the hypothesis R(Λ) < ∞, on pp. 202–208 of the book, that is, in Vol. I, Chapter V, Section 6 (table of contents checked; the book itself was not accessible).
* old: `does not depend on $f$; see \cite{Zyg} and \cite[Section~3.4]{N93}.`
* new: `does not depend on $f$; see \cite[Vol.~I, Chapter~V, Section~6]{Zyg} and \cite[Section~3.4]{N93}.`

**M2** (l. 150). P and E are defined for the Haar measure on T^r only, but are used for other random variables in Sections 3.3, 6 and 7.
* old: `we denote by $\PP$ the Haar probability measure on $\T^r$ and by $\EE$ the corresponding expectation.`
* new: `we denote by $\PP$ the Haar probability measure on $\T^r$ and by $\EE$ the corresponding expectation. (In Sections~\ref{ss:random}, \ref{s:glue} and~\ref{s:kis} the same letters are used for auxiliary random variables.)`

**M3** (l. 174). "Regular density" is not defined. In [LL] it is a proximate order ρ(t) with limit ρ < 1 and N(t) ~ t^{ρ(t)}.
* old: `constructed, for every regular density of order less than $1$, a function $f\not\equiv0$ whose frequencies have this density and which has a zero as deep as their uniqueness theorem allows, up to a constant factor in the exponent.`
* new: `constructed, for every proximate order $\rho(t)$ with limit less than $1$, a function $f\not\equiv0$ with $\#(\spec f\cap[-t,t])\sim2t^{\rho(t)}$ which has a zero as deep as their uniqueness theorem allows, up to a constant factor in the exponent.`

**M4** (l. 178). Precise reference. (The argument does work for R(Λ) < ∞; I re-derived it.)
* old: `for all large $t$, by an argument of Erd\H os; see \cite[Chapter~II]{HR}.`
* new: `for all large $t$, by an argument of Erd\H os; see \cite[Chapter~II, Theorem~8]{HR} for $B_2$-sets.`

**M5** (l. 184). n is not introduced here.
* old: `we use the graph of $x\mapsto x^2$ over a finite field $\FF_{n^l}$, written in coordinates over the prime field.`
* new: `we use the graph of $x\mapsto x^2$ over a finite field $\FF_{n^l}$ with an odd prime $n$, written in coordinates over the prime field.`

**M6** (l. 189). As printed the sentence is false without a normalization of the coefficients.
* old: `A sum of exponentials whose frequencies are $O(M_i^s)$ and which has a zero of order $2M_i$ is at most $e^{-2M_i}$ on an arc of length comparable to $M_i^{1-s}$.`
* new: `If a sum of exponentials has frequencies $O(M_i^s)$, coefficients with a bounded sum of moduli, and a zero of order $2M_i$ at $0$, then it is $O(e^{-2M_i})$ on an arc of length comparable to $M_i^{1-s}$.`

**M7** (l. 191). The proof gives ≥ ¼ (not "close to 1"), for a suitable choice of the variables, and with a constant factor.
* old: `Hence, if we average $|f|^2$ over $k$ randomly chosen variables, the result is close to $1$ outside a set of measure $e^{-\kappa k}\lambda_4(F)^4$.`
* new: `Hence, for a suitable choice of $k$ variables, the average of $|f|^2$ over these variables is at least $\frac14$ outside a set of measure at most $2e^{-\kappa k}\lambda_4(F)^4$.`

**M8** (l. 191). The coupling is not exact; it has the error 2π/q_l.
* old: `An exact coupling replaces the exponentials $e^{iQ_lx}$ by independent variables.`
* new: `An explicit coupling replaces the exponentials $e^{iQ_lx}$ by independent variables, with a small error.`

**M9** (l. 202). C_s is a fixed number in (2.9).
* old: `Constants $C,c,C_s,\dots$ are positive and may change from line to line.`
* new: `Constants $C,c,\dots$ are positive and may change from line to line, unless they are given by a formula.`

**M10** (l. 316). The logic of "so that" is not right: p₁ has to be chosen beyond all thresholds.
* old: `Finitely many conditions on $p_1$ will be stated below; each of them is satisfied by all sufficiently large primes, so that it holds for all $p_i\ge p_1$ as well.`
* new: `Finitely many conditions on $p_1$ will be stated below. Each of them is satisfied by all sufficiently large primes, and we choose $p_1$ so large that they hold for all primes $p\ge p_1$, in particular for all $p_i$.`

**M11** (l. 328). The start of the induction is missing.
* old: `By Lemma~\ref{lem:Bs} and induction, every $\Lambda_i$ is a $B_s$-set and the blocks $F_i$ are pairwise disjoint.`
* new: `By Lemma~\ref{lem:Bs}, applied first with $\Lambda'=\emptyset$ and $p=p_1$ and then with $\Lambda'=\Lambda_i$, $D=D_i$ and $p=p_{i+1}$ for $i=1,2,\dots$, every $\Lambda_i$ is a $B_s$-set and the blocks $F_i$ are pairwise disjoint.`

**M12** (l. 357). (2.11) uses 4 ≤ e^{M_i}; this condition on p₁ is not stated.
* old: `By \eqref{eq:gi}, $|f-f_i|\le\sum_{j\ge i}e^{-p_j}\le2e^{-p_i}\le2e^{-2M_i}$. Hence`
* new: `By \eqref{eq:gi}, $|f-f_i|\le\sum_{j\ge i}e^{-p_j}\le2e^{-p_i}\le2e^{-2M_i}$. We may assume that $p_1\ge7$; then $M_i\ge2$ and $4\le e^{M_i}$. Hence`

**M13** (l. 376). Credit: the criterion for cyclic vectors is well known.
* old: `Let $g\in L^2(\T)$ be orthogonal to all these functions, and let $h=f\bar g\in L^1(\T)$.`
* new: `The following argument is classical; it shows this for every $f\in L^2(\T)$ with $f\ne0$ almost everywhere and $\log|f|\notin L^1(\T)$. Let $g\in L^2(\T)$ be orthogonal to all these functions, and let $h=f\bar g\in L^1(\T)$.`

**M14** (l. 376). Precise reference.
* old: `see \cite[Chapters~2 and~3]{Dur}.`
* new: `see \cite[Theorems~2.2 and~3.4]{Dur}.`

**M15** (l. 389). A reason is needed for the normalization, since log(1+1/|cf|) is not homogeneous.
* old: `because we may normalize $f$ by $\|f\|_2=1$, and then $K_p(\Lambda)=\infty$.`
* new: `because we may normalize $f$ by $\|f\|_2=1$ (the integral remains infinite, since $\log(1+\frac t c)\ge\frac1c\log(1+t)$ for $c\ge1$, $t\ge0$), and then $K_p(\Lambda)=\infty$.`

**M16** (l. 430). The parameter m of Lemma 2.3 is used in the next line and should be named.
* old: `Let $g_i$ be the polynomial which Lemma~\ref{lem:interp} gives for $v=f_{i-1}$, $D=D_{i-1}$ and $F=F_i$.`
* new: `Let $g_i$ be the polynomial which Lemma~\ref{lem:interp} gives for $v=f_{i-1}$, $D=D_{i-1}$, $m=m_{i-1}$ and $F=F_i$.`

**M17** (l. 713). Theorem 1.4 of [N93] states the inequality with 16e/π and also with 14, so the parenthesis is misleading and not needed.
* old: `We use the following form of Tur\'an's lemma, which is due to Nazarov. (In \cite{N93} the constant is $16e/\pi<14$.)`
* new: `We use the following form of Tur\'an's lemma, which is due to Nazarov.`

**M18** (l. 762). Credit and comparison: the earlier uniform estimate of the type (1.4) is in [N95].
* old: `The rate in \eqref{eq:sqrt} can be improved, but not to a power of $e^{-u}$.`
* new: `The rate in \eqref{eq:sqrt} can be improved, but not to a power of $e^{-u}$. For comparison, if $\Lambda$ has Hadamard gaps, then \eqref{eq:zyg} holds with $C(E,\Lambda)\le\exp\{B\log^{10}(2/\mu(E))\}$ by \cite{N95}, and this gives \eqref{eq:sqrt} with $u^{1/10}$ in place of $\sqrt u$.`

**M19** (l. 779). Λ(p)-sets are defined in the paper only for p ≥ 2, and only p = 4 is used here.
* old: `a $\Lambda(p)$-set, $p>0$, contains no such sets of arbitrarily large dimension $k$,`
* new: `a $\Lambda(p)$-set, $p>2$, contains no such sets of arbitrarily large dimension $k$,`

**M20** (l. 838). Wrong publisher.
* old: `\emph{Quasianalytic Classes of Functions}, GIITL, Moscow--Leningrad, 1937 (Russian).`
* new: `\emph{Quasianalytic Classes of Functions}, ONTI, Leningrad--Moscow, 1937 (Russian).`

## 6. Optional strengthening of Theorem 4 (not in `fixes.diff`; needs its own second check before use)

The same proof gives, for every integer s ≥ 2 and every q > 2s, a B_s-set of positive integers that satisfies (1.4) and is not a Λ(q)-set. Theorem 4 is the case s = 2.

*Changes in the proof.* Take a prime n > s with n^{κ/2} ≥ 2^{3/2}q, κ = 1/(2s)−1/q, and the curve G = {(x,x²,…,x^s) : x ∈ F_{n^l}} ⊂ {0,…,n−1}^{sl}, r = sl.
* If two s-tuples of G have the same sum in Z^r, then the power sums of order 1, …, s of the parameters agree, and Newton's identities (characteristic n > s) give the same multiset. So G is a B_s-set in Z^r, in particular (5.1) and λ₄⁴ ≤ 2 hold.
* |G| = n^{r/s}, so |F_r| ≥ n^{r/s}(2n^κ)^{−r}, and Lemma 5.1 gives the ratio ≥ (n^{1/(2s)−κ/2−1/q}2^{−1/2}q^{−1})^r = (n^{κ/2}2^{−1/2}q^{−1})^r ≥ 2^r.
* In Section 6 take r_j = sj and q_l ≥ sn, so that s digits add without carries. The digit at place l_j counts the summands in block j, and the B_t-property of the curve, t ≤ s, finishes the proof of (b). The proofs of (a) and (c) do not change.

The B_s-property was checked exactly for s = 3 (n = 5, 7, l ≤ 2), s = 4 (n = 5, l ≤ 2; n = 7), s = 5 (n = 7); it fails for s = n = 3, so n > s is needed. Possible text, to be placed before Section 8 (compiles without warnings):

```latex
\begin{remark}\label{rem:Bs}
Let $s\ge2$ be an integer and $q>2s$. We replace the graph of $x^2$ in Lemma~\ref{lem:sets} by the curve $\{(x,x^2,\dots,x^s):x\in\FF_{n^l}\}\subset\{0,\dots,n-1\}^{sl}$ with a prime $n>s$, and $\kappa$ by $\frac1{2s}-\frac1q$. Then the same proof gives a $B_s$-set $\Lambda$ of positive integers that satisfies \eqref{eq:sqrt} and is not a $\Lambda(q)$-set. So \textup{(b)}$_{2s}$ and \textup{(c)}$_p$ for all $p>2$ together do not imply \textup{(b)}$_q$ for any $q>2s$. The $B_s$-property of the curve follows from Newton's identities as in the proof of Lemma~\ref{lem:Bs}; compare \cite[Section~5]{Haj}. In Section~\ref{ss:set} one takes $r_j=sj$ and $q_l\ge sn$.
\end{remark}
```

## 7. Writing and form

The author line, the PDF metadata and the Acknowledgments subsection are exactly as prescribed. No other names of tools, no e-mail addresses. The original file compiles without warnings (18 pages). The two translations from [N92] are accurate. The text is clear to an expert and self-contained; no undefined symbols except those in M2, M3, M5; no unused references.

## 8. What was not checked

* The proofs of the quoted theorems: Talagrand's (2.7), Nazarov's Theorems 1.4 and 3.6, Bourgain's Theorem 1, the Littlewood–Paley inequality. Only their statements were compared with the sources.
* Not opened: the books [Zyg], [HR], [HJ], [Man]; [MW] (checked through [LL] and [Bel]); [Mik], [Mih] (through [N93] and [Hare]); [ET] (through [Rud, 4.7]); [CW]. Of [Dur] only passages were seen.
* The published version of [Sar] (the numbering was checked in arXiv version 3, as the paper says).
* The numerical runs are evidence only; no step of the paper depends on them.

## 9. Files

`code_audit1/fixes.diff` (the 20 replacements; `patch -p1` inside the paper folder); `check_lemma22.py`, `check_lemma23.py`, `check_construction.py`, `check_sections4_6.py`, `check_optional_curve.py`, `check_outputs.txt` (independent tests, a few seconds on one core).
