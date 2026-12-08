# Paper audit 1 — paper/bounded-onb-exponentials

- Paper: "Bounded orthonormal bases of exponential sums after a change of density: arithmetic progressions"
  (`main.tex` / `main.pdf`, 13 pp., commit 187843e7), problem N187 (Nazarov–Oberlin–Thiele, Math. Res. Lett. 17 (2010)).
- md5 checked at the start and again at the end: `main.tex` f22458014a4df7d41ef8b71992c1bff0,
  `main.pdf` acb2bf8fe593d7e49be9d59e1bf52c09 (both unchanged since commit 187843e7).
- Independent of paper audit 2 (not read).
- Status: **COMPLETE**

## Verdict: PASS WITH FIXES

The three theorems and every lemma, proposition and corollary are correct as stated, with the stated constants. I
checked every proof line by line, re-derived every constant by hand, and confirmed the constants in 40-digit arithmetic
and by an independent numerical reconstruction of the construction (`code_audit1/`). The flagged items are correct:
the constant (9/8)^{1/4} of Proposition 4.10, Lemma 4.8(b), Lemma 4.9(iv), and Theorem C, including Watson's and
Landau's exact statements and hypotheses. The quotation of NOT is verbatim and correctly located, the normalisation
discussion and the scope statements are accurate, and the numerics are labelled as evidence. All twelve references,
and every cited page, equation and theorem number, check out in the cited versions. The author line and the
acknowledgment follow the rules. A fresh build reproduces the committed PDF, and the four scripts reproduce their
committed outputs.

There are two required fixes, both in Section 6, and neither affects a theorem. (R1) Remark 6.1 states, as an
equivalence, something that needs an unproved lower bound on the Christoffel barrier. (R2) Five of the ten numbers
quoted for the gluing scale are wrong in the third digit, because of the sampling grid in `code/check_clusters.py`.

## Required fixes

### R1. Remark 6.1, last sentence (`main.tex` l. 519; PDF p. 11)

Old:

> Hence the fixed-weight version of Problem~\ref{prob:main} with $w_0=\one_{3I}$ asks whether every $\cH(\Xi)$ has an orthonormal basis in $L^2(3I)$ that is \emph{flat} on $I$, i.e.\ bounded by a constant multiple of the barrier $\lambda_{\one_{3I}}(\Xi)$; the inequality \eqref{eq:BE} gives the size of the barrier, and what is missing is flatness.

New:

> Hence the fixed-weight version of Problem~\ref{prob:main} with $w_0=\one_{3I}$ has a positive answer if every $\cH(\Xi)$ has an orthonormal basis in $L^2(3I)$ that is \emph{flat} on $I$, i.e.\ bounded by a constant multiple of the barrier $\lambda_{\one_{3I}}(\Xi)$ (the converse would need $\inf_\Xi\lambda_{\one_{3I}}(\Xi)>0$, which we do not prove); the inequality \eqref{eq:BE} bounds the barrier by $1$, and what is missing is flatness.

Reason. The fixed-weight version asks for orthonormal bases in L²(3I) that are bounded on I by an absolute constant.
Because λ ≤ 1, a flat basis is such a basis. The converse holds only if λ_{1_{3I}}(Ξ) is bounded below uniformly in Ξ,
and neither the paper nor any source it cites proves that. Table 1 suggests λ ≈ 0.47–0.49 in the examples, but that
is evidence only. Also, (1.1) gives only the upper bound λ ≤ 1, not "the size" of the barrier.

### R2. Section 6, paragraph "The gluing method stops at the scale n²" (`main.tex` l. 530; PDF p. 12), and part (6) of `code/check_clusters.py`

Old:

> Numerically (script \texttt{check\_clusters.py}), $\eta(n)=1.040$, $1.498$, $1.995$, $2.751$, $3.714$ for $n=2,4,8,16,32$, and the smallest $D_*$ with $\eta(D)\le1/2$ for all $D\ge D_*$ is $0.905n^2$, $0.841n^2$, $0.733n^2$, $0.707n^2$, $0.691n^2$ for the same $n$.

New:

> Numerically (script \texttt{check\_clusters.py}), $\eta(n)=1.040$, $1.496$, $1.983$, $2.720$, $3.669$ for $n=2,4,8,16,32$, and the smallest $D_*$ with $\eta(D)\le1/2$ for all $D\ge D_*$ is $0.905n^2$, $0.840n^2$, $0.733n^2$, $0.714n^2$, $0.698n^2$ for the same $n$.

The script should then compute these values. In part (6), evaluate η at D = n itself instead of at the nearest grid
point, and scan D with a step of at most 0.01, or refine near the last crossing of 1/2.

Reason. Part (6) samples D at 3000 equally spaced points of [0.02n², 3n²]. That is a step of 0.254 for n = 16 and
1.018 for n = 32, while η(D) oscillates in D with period about 2. So the script prints η at the grid point nearest to
n (D = 3.993, 8.021, 16.058, 31.673), and it misses the last peak of η above 1/2: η = 0.5005 at D = 182.90 for n = 16,
and η = 0.5001 at D = 714.81 for n = 32. I confirmed both effects with the script's own function `cross_block`. The
new values come from `code_audit1/audit1_gluing_scale.py` (coarse scan, then refinement to step 0.001). A scan with
step 0.005 confirms η ≤ 0.4999 on (D_*, 3n²]. Beyond the scan window, the estimate in the proof of Theorem C gives
η ≤ 1/2 for D ≥ (2/3)(2K_W n²(n+1))^{2/3}, which is less than 3n². The conclusion of the paragraph is unchanged.

## Optional suggestions

1. §6, same paragraph (PDF p. 12): "So the scale $n^2$ in Theorem~\ref{thm:C} cannot be lowered within this method"
   → "So, numerically, the scale $n^2$ in Theorem~\ref{thm:C} cannot be lowered within this method". The statement
   extrapolates from n ≤ 32. My extension gives D_*/n² = 0.689 at n = 64 and about 0.684 at n = 128 (coarser scan).
   The ratio is still decreasing slowly, so the statement is supported but not proved. One could add that, for two
   blocks, the estimate in the proof of Theorem C gives D_* ≤ (2/3)(2K_W n²(n+1))^{2/3} ≈ 0.955 n²(1+1/n)^{2/3}.
2. Abstract, first sentence (PDF p. 1): "after a bounded change of density on the tripled interval" is the paper's
   reading (§1.2(b)) of NOT's "an appropriate perturbation of the Hilbert space". Suggested wording: "after an
   appropriate perturbation of the Hilbert space, here a bounded change of density on the tripled interval,".
3. Abstract ("two clusters of $n$ frequencies at distance comparable to $n$") and §1.4 ("the smallest open case
   concerns gaps of order $n_*$"). Problem 2 is open for every distance 0 < D < 4.6n², not only for D of order n.
   Suggested wording in §1.4: "whereas the two-cluster case of Problem~\ref{prob:two} is open for all gaps below
   $4.6n_*^2$, in particular for gaps of order $n_*$".
4. §1.2(a) (PDF p. 2): "the proofs in \cite[\S\S2--4]{NOT} also contain $e^{2\pi i\xi x}$". §5 of NOT (the L^p
   bound) uses e^{2πiξx} too, so "§§2–5" would be complete.
5. [Wa]: say that "p. 447" refers to the 1922 edition, where I checked it.

## 1. Mathematics (line by line)

Numbering follows the compiled PDF (labels taken from the `.aux` file of my build).

**§1.** The restatement of [NOT, Theorem 1.1] matches the published conditions (2)–(5). Definition 1.2 and Problem 1
are consistent with every later use. Comment (a) follows from Lemma 2.5(iii), with the bound C|I|^{−1/2} on a general
interval. Comment (b) follows from Lemma 2.4 and Remark 2.3. In comment (c), Remark 2.6 gives the factor C^{3/2}, and
(1.1) bounds every orthonormal basis of H(Ξ) in L²(3I) by N^{1/2} on I, because Σ_j|u_j(x)|² = K(x,x) ≤ N.

**§2.**
- Lemma 2.2: with λ = (mM)^{−1/2}, the weight λw is (M/m)^{1/2}-admissible, and the basis λ^{−1/2}u_j is bounded
  by B(mM)^{1/4}.
- Remark 2.3: min_I W_0 = (4/3π)(8/9)^{1/2} = 0.400141, max W_0 = 4/(3π) = 0.424413, and 1/min_I W_0 = 2.49912 > 2.49.
- Lemma 2.4, Lemma 2.5 and Remark 2.6: correct.
- Lemma 2.7: the binomial series gives ‖(Id+X)^{−1/2}‖_{1→1} ≤ Σ_k|binom(−1/2,k)|η^k = (1−η)^{−1/2}.
- Proposition 2.8: the parametrisation Φ_η(v)(x) = [exp((x−1/2)A(c(η)))v]_1 is continuous in η uniformly on 3I and
  covers multisets. Extracting a weakly convergent subsequence of weights preserves the bounds, and the limit
  functions are orthonormal and span H(ξ). The fixed-weight variant is correct too.
- Corollary 2.9 (factor 3) and Remark 2.10: correct.

**§3.**
- Proposition 3.1: λ = 1/2 lies inside the range 0 < λ < 1 of [DLMF, (18.14.7)], and
  (2/3)^{1/2}(2/π)^{1/2}(9/8)^{1/4} = (√2/π)^{1/2} = 0.670938 < 0.671.
- Proposition 3.2: correct.
- Theorem B: γ_0 = π(32/27)^{1/2} = 3.420133, column sums at most 1/2, and C = max{(3/2)^{1/2}, 1.0434} = 1.224745.
- Remark 3.3: the eigenvalue bound 3C/(N cos²(3σ/4)) is right, and 3/cos²(3/4) = 5.60362 < 5.61.

**§4.**
- Set-up: a = cos(3δ/4), the map θ(x), z(x) = −e^{iδ(x−1/2)}, and H({jδ}) = {P∘z : P ∈ P_{N−1}} are all correct.
- Lemma 4.1(a):
  - the roots of q are e^{±iθ_a}, so R is analytic on D and continuous up to the boundary, and f(0) = −a;
  - the quadratic (4.3) holds, and the substitution g = −ie^{iθ/2}Y/a gives Y² − 2sY + a² = 0;
  - |g| = 1 off Γ°, and the branch on Γ° is fixed by g(−1) = (1−ρ)/a;
  - the maximum principle and the Schwarz lemma give |f| ≤ 1, and f = (−a + zf)/(1 − azf) makes every Schur
    parameter equal to −a.
- Lemma 4.1(b): g(1) = −1, so F is continuous on the closed disc, and Re F = (1−|g|²)/|1−g|² = S/((1−a)s), using
  a² + Δ² = 2sΔ and a² − Δ² = 2SΔ. Geronimus' and Verblunsky's theorems then give μ = μ_a. Numerically
  (`code_audit1`, part B), the density (4.2) has mass 1 to 10^{−10}, and the polynomials from the Szegő recursion
  with α_n = −a are orthonormal against it (max |Gram − I| ≤ 10^{−8} for n < 40, at seven values of δ).
  This confirms the factor (1−a)^{−1}.
- Lemma 4.5: the transfer matrix S has determinant 1 and trace 2cos κ; Cayley–Hamilton gives
  S^n = U_{n−1}S − U_{n−2}; and (S1)_1 = (1+a)cos κ + i(1−a)s/ρ. The translation of [Sm, Theorem 3.1] with α = −a
  and x = cos κ is right. The recursion agrees with (4.7) to 5·10^{−8} for n < 400.
- Lemma 4.8 (flagged (b)):
  - (a): |cos κ| ≤ sin(δ/4)/sin(3δ/4) = 1/(3 − 4 sin²(δ/4)) ≤ 1/2, so P² ≤ a²/3 and Q² ≤ (4/3)(1−a)/(1+a);
    h′ ≤ 0 because a(1+a)² ≤ 4, and h(0) = 7/3.
  - (b): I re-derived P² = a²(1−s²)/(s²−a²), Q² = (1−a)²s²/(s²−a²), τ = 1 + P² + Q² = 2(1−a)s²/(s²−a²) and
    τ² − 4Q² = 4a²(1−a)²s²/(s²−a²)². Hence λ_max(M) = (1−a)s(s+a)/(s²−a²) = (1−a)s/(s−a).
  - (c): 1 − a = 2sin²(3δ/8) and c − a = 2 sin(δ/2) sin(δ/4) = 4c sin²(δ/4). Also
    sin(3δ/8)/sin(δ/4) = 2u − 1/(2u) with u = cos(δ/8), which increases to 3/2 at u = 1. So B_δ² < 9/8.
    Numerically, sup_{n<3000} sup_I |u_n| equals B_δ to within 3.2·10^{−5}, so the bound is essentially sharp.
- Lemma 4.9 (flagged (iv)):
  - (ii): w_a ≤ ρ/(1−a) = cot(3δ/8) < 8/(3δ).
  - (iii): c² − a² = sin δ sin(δ/2) and 1 − a < 9δ²/32. The chord bounds sin δ ≥ (3√3/4π)δ and
    sin(δ/2) ≥ (3√3/4π)δ hold on [0, 2π/3].
  - (iv): with a = c(4c²−3) and y = c², one has 1 − a² = (1−y)(4y−1)² and c² − a² = 8y(1−y)(2y−1). So
    (M/m)² = (4y−1)²/(8(2y−1)), whose derivative 2(4y−1)(4y−3)/(2y−1)² is positive for y > 3/4, with value 9/8 at
    y = 1. Next, B²M = (δ/2π)ρc/(c−a); with ρ < 3δ/4, sin(δ/2) ≥ (3√3/4π)δ and sin(δ/4) ≥ (3/4π)δ this gives
    B²M < π/(3√3).
  - Numerically, max W = M_δ and min_I W = m_δ to 8 digits at seven values of δ.
- Theorem A: M/m = π/√3, so C = max{1.346774, 0.857503}. The Gram–Schmidt statement is right: the leading
  coefficients are positive and z^j = e^{ij(π−δ/2)}e_{jδ}.
- Proposition 4.10 (flagged constant): since m ≤ M, B(mM)^{1/4} ≤ (B²M)^{1/2} < (π/(3√3))^{1/2} = 0.777560 < 0.7776,
  and (M/m)^{1/2} < (9/8)^{1/4}; so C_δ < (9/8)^{1/4}. On 3211 steps δ ∈ [2.1·10^{−8}, 2π/3), every inequality of
  Lemmas 4.8–4.9 and Proposition 4.10 holds strictly in 40-digit arithmetic. The margins tend to 0 only as δ → 0,
  as Remark 4.11(b) says.
- Remark 4.11:
  - (a): the limits W → W_0, u_n → (−i)^nU_n(t) and W → (1/3)1_{3I} are right.
  - (b): sup_n sup_{|t|≤1/3}|U_n(t)| = (9/8)^{1/2} holds because arccos(1/3)/π is irrational. The quoted numerics
    are reproduced.
  - (c): correct.

**§5.**
- Proposition 5.1: correct.
- Lemma 5.2: (5.3) follows from [DLMF, (10.9.2)], valid for m ∈ Z, from (10.6.1) and from telescoping, and
  Σ(m_j+1) = (k+1)(l+1). Direct quadrature, with U_k from the three-term recurrence, matches (5.3) to 2·10^{−13}.
- Lemma 5.4(a) (flagged): [Wa, §13.74, (1), p. 447] reads "when x ≥ ν ≥ 1/2,
  2/(πx) ≤ J_ν²(x) + Y_ν²(x) ≤ 2/(π(x²−ν²)^{1/2})". I read it in the OCR of the 1922 edition, pp. 446–447.
  - Watson proves it from Nicholson's integral, by showing that (x²−ν²)^{1/2}(J_ν²+Y_ν²) increases for x > ν > 0 and
    that its limit is 2/π. He attributes an elementary proof of the inequality to Schafheitlin (Berliner
    Sitzungsberichte 1906). The paper describes this correctly.
  - The lemma uses the inequality for integer ν ≥ 1 and |Λ| ≥ 2ν > ν, inside the hypotheses. Then
    Λ² − ν² ≥ ¾Λ² gives K_W = (2/π)^{1/2}(4/3)^{1/4} = 0.8573828 < 0.857383.
  - Numerically, (π/2)(x²−ν²)^{1/2}(J_ν²+Y_ν²) ≤ 0.99999999 for 1 ≤ ν ≤ 300 and ν < x < 2ν + 3000. Also
    max √x|J_ν(x)| = 0.999992 K_W, at ν = 125 and x = 2ν, so K_W is essentially sharp under |Λ| ≥ 2ν.
- Lemma 5.4(b) (flagged): Landau's abstract (via OpenAlex) says "for all positive v and real x, |J_v(x)| ≤ c|x|^{−1/3}
  where c = 0.7857468704… is the best possible such constant". The use (integer ν ≥ 1, Λ > 0) is covered.
  - Numerically, max x^{1/3}|J_ν(x)| = 0.728 for integer ν ≥ 1 (at ν = 1), and c_L = sup_x x^{1/3}|J_0(x)|, so
    the constant is approached only as ν → 0.
  - The abstract also says that "errors in work by … Watson are pointed out". I could not access the full text to
    see which, but the inequality used here is proved in §13.74 itself and is confirmed numerically above.
- Theorem C (flagged):
  - |Λ_{ii′}| ≥ 6.9n_*² and 1 ≤ ν ≤ 2n_*−1, so 2ν < |Λ|.
  - The column sums are at most 4K_W ζ(3/2)(2/3)^{3/2} n_*³ g^{−3/2}, with 4·0.857383·2.612375·0.544331 = 4.876783
    < 4.877, 4.6^{3/2} = 9.865901 > 9.8659 and 4.877/9.8659 = 0.494329 < 0.4944.
  - Then (1−η)^{−1/2} < √2 and B√2 = 3/2. With m = 8√2/(9π) and M = 4/(3π), M/m = (9/8)^{1/2} and
    (3/2)(mM)^{1/4} = 0.962923, so C = (9/8)^{1/4}.
- Remark 5.5(a): 4c_L ζ(4/3)(2/3)^{4/3} = 6.591282 < 6.592, 7^{4/3} = 13.390518 and 6.592/7^{4/3} = 0.492289 < 0.4923.
- Remark 5.5(b): reproduced independently. For 41 clusters of size n = 1, 2, 3, 4, 6, 8, 12, 16 at gap 4.6n², the
  maximal column sums are 0.1548, 0.1949, 0.1717, 0.1357, 0.1347, 0.1397, 0.1264, 0.1229, all at most 0.195. The
  Löwdin bases for (n, r) = (3,5), (6,4), (10,3) are bounded on I by 1.0261, 1.0404 and 1.0551, all at most 1.056.
- Lemma 5.6 and Corollary 5.7: (9/8)^{1/4} = 1.029884 < 1.03, and ε = 0.01. The non-uniformity of the
  neighbourhood is stated.

**§6.**
- Remark 6.1: max_j sup_I|u_j| ≥ λ_w(Ξ) because Σ_j|u_j(x)|² = K_w(x,x), and "(1.1) says exactly that
  K_{1_{3I}}(x,x) ≤ N on I" is right. The last sentence needs R1.
- Problem 2 and "What is known": correct. The implication from a negative answer uses Proposition 2.8.
- The gluing paragraph needs R2 (and see O1). The heuristic explanation is labelled as such.
- Table 1 and the last paragraph are reproduced exactly (see §7 below) and are labelled as evidence.

## 2. Completeness, the fixes F1–F6, scope

Every statement has a complete proof or a precise citation. §1.5 says that no proof depends on the scripts, which is
true: the scripts enter only Remarks 4.11(b) and 5.5(b) and Section 6.

The fixes recorded in `STATUS.md` are all applied:
- F1: Remark 2.3, with the semicircle weight as a non-admissible example; §1.2(b); Lemma 2.4 states only
  consequences of a C-good pair.
- F2: Corollary 2.9(b), "equivalent, up to a factor 3 in the constants".
- F3: Proposition 3.1 cites [DLMF, (18.14.7)] with λ = 1/2 and gives the sharper 0.671.
- F4: Lemma 5.4(b) cites [La], and Remark 5.5(a) states the 7n_*^{9/4} version.
- F5: Theorem C is unconditional, via Watson §13.74 (1). No statement calls the n_*² threshold conditional.
- F6: §4, first sentence, Remark 4.11(a) last sentence, and the localized-case sentence in §1.4.

Nothing goes beyond the verified scope. The paper says it does not solve Problem 1 (§1.4 and §6). The "Moreover"
part of Theorem C is flagged as non-uniform. The only overstatements I found are R1 and the numerical extrapolation
in O1.

## 3. The question, the normalisation, the scope

- The quotation in §1.1 agrees word for word with the published PDF of NOT, p. 530, §1, immediately after Theorem
  1.1. Where the text extraction drops the ε of C_ε N^{1−ε}, I checked it on a 400 dpi rendering of p. 530.
- NOT's [1] and [4] are Borwein–Erdélyi and Demeter, as the paper says, and NOT's (9) is (1.1).
- The arXiv differences stated in §1.1 are correct: H ⊂ L²(I), "a perturbation of the inner product of H", and the
  factor N^{1/2} in NOT's (4), the bound for ‖f_I − b_I‖_2, instead of N^{−1/2} in (3), the bound for ‖f_I‖_1.
- Normalisation: NOT's Theorem 1.1 and the quoted passage use e^{iξ_jx}, while their §§2–5 use e^{2πiξ_jy}. The
  consequences for the separated case (Remark 3.3 and the remark after Theorem B, γ_0/(2π) = (8/27)^{1/2} = 0.5443)
  are right.
- Scope: the general case is stated as open (§1.4 and §6), as are the localized case beyond progressions, separation
  between 1 and γ_0, and the two-cluster test case (Problem 2). The numerics are labelled "evidence, not proof".

## 4. Credits, novelty, literature search

- NOT's separated and localized cases are credited to NOT. The paper notes that NOT give no proofs, and that their
  §3 after (13) indicates the method used for Theorem B; I checked both. The claim "only the explicit constants are
  new" for Theorem B is appropriate.
- Geronimus polynomials and OPUC on arcs are credited to [Ge], [GNV], [Go], [Si1, Example 1.6.12] and [Sm], and the
  formula used is [Sm, Theorem 3.1]. Lemmas 4.1 and 4.5 are labelled classical.
- [GNV, (21)] is described correctly. There, |φ̂_n| ≤ C min(n, v_α(θ)) with an unspecified constant, where
  v_α(θ) = sin(θ/2)|cos α − cos θ|^{−1/2}. On the middle third, cos α − cos θ lies roughly in [δ², 9δ²/8], so the
  majorant is of order δ^{−1}.
- The Christoffel and Nikolskii bounds are credited: (1.1) to Borwein–Erdélyi via NOT (9), and Remark 6.1 is
  labelled "known".
- The novelty claims are hedged ("new as far as we can tell") and modest. Theorem C is called modest.
- My own search:
  - arXiv API on titles and abstracts: "orthonormal basis" with "exponential sums", "bounded orthonormal" with
    exponentials, "uniformly bounded orthonormal", "Christoffel function" with exponentials or "exponential sums",
    "Nikolskii" with exponential sums, "constant Verblunsky coefficients", "Geronimus polynomials", and title
    searches.
  - OpenAlex: the 34 works that cite NOT. All are in time-frequency analysis or ergodic theory (Carleson operators,
    variational estimates, multi-frequency lemmas), and none constructs bounded orthonormal bases.
  - A general web search.
  - I found no construction of bounded orthonormal bases of exponentials for arithmetic progressions, and no
    resolution of NOT's question. Related but different work: uniformly bounded orthonormal bases of homogeneous
    polynomials on the sphere (Rudin's problem, arXiv 2610.14160 and 2610.29946), and Lubinsky (Sb. Math. 213
    (2022)) on uniform boundedness of OPUC on subarcs for a fixed measure. Neither needs to be cited.

## 5. Bibliography

I checked all ten DOIs against Crossref; title, journal, volume, issue, pages, year and authors match each entry
(Crossref spells "Vanassche"; "Van Assche" is right). arXiv API: 0912.3010, math/9510211, math/0502485 and
1708.05781 exist. Each has only v1; for 1708.05781 the journal reference is PAMS 146 (2018), no. 9.

| Entry | Check | Cited locations verified in the cited version |
|---|---|---|
| [BE] | Crossref: PAMS 134 (2006) no. 11, 3243–3246 | via NOT (9) |
| [De] | Crossref: Rev. Mat. Iberoam. 26 (2010) no. 3, 947–964 | NOT's [4] |
| [DLMF] | live pages: "Version 1.2.8; Release date 2026-09-15"; editors as in the standard citation | (18.14.7): (n+λ)^{1−λ}(1−x²)^{λ/2}\|C_n^{(λ)}(x)\| < 2^{1−λ}/Γ(λ), 0 < λ < 1; (10.9.2), n ∈ Z; (10.6.1) |
| [Ge] | Crossref: "Orthogonal polynomials", Ja. L. Geronimus, AMS Transl. (2) 108 (1977), 37–130 | GNV's [19] is this work, with the same description (translation of the appendix to the Russian Szegő, Fizmatgiz, Moscow, 1961), and GNV cite "(XI.26) and (XI.27), p. 94" from it |
| [GNV] | Crossref: JAT 83 (1995) no. 3, 392–422; arXiv math/9510211 | p. 7: (20)–(23) and the density display √(sin((θ+α)/2) sin((θ−α)/2))/(2π sin((θ−β)/2)), whose mass is 1 − a for real a (with cos(α/2) = (1−\|a\|²)^{1/2} and Φ_n(0) = a); (21)–(22) |
| [Go] | Crossref: Methods Appl. Anal. 6 (1999) no. 4, 421–436 | general citation |
| [La] | Crossref: JLMS (2) 61 (2000) no. 1, 197–215; abstract via OpenAlex | abstract wording as quoted in §1 above |
| [NOT] | Crossref: MRL 17 (2010) no. 3, 529–545; published PDF | p. 530, Theorem 1.1, (2)–(5), (9), §3 after (13), §§2–4, references [1] and [4] |
| [Si1] | Crossref: Colloq. Publ. 54, Part 1 (2005) | (1.3.30) is the Herglotz representation, checked in a copy of §1.3 of the book. Theorem 1.7.11 (one of the four proofs of Verblunsky's theorem), §3.1 (the proof of Geronimus' theorem) and Example 1.6.12 (Geronimus polynomials) are as [Si2] cites them. §1.6 is as [Sm] cites it ([Sm]'s [25] is this book) |
| [Si2] | Crossref: Bull. AMS 42 (2005) no. 4, 431–460; arXiv math/0502485 | (2.2) Carathéodory function, (2.4) Schur function, (2.6) weak limit, (2.9) finite Blaschke products, (2.17) Szegő recursion, (2.20) norms, (3.2) Schur algorithm, Theorem 2.3 Verblunsky, Theorem 3.1 Geronimus |
| [Sm] | Crossref: PAMS 146 (2018) no. 9, 3995–4007; arXiv 1708.05781v1 | §3 (support on {2 arcsin\|α\| ≤ θ ≤ 2π − 2 arcsin\|α\|} and possibly one point) and Theorem 3.1 (the formula, which gives (4.7) with α = −a) |
| [Wa] | 1922 edition, public scan | §13.74, inequality (1), p. 447, with Nicholson's integral and the Schafheitlin attribution |

## 6. Author line, acknowledgment, writing rule

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 39), and `pdfauthor={Curated by Paata Ivanisvili}`
  (l. 5). The PDF Info Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- The only mention of software agents is the one-line acknowledgment (l. 555), just before the bibliography. A
  case-insensitive search of `main.tex`, the PDF text and every file in `code/` for company, lab and product names
  finds nothing else, and there are no e-mail addresses.

## 7. Compilation and code

- Build: a fresh copy in `/tmp`, four pdflatex passes. The log is clean (no warnings, no overfull or underfull
  boxes, no undefined references), and the PDF has 13 pages. It is byte-identical to the committed `main.pdf` after
  removing CreationDate, ModDate and /ID (both 454060 bytes), and its text extraction is identical.
- `code/` rerun on copies in `/tmp`, at nice 10 with one thread. All four scripts exit 0:
  `check_ap_construction.py` in 4.4 s, `check_clusters.py` in 63 s, `check_separated.py` in 1.1 s and
  `two_cluster_evidence.py` in 173 s. Their outputs are identical to the committed `*_output.txt` apart from timing
  lines, and every number quoted from them matches.
  - Table 1 matches the "opt fine" column; max opt/λ = 1.0228 and opt/λ = 1.0128 at N = 128.
  - C_δ goes from 1.029884 down to 1, and sup_n|u_n| is within 3.2·10^{−5} of B_δ.
  - The column sums are at most 0.1949, and the Löwdin bases are bounded by 1.0551.
  - The exception is part (6) of `check_clusters.py`, where the printed values are accurate only to the sampling
    grid (R2).
- My scripts are in `code_audit1/`.
  - `audit1_checks.py` → `audit1_checks_output.txt` (3.5 min): Lemmas 4.8–4.9 and Proposition 4.10 on a δ grid in
    40 digits; the construction rebuilt from the Szegő recursion and quadrature; all numerical constants; the Watson
    and Landau bounds; (5.3) by quadrature; the column sums and Löwdin bases.
  - `audit1_gluing_scale.py` → `audit1_gluing_scale_output.txt` (40 s): η(n) and D_* for n ≤ 128.

## Confirmation round (revision 1)

- Checked: revision 1 (commit d89c7c5b), 13 pp. `main.tex` md5 294b91b8c3804a7ecb828d002659f1e2 and `main.pdf` md5
  5ee41c453300803c76b3bce33ba244b6, checked at the start and at the end of this round; both equal the files of d89c7c5b.
- Read: `REVISIONS.md`, and `git diff 187843e7 d89c7c5b` for `main.tex`, `code/check_clusters.py`,
  `code/check_clusters_output.txt` and `STATUS.md`. I did not read the other auditor's report or scratch files. I judged
  its fix G1 and suggestions S1–S5 from the texts quoted in `REVISIONS.md` and from the diff.
- Scratch work in `/tmp` only. No file other than this report was edited.

### Verdict: PASS

R1 and R2 are correctly applied, including the deviations the reviser reports. The paper's gluing numbers match the
output of the rerun script. No other change introduces an error or an overclaim. The build is clean and reproduces the
committed PDF.

### 1. Required fixes R1 and R2

- R1 (Remark 6.1, l. 519, p. 11): applied verbatim with my text.
- R2 (§6, l. 530, p. 12): the ten numbers are exactly those of R2. η(D) at D = n is 1.040, 1.496, 1.983, 2.720, 3.669,
  and D_* = 0.905, 0.840, 0.733, 0.714, 0.698 times n². The three deviations the reviser reports are correct:
  - S2's wording, "η(D) at D = n equals", is fine.
  - The clause "(the quantity η of Proposition 5.1 for these two blocks)" is correct. Proposition 5.1 defines
    η = ‖X‖_{1→1}, the largest column sum of the off-diagonal part X. For two blocks, the columns of X are those of the
    cross-Gram matrix A and those of A*. By (5.3), |A_{kl}| depends only on |k − l| and min(k, l), so the row sums of A
    equal its column sums, and η is the column-sum norm of A, which is what the script computes.
  - "So, numerically, the scale ..." is the first part of my O1.
- Code: part (6) of `code/check_clusters.py` now does the following.
  - It evaluates η at D = n itself.
  - It scans [0.02n², 3n²] with step 0.01, refines every local maximum above 0.45 after the last sampled crossing of 1/2
    (bounded Brent), and locates the crossing by bisection.
  - It checks that the scan extends past Dg = (2/3)(2K_W n²(n+1))^{2/3}, beyond which the analytic bound applies, and
    that 3Dg/2 ≥ 2(2n − 1), which is Watson's hypothesis |Λ| ≥ 2ν.
  - The vectorised η uses step-2 prefix sums of i^m (m+1) J_{m+1}(Λ), which reproduces (5.3); its maximum deviation from
    `cross_block` is 5.6·10^{−17}.
  - I checked the logic. A refined peak above 1/2 can only move the crossing to the right, and every sample after the
    last sampled crossing is at most 1/2, so the bisection bracket is valid.
- Rerun on a copy in `/tmp`, at nice 10 with one thread: exit 0 in 80.2 s.
  - The output is identical to the committed `check_clusters_output.txt` except the total-time line (79.9 s against
    79.3 s), and parts (1)–(5) are identical to revision 0.
  - Part (6) gives exactly the paper's numbers. It also agrees with my independent `code_audit1/audit1_gluing_scale.py`:
    D_* = 3.621, 13.447, 46.930, 182.905, 714.813 against 3.62, 13.45, 46.93, 182.91, 714.81.
  - The largest local maxima of η after D_* lie between 0.3656 and 0.4989, all below 1/2.

### 2. The other changes

Every change lies inside one source line (11 lines changed; 597 lines before and after), as `REVISIONS.md` says. All are
correct.
- G1 (l. 46, 119, 522): "smallest" is removed in all three places. The two remaining uses are correct: "smallest
  eigenvalue" in Remark 3.3, and "the smallest D_*" in §6.
  - The new parenthetical at l. 522, "already the point 0 with multiplicity n ≥ 2 together with the single point D = n is
    not covered", is correct as a statement about a uniform constant, which is the sense of Problem 2.
  - That multiset is not a progression and is not covered by Theorem B, because it has a multiple point. Nor is it
    covered by Theorem C, because the gap n is less than 4.6n².
  - Gluing with Proposition 5.1 and Chebyshev blocks fails too. By (5.3), the column sum at D = n is
    (2/Λ)Σ_{k<n}(k+1)|J_{k+1}(3n/2)|. I computed 0.874 for n = 2, 1.033 for n = 10, 1.721 for n = 32 and 3.397 for
    n = 128, so it exceeds 1 from n = 10 on.
- O2 (l. 46): my wording.
- O4 (l. 85, and Remark 3.3 at l. 259 for consistency): "§§2–5" is correct.
- S3 (l. 421, Remark 4.11(b)): correct.
  - The script's C_δ column does not increase along the eleven steps; it goes from 1.029884 down to 1.000000 at
    δ = 2.09439.
  - The limit 1 as δ → 2π/3 follows from the closed forms: a → 0, M_δ/m_δ → 1 and B_δ → 1.
- S1 = O5 (l. 473): "p. 447 of the 1922 edition" is correct; that is the edition in which I checked the page.
- S5 (l. 528): for n = 1 the multiset {0, D} is a two-term progression, covered by Theorem A.
- S4 (l. 552): the further test case, multiplicities n and 1, is indeed not an instance of Problem 2. The paper does not
  settle it (see G1 above), so listing it as open is accurate.
- `STATUS.md`: the changes agree with the paper and with `REVISIONS.md`.
- One remark that requires no fix, about l. 119: "whereas the open case of Problem 2 concerns gaps of order n_*". As §6
  says, Problem 2 is also open for larger gaps below 4.6n², apart from small D for each fixed n. This was my optional O3,
  and the reviser gave a reasonable argument for declining it.

### 3. Build, metadata, author line, acknowledgment

- Build: a fresh copy in `/tmp`, four pdflatex passes, all exit 0.
  - The log has no warnings, no undefined references or citations, and no overfull or underfull boxes. The only lines
    matching "warning", "error" or "rerun" are package information lines.
  - The PDF has 13 pages. PDF Info: Title is the paper title, Author is "Curated by Paata Ivanisvili", and Subject,
    Keywords, Creator and Producer are empty.
  - After masking /CreationDate, /ModDate and /ID, the rebuilt PDF is byte-identical to the committed `main.pdf` (both
    are 454889 bytes), and the extracted texts are identical.
  - Every changed passage appears on the page stated in `REVISIONS.md` (pp. 1, 2, 3, 6, 9, 10, 11, 12).
- Author line unchanged: l. 39 `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and l. 5
  `pdfauthor={Curated by Paata Ivanisvili}`.
- Acknowledgment: the line at l. 555 is unchanged and is still the only mention of software agents, both in `main.tex`
  and in the PDF text.
- There are no e-mail addresses. `code/`, `STATUS.md` and `REVISIONS.md` contain no company, lab or product names.
