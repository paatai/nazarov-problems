Curated by Paata Ivanisvili

# Paper audit 2: `paper/turan-constant-four-lists` (N129)

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue; 6 minor and 2 cosmetic corrections (Section 7). All theorems, propositions, lemmas and corollaries are true as printed, with these constants, and their proofs are complete.

- md5 of the `main.tex` that I read: c70c4af82f50cb76f6729137de147c7a (version 1.0, 21 pages).
- Start: Wednesday 30 December 2026, 6:01 AM PT. End: 6:25 AM PT.
- **The constant 4 without any loss is proved where it is claimed:** Theorem 1.2 (n ≥ n_0, |E| ≥ δ_0|I|, with the gain e^(−cn)), Theorem 1.4 (the same), Theorem 1.7 (every n), and Theorem 1.5 for one block without exceptions. In Theorem 1.1 and Corollary 1.6 there is a factor, as the paper says.
- **Joints of the two source texts:** Theorem 1.2 (M4 with M5), Theorem 1.4 (exact constant), Section 2 (M and P), and Section 8.4, which uses Lemma 4.3 of the other text. All hypotheses fit together; no hypothesis of the sources was lost in a theorem. Only the abstract omits one (correction 1).
- The corrections concern the abstract, the introduction, one remark and one reference.

## 1. Object

`main.tex` md5 c70c4af82f50cb76f6729137de147c7a, commit babe29bbb. The report of the first auditor (`n129_AUDIT_paper_lists_1.md`) was not opened while I wrote this one.

## 2. Statements

| Statement | Verdict | Corrections |
|---|---|---|
| Theorem 2.1, Proposition 2.2 | VALID (with the quoted theorems of [MTV], [KMT], compared in the originals) | 5 (credit) |
| Proposition 2.3 | VALID | – |
| Lemma 3.1, Proposition 3.2 | VALID | – |
| Lemmas 4.1, 4.2, 4.3, Proposition 4.4 | VALID | – |
| Theorem 1.1 | VALID | – |
| Proposition 6.1, Lemma 6.2, Theorem 1.2 | VALID | – |
| Corollary 1.3 | VALID | – |
| Theorem 1.4 | VALID | – |
| Lemma 8.1, Proposition 8.2, Lemmas 8.3, 8.4 | VALID | – |
| Theorem 1.5, Corollary 1.6 | VALID | 1 (abstract) |
| Remark 8.5 | VALID | – |
| Lemma 9.1, Theorem 1.7, Remark 9.2 | VALID | – |
| Section 1.1, "the open lists have many large gaps" | **FALSE as stated** | 3 |
| Section 1.3, open lists, examples (a)–(c) | VALID: none of them is covered by a quoted theorem ([L5]: θ ≤ 0.11 for A_1 = 21, and K > 1) | – |
| Section 10 | VALID WITH FIX | 7 |

## 3. Proofs, section by section

### 3.1 Section 2 (determinant inequality)

| Place | What I derived | Result |
|---|---|---|
| (2.1) | leading coefficient det((iμ_j)^l) ≠ 0 | correct |
| (2.5) | Cauchy–Binet, rows m_r = λ_{k+1−r}+r−1, ∏m_r! = ∏l_i! | correct |
| (2.6) | T_0(t) = ∏(t−t_s), π_0(t) = e^{itΣμ}∏(t−t_s), so the common factor is e^{−itΣμ}. Test of the signs for k = 1: ∏(t−t_s+∂_H)e^{zH} at H = iμ is e^{−iμt}f(t+z) | correct |
| (2.7), (2.8) | Frobenius, Schur, f^λ/\|λ\|! = ∏(l_i−l_j)/∏l_i!; tr(E_{ji}M) = M_{ij}; t−t_s+M = UXU*−t_s; factor e^{−itΣμ} | correct |
| Coinciding zeros | discriminant not identically 0; w_ν → w; φ_ν(X) = ⟨R_ν w_ν, w_ν⟩ converges also if Δ(x) = 0 | correct |
| Theorem 2.1 | \|e^{tr(hUXU*)}\| = 1, norm of a tensor product | correct |
| Proposition 2.3 | exponents iε,…,iεk; d' = Σn_j; \|C_ε\|∏_{s>d}\|x−t_s\| → \|κ\|; \|tr(hUXU*)\| ≤ εk²max\|x_l\| | correct |

### 3.2 Section 3 (Lemma 3.1, Proposition 3.2)

| Place | What I derived | Result |
|---|---|---|
| Step 1, (3.1) | ν = (1^r), r = k−1−l, gives the orders 0,…,k−1 without l; denominator ∏i!/l!; Pieri for vertical strips | correct |
| Step 2 | r!/(r−p)! ≤ C(r,p) r^p; binomial sum; r ≤ k−1 | correct |
| Step 3, (i) | coefficient of Π_ν from Tr(Π_ν D^{⊗j}) = f^ν s_ν(y), Tr Π_ν = f^ν s_ν(1^m) | correct |
| (ii) | every π′ ∈ S_{j−1} comes from j−1 permutations with the opposite sign; factor (m−j+1)/j; product C(m,j)/C(m,q) | correct |
| (iii) | Hilbert–Schmidt, XX* and Y*Y computed | correct |
| (iv), (3.2) | ‖M_0−t_s‖ = m_s needs k ≥ 2 (assumed); Σ_q μ_*^{j−q}σ^q/((j−q)!q!) | correct |
| Test k = 2, d = 0 | \|D_1\| = 2\|sin((μ_2−μ_1)β/2)\|/\|μ_2−μ_1\| ≤ \|β\|: the bound of the lemma | correct |
| Proposition 3.2 | Cramer, Cauchy; \|β\|L ≤ S/2+2d+k−1 ≤ S+4ν; x^r ≤ (x/m)^m m^r for r ≤ m ≤ x | correct |

### 3.3 Sections 4 and 5 (good points, Theorem 1.1)

| Place | What I derived | Result |
|---|---|---|
| (4.2) | subtraction of (im t)²; u < 0: 1+(b−a)/(a−u) ≤ b/a; a = u only if a = t* | correct |
| Lemma 4.1(a), (b) | θ ≥ θ_0: e^{−θ} ≤ 1−δ_0²/2000; θ < θ_0: \|N_2\| < 0.04δ_0 d, Markov 0.1354δ_0, 4τ = 0.1δ_0, total ≤ 0.6482·4/A | correct |
| Lemma 4.2 | (1.6) with r = 2\|x\|; Phragmén–Lindelöf for a bounded function; ν = 1 trivial | correct |
| Lemma 4.3 | on D(4): 2S+(ν−1)log 44 ≤ Θ; Harnack 13/3; gradient 2/R; 208/9 < 23.2; 2.5/log 2+23.2 < 26.9; 26.9·3.79 < 102 | correct |
| Proposition 4.4 | the point a exists by measure; A^{ν−k} | correct |
| Theorem 1.1 | \|X(A)\| ≤ 2^{−1/d}(1−η)δ; (1) 4 log 2 < 3; (2) c(3.58+log 1/c) = 0.01871 ≤ 2/102, w ≤ k; (3) monotone in k; e²/c = 3889 < 4096 | correct |

### 3.4 Section 6 (Theorem 1.2, Corollary 1.3; joined by the integrator, in none of the checked sources)

| Place | What I derived | Result |
|---|---|---|
| Proposition 6.1 | 4(1−c_0) ≤ A ≤ 4/δ; \|X\|+\|{g ≥ w}\| ≤ (1−η/2)δ; (1−c_0)/(1−c_0/2) ≤ e^{−c_0/2}; d ≥ n/2 (uses d ≤ n−1) and d < n/2; exponents −¼+1/16+1/16+1/16 = −1/16 | correct; **constant exactly 4, without a loss** |
| Lemma 6.2 | T with e_{m−j}; radius 1 in \|z\| ≤ 3/2; (8(1+R))^{n′−1} ≤ 8^{2n}(2R)^{n′}; S_γ; 1+log 64+log 400 = 11.15; 5s_0/4 ≤ 2s_0 | correct, also if Λ′ and Γ have common elements |
| Order of the constants | κ_*, n_* from (s_0, δ_0); κ_0 = κ_*/2; then θ, R, κ_1 from K; then n_0 | correct; κ_0 does not depend on K |
| One step | (12+2s_0)+1−(14+2s_0+l_0) = −(1+l_0) | correct |
| (6.2), end | (1+ε)^K ≤ e; P with (4/δ)^{ñ−n} ≤ e^{l_0(θn+K)}; −1/16+2/64 = −1/32; 2P; c_0/64 = δ_0²/128000 | correct |
| Conditions on n | n ≥ 2K, 2K/κ_*, n_*, 64Kl_0/c_0, Ke^{−(l_0+1)n} ≤ 1, 4eKe^{−n} ≤ 1, 2 ≤ e^{c_0n/64}: all depend on s_0, δ_0, K only | correct |
| Corollary 1.3 | open intervals, so liminf μ_n(O) ≥ μ(O) > 1−κ_0 | correct |

### 3.5 Section 7 (Theorem 1.4; exact constant 4 written out by the integrator)

| Place | What I derived | Result |
|---|---|---|
| c_0, η | (δ_0/2)²/2000 = δ_0²/8000; η = δ_0²/64000; k = 1 by Proposition 6.1 | correct |
| 7.1 | pigeonhole for k−1 gaps and k intervals; midpoints of different groups are farther than RG | correct |
| (7.1), (7.2) | Z ≥ 816, log(e/ϱ) ≤ 2 log Z, 102kG/Z = ηδ_0/4; τ/2 ≤ \|J\| ≤ τ; bad intervals ≤ ηδ/4 | correct |
| Claim | e+1 < 4; off-diagonal sum ≤ (2k/RG)Σ\|Q_g(a)\|², 2k/(RG) ≤ τ/3 ≤ ⅔\|J\|; 316·4 = 1264; 8k/T−4k/T | correct |
| Size of R | log Z ≤ (2k−1)log Y ≤ kY; 4896/816 = 6 | correct |
| 7.3 | A ≥ 1, A ≤ 4/\|E*\| ≤ 8/δ_0, so Lemma 4.1(b) for δ_0/2 applies; k+4 ≤ 3k for k ≥ 2; (1−c_0/2)(1−3c_0/16) ≥ 1−c_0; (6.1) needs only A ≤ (4/δ)e^{−c_0/2} and d ≤ n−1 | correct; **constant exactly 4** |
| End | k² log n = o(n), k³ log(2/δ_0) ≤ c_1³ n log(2/δ_0); c_0/8 = δ_0²/64000 ≥ c | correct |

### 3.6 Section 8 (Theorem 1.5, Corollary 1.6)

| Place | What I derived | Result |
|---|---|---|
| Lemma 8.1 | lowest and highest terms, Vandermonde of the exponents | correct |
| Proposition 8.2 | Σ(e/8m)^m = 0.37016 < 0.371; e^{1/8}/0.629 = 1.8015 < 1.81; zeros at 0 count 1/\|α\| | correct |
| (8.3), Lemmas 8.3, 8.4 | radial comparison; case y ∉ [0,1]: g(0)+g(1) ≥ 2cos²(χ/2) ≥ 1, convex below concave; capacity of an arc | correct |
| Case 2, measure of E′ | h ≤ 2π: h > 5/2; h > 2π: hδ/(1+h/2π) ≥ πδ; 5/2−2π/3 = 0.4056 | correct (STATUS, point 5) |
| Good point α | \|z−τ_s\| ≥ v_s/π; \|Z_1\|, \|Z_2\| ≤ γ_0/4 | correct |
| Points w_l | 64π log 9 = 441.8 > 400; min{u: ψ(u) ≥ y} is in K_0; (8.6) leading coefficient ½(4/g)^{k′−1}; 32/(0.999·0.498) = 64.32 | correct |
| Size of ℛ | Case 1: 3.301 ≤ 3.31, 166.4, 21446+9.6 ≤ 21460; Case 2: 4.895 ≤ 4.90, 307.9, 2023.2, 39013 ≤ 39100 < 50625 = 15⁴ | correct |
| 8.4 | (8.9); 4/√e = 2.426; 51^{3/2}·2.43 = 885.1; (1−1/2N)^{−4N} ≤ 16 (N = 1); e²+16e = 50.9; exponent 4(k−1)+4+4m = 4(k+m) | correct |
| Corollary 1.6 | cutting the blocks to the hull of Λ does not increase their number | correct |

### 3.7 Section 9 (Theorem 1.7)

| Place | What I derived | Result |
|---|---|---|
| 9.1 | reflection, c_n increasing, l/δ; (H); compactness of 𝒬; c_n ≥ c_n(1) = n | correct |
| (a), (b), (c) | signs of u and q_* on A_*: (−1)^i against (−1)^{i−1}; the multiple zero lies to the right of b | correct |
| Lemma 9.1(a) | translation acts by a matrix, factor det; q_{Z+s}(b) = c·q_Z(b−s) | correct |
| Lemma 9.1(b) | q_Z ≢ 0 by (H); Plücker relation with A = ζ′, B = ζ, C = x, D = b; the four signs give sgn(ζ−x) | correct |
| 9.4 (i), (ii) | count n−2+2 and 1+(n−2)+1 of zeros of q_*′; all z_j < x_n ≤ b, so Lemma 9.1(b) applies; Z_1 empty: w_0 > 0 | correct (STATUS, point 6) |
| 9.5 | leading coefficient C^{2m−(m−1)}; Rolle down to v_{n−1}; multiplicities by the commuting product of the L_i | correct |

## 4. Numerical tests (own programs in `n129_AUDIT_paper_lists_2_code/`; evidence, not a proof)

**4.1 Determinants** (`det_tests.py`, 40 digits, 1260 random spaces, k = 2, 3, 4, with a search for the worst points). Largest quotient left side / right side: Theorem 2.1: 1−2·10^{−14} (k = 2), 1−10^{−9} (k = 3), 1−7·10^{−9} (k = 4); Proposition 2.3 (complex points): 1 up to rounding (equality for d = 0); Lemma 3.1: 1−7·10^{−13}; Proposition 3.2: 0.033; Proposition 8.2: 0.55. No violation.

**4.2 Lemma 4.1 and constants** (`constants_and_room.py`). 4000 random positions of the t_s: |X(A)| is at most 0.9972 of the bound in (a) and at most 0.9007·4/A, where (b) claims 1−c_0. All 25 decimal inequalities of Sections 4–8 that I put into the program are true. Section 10: log cot(0.05π) = 1.84273, maximum of the Green function 1.345015 (at the end points), log 20 = 2.99573.

**4.3 The constant 4 on small lists** (`small_lists.py`, extremal problem solved by Lawson's iteration, sets E of one to three intervals). Theorem 1.7: five symmetric families, sup_I/(c_n(r) sup_E) at most 0.60. Lists with two or three different frequencies (n = 8, 9) and two blocks with h|I| up to 9 (n = 8): the base (quotient)^{1/(n−1)}·|E|/|I| is at most 3.40. No list with a base above 4, also without a factor.

**4.4 The key step of Section 9.4** (`interval_is_worst.py`): for b at the right end of I an interval is the worst set of measure δ. Four families of symmetric lists, 45 sets each. Inside of the hypothesis the quotient against the worst interval is at most 0.998. Control outside of the hypothesis (progression with a step of 1.9 periods, two resonant intervals): 7.93. So the test can see a violation, and there is none.

## 5. Quotations and credits (originals opened unless noted)

| Reference | What I compared | Result |
|---|---|---|
| [KMT] Theorems 2.5, 4.1 (arXiv v2) | definition of T_λ (z_s = −t_s, derivative in the direction E_{ji}, factor E_{ij}^{(s)}), Plücker coordinates, "up to rescaling"; 2.5(ii) gives an eigenspace for every V, which does not depend on t | exact |
| [MTV] Theorem 7.1 | K_i and b_s distinct | exact; the paper uses it for different t_s only |
| [KP] Theorems 1.3, 1.9 | arXiv v2 | exact |
| Serre, MathOverflow 277771 | August 2017; the bound is in the "Edit" of the question | exact |
| [Fr] Theorem 1.2; [TY] Theorem 1.2; [NSV] Section 2 | arXiv | right |
| [L1] Theorem 1.3; [L2] Theorem 1.1; [L3] Theorems 1.1, 1.2, 1.4, Corollary 1.3; [L5] Theorem 1.3 | own reading of the companion papers | numbers and contents right |
| [Rep], Theorem A | `targets/turan-measurable-sharp/` | statement right. **The bibliography is not:** it says that "the complete proof" is in `constructor_A.md`. By `AUDIT.md` and `audit_hostile_A.md` (Issue 1) Lemma 7(a) in this file has a gap; the file was not changed, the repair is in the audit, and a second complete proof is in `blind_reconstruction_A.md` |

Also compared: [L3], Corollary 2.2(b) and Remark 4.2 (right). Bibliographic data of [ALTZ], [CMP], [HC], [IZ], [KMT], [MTV], [Tr], [TY] agree with the DOI registry. Not opened: [CMP], [Co], [GM], [HC], [IZ], [Na], [Po], [Ra], [Re], [Tr], [Tu]; the facts that are used from them (inequality of Pólya, capacity of a subset of an arc, the unitary integral, Nazarov's constant 316) are standard, and I know them in the quoted form.

## 6. Introduction, abstract, language, form

- Every sentence of the abstract and of Sections 1 and 10 was read a second time after the proofs; corrections 1 and 3 to 8 come from this reading.
- Hypotheses on the lists: spread at most sn/|I| (Theorem 1.1), at most s_0n/|I| (1.2, 1.3), none (1.4); one interval of length S for Λ and γ+hA (1.5), polynomial spread (1.6); symmetry and the condition on zeros on an interval longer than I (1.7). In the text they agree with the proofs. "Small groups" means groups of length κ_1n/|I|.
- First page, `pdfauthor`, the sentence on the generation of the proofs: as required. No names of companies or products elsewhere, no e-mail addresses. Own build: 21 pages, no undefined reference, two overfull boxes of 2.0 and 3.8 pt.
- With all corrections: 21 pages, the same two boxes, no number changes.

## 7. Corrections (lines of the `main.tex` above; every old text occurs exactly once)

**1** (minor). Abstract, line 45. The hypothesis on the spread is missing. Corollary 1.6 needs spread at most n^{O(1)}/|I|, and the proof needs it: the second factor in (1.5) contains S|I|.

Old:

```latex
Up to a factor $e^{o(n)}$ it is true if the frequencies are, with few exceptions, the union of $o(n/\log n)$ blocks of one arithmetic progression, also if the period of the progression is shorter than $I$.
```

New:

```latex
Up to a factor $e^{o(n)}$ it is true if the frequencies lie in an interval of length $n^{O(1)}/|I|$ and are, with few exceptions, the union of $o(n/\log n)$ blocks of one arithmetic progression, also if the period of the progression is shorter than $I$.
```

**2** (minor). References, [Rep], line 919. Not correct. By `targets/turan-measurable-sharp/AUDIT.md` and `audit_hostile_A.md` (Issue 1, "essential") Lemma 7(a) in `constructor_A.md` has a gap, and this file was not changed. The repair is in Section 3 of the audit; `blind_reconstruction_A.md` has another complete proof. (The companion paper `turan-constant-four-sets` has the same entry.)

Old:

```latex
report, 2026; the complete proof is in the file \path{targets/turan-measurable-sharp/constructor_A.md} of the repository that contains this paper.
```

New:

```latex
report, 2026, in the folder \path{targets/turan-measurable-sharp} of the repository that contains this paper. The proof in the file \path{constructor_A.md} has a gap in Lemma~7(a), which is closed in Section~3 of \path{audit_hostile_A.md}; another complete proof is in \path{blind_reconstruction_A.md}.
```

**3** (minor). Section 1.1, second paragraph, line 63. Contradicts example (b) in Section 1.3: that list is open and has only one long gap. What follows from [L3] is a statement on the total length.

Old:

```latex
So the open lists have many large gaps.
```

New:

```latex
So in the open lists the gaps that are longer than $2.19/|I|$ have a total length that is not $o(n/|I|)$; this can also be one very long gap.
```

**4** (minor). Section 1.1, first paragraph, line 57. The quoted theorems of [Na] and [L3] are stated for different frequencies, but here lists may have repetitions. The step is easy, but it must be said.

Old:

```latex
By \cite[Theorem~1.4]{L3} one can take $A=21$.
```

New:

```latex
By \cite[Theorem~1.4]{L3} one can take $A=21$. (In \cite{Na,L3} the frequencies are different. If $\Lambda$ has repetitions, then every $p\in\HL$ is a uniform limit on $I$ of sums with $n$ different real frequencies, and the inequalities follow in the limit.)
```

**5** (minor). Section 1.4, "Determinants", line 154. For constant P_j (d = 0) formula (2.4) is the classical integral itself. The novelty was searched for only briefly, so it needs "as far as we know".

Old:

```latex
New here are the representation \eqref{eq:Wstar} of the determinant by an integral over the unitary group and the bound that follows from it.
```

New:

```latex
As far as we know, the representation \eqref{eq:Wstar} of the determinant by an integral over the unitary group, and the bound that follows from it, are new. For constant $P_j$ formula \eqref{eq:Wstar} is the integral of Harish-Chandra, Itzykson and Zuber \cite{HC,IZ}.
```

**6** (minor). Section 1.5, last paragraph, line 163. Not correct: Sections 5-7 use Section 4, Section 7 also uses (6.1) and Proposition 6.1, Section 3 uses Proposition 2.2 and not Theorem 2.1, Section 8 uses also Pólya's inequality from Section 4.1, Section 9 also [L3, Corollary 2.2(b)].

Old:

```latex
The sections can be read independently, except that Sections~\ref{s:transition}--\ref{s:anyspread} use Theorem~\ref{thm:W}, Section~\ref{s:blocks} uses Proposition~\ref{prop:complex} and Lemma~\ref{lem:doubling}, and Section~\ref{s:symmetric} uses only \eqref{eq:interval}.
```

New:

```latex
Sections~\ref{s:transition}--\ref{s:anyspread} are based on Proposition~\ref{prop:formula} and build on each other; Section~\ref{s:anyspread} also uses \eqref{eq:Ad} and Proposition~\ref{prop:proportion}. The last two parts can be read independently: Section~\ref{s:blocks} uses only Proposition~\ref{prop:complex}, P\'olya's inequality from Section~\ref{s:good} and Lemma~\ref{lem:doubling}, and Section~\ref{s:symmetric} uses only \eqref{eq:interval} and one result of \cite{L3}.
```

**7** (cosmetic). Section 10, "The constant", line 854. In Theorems 1.2 and 1.4 the inequality with 4 has the factor e^{-cn} for fixed δ_0, so there a smaller base is possible for every single δ_0. "Best possible" is true for all δ_0 together.

Old:

```latex
In all theorems of this paper $4$ is best possible, because all lists with one element of multiplicity $n$ are admitted, or lists that converge to such a list, and for them the Chebyshev polynomials give the lower bound $4\cdot2^{-1/(n-1)}$ for the constant in \eqref{eq:nazarov}.
```

New:

```latex
In all theorems of this paper $4$ cannot be replaced by a smaller absolute constant, because all lists with one element of multiplicity $n$ are admitted, or lists that converge to such a list. For them the Chebyshev polynomials give the lower bound $4\cdot2^{-1/(n-1)}$ for the constant in \eqref{eq:nazarov}, in the limit $|E|/|I|\to0$. (In Theorems~\ref{thm:bounded} and~\ref{thm:anyspread} this is a statement on all $\delta_0$ together.)
```

**8** (cosmetic). Section 1.4, "Determinants", line 154. The zero function.

Old:

```latex
then no element of the space has $k$ zeros on an interval without such zeros.
```

New:

```latex
then no element of the space except $0$ has $k$ zeros on an interval without such zeros.
```

## 8. Optional improvements

1. Section 1.3, "For lists with spread O(n/|I|) the following remains": one could add that more than θn elements lie in one interval of length Kn/|I|, and that the list is not one of (iv). The sheet says the second.
2. Corollary 1.6: instead of polynomial spread the proof needs only (k+m_0) log(n+S|I|) = o(n); the source P has this form (Corollary L1).
3. Section 8.3, "it is at most ε and at least 0.998 ε": "their length is at most ε …" is clearer.

## 9. Sheet N129 (lines of `problem.tex`, md5 fb65b61d63b4690078df421d52c7c360)

The theorem on the lists with the constant 4 agrees with the paper in all hypotheses and constants of (a), (b), (d), (f); the polynomial spread is stated there. The numbers 6.31, 3.84 and 20 are right.

**S1** (cosmetic). Theorem, item (f), line 118. The examples must satisfy the condition with some ε > 0. The paper proves this for gaps smaller than π/|I|. For gaps equal to π/|I| the inequality is known from the fourth paper, but by another argument.

Old:

```latex
and the symmetric lists of different frequencies with gaps at most $\pi/|I|$.
```

New:

```latex
and the symmetric lists of different frequencies with gaps smaller than $\pi/|I|$ (for gaps at most $\pi/|I|$ see Theorem~1.2 of the fourth paper).
```

**S2** (after the merge). "Sources and checks", line 128. The common form of (a) and the range n^{1/3} in (b) now have two independent checks, by the auditors of the fifth paper.

Old:

```latex
The common form of (a) with $e^{-cn}$, the range $n^{1/3}$ in (b), the statement (c) and the other cases of (g) were found during the checks and during the integration. Their proofs are complete in the two draft papers, but they have no independent check yet.
```

New:

```latex
The common form of (a) with $e^{-cn}$ and the range $n^{1/3}$ in (b) were found during the checks and during the integration; their proofs were checked by the two auditors of the fifth paper. The statement (c) and the other cases of (g) were found in the same way. Their proofs are complete in the sixth paper, but they have no independent check yet.
```

The sheet does not compile on my machine, also without changes (Cyrillic font files are missing); so the two texts were only tested for an exact match.

After the merge also: "draft" and the version of the fifth paper in the list of papers.
