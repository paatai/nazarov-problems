Curated by Paata Ivanisvili

# Paper audit 3: the passages that were added in the merge (`paper/square-function-riesz-all-odd-kernels`, version 1)

## 1. Verdict

**ACCEPT, no change needed. FATAL 0, MAJOR 0, MINOR 0.**

- All items A1–A13 of `REVISIONS.md`, Section A, were read line by line. Every new statement is correct and completely proved. The new mathematics is Lemma 4.3, Propositions 4.2 and 4.4, and the range in Theorem 1.2.
- All certificates were verified twice for this audit: with a new exact program (`code_audit3/check_kernels.py`), and by running `anc/verify.py` again (output equal to `anc/verify.txt`).
- The ranges of Theorem 1.2 were recomputed with own code, exactly and for all real s, not on a grid. They agree with the paper, and the list of integer pairs that are not covered agrees as well.
- `main.tex` and `main.pdf` were not changed. Only the third reading is entered in `STATUS.md`.

Audited version: `main.tex` md5 41fc56decfdd8865c67984d182c8848b (1368 lines), `main.pdf` md5 abd5a4734b45e8a885a577c6af599229 (30 pages), `anc/certificates.json` md5 886b85947481493bb7e63e960f8a10db, `anc/verify.py` md5 83eb772f6b2eed73ca64fe77dc54bb22. Line numbers refer to this `main.tex`; the numbers of statements and equations are those of the PDF.

## 2. What was read

- **The list is complete.** I compared draft 1 (from the history of the repository, md5 2d6f9cfb08d85f4dda80af25f18b6549) with version 1 word by word. The differences are the places in the list, the two macros in lines 35–36 and the heading in line 530, and nothing else.
- **Older proofs that carry more weight now.** For d = 58 the paper claims all real s, and this needs (R1) and (R3) for *regular* kernels, not only for sums of monomials. So I also derived again the chain for regular kernels: Lemmas 2.1, 2.3, 3.1, 3.2, the measure G_j for real j, the rules (R2) and (R3), and all four steps of the proof of Theorem 1.3; and formula (2.11) with Proposition 4.1. All correct (Sections 4.3 and 4.5).
- The other unchanged parts of the paper were not read again. Of Section 5 only Propositions 5.4 and 5.5 were used, for line 229.

## 3. Verdict for each item

| Item | Statement | Verdict | How checked |
|---|---|---|---|
| A1 | (4.1), (4.2) and the text before Lemma 4.3 | correct | by hand |
| A1 | **Lemma 4.3** (series (4.3), its constant, absolute convergence) | **correct, proof complete** | Section 4.1; numerically, Section 5 |
| A1 | **Proposition 4.4**, (i), (ii), divisibility by T | **correct** | own exact program |
| A1 | **Proposition 4.4**, (14,d) ∈ 𝓡 for all d ≥ 15 | **correct, proof complete** | Section 4.2 |
| A1 | remark after Proposition 4.4 | correct | 𝒩₁(ξ₃,0) = −18045917/164062500; negative values occur exactly for n = 3,…,12 |
| A2 | **Proposition 4.2**, its proof, Table 1 | **correct** | own exact program; all numbers in the table agree with the file |
| A3 | **proof of Theorem 1.2** | **correct, proof complete** | Section 4.4; own exact program |
| A4 | Theorem 1.2, the sentence before it, the text after it | correct | follows from A1–A3 |
| A5 | abstract: ranges, "eight explicit kernels" | correct | agrees with Theorems 1.2 and 1.4 |
| A6 | how (ii) and (iv) are stated in [JNT18, Theorem 1.3] | correct | source |
| A7 | Theorem 1.8(a), second sentence | correct | it is [RSF, Theorem 1.4(b)], whose proof uses only what every positive pair has |
| A8 | question of Jaye and Nazarov; [HKW]; [DT26]; Ahlfors–David regular measures | correct | sources |
| A9 | Tolsa's theorem for s = 1, d = 2 | correct | source (title, Theorem 1.1, method of proof) |
| A10 | Section 1.7, last two sentences of "Positive kernels" | correct | agrees with Section 4 |
| A11 | Section 1.8: pairs that are not listed; pairs without a positive kernel | correct | Section 4.6; own exact program |
| A12 | lines 232, 437, 560–563, 819 | correct | κ in (3.3) has no conflict with the order κ in Theorem 1.3; the printed kernel is equal to the one in the file and passes (C1)–(C3) for d = 56, K = 8 |
| A13 | references [HKW], [Tol04] | correct | sources |

## 4. The proofs, line by line

### 4.1 Lemma 4.3 (lines 566–627)

*Setting.* s' > 2, so s = s'−1 > 1, and Lemma 3.1 applies with A = s'+1, E = s'−1 > 1 = j. Hence B in (4.2) is regular of order s and has multipliers. (A1) for B' is not used here. The products in (4.1) have real parts that are even in η, so 𝒩 is a polynomial in ξ and T = η².

*Step 1 (decay for complex γ).* For |t| ≥ 1 and |γ| ≤ 1 the number x = 2γe^{−|t|} − e^{−2|t|} satisfies |x| ≤ 2/e + 1/e² < 0.88 < 1. So the expansion in powers of e^{−|t|} converges absolutely and uniformly, also with absolute values inside. The exponents are integers because a, b, c are integers. By (A2) the function is O(e^{−|t|}) for real γ ∈ [−1,1], so q_m = 0 on [−1,1] for m ≤ 0, one after the other from m₀ on, hence q_m = 0 identically. The remaining series is O(e^{−|t|}) uniformly for complex |γ| ≤ 1. For |t| ≤ 1 one needs θ < 1. Cauchy's estimates on the circle |γ| = (1+θ)/2 give (4.4).

*Step 2 (Fourier transform of β_n).* With α = a−b, ν = n−c, and −c = s'+a+b, one has ½(ν ± α) = ξ_n + a and ξ_n + b. The two exponentials of the cosine give conjugate products, hence the real part and the factor 1/(2·n!). For the analytic continuation: the integral converges for Re w > −1 by (4.4); on the other side the arguments of the two Gamma functions have the imaginary parts ½(Im w ∓ τ) ≠ 0 for |Im w| < |τ|, and 1/Γ(ν) is entire. The region {Re w > −1, |Im w| < |τ|} is convex and contains numbers with large real part. So w = 0 is allowed. For c ≥ 0 either (−c)_n = 0 (n > c) or 1/Γ(n−c) = 0 (n ≤ c). For c < 0 one gets 1/(−c−1)!. With a, b ≥ −K the functional equation gives (4.5).

*Step 3 (regularized kernel).* The substitution (a,b) → (e^{t/2}a, e^{−t/2}b) has Jacobian 1. The sum P+Q−R of the new arguments is 2γ + 2ab, and homogeneity gives the factor (uv)^{−s'} and the new variables t + log(u/v), θ(γ+ab)/(uv). As |γ| + |ab| ≤ 1 + |ab| ≤ uv, the triple sum of absolute values is at most C_θ(uv)^{−s'}e^{−|t+log(u/v)|}, which is integrable in a, b, t, and σ. The shift in t gives the factors (1+a²)^{iη}, (1+b²)^{−iη}; this explains the signs in the exponent −ξ_n−k+iη. Then

- ∫a^{2k}(1+a²)^{−ξ_n−k+iη}da = Γ(k+½)Γ(ξ_n−½−iη)/Γ(ξ_n+k−iη), and ξ_n−½ = (n+s)/2;
- the integral over the sphere is right, also for l = 0 and d = 2;
- C(N,2k)·4^k/N! = 1/(n!·k!·(½)_k) for N = n+2k, because (2k)! = 4^k·k!·(½)_k.

The constants multiply as (1/2π) · 2π^{d/2} · ½ · π = ½π^{d/2}, where 1/2π is the factor in definition (2.3). So (4.6) holds with its constant.

*Step 4 (θ → 1).* R_θ lies between P+Q and R, so the triple stays in 𝒯, and P+Q ≥ R/2. The size of B'_θ is bounded by (A2) uniformly in θ. Lemma 3.1 gives a common majorant for the B_θ, and (2.4) allows the limit in (2.3). In (4.6) the sign of a term depends only on n' = l+2m+2k, and for each n' there are finitely many (m,k). So only finitely many terms can be negative, and monotone convergence for the others gives absolute convergence at θ = 1 and the value of the sum.

### 4.2 Proposition 4.4 (lines 629–662)

- *(ii) from the computation.* For each n = 13,…,321 the polynomial 𝒩₁(ξ_n,·) is positive on [0,∞), so its infimum is positive. For n ≥ 321, that is ξ_n = 168+X, the product with the 40th power has non-negative coefficients and a positive constant term, so 𝒩₁ ≥ c·[(9X+1440+T)(3X²+960X+76800+10T)]^{−40}. Together this is (ii).
- *Terms with ξ_n + k > 20.* ξ_n + k = ξ_{n+2k}, and ξ > 20 means n+2k ≥ 26 ≥ 13. So these terms are positive by (ii), Lemma 4.3 applies, and F_n ≥ T·G_n > 0 for all n ≥ 0 and T > 0. For n ≥ 13 this is the term k = 0.
- *l = 1.* 𝒟(8+k,T) contains the factor T exactly for k = 0,1,2,3, each time once. So the common denominator contains T exactly once. As the numerator is positive at T = 0, G₁ ≥ cT^{−1} for 0 < T ≤ ¼, and b₁(τ) ≥ c₁ > 0 near 0, also at τ = 0 by continuity.
- *|τ| ≥ 1.* There is exactly one integer m with T+7 ≤ m < T+8. Then l+2m ≥ 14 and z = (l+14)/2 + m ≥ max(1,T). From Σ_{q≥0}(z+q)^{−2} ≤ z^{−2}+z^{−1} one gets |Γ(z+iη)|² ≥ e^{−2}Γ(z)². The quotient of Gamma functions is of the order m^{13−d/2}. The numerator of G_{l+2m} is bounded below by (ii), the denominator is at most a power of 1+T. So (A3) holds with constants that depend on l and d.
- *(A1), regularity.* The kernel (4.2) is κ times the kernel (3.3) for j = k = 1. That part of the proof of (R3) does not use (A3) for B'. So B is one function that serves all dimensions d ≥ 15.

### 4.3 Proposition 4.2 (lines 543–558)

The hypotheses of Proposition 4.1 hold for the eight orders: h = (s₁+1)/2 ≤ K < 30, and all exponents are at least −K. I derived formula (2.11) and Proposition 4.1 once more. For integer exponents ≥ −K the multipliers of the monomials are a common positive factor times products of the linear factors of the Gamma quotients, and their sum is 𝒫. My program computes 𝒫 in this form, without the polynomials A_j of (2.10).

### 4.4 Proof of Theorem 1.2 (lines 666–673)

- *(a).* For d ≥ 2 the number d' = d+18 is at least 16, so (d'−14,d') ∈ 𝓡 by (R1). With s' = d+4 one has j = (d−s)+4 ∈ (4,18], and (R3) allows real j ∈ [1,d'−d]. The second case follows by (R1), as 1 < d−s < d−1.
- *(b)–(d).* The odd numbers 15,…,45 are the eight orders and their complements to 60: 29, 33, 35, 37, 39, 41, 43, 45. For s > 14 and d−s > 14 an odd m ∈ [s+1, s+60−d] satisfies 15 < m < 46.
- *d ≤ 57.* The interval has length 59−d ≥ 2, so it contains an odd integer.
- *d = 58.* [s+1,s+2] contains no odd integer if and only if 2i < s < 2i+1. Then 59−s < 59−2i and 59−2i < 60−s, so the interval for 58−s contains 59−2i. The pair (58−s,58) satisfies the same two assumptions. (R1) is applied to a kernel that comes from (R3), that is, to a regular kernel. This is allowed by Theorem 1.3.
- *d = 59, s an integer.* One of s, 59−s is even, and m = s+1 is odd for even s.

### 4.5 Regular kernels

- *Lemmas 2.1 and 2.3.* (2.4) follows from the substitution v = e^tω. In (c) the test functions concentrate |ĝ|² at ±τ₀, also against functions of polynomial growth. In Lemma 2.3 one has 2e+N_e ≥ 2(1−h) = 1−s for all exponents e, and (C2) is exactly what makes g_e and h_e vanish of order N_e at ξ = 0.
- *The measure G_j, Lemma 3.1.* Gr is invariant under maps with determinant ±1, and the angular integral has the exponent (j−3)/2 > −1 for j > 1. The coefficients in (3.2) are non-negative because (j−k)/2 ≤ 0. Lemma 3.1 needs A > j and E > j; with A = s'+1, E = s'−1 this is s > 1.
- *(R3), regularity and (A1).* The distances of the lifted points are not smaller than those of x₁, x₂, x₃, so the derivative bounds survive under the integral, with the exponents −s'−1+j = −s−1 and 1−s'+j = 1−s. The two substitutions have determinant −1 and 1. The part with a·b is odd and drops out, and the rest gives κT_s with the constant κ of (3.3).
- *(R3) and (R2), (A3).* All terms of the expansion are non-negative, so one may keep one term and one harmonic. The integral over a gives |y|^{−s−iτ}Y(ŷ) times I(τ), and |I(τ)|² ≥ c_l(1+|τ|)^{−j}. In (R2) the majorant is C(1+|y−z|^{1−s}) with s−1 < d. (R2) is used for d = 58 when j = 1, that is, for even integers s.
- *Lemma 3.2.* The scaling gives 2^{j(s+1)+k(s−1)} because d−κ = s. The sum over all j, k gives the first bound (it needs s > 1), the sum over j ≤ k the second one. The minimum of the two bounds is locally integrable, since s−1 < d and 2s < 2d.
- *Theorem 1.3, Step 1.* The three pieces near y = 0, z = 0, y = z are of the form in Lemma 3.2. In each case a derivative in x_i costs at most Cℓ_i^{−1}, and without derivatives both bounds are at most C𝔐^{−s−1}𝔪^{1−s}. The remaining piece is smooth and homogeneous of degree −2κ ∈ (−2d,0), so its transform is smooth away from 0 and has no part at the origin.
- *Theorem 1.3, Steps 2–4.* The symmetry, the homogeneity, the three substitutions for the cyclic sum and the signs (−ic₀)² are correct. In Step 4 the powers of π cancel and (1.3) results; the quotient of the Gamma functions has no zeros and decays or grows like a power of |τ|.
- *Example.* (31,60) → (29,60) by (R1) → (27.5,58) by (R3) with j = 1.5 → (30.5,58) by (R1).

### 4.6 Section 1.8 (line 229)

- Pairs that are not listed have s > 14, d−s > 14 and d ≥ 59, and d ≥ 60 for integers s. For d = 60 the integers that are not covered are 16, 18, …, 44.
- Proposition 5.5 gives (31,91) and (61,97), and Proposition 5.4 extends them to s = 31, d ≥ 91 and s = 61, d ≥ 97.
- If s ≥ 60 and d−s ≥ 32, then the dual pair (d−s,d) satisfies the second condition of Theorem 1.4. So a regular positive kernel for (s,d) would contradict Theorems 1.3 and 1.4. The words "at least none that is regular" are exactly what is proved.

## 5. Computations

**Own programs (`code_audit3/`).** They read only the numbers in `anc/certificates.json` (and the printed kernel and the printed numbers of Proposition 5.5 from `main.tex`).

| Program | Method | Result |
|---|---|---|
| `check_kernels.py`, output `check_kernels.txt` | rational arithmetic; (C2) through Taylor coefficients; multipliers as products of linear factors; positivity on [0,∞) by Descartes' rule of signs with bisection, for l ≥ 80 (n ≥ 321, l ≥ l₀) by signs of coefficients | eight kernels: (C1), (C2), (C3) hold; printed kernel (15,56): equal to the file, (C1)–(C3) hold; Proposition 4.4: divisibility, (i), (ii), simple factor T for n = 1; Proposition 5.5: both dual certificates hold and the printed numbers are equal to the file |
| `ranges.py`, output `ranges.txt` | exact unions of intervals for all real s, from the rules (R1), (R3) and the two inputs "order 14" and "odd orders in dimension 60" | (a) for d ≤ 82; (b) all real s for d = 2,…,58; (c) all integers for d ≤ 59; (d) all odd integers for d = 60; not covered for d = 60: 16, 18, …, 44 |
| `series_test.py`, output `series_test.txt` | numerical, evidence only: (4.3) with its constant against a direct quadrature of (4.2) and (2.3), for another kernel, order 5 → 4, d = 9 and 12, l = 0,…,3; formula (4.5) for the kernel of order 15 | relative differences at most 3·10^{−6}, and they decrease when the quadrature is refined; (4.5) agrees in 10 to 12 digits, also where the value is negative |

Two errors in my own programs were found and repaired on the way: a first version of the positivity test reached its depth limit, and a first version of the test of (4.5) used too few digits (the single terms of the kernel grow like e^{7|t|}). Neither concerns the paper.

**Programs of the paper and of the earlier readings, run again (copies in /tmp).**

| Program | Result |
|---|---|
| `anc/verify.py` | ALL CERTIFICATES VERIFIED (3 minutes of CPU time); output equal to `anc/verify.txt` |
| `code_merge/check_merged.py` | ALL CHECKS PASSED; output equal to the recorded one |
| `code_merge/check_series.py` | output equal to the recorded one |
| `code_audit1/recheck.py`, applied to `anc/certificates.json` | ALL CERTIFICATES CONFIRMED (eight kernels, two dual certificates); same lines as in `recheck_dim60.txt` |
| `code_audit1/optional_A5_A6/anc/verify.py` and `check_order15.py` | all verified, outputs as recorded; the eight kernels and the two dual certificates in this second file are equal to those in `anc/certificates.json` |

**Build.** Three runs of pdflatex on a copy in /tmp: 30 pages, no warnings, no overfull or underfull boxes, no undefined references; the text of the PDF is identical to `main.pdf`.

## 6. Sources compared

[JNT18] Theorems 1.2, 1.3; [JN16] p. 3; [DT26] Theorem 1.2; [HKW] main theorems; [RSF] Theorems 1.4(b), 1.6, 1.7, Sections 1.1, 1.7, 1.8; [SFD] Section 1.1; [Tol04] title, Theorem 1.1 and method; [UR26] Theorem 1.3 (statement only: n-dimensional Ahlfors–David regular measures, 2 ≤ n ≤ d−2; its proof was not checked). [DT26, Theorem 1.2] is formulated with balls and a truncated integral; this is equivalent to the form in Theorem 1.8(d), and the sentence in line 201 is correct as it stands.

## 7. Independence and limits

- This morning I wrote the blind reconstructions of the two underlying results (`targets/riesz-null-forms-integer/blind_reconstruction_A5.md`, `blind_reconstruction_A6.md`), with own kernels. So the subject was not new to me, but I had no part in the paper or in the merge.
- I did not open `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, or the constructor files and audits of the supplements A5 and A6. I read `anc/verify.py` completely; the programs of audit 1 and of the merge were only run.
- The three points in `REVISIONS.md`, "What to check first", are answered in Sections 4.1, 4.2, and 4.4 with 4.5.

Times (22 December 2026, Pacific time): start 11:04, computations 11:10–11:34, report finished 11:34.
