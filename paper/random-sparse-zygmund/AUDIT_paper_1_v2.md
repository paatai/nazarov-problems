# Paper audit 1, version 2: `paper/random-sparse-zygmund/` (N233)

Independent audit by paper auditor 1. I did not read any other auditor's report.

**Object.** `main.tex`, md5 `cfb301f8ad002a2bb7e4505cfdfcda54`; it is identical to `main.tex` at source commit 255cd2b6. `main.pdf` is in the working tree, md5 `bb475f7087871e300a33a94660cdbe5e`, 26 pp.

**Background read:** `STATUS.md`; `targets/random-sparse-zygmund/AUDIT.md` (coordinator's verdict, second pass); `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`.

**Excluded as instructed:** the §1.6 sentence "Section sec:fixed has not yet been audited in its written form".

## Verdict: PASS WITH FIXES

I found no mathematical error in Section 9 or in the new statements of Section 1.

- Every proof of Section 9 was checked line by line, and the cited results of Tropp were checked against the sources.
- Every explicit constant was recomputed.
- Every script in `code/` was rerun and reproduces its stored output.
- The fixed-set, all-D statement of Theorem 1.9(b) is fully recovered without Bourgain's theorem, as the paper claims.

There are four required fixes, all in wording or notation; none touches a theorem, a lemma or a proof:

| Fix | Location | Problem |
|---|---|---|
| F1 | paragraph after Corollary 1.14 | understates the complexity parameter k₀ and drops the sign of D |
| F2 | abstract | calls an uncountable family "of polynomial size" |
| F3 | §12 | omits the measure restriction that Remark 9.6 proves necessary |
| F4 | from l. 250 on | redefines the symbols 𝒮₁, 𝒮₂ of Theorem 1.10 with a different meaning |

Each old text below is unique in `main.tex`; for F4 each of the nine pieces is unique. I checked this with `code_audit1_v2/check_fixes.py` (output in `check_fixes.txt`). A scratch copy of `main.tex` with F1–F4 applied builds with three pdflatex passes: 26 pp., no warnings.

## Required fixes

### F1. §1.3, paragraph after Corollary 1.14 (l. 270), second sentence

Old:
```
For $D_1,D_2\le n$, Corollary~\ref{cor:poly}(c), with $k_0=2$ and $C_0=1$, gives the positive answer for these sets with probability tending to one, and without Bourgain's theorem.
```
New:
```
For $|D_1|,|D_2|\le n$, Corollary~\ref{cor:poly}(c), with $C_0=1$ and with $k_0=2$ for boxes and $k_0=2k$ for unions of cells, gives the positive answer for these sets with probability tending to one, and without Bourgain's theorem.
```

**Why: the value of k₀.** "These sets" means two things here: the box sets, and, for fixed k, the unions of cells I₁×I₂ of two partitions into at most k arcs.
- A union of cells is a Boolean combination of the sets {x : D₁x ∈ I} and {x : D₂x ∈ I′}, over the up to k arcs of each partition. That is up to 2k periodized arcs, so Corollary 1.12(c) needs k₀ = 2k.
- k₀ = 2 covers only the boxes.

**Why: the sign of D.** In this paragraph D₁, D₂ range over ℤ∖{0}, while Corollary 1.12(c) uses D ∈ ℕ with D ≤ n^{C₀}.
- Since {x : Dx ∈ I} = {x : |D|x ∈ −I}, the condition for C₀ = 1 is |D_j| ≤ n.
- For example, D₁ = −n² satisfies "D₁ ≤ n" but needs C₀ = 2.

**The conclusion is unaffected.** Half-open and closed arcs differ by null sets, which change neither μ(E) nor C(E,A_n). With k₀ = 2k one needs s(1−p) − p > 2k, which holds for s = s_{2k+1}; a small θ > 0 then exists. So "with probability tending to one, and without Bourgain's theorem" is correct.

### F2. Abstract (l. 50)

Old:
```
and a union bound extends the result, with other exponents, to families of polynomial size, such as Boolean combinations of boundedly many sets $\{x:Dx\in I\}$ with arcs $I$ and $D\le n^C$.
```
New:
```
and a union bound extends the result, with other exponents, to families of polynomial size and, through an approximation by such families, to Boolean combinations of boundedly many sets $\{x:Dx\in I\}$ with arcs $I$ and $D\le n^C$.
```

**Why.** The family 𝓑_n of such Boolean combinations has arcs with arbitrary endpoints, so it is uncountable and is not an example of a family of polynomial size. Corollary 1.12(c) reaches it in three steps:
1. inner approximation by grid arcs (Lemma 9.5);
2. a union bound over the polynomial family 𝓕′_n;
3. accepting the loss from 3/(2c_s) to 2/c_s.

### F3. §12, Concluding remarks (l. 1000), second sentence

Old:
```
and so do, with other exponents, all sets of a family of polynomial size at once (Theorem~\ref{thm:fixed} and Corollary~\ref{cor:poly});
```
New:
```
and so do, with other exponents, all sets of measure at least $n^{-\theta}$, for a small $\theta>0$, in a family of polynomial size at once (Theorem~\ref{thm:fixed} and Corollary~\ref{cor:poly}; by Remark~\ref{rem:range} the restriction on the measure cannot be dropped);
```

**Why.** As written, the sentence asserts the bound 3/(2c_s(μ(E))) simultaneously for all sets of any polynomial-size family, with no lower bound on μ(E). The paper's own Remark 9.6 refutes this:
- For large n, every N-element set A violates even 2/c_s(μ(E)) for every arc of length at most n^{−(1−p)−ε′}.
- So the claim already fails for the one-element family {[0, 1/n]}, since 1/n ≤ n^{−(1−p)−ε′} for ε′ ≤ p.

What is actually proved:
- Corollary 1.12(b): the bound for μ(E) ≥ n^{−θ}.
- Corollary 1.12(a): for fixed m, the bound 3/(2c_s(m)) for μ(E) ≥ m.

### F4. Notation clash: 𝒮_K(k) versus 𝒮₁(k), 𝒮₂(k) of Theorem 1.10

The two meanings:
- Theorem 1.10 (l. 179; also used at l. 181–186 and in its proof at l. 500, 506) defines 𝒮₁(k) = 𝒜_k and 𝒮₂(k) = {F^{(D)}}.
- Line 250 then defines 𝒮_K(k) as the rank-K Bohr-type family, with the same symbol.

They do not agree. For K = 1, the new 𝒮₁ is, up to null sets, the old 𝒮₂; for K = 2, the new 𝒮₂ is a different family again. As a result, the sentence at l. 250 "Up to null sets, 𝒮₁(2k) contains the periodizations" is false under Theorem 1.10's definition 𝒮₁(2k) = 𝒜_{2k}.

**Fix: rename the new family to 𝒢_K(k)** ("grid"). Calligraphic 𝒢 is unused in the paper, and it is written inline as `\mathcal G`, like the existing `\mathcal B`, `\mathcal R` and `\mathcal U`. Theorem 1.10, which comes from version 1, stays unchanged. These are the nine replacements, each old text unique; afterwards no `\cS_K(` remains:

| | Location | Old | New |
|---|---|---|---|
| F4a | l. 250 | `Let $\cS_K(k)$ be the family of the sets $E_{D,B}$` | `Let $\mathcal G_K(k)$ be the family of the sets $E_{D,B}$` |
| F4b | l. 250 | `Up to null sets, $\cS_1(2k)$ contains the periodizations` | `Up to null sets, $\mathcal G_1(2k)$ contains the periodizations` |
| F4c | l. 259 | `and every $E\in\cS_K(k)$ with $\mu(E)\ge m$, we have` | `and every $E\in\mathcal G_K(k)$ with $\mu(E)\ge m$, we have` |
| F4d | l. 260 | `for every $E\in\cS_K(k)$ with $\mu(E)\ge m$.` | `for every $E\in\mathcal G_K(k)$ with $\mu(E)\ge m$.` |
| F4e | l. 267 | `holds for the family $\cS_K(k)$:` | `holds for the family $\mathcal G_K(k)$:` |
| F4f | l. 267 | `for all $E\in\cS_K(k)$ with $\mu(E)>0$.` | `for all $E\in\mathcal G_K(k)$ with $\mu(E)>0$.` |
| F4g | l. 838 | `let $E=E_{D,B}\in\cS_K(k)$ with` | `let $E=E_{D,B}\in\mathcal G_K(k)$ with` |
| F4h | l. 914 | `for the Bohr-type sets of $\cS_K(k)$ with` | `for the Bohr-type sets of $\mathcal G_K(k)$ with` |
| F4i | l. 1002 | `they also cover the sets of $\cS_K(k)$ with` | `they also cover the sets of $\mathcal G_K(k)$ with` |

The remark at l. 263, "For K=1, part (b) is essentially Theorem 1.10(b) with j=2", stays correct after the rename. 𝒢₁(k) ⊂ 𝒮₂(k) up to null sets, because E_{D,B} = (±B)^{(|D|)} and B ∈ 𝒜_k. The bounds also agree: 2/c_{s₂}(m) in both.

## Findings by item

### 1. Fixed set, all D, without Bourgain (l. 245)

The claim is correct and complete.

**Quantifiers.** E is fixed with μ(E) > 0. There is one event, depending on E, of probability tending to one, on which C(E^{(D)},A_n) ≤ 3/(2c_{s₂}(μ(E))) holds for all D ∈ ℕ at once.

**D ≥ n.** Elements of A_n ⊂ [n] differ by at most n − 1 < D, so the residue classes modulo D are singletons. Lemma 2.1 then gives C = 1/μ(E) deterministically. Moreover 1/μ ≤ 3/(2c_{s₂}(μ)), since c_{s₂}(μ) ≤ μ/2.

**D < n.**
- The family {E^{(D)} : 1 ≤ D < n} has n − 1 ≤ n¹ members. It is chosen independently of A_n, and every member has measure μ(E).
- Corollary 1.12(a) applies with A₀ = 1, s = s₂ and m = μ(E). The needed condition holds: s₂(1−p) − p > (2 − (1−p)) − p = 1, because ⌊x⌋ > x − 1.
- The failure probability is at most n·(s₂!(1024L_n³/c²)^{s₂} n^{p−s₂(1−p)} + n^{−2} + e^{−N/4}). This equals O(L_n^{3s₂} n^{1+p−s₂(1−p)}) + n^{−1} + n e^{−N/4}, which tends to 0 for n ≥ n₀(p, s₂, μ(E), 2).

**Uniformity and independence from Bourgain.** The uniformity in D is complete: deterministic for D ≥ n, a union bound for D < n. Theorem 1.11 uses only Lemmas 9.1–9.4, Turán's lemma and Tropp's matrix Bernstein inequality; there is no Λ(q) input.

**"Better constant".** 4/c_{s₂}(μ/2) = 2^{2s₂+1}/c_{s₂}(μ), which is larger than 3/(2c_{s₂}(μ)).

**The claim ℓ₂ > s₁ + 1 at l. 232.** Put q = 1/(1−p) > 2. Then ℓ₂ ≥ 2q − 1 > q + 1 ≥ s₁ + 1. I also checked it on a grid of p.

### 2. New proofs and the cited results

All proofs are correct.

**Lemma 9.1.**
- (a) The convexity bound, the choice λ = b^{−1}log(t/μ̄), and the chain (eμ̄/t)^{t/b} ≤ e^{−t/b} ≤ e^{−ℓ} all check.
- (b) The exponent is −μ̄(1 − log 2)/2 = −0.153μ̄ ≤ −μ̄/8.

**Lemma 9.2, the decoupling inequality (9.1).**
- The identity Y = 2E_η[M_η + M_η*] uses that Y is Hermitian with zero diagonal. I verified it by exact enumeration over η for n = 8.
- ‖M_η + M_η*‖ = ‖M_η‖ because the matrix is block anti-diagonal.
- From x ≤ t/2 + 2xP_ξ it follows that P_ξ > 1/4 when x > t. Fubini then gives (9.1). This step allows any distribution of ξ.

**Lemma 9.2, the one-block estimate.**
- G depends only on ξ_J.
- ‖g_u‖² is a sum of independent variables in [0, τ²] with mean at most ϑβ². Since max{e²ϑβ², τ²L} ≤ ρ₀², Lemma 9.1(a) gives P(ℛᶜ) ≤ ne^{−L}.
- Conditionally on ξ_J, the matrices Z_u are independent, centred, and satisfy ‖Z_u‖ ≤ ρ₀ on ℛ.
- The variance terms are ΣE Z_uZ_u* = ϑ(1−ϑ)Σ‖g_u‖² e_ue_u* and ΣE Z_u*Z_u = ϑ(1−ϑ)G*G, so σ² ≤ ϑh̄².
- Writing t_B = a + b gives t_B²/2 ≥ a²/2 + bt_B/2 ≥ L(σ² + ρ₀t_B/3).
- With the Z_u regarded as I×J matrices, d₁ + d₂ = n. Together these give the bound 4·2ne^{−L}.

**Tropp's matrix Bernstein inequality.** The statement at l. 675 coincides with [Tr2, Theorem 1.6] of arXiv:1004.4389v7, "Matrix Bernstein: Rectangular Case":
- a finite sequence of independent random d₁×d₂ matrices with E Z_k = 0 and ‖Z_k‖ ≤ R almost surely;
- σ² = max{‖ΣE(Z_kZ_k*)‖, ‖ΣE(Z_k*Z_k)‖};
- P{‖ΣZ_k‖ ≥ t} ≤ (d₁+d₂)exp(−(t²/2)/(σ²+Rt/3)) for t ≥ 0.

Section 2.1 of that paper says matrices are arrays of complex numbers, which supports the paper's parenthesis. All hypotheses hold conditionally on ξ_J.

**Tropp's decoupling inequality and Theorem 1.1.** [Tr1] is C. R. Acad. Sci. Paris 346 (2008); I fetched the PDF.
- [Tr1, Proposition 2.1] assumes H Hermitian with zero diagonal and independent identically distributed random restrictions R, R′ (independent 0–1 selectors with common mean δ). It gives E_p‖RHR‖ ≤ 2E_p‖RHR′‖.
- [Tr1, Theorem 1.1], "Random principal submatrices", assumes A Hermitian, written A = D + H, with p ∈ [2,∞) and q = max{p, 2 log n}. It gives E_p‖RAR‖ ≤ C[q E_p‖RHR‖_max + (δq)^{1/2} E_p‖HR‖_{1→2} + δ‖H‖] + E_p‖RDR‖, with an unspecified constant C. Tropp notes that tail bounds follow by Markov's inequality.
- The paper uses neither result. It proves (9.1) from scratch under the same hypotheses: Hermitian, zero diagonal, independent coordinates.
- The remark's phrase "bounds the expected norm" is incomplete, since Theorem 1.1 bounds all moments with p ≥ 2; see optional suggestion O3.

**Lemma 9.3.** The identity C(n−N,k−N)/(C(n,k)C(k,N)) = 1/C(n,N) holds; I checked it for all n < 30. Hence A has the law of A_n, and P[#U < N] ≤ e^{−N/4}.

**Lemma 9.4.** At most n·s!(#S)^s sets are S-connected; a brute-force count gives a ratio of at most 0.46 to this bound. Together with π_{s+1} ≤ δ^{s+1} and Markov's inequality this gives the lemma.

**Theorem 1.11.**
- #S ≤ 1024L³/c², and ‖H‖ ≤ 1 + 16L^{3/2}/c ≤ 17L^{3/2}/c.
- T − H_A is block diagonal, so T − T^♭ = H_A − H_A^♭. This gives (9.2).
- The four parts of t_* are bounded by 68, 136√2 = 192.33 ≤ 193, and 10.25Lν ≤ 6L²ν/c (because 6L/c ≥ 33.3), plus the last term c/12.
- Since 267/4100 = 0.0651 < 1/12, we get t_* < c/6 and λ_min ≥ 2c/3. Also 8ne^{−L_n} = n^{−b}.
- The last part of the theorem checks: s₁ is the least admissible s, s₁ = ℓ₁ when 1/(1−p) ∉ ℤ, and 3/(2c_{s₁}) = 3·28^{2s₁−2}m^{−(2s₁−1)}.

**Lemma 9.5 and Corollary 1.12(a)–(c).**
- The grid-arc count and the approximations of Lemma 9.5 are correct.
- μ(E∖E′) ≤ 4k₀/M ≤ n^{−θ}/(4(2s−1)), and #𝓕′_n = O(n^{k₀C₀+4k₀θ}).
- (1−x)^{2s−1} ≥ 3/4, which gives the constant 2/c_s(m).
- For 0 < m < n^{−θ} the bound F(m) follows from Turán's lemma with N_n ≤ N^♯(m).

### 3. Scope

**Theorem 1.13(b) (previously checked only by the audit).** Correct.
- L is fixed, depending on k, K, m and η.
- Lemma 9.8 with s′ = s_{K+1} and W = L gives P((Ω^♭)ᶜ) ≤ 3^K(3s′L)^{s′K} n^{K+1−(s′+1)(1−p)}. This tends to 0 because s′+1 > (K+1)/(1−p).
- The argument of (a), with s′ and c′, gives the bound 2/c′. The event has probability at least 1 − η − o(1) for every η, and it does not depend on η.
- Bourgain's theorem is used at every confidence level, as the text says.

**Corollary 9.10 (previously checked only by the audit).** Correct. It uses only 0 ≤ φ ≤ 1, |ψ| ≤ 1, and spectrum in S_L(D) with L ≤ W_n; Lemma 9.8 is uniform over D ∈ ℤ^K.

**Remark 9.6 (previously checked only by the reconstruction).** Correct.
- Inputs: Proposition 1.5 with J = N, (N−1)! ≥ ((N−1)/e)^{N−1}, N − 1 ≥ n^p/2, and ℓ ≥ a·log n with a < 2.
- These give log C ≥ (N−1)ε′ℓ/2.
- On the other side, log(2/c_s(m)) = log(4·28^{2s−2}) + (2s−1)ℓ ≤ 7s + 2sℓ ≤ 3sℓ once ℓ ≥ 7, using log(4·28^{2s−2}) ≤ 6.64s.
- So the bound fails as soon as (N−1)ε′ > 6s.

**The range of m.**
- Corollary 1.12(b),(c) are stated for μ(E) ≥ n^{−θ}, with 4(2s−1)θ < 1−p.
- Remark 9.6 excludes m ≤ n^{−(1−p)−ε′}. This is consistent, since θ < 1 − p.
- Line 245 says only that the range cannot be extended to all of (0,1], not that n^{−θ} is optimal. This matches the coordinator's verdict; §12 needs F3.

**Theorem 1.13(a).**
- The probability 1 − η − 3^K(3s)^{sK}n^{K+p−sε} is right: the exponent is 1 + K + s(1−p−ε) − (s+1)(1−p) = K + p − sε.
- The event does not depend on m, k, D or E.

### 4. Γ(m), via Lemma 8.1, and the explicit constants

**Lemma 9.9.** ‖ψ‖² ≤ 3kK²/(π(L+1)). This follows from:
- Lemma 8.1 with k = 1 for each arc, with at most k arcs per partition;
- 1 − Πt_j ≤ Σ(1 − t_j);
- the triangle inequality over the K coordinates;
- the fact that x ↦ D_jx preserves measure (D_j ≠ 0).

**Numerical check of Lemma 8.1.** I computed ‖χ_I − σ_Lχ_I‖² exactly by Parseval for L ≤ 64, L ∈ {128, 256, 512}, and 3999 arc lengths. The worst ratio to 3/(π(L+1)) is 0.234.

**Γ(m).** Γ(m) = (3K²/π)max{16s²/c², (4C²/c)^r}. For L = ⌈kΓ⌉ this gives 3kK²/(π(L+1)) < 3K²/(πΓ) = min{(c/(4s))², (c/(4C²))^r}. These are exactly the two requirements:
- for the components, s‖ψ‖₁ ≤ s‖ψ‖ ≤ c/4;
- for the error term, C²‖ψ‖_r ≤ C²‖ψ‖^{2/r} ≤ c/4, by Hölder (7.1) with r = q/(q−2).

The total is c − c/4 − c/4 = c/2.

**The bound on κ.** Let x = n^{(1−p−ε)/K} ≥ 4Γ + 4, so W_n ≥ x − 1. Then κ ≥ (x−2)/Γ − 1 ≥ x/(4Γ), because (3/4)x ≥ Γ + 2.

**Lemmas 9.7 and 9.8.**
- Lemma 9.7: brute force over a box of D gives a ratio of at most 1.
- Lemma 9.8: the count is n(3sW)^{sK}(3n)^K.

**Recomputed constants** (`code_audit1_v2/constants.py`, output in `constants.txt`):
- §11.3, with p = 0.6, m = 1/4, s = 2, b = 1, so c₂(1/4) = 1/100352:
  - the conditions on n hold if and only if log₁₀ n ≥ 94.486;
  - the first term is at most 1/2 if and only if log₁₀ n ≥ 223.549;
  - this confirms the paper's "n > 10^94" and "n > 10^223".
- Theorem 1.11: 1024, 16, 192.33, 10.25, 33.3, c/12, 267/4100.
- Lemma 9.1(b): (1 − log 2)/2 = 0.1534 ≥ 1/8.
- log(4·28^{2s−2}) ≤ 7s, and 2/c_J = 4·28^{2J−2}m^{−(2J−1)}.
- φ(1/4) = 0.0342 and φ(1/2) = 0.1534.
- On a grid of 4999 values of p: s₂(1−p) − p > 1, ℓ₂ > s₁ + 1, s₁ is the least admissible s, and s₁ = ℓ₁ when 1/(1−p) ∉ ℤ.

**Numbers quoted in the text.** All of them match the reproduced `summary_v2.txt`:
- In §11.3: 72 runs, split 63/7/2; factors 1.09–8.61, 1.05 and 1.01; the cell ranges; 11 runs with ratios 1.805–2.640; the run with D₂ = 2D₁ (121, 242); ties for the minimum over D; components of 4–9 points.
- In Remark 10.8: 1.853 ≤ 1.86; deviations 0.0029 and 0.0064, both within 0.007; λ ranges [0.0296, 0.0347] and [0.1444, 0.1530].

### 5. Bibliography

**[BT]** J. Bourgain and L. Tzafriri, *Invertibility of "large" submatrices with applications to the geometry of Banach spaces and harmonic analysis*, Israel J. Math. 57 (1987), no. 2, 137–224. Correct: it matches Crossref (DOI 10.1007/BF02772174) and the reference lists of [Tr1] and of Tropp's other papers.

**[Tr1]** J. A. Tropp, *Norms of random submatrices and sparse approximation*, C. R. Math. Acad. Sci. Paris 346 (2008), no. 23–24, 1271–1274. Correct: it matches Crossref (DOI 10.1016/j.crma.2008.10.008) and the PDF header, "C. R. Acad. Sci. Paris, Ser. I 346 (2008) 1271–1274".

**[Tr2]** J. A. Tropp, *User-friendly tail bounds for sums of random matrices*, Found. Comput. Math. 12 (2012), no. 4, 389–434; arXiv:1004.4389. Correct: it matches Crossref, and Theorem 1.6 of v7 is the rectangular Bernstein inequality, as cited.

**Locators.**
- [Tr1, Theorem 1.1] is "Random principal submatrices", and [Tr1, Proposition 2.1] is "Decoupling". Both are correct.
- [BT, Proposition 1.9] comes from Tropp, as the paper's wording indicates:
  - [Tr1], p. 1272: "a decoupling result for the spectral norm that refines a classical proposition from harmonic analysis [1, Prop. 1.9]", where [1] is [BT];
  - Tropp's random-subdictionaries paper (preprint `Tro07-Conditioning-Random-preprint.pdf`), §10: "See [BT87, Prop. 1.9] and [LT91, Sec. 4.4]".
- The original BT87 is paywalled, and I could not check it directly.
- **A discrepancy in Tropp's own papers:** his paving paper (Studia Math. 185 (2008); arXiv math/0612070v5, Proposition 6) cites "[BT87, Prop. 1.1]" for the decoupling inequality with constant 20. The paper's locator agrees with the source it cites, so this is not an error. O3 proposes attributing the description to [Tr1].

### 6. Novelty and credit

These passages match the coordinator's qualified verdict:
- l. 202, l. 232 and l. 245;
- l. 263 ("the new content starts at K=2"; part (a) uses Bourgain's theorem, part (b) uses it at every confidence level);
- §1.5 (l. 276): the qualitative content of Theorem 1.11 for one set is in Theorem 1.9(b); what is new is the exponent, the rate, the uniformity and the absence of Bourgain's theorem; Lemma 9.2 is a tail form of known bounds [Tr1] obtained with [Tr2]; Lemma 9.9 is the product form of Lemma 8.1.

The list in §1.6 of what each pass confirmed matches `AUDIT.md`, excluding the sentence set aside as instructed. After F1–F3, the summary sentences also match the theorems.

### 7. Reruns

Every script in `code/` was rerun in a scratch copy with the documented arguments: `arcs.py 100000`, `arcs.py 10000 per`, `progressions.py 0.7 4`, and the others without arguments.

- Byte-identical to the stored outputs: `arcs_n1e5.txt`, `arcs_n1e4.txt`, `b1_nonadaptive.txt`, `checks.txt`, `progressions.txt`, `pseudorandom_sublevel.txt`, `small_m.txt`, `random_min.txt`.
- `bohr2_adaptive.txt` is identical except for its eight `time Ns` fields.
- `summary_v2.py` and `summarize.py`, run on the rerun outputs, reproduce `summary_v2.txt` and `summary.txt` byte for byte.

The log is in `code_audit1_v2/rerun_comparison.txt`, written by `compare_reruns.sh`.

### 8. Formalities

- The author line (l. 44) and `pdfauthor` (l. 5) are exactly "Curated by Paata Ivanisvili"; PDF metadata Author: "Curated by Paata Ivanisvili".
- The acknowledgment (l. 1005) is exactly "This work was done with Grok Bot and Cursor agents."
- No company names appear outside the acknowledgment.
- A rebuild in a scratch copy is clean: 26 pp., no warnings, and its text is identical to the working-tree PDF.
- `main.tex` and `main.pdf` were not modified; their md5 sums are unchanged.

## Optional suggestions

**O1. Lemma 9.2 statement (l. 678).** The row-sum condition is quantified over u only.

Old:
```
such that $|h_{uv}|\le\tau$ and $\sum_{v\in[n]}|h_{uv}|^2\le\beta^2$ for all $u,v\in[n]$, and $\|H\|\le\bar h$.
```
New:
```
such that $|h_{uv}|\le\tau$ for all $u,v\in[n]$, $\sum_{v\in[n]}|h_{uv}|^2\le\beta^2$ for all $u\in[n]$, and $\|H\|\le\bar h$.
```

**O2. Proof of Lemma 9.2 (l. 697).** Say why d₁ + d₂ = n.

Old:
```
and the matrix Bernstein inequality, with $d_1+d_2=n$, gives
```
New:
```
and the matrix Bernstein inequality, applied to the $Z_u$ regarded as $I\times J$ matrices, so that $d_1+d_2=n$, gives
```

**O3. Remark after Lemma 9.2 (l. 701).** Three changes:
- [Tr1, Theorem 1.1] bounds all moments with p ≥ 2, with an unspecified constant, and tail bounds follow by Markov's inequality; so the real reason for (9.1) is the explicit constants.
- Attribute the "refinement" description to [Tr1].
- The authors may also want to check BT87 directly, because of the Prop. 1.1 versus Prop. 1.9 discrepancy noted in item 5.

Old:
```
compare \cite[Theorem~1.1]{Tr1}, which bounds the expected norm and is proved with the decoupling inequality \cite[Proposition~2.1]{Tr1}, a refinement of \cite[Proposition~1.9]{BT}. We need an explicit tail bound, and \eqref{eq:decoupling} is a tail form of this decoupling.
```
New:
```
compare \cite[Theorem~1.1]{Tr1}, which bounds the moments $(\EE\|H_U\|^p)^{1/p}$, $p\ge2$, up to an unspecified absolute constant, and is proved with the decoupling inequality \cite[Proposition~2.1]{Tr1}, which \cite{Tr1} describes as a refinement of \cite[Proposition~1.9]{BT}. We need a tail bound with explicit constants, and \eqref{eq:decoupling} is a tail form of this decoupling.
```

**O5. Remark 9.6 (l. 775).** Arcs of length at most n^{−(1−p)−ε′} with endpoints in n^{−C}ℤ exist as soon as C ≥ 1−p+ε′, so the condition can be weakened.

Old:
```
and to every family that contains the arcs with endpoints in $n^{-C}\Z$, $C\ge1+\eps'$.
```
New:
```
and to every family that contains the arcs with endpoints in $n^{-C}\Z$, $C\ge1-p+\eps'$.
```

**O6. Proof of Theorem 1.13(b) (l. 834).** q and r are already fixed in the statement.

Old:
```
(b) Fix $q\in(2,2/p)$, $r=q/(q-2)$ and $\eta\in(0,1)$, let
```
New:
```
(b) Fix $\eta\in(0,1)$, let
```

## Files

Audit files in `paper/random-sparse-zygmund/code_audit1_v2/`:

| File | Contents |
|---|---|
| `constants.py`, `constants.txt` | recomputation of the explicit constants, plus small exact or brute-force checks of Lemmas 8.1, 9.2 (decoupling identity), 9.3, 9.4 and 9.7 |
| `check_fixes.py`, `check_fixes.txt` | uniqueness of every old text, and application of F1–F4 (`python3 check_fixes.py OUT.tex`) |
| `compare_reruns.sh`, `rerun_comparison.txt` | comparison of the reruns with the stored outputs |

Scratch material outside the repository, in `/tmp/audit1v2/`:
- `rerun/`: the reruns;
- `build/`: the clean rebuild;
- `build_fixed/`: the build with F1–F4 applied;
- Tropp's arXiv v7, the CRAS note, the paving paper and the subdictionaries preprint, as PDFs and text.

## Confirmation round (version 2, revision 1)

**Object.** Source commit afb876a2. `main.tex` md5 `a8e7b7198083b6a264476e87476889e6`; it is identical to the working tree and unchanged at HEAD ff248f93. `main.pdf` md5 `b51e79079ea050b060debd3da695bcd9`, 26 pp., in the working tree.

### Verdict: PASS

**1. My fixes are resolved.** I checked with `code_audit1_v2/check_fixes.py`: each new text occurs exactly once, each old text is gone, and no `\cS_K(` or `\cS_1(2k)` remains.
- F2 (abstract), F3 (§12) and F4a–F4i (𝒢_K(k) in all nine places) are applied verbatim.
- F1 (l. 270) is applied as "with $C_0=1$ and with $k_0=2$ for the boxes and $k_0=2k$ for the unions of cells", together with $|D_1|,|D_2|\le n$. This is mathematically the same as my wording.

**2. The other changes introduce no error.**
- **Line 1002**, "$|D_1|,|D_2|\le n$": correct. The sentence concerns boxes, for which Corollary 1.12(c) applies with k₀ = 2 and C₀ = 1, and {x : Dx ∈ I} = {x : |D|x ∈ −I}.
- **Line 273**, "have more than $a_\eta(m)n^{2(1-p)-\eps}$ arcs": correct. It now matches the sentence before it in the same paragraph (by Theorem 10.x (windows), at level 1−η such sets have more than a_η(m)n^{2(1−p)−ε} arcs), and a_η(m) is introduced there. The old phrase "many more than n^{2(1−p)}" overstated what is proved.
- **§1.6**, "Section~\ref{sec:fixed} then passed two independent audits of the written text.": confirmed. Both paper audits of version 2 checked Section 9 in its written form; their required fixes are merged, and this confirmation is a PASS. The sentence reads correctly in context, and its wording parallels the version-1 sentence earlier in the paragraph.

**3. Nothing else changed.** A token-level diff of `main.tex` between 255cd2b6 and afb876a2 shows 27 changed segments, all at the locations above:
- l. 50 (F2);
- l. 250, 259, 260, 267, 838, 914 and 1002 (F4);
- l. 270 (F1);
- l. 273;
- l. 279 (§1.6);
- l. 1000 (F3);
- l. 1002 ($|D_1|,|D_2|$).

The author line, `pdfauthor` and the acknowledgment are unchanged and exact. `code/` is unchanged since 255cd2b6, so the reruns of the first round remain valid. The "Version 2, revision 1" entry of `REVISIONS.md` describes the diff accurately.

**4. Rebuild.** The scratch copy in `/tmp/audit1v2/confirm/build/` built with three pdflatex passes: 26 pp., no warnings, no undefined references. PDF metadata Author: "Curated by Paata Ivanisvili". The extracted text is identical to the working-tree `main.pdf`.
