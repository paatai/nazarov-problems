# Revisions to `main.tex` in response to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`

Both audits returned **PASS WITH MINOR REVISIONS** and found no mathematical error. Every required change has been applied
(Part A). Most optional suggestions were also adopted (Part B); the others are listed with reasons in Part C.

Line numbers refer to the revised `main.tex` (726 lines); "audited l." refers to the version the auditors read. Theorem,
proposition, remark, table and section numbers are unchanged. Equation numbers in §1.2 have shifted:
- (1.3) is now the Makai–de Bruijn factor P_{m,n};
- the range of A_n, formerly (1.3), is now (1.4);
- (1.5) is the new bound for |I| ≤ 2|J|.

Appendix A now has (A.1)–(A.4). The PDF has 16 pages (was 14).

## A. Required changes

### A1. Dancs and Makai–de Bruijn: the classical range is 4 ≤ A_∞ ≤ 2e
*Source: audit 1, R1; audit 2, R1 (a)–(h).*

**What was asked.** Credit Dancs (1958) and Makai (1959) / de Bruijn (1960), as reported in [Ge, p. 1]. State that they give
A_n < 2e for every n and A_3 = 2√2. Correct every "best known bounds" statement (audited l. 100, 130, 324, 328, 582) and
Appendix A. The classical range is 4 ≤ A_∞ ≤ 2e.

**Sources.**
- I read [Ge, p. 1] on the scan of the report (CWI repository, item 7106; read in `/tmp`, not saved). It confirms three
  statements:
  - Satz VII is stated for integers m ≥ −1;
  - Dancs's factor is (1/2e)(n/(2e(m+n)))^{n−1};
  - the best possible value found by Makai and de Bruijn is {Σ_{j=0}^{n−1} 2^j C(m+j, j)}^{−1}.
- The three original papers are now cited directly: [Da], [Ma], [dB]. Their volumes, issues and pages were checked against
  the DOI records 10.1007/BF02020259, 10.1007/BF02024505 and 10.1007/BF02020939.
- I did not read the three papers themselves. Appendix A says that their results are quoted from [Ge, p. 1].

**Changes.**
- **§1.2** (l. 99–110). New paragraph:
  - Turán's lemma comes from his first main theorem on power sums, with the factor (2e(m+n)/n)^n;
  - Dancs replaced it by 2e(2e(m+n)/n)^{n−1};
  - Makai and de Bruijn found the best factor P_{m,n} of (1.3);
  - the new range (1.4) is 4·2^{−1/(n−1)} ≤ A_n ≤ c_n := 2^{n/(n−1)}(n−1)/((n−1)!)^{1/(n−1)} < 2e (n ≥ 2) and 4 ≤ A_∞ ≤ 2e;
  - for n = 3 the lower bound is attained: M_3(1+k/2) = T_2(k+1) for k ≥ 1 and A_3 = 2√2;
  - the bound (1.5) for |I| ≤ 2|J| (see A2).

  The paragraph ends: "We are not aware of any improvement of A_∞ ≤ 2e." The earlier statements are removed: "classical
  statements give 4 ≤ A_∞ ≤ 4e", "A_∞ ≤ 2e via [Na2, (1.2)]" as the best bound, and "not aware of any improvement of (1.3)".
- **Abstract** (l. 52). New sentence: "The sharp form of Turán's first main theorem on power sums, due to Makai and de Bruijn,
  gives a constant below 2e for every n, the sharp constant 2√2 for n = 3, and the bound e(4|I|/|J|)^{n−1} when |I| ≤ 2|J|;
  so for the asymptotic constant only ratios |I|/|J| > 2 matter." This also adopts audit 2's O1.
- **§1.3, after Corollary A1** (l. 141; audited l. 130), following audit 2 R1(c):
  - A(κ) < 4e for κ ≤ 0.105 and A(κ) < 2e for κ ≤ 0.0303;
  - the constant 5.431 (for Λ|I| ≤ 0.057(n−1)) improves the classical bound A_∞ ≤ 2e in that regime;
  - "for each fixed n ≤ 4307, however, the classical bound for A_n in (1.4) is itself below 5.431".
- **§1.3, last paragraph** (l. 182; audited l. 171). "Nothing better than the bounds derived from Turán's inequality" became
  "nothing better than the classical bounds (1.4)", and the regime is restricted to |I| > 2|J| (see A2).
- **Remark 4.2** (l. 335–339; audited l. 324, 328), following audit 2 R1(d), (e):
  - "We have A(0.105) < 4e and A(0.0303) < 2e";
  - Corollary A1 improves Turán's 4e for κ ≤ 0.105, and it gives A_∞(κ) < 2e, an improvement of the classical A_∞ ≤ 2e,
    for κ ≤ 0.0303;
  - "As 5.431 < 2e, in this regime Theorem A improves the asymptotic bound A_∞ ≤ 2e. For a fixed n it improves the
    classical bound A_n ≤ c_n of (1.4) only if that bound exceeds 5.431, which happens only for n ≥ 4308."

  The old sentence "improves the bound A_n ≤ 2e n^{1/(n−1)} … for every n" is gone.
- **§8, after Question 8.1** (l. 597; audited l. 582), following audit 2 R1(f): "there the best known bounds are
  A_n ≤ c_n < 2e and A_∞ ≤ 2e, from the sharp form of Turán's first main theorem (Appendix A)", and "Between these two
  ranges, and for r > 2, we know nothing better than the bounds of Appendix A."
- **Appendix A** (l. 630–687), following audit 2 R1(g) and audit 1 R1. It is retitled "Turán's first main theorem and the
  classical bounds" and split into subsections:
  - *Introduction.* Nazarov's form (A.1); Satz VII quoted with m ≥ −1; Dancs; Makai–de Bruijn, quoted from [Ge, p. 1].
  - *Discretization.* The equally spaced points of J, with |z_j| = 1 and S_0 = p(x_0), and the bounds (A.2):
    m+1 ≤ ⌈(n−1)(r−1)⌉ and m+n−1 < (n−1)r.
  - *The bounds 4e and 2e.* As before. Satz VII alone gives (2er)^n, which is not of the form (1.1). Dancs's form gives
    A_n ≤ (2e)^{n/(n−1)}.
  - *The sharp factor.* (A.3) M_n(r) ≤ P_{m(r),n} with m(r) = ⌈(n−1)(r−1)⌉ − 1. Then A_n ≤ c_n < 2e, with audit 2's
    proof (binomial bound, Stirling, 2π(n−1) > 4). Values: c_2 = c_3 = 4, c_10 < 4.69, c_100 < 5.30, and c_n < 5.431 for
    2 ≤ n ≤ 4307.
  - *Two and three terms.* P_{m,3} = 2m² + 8m + 7 = T_2(m+2). Hence M_3(r) ≤ T_2(k+1) on (1+(k−1)/2, 1+k/2], with
    equality at r = 1+k/2 by Lemma 2.2. Then M_3(r)^{1/2}/r < 2√2, so A_3 = 2√2. The case n = 2 is in A3 below.
  - *Ratios at most 2* (A2) and *A fixed ratio* (Part B).
- **Bibliography** (l. 696, 698, 710):
  - [Da] I. Dancs, *On an extremal problem*, Acta Math. Acad. Sci. Hungar. 9 (1958), no. 3–4, 309–313.
  - [dB] N. G. de Bruijn, *On Turán's first main theorem*, ibid. 11 (1960), no. 3–4, 213–216.
  - [Ma] E. Makai, *The first main theorem of P. Turán*, ibid. 10 (1959), no. 3–4, 405–411.
- **Code.** `check_constants.py` now certifies the new constants in ball arithmetic:
  - A(0.0303) < 2e (it prints A(0.0304) > 2e for information);
  - c_2 = c_3 = 4, c_10 < 4.69, c_100 < 5.30;
  - c_n < 5.431 for all 2 ≤ n ≤ 4307 (via log Γ; it prints c_4308 > 5.431 for information);
  - 3 + 2√2 < 5.83;
  - the identities P_{m,2} = 2m + 3 and P_{m,3} = T_2(m+2), checked in exact integers.

### A2. Ratios |I| ≤ 2|J| are classical; only ratios above 2 are open
*Source: audit 1, R2.*

**What was asked.**
- State that the sharp constant gives sup_I|p| ≤ e(4r)^{n−1} sup_J|p| for r ≤ 2, so that the asymptotic constant 4 is
  classical for r ≤ 2 and only ratios above 2 are open.
- Formulate the novelty claims for Theorems A and A′ accordingly.
- Adjust §1.2, audited l. 171, §8 (audited l. 582), Question 8.1 and Question 8.2.

**Changes.**
- **(1.5)** (l. 108) states the bound in §1.2, followed by: "So the inequality (1.1) with the constant 4 holds, up to the
  factor e, for all ratios |I|/|J| ≤ 2, and the question whether A_∞ = 4 concerns only ratios |I|/|J| > 2."
  - The proof is in Appendix A, "Ratios at most 2" (l. 669–674). It is auditor 1's argument: the hockey-stick identity,
    C(K+s, K) ≤ (1+s/K)^K (1+K/s)^s, and the monotonicity of x ↦ (1+K/x)^x. The script also checks the bound
    P_{m,n} ≤ e(4(1+m/K))^K in exact arithmetic for n ≤ 80, for information.
  - The wording avoids calling 4 "sharp" for r ≤ 2. For r ≤ 2 the polynomial lower bound is only ρ(r)/r ≤ ρ(2)/2 < 3, so
    what is classical is that the constant 4 *suffices*.
- **Abstract.** The new sentence of A1 ends "so for the asymptotic constant only ratios |I|/|J| > 2 matter". The last
  sentence now reads: "Whether the asymptotically sharp constant equals 4, i.e. whether the constant 4 also suffices
  asymptotically for ratios |I|/|J| > 2, remains open."
- **§1.3, before Theorem A** (l. 124): "By (1.5), the new information concerns ratios |I|/|J| > 2."
- **§1.3, last paragraph** (l. 182): "By (1.5) it concerns only ratios |I|/|J| > 2, and by Corollary A1 the answer is
  positive in the regime Λ(p)|I| = o(n). For Λ(p)|I| ≥ κ(n−1) and |I| > 2|J| we know nothing better than the classical
  bounds (1.4)…"
- **§1.4, novelty** (l. 185) now begins: "As far as we can tell, Theorems A, A′ and B and Proposition H are new, with the
  following qualification. For |I| ≤ 2|J| the classical bound (1.5) holds for all real frequencies and, for large n, is
  stronger than Theorem A and Corollary A1; their new content concerns ratios |I|/|J| > 2. Theorem A′ is new for every r > 1:
  the classical growth rate 2r^r/(r−1)^{r−1} and the rate ρ(r)^4 that follows from [Zh] both exceed ρ(r)."
  - The claim for Theorem A′ is proved in Appendix A, "A fixed ratio" (l. 676–687). It shows
    limsup_n M_n(r)^{1/(n−1)} ≤ 2r^r/(r−1)^{r−1} and proves ρ(r) < 2r^r/(r−1)^{r−1} for every r > 1 by an elementary chain
    of inequalities.
- **After Theorem A′** (l. 150): "For comparison, the classical bounds give limsup_n M_n(r)^{1/(n−1)} ≤ 2r^r/(r−1)^{r−1}
  for arbitrary real frequencies (Appendix A), and this exceeds ρ(r) for every r > 1; at r = 2 the two values are 8 and
  3 + 2√2 < 5.83."
- **After Question 8.1** (l. 597), auditor 1's sentence: "By (1.5) the inequality holds, with e in place of e^{o(n)},
  uniformly for 1 ≤ r ≤ 2; so it suffices to consider r > 2." The open regime is now "Λ(p)|I| ≥ κ(n−1) with κ > 0 fixed
  and r > 2".
- **Question 8.2** (l. 605): "For r ≤ 2 the answer is positive by (1.5), so only r > 2 is open."

### A3. The novelty of n = 2 (A_2 = 2, M_2(r) = 2r − 1), re-examined
*Source: the revision request; audit 2's note in the coordinator's log.*

**Conclusion: Proposition 1.1 does not follow from the classical sharp power-sum results. They give it only at integer
ratios.**
- For n = 2 the factor is P_{m,2} = 2m + 3, and (A.3) gives M_2(r) ≤ 2⌈r⌉ − 1. With Lemma 2.2, this yields
  M_2(r) = 2r − 1 when r is an integer.
- For non-integer r the bound is larger (it tends to 3 as r ↓ 1), so it gives only A_2 ≤ 3, not A_2 = 2.
- It says nothing about the exact extremal ratio g_r(Λ|J|/4) for a given frequency gap, or about where the supremum is
  approached.
- The two sample points of the discretization are the endpoints of J only when r is an integer.

**Changes.**
- **§1.4** (l. 185): "For integer ratios r the identity M_2(r) = 2r − 1 also follows from the sharp factor (1.3), since
  P_{m,2} = 2m + 3, together with Lemma 2.2. For other ratios that factor gives only M_2(r) ≤ 2⌈r⌉ − 1, hence only
  A_2 ≤ 3 (Appendix A); the identity M_2(r) = 2r − 1 for non-integer r, the value A_2 = 2 and the exact ratio for each
  frequency gap do not follow from it."
- **Appendix A, "Two and three terms"** (l. 666–668) contains the computation.
- Proposition 1.1 is still called elementary, and no novelty is claimed for it. For n = 3 the classical result
  (A_3 = 2√2) is credited in §1.2 and in the abstract.

### A4. Zhang, arXiv:2607.10501
*Source: audit 1, R3.*

**What was asked.** Cite the preprint with an accurate one-line description.

**What the preprint says.** I read the abstract and Theorem 1.1 of the arXiv HTML version (in `/tmp`; nothing saved).
For k-Fourier-sparse signals g(t) = Σ v_j e^{iλ_j t} with arbitrary real frequencies and x ≥ 1:
- |g(x)| ≲ k e^{4k arcosh x} ‖g‖_{L²[−1,1]};
- the exponent is optimal up to a constant factor (Chebyshev polynomials, its Proposition 4.3);
- near x = 1 + δ the factor is e^{4k√δ}.

**Changes.**
- **§1.4** (l. 185): "For k-term sums with arbitrary real frequencies, a recent preprint of Zhang [Zh] proves
  |p(x)| ≤ Ck e^{4k arcosh x}‖p‖_{L²[−1,1]} for x ≥ 1, with an absolute constant C and with the exponent optimal up to a
  constant factor. With J = [−1, 1] and x = 2r − 1 this gives M_n(r) ≤ C′n ρ(r)^{4n}, a growth rate that tends to 1 as
  r → 1 and is better than the classical rate 2r^r/(r−1)^{r−1} for r very close to 1; it does not improve A_∞ ≤ 2e."
- The rate ρ(r)^4 is also used in the novelty statement for Theorem A′ and in the fixed-ratio question in §8 (l. 599).
- `check_constants.txt` prints ρ(r), ρ(r)^4 and 2r^r/(r−1)^{r−1} at several r, for information. The crossover lies
  between r = 1.001 and r = 1.01.
- **Bibliography** (l. 722): [Zh] R. Zhang, *Optimal extrapolation bounds for sparse Fourier sums*, preprint,
  arXiv:2607.10501 (2026).

### A5. Satz VII with m ≥ −1
*Source: audit 2, R2; audit 1, O6.*

**Appendix A** (l. 636) now reads: "for b_j, z_j ∈ ℂ and an integer m ≥ −1 there is an integer ν ∈ [m+1, m+n] with …".
This was checked on the scan of [Ge, p. 1]. The derivation uses m ≥ 0.

## B. Optional suggestions adopted

**Audit 1.**
- **O1** (l. 80): "We read the remark as saying that the optimal constant in (1.1) is unknown".
- **O3**, which is the same as audit 2's O6.
  - The cluster condition in Proposition 6.1 is weakened to |Ω − λ_c||J| ≥ 2(n−1)π + δ|J| (statement l. 457; proof),
    since the proof uses only |Ω − λ| ≥ 2(n−1)π/|J|.
  - Adjusted accordingly in §8: Corollary 6.3 "covers ω|J| ≥ 2(n−1)π + δ|J|", and the upper limit in Question 8.2 is now
    r(2(n−1)π + δ|J|).
- **O4** (l. 180): "if |Ω − λ||J| ≥ 2(n−1)π for the far frequency Ω and every active frequency λ of the cluster".
- **O5** (l. 477): Example 6.2 uses τ instead of κ. β is already the right endpoint of J in Appendix A and a symbol in the
  proof of Theorem A.
- **O7**: the [Ge] entry adds "(the name is spelled Geysel on the title page)". Checked on the scan: "J.M. Geysel,
  z.w. 1968-013, July 1968".
- **O8** (build), which is the same as audit 2's O8.
  - `bookmark` is loaded (l. 8), which removes the outline-rerun warning.
  - The new text then caused a second dependence on a third pass: a near-tie page break on p. 8, decided by the width of
    "??" in the first pass. Removing one redundant sentence from Remark 4.2 resolved it. That sentence ("for |I| ≤ 2|J|
    Theorem A is weaker than (1.5)") is stated in §1.4.
  - A fresh build in an empty directory now needs only two pdflatex passes. After the second pass the log has no
    warnings, no overfull or underfull boxes and no undefined references.
- **O9** (partly): Tikhonov–Yuditskii is cited in §1.4: "For algebraic polynomials on the unit circle, i.e. trigonometric
  polynomials with integer frequencies, Tikhonov and Yuditskii [TY] found the sharp constant in the Remez inequality for
  sets of given measure." The abstract of arXiv:1809.09726 was read, and the journal data were checked against the DOI
  record 10.1007/s00365-019-09473-2: Constr. Approx. 52 (2020), no. 2, 233–246. Not adopted: see C.
- **O10**:
  - the fixed-ratio rates are compared after Theorem A′, in §1.4 and in Appendix A, "A fixed ratio";
  - §8 (l. 599) adds the sharpened question: "is limsup_n M_n(r)^{1/(n−1)} = ρ(r) for every r > 1? … For arbitrary real
    frequencies the best bound we know is min{ρ(r)^4, 2r^r/(r−1)^{r−1}}, by [Zh] and Appendix A."

**Audit 2.**
- **O1**: the abstract sentence, adopted in the expanded form quoted in A1.
- **O2** (l. 626), after Question 8.4: "For n = 2 the identity holds for all r ≥ 1 (Proposition 1.1), and for n = 3 it holds
  at least for r ∈ {3/2, 2, 5/2, …} (Appendix A)."
- **O3**: the bound 2er is replaced by 2r^r/(r−1)^{r−1}, now (A.4), with a proof that it exceeds ρ(r) for every r > 1
  (Appendix A, "A fixed ratio").
- **O5**: the optimized examples at r = 1.025 are adopted, but with coefficients from our own search.
  - `find_examples.py` was re-run with the cases (n, x_0) = (3, 1.05) and (4, 1.05) added. The seven old cases were
    reproduced exactly.
  - Our optima are slightly better than those in the audit:
    - n = 3: Λ = 15.77, floating-point ratio 1.0361, against 1.0348 at Λ = 12.54;
    - n = 4: Λ = 23.1, ratio 1.0802, against 1.0797.
  - The rounded coefficients were added to `certify_counterexamples.py`. Certified ratios: ≥ 1.035960 (n = 3) and
    ≥ 1.080125 (n = 4).
  - Tables 1 and 2 have two new rows (l. 554, 558), and §7.2 (l. 544) says that the optimized example improves the
    hand-made one to M_3(1.025) ≥ 1.0359 T_2(1.05).
- **O6**: see audit 1's O3.
- **O7**: "already for n = 3" was added in the statement of Proposition 6.1 (l. 457) and in the summary in §1.3 (l. 180).
- **O8**: see audit 1's O8.

## C. Optional suggestions not adopted

- **Audit 2, O4** (state O(σ⁴) in Theorem B(a)). The theorem keeps the remainder O(σ³), as it was verified upstream. The
  stronger remainder is proved in Remark 5.1 and announced in the sentence right after Theorem B.
- **Audit 2, O9** (publishers of [Tu1], [Tu2]). The entries are left as they are. The audit itself leaves this to the
  coordinator, and the books are identifiable as cited.
- **Audit 2, O10** (pages in `catalog/papers/P004.md`). This is outside `paper/turan-constant/`, so it is left for the
  coordinator. The paper already gives the correct English pages, 195–198.
- **Audit 1, O2** (check the [Na2] numbering against the journal version). The journal version was not accessible here.
  The numbering is the one auditor 1 checked against the 1992 preprint version.
- **Audit 1, O9**, remaining items: Chen–Price, Kós 2008, Erdélyi 2018 (even trigonometric polynomials), and Nazarov's
  Turán lemma on the circle (2000). These were not added, to keep the related-work paragraph to results that bear directly
  on the constant in (1.1). [TY] covers the integer-frequency sharp Remez problem, and [Zh] covers the edge-growth question
  of Chen–Price.

## D. Files changed

- `main.tex`, `main.pdf` (16 pages).
- `code/check_constants.py` and `.txt`: new section "Section 1.3 and Remark 4.2" and "Appendix A". All checks certified.
- `code/certify_counterexamples.py` and `.txt`: 10 examples, all certified.
- `code/find_examples.py` and `.txt`: two cases added.
- `STATUS.md`.
- This file.

`check_prop_H.py` and `check_theorem_B.py` are unchanged. `check_prop_H.py` was re-run and reproduces its output byte for
byte; `check_constants.py` and `certify_counterexamples.py` reproduce their new outputs byte for byte.

## Version 1.1 (00:57 PT, 22 December 2026): earlier bounds for ratios close to 1 are credited; the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 3; `catalog/recheck/sheet_update_geometry.md`, sheet N129.

1. Section on novelty and related work, third sentence. Old: "the classical growth rate $2r^r/(r-1)^{r-1}$ and the rate $\rho(r)^4$ that follows from \cite{Zh} (see below) both exceed $\rho(r)$." New: "the classical growth rate $2r^r/(r-1)^{r-1}$ and the rates that follow from \cite{Hal,LR,Zh} (see below) all exceed $\rho(r)$."
2. Same section, after the sentences on Zhang's preprint. Inserted: "Bounds of this kind are older. Hal\'asz \cite[Theorem~1]{Hal} proved in 1983 that $M_n(r)\le30\,n^2e^{6n\sqrt{r-1}}$ for $1<r\le2$, and asked whether the Chebyshev polynomials, which give $2$ in place of $6$, furnish the best possible constant; Lorch and Russell \cite[Corollary~2.1]{LR} improved the growth rate to $e^{3.3\sqrt{r-1}}$."
3. Section on open questions, remark on a fixed ratio. Old: "For arbitrary real frequencies the best bound we know is $\min\{\rho(r)^4,\,2r^r/(r-1)^{r-1}\}$, by \cite{Zh} and Appendix~\ref{app:turan}." New: "For $r$ close to $1$ this is, in essence, a question of Hal\'asz \cite[p.~259]{Hal}. For arbitrary real frequencies the best bound we know is $\min\{e^{3.3\sqrt{r-1}},\,2r^r/(r-1)^{r-1}\}$, by \cite{LR} and Appendix~\ref{app:turan}; the first term is the smaller one only for $r<1.1$."
4. Bibliography, new entry [Hal]. Old: "\bibitem[Iv]{Iv} Curated" New: "\bibitem[Hal]{Hal} G.~Hal\'asz, \emph{On the first and second main theorem in Tur\'an's theory of power sums}, in: Studies in Pure Mathematics, Birkh\"auser, Basel, 1983, 259--269.

\bibitem[Iv]{Iv} Curated"
5. Bibliography, new entry [LR]. Old: "\bibitem[Ma]{Ma} E.~Makai" New: "\bibitem[LR]{LR} L.~Lorch and D.~Russell, \emph{On some contributions of Hal\'asz to the Tur\'an power-sum theory, II}, in: Constructive Theory of Functions (Varna, 1987), Sofia, 1988, 297--304.

\bibitem[Ma]{Ma} E.~Makai"
6. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
7. Version line "Version 1.1, 22 December 2026" on the first page.

No theorem and no proof changed. The only changed formula is the best known bound in the remark on a fixed ratio, which became smaller.

md5: `main.tex` 9b0484d97b9c3f9f556adbac3721a044, `main.pdf` cff74cfa95dc53c7f36268048bafd736. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Note on later results (31 December 2026, 08:07 PT)

1. Abstract, added at the end: "(Note added on 31 December 2026: it has been answered since, in the affirmative; see Section 8.)"
2. Section 1, after "The main question, whether $A_\infty=4$, remains open.", added: "(Note added on 31 December 2026: the answer is yes, see the note at the beginning of Section 8; the rest of this paragraph describes the state before.)"
3. Section 8, new first paragraph "Note added on 31 December 2026.": Questions 8.1 and 8.2 and the question on a fixed ratio are answered in the affirmative by [Iv2, Theorem 1.3 and Corollary 1.4(b)]; Questions 8.3 and 8.4 are not treated there; the text below describes the state before that paper.
4. References: [Iv2] added.

No theorem, proof or number changed. The new sentences were not read by the paper auditors. `main.tex` md5 `d929f2758d69ff518e79e930b5eab920` (before: `9b0484d97b9c3f9f556adbac3721a044`), `main.pdf` md5 `668363a06adba629e69664d63b49e257` (before: `cff74cfa95dc53c7f36268048bafd736`).
