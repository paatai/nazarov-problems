# Revisions — paper/bernoulli-factory

Response to `AUDIT_paper_1.md` (R1–R3, O1–O8) and `AUDIT_paper_2.md` (R1–R5, O1–O8). Both audits returned PASS WITH MINOR
REVISIONS. "Old l." refers to the audited `main.tex`; "new l." refers to the revised one. Every edit was made inside an existing
line, so the line count is unchanged and each changed line keeps its number (old l. = new l. throughout).

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `74f1f059df5602b8655a07071d4bf760`, 672 | `3fec4720a6747ba95c4a988cffccdf05`, 14 pp. |
| revised | `7bb4bb3da4d710c255bd8bdad71b770b`, 672 | `3e910bc8dec192580d5c42997437454d`, 14 pp. |

- Three pdflatex passes give no warnings, no overfull or underfull boxes and no undefined references or citations (`main.log`).
- `pdftotext main.pdf - | grep -c '??'` gives 0.
- Auxiliary files were removed with `latexmk -c`.
- PDF metadata: the Title is unchanged, the Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty. The author
  line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged.
- The acknowledgment line is unchanged and is still the last line before the bibliography (old and new l. 646). A grep of
  `main.tex`, `code/`, `STATUS.md` and the PDF text finds no other mention of companies, AI labs or agents.
- Two statements changed. Theorem 1.1 now says f ∈ C^r[0,1] (in particular f is continuous) instead of "f is continuous"; the
  regularity paragraph of Section 7 (l. 498) already proved this. Inequality (4.4) of Lemma 4.1 is now restricted to j ≥ 1. The
  changed proofs are those of Lemma 3.1(a) (one clause), Lemma 3.4 (the form of Markov's inequality), Lemma 4.1 (the j ≥ 1
  restriction) and Theorem 1.1 (first sentence). The other changes are in the abstract, the introduction, the parameter paragraph
  of Section 7, Remark 7.4, Section 8.1 and the bibliography. No new mathematical claim was added.
- The page count is unchanged (14).
- Code: `code/check_lemmas.py` now prints Λ_q exactly and scans the dyadic defect exactly for all m ≤ 512; `code/check_lemmas.txt`
  was regenerated. The other files in `code/` are byte-identical to the audited ones.

## Audit 1

**R1 (reading of the conjecture; the same point as audit 2, R1).**
- Source check. arXiv:0808.1936v3 (TeX source `smooth.tex` and PDF) was fetched again into /tmp. Conjecture 34 (p. 28; source
  lines 1819–1824) has four sentences: "Let α ∈ ℕ." / "Let f ∈ C^α*[0,1] be a function bounded strictly between 0 and 1." /
  "Then f can be simulated at the rate (Δ_n(x))^α on [0,1]." / "Precisely, there exist polynomials g_n and f_n satisfying
  conditions (i) – (iv) of Result 3 and bound (7)." The sentence that fails with (ii) is the fourth, which is the last.
- Old l. 84, new l. 84: "the second sentence of Conjecture~34 fails" becomes "the last sentence of Conjecture~34 (the one
  beginning ``Precisely'') fails". This is audit 2's wording; audit 1's is the same without the parenthesis.

**R2 (HNP's sections; the same point as audit 2, R2).**
- Source check (same copy):
  - Section 4, "Lorentz operators and simultaneous approximation" (pp. 10–18), opens with "In the following three sections, we
    restrict attention to α ∉ ℕ."
  - Section 5, "The iterative construction" (pp. 18–24), opens with "The goal of this section is to prove the suffiency part of
    Theorem 8" and ends with Step 5 ("This proves (49)", p. 24).
  - Section 6, "Revisiting the claim of Lorentz" (pp. 24–27), opens with "The goal of this section is to demonstrate that Lorentz'
    Claim 10 made in [3] is invalid."
- Old l. 108, new l. 108: "is proved in Sections~4--6 there, where ``we restrict attention to $\alpha\notin\N$''
  \cite[p.~10]{HNP}." becomes "is proved in Sections~4 and~5 there; Section~4 opens with the sentence ``In the following three
  sections, we restrict attention to $\alpha\notin\N$'' \cite[p.~10]{HNP}." This is audit 1's wording; audit 2's differs only in
  "begins:" for "opens with the sentence".

**R3 (Λ_4; the same point as audit 2, R4).**
- Recomputed independently with sympy, using the Lagrange basis for the nodes 0, …, 4 and not `bfexact.py`:
  A_{4,2} = 80/3, A_{4,3} = 32 and A_{4,4} = 16, hence Λ_4 = 1 + 2·16²·(80/3) + 2²·16³·32 + 2³·16⁴·16 = 26779651/3 ≈ 8926550.33.
  The values Λ_1, Λ_2, Λ_3 = 1, 513, 58753 are integers and were already correct.
- Old l. 621, new l. 621: "$8926550$" becomes "$26779651/3\approx8.93\cdot10^6$". The comparison with the largest observed value,
  158939, is unaffected.
- Derived number. The integer 8926550 came from `check_lemmas.py`, which printed Λ_q with the format `.0f` (old code l. 114).
  The script now prints the exact fraction, and adds the decimal value when Λ_q is not an integer (new code l. 113–115). Line 23 of
  `check_lemmas.txt` now reads "Lambda_q = 26779651/3 = 8926550.33"; the lines for q = 1, 2, 3 are unchanged. No other number in
  the paper or in `STATUS.md` depends on Λ_4.

**Optional suggestions.**
- O1 (Theorem 1.1, l. 89): applied.
  - Old l. 89, new l. 89: "Then $f$ is continuous," becomes "Then $f\in C^r[0,1]$ (in particular $f$ is continuous),".
  - Old l. 567, new l. 567, first sentence of the proof of Theorem 1.1: "Continuity of $f$, $M<\infty$ and $\delta>0$ were shown
    above." becomes "We showed above that $f\in C^r[0,1]$, $M<\infty$ and $\delta>0$."
  - The regularity paragraph of Section 7 (l. 498) derives f ∈ C^r[0,1] from Lemma 3.1, so the theorem now states what was
    already proved.
- O2 (uniform reading of the simulation rate, l. 44): applied.
  - Source check. HNP Definition 1 (p. 2): "If a simulation algorithm with IP_p(N > n) = O(ψ_n(p)) exists, we say that the
    function f can be simulated at the rate ψ_n(p)." The "Precisely" clauses of Theorem 8 (p. 6) and Theorem 13 (p. 9) require
    h_n(x) − g_n(x) = O((Δ_n(x))^α), respectively O(Δ_n^{r+1}(x)), "uniformly in [0, 1]".
  - New l. 44 adds, after "with $C$ independent of $n$ and $p$.", the sentence "(Definition~1 of \cite{HNP} writes
    $\Pb_p(N>n)=O(\psi_n(p))$; the uniform reading is the one used in the ``Precisely'' clauses of \cite[Theorems~8
    and~13]{HNP}.)"
- O3 (dates of [KKLS]; the same point as audit 2, O4): applied in part.
  - The arXiv API gives v1 on 2025-10-02 and v2, the current and cited version, on 2026-09-01.
  - Old l. 116, new l. 116: "A 2026 preprint \cite{KKLS} still refers" becomes "A 2025 preprint \cite{KKLS}, revised in 2026,
    still refers". The quoted phrase is from v2, so "still" keeps its meaning.
  - Old l. 656, new l. 656: "preprint, arXiv:2510.01941v2, 2026." becomes "preprint, arXiv:2510.01941v2, 2026 (first version
    2025)."
  - Not applied: a common label for [KKLS] and [Ta]. Whether [KKLS] has been refereed was not established, so it stays a
    "preprint". Both labels are neutral, and "unrefereed preprint" for [Ta] is unchanged.
- O4 (DOIs): applied. The Crossref records (api.crossref.org/works/<doi>) agree with the bibliography in authors, title, journal,
  volume, issue, pages and year for all five entries. The DOIs are added in the form `\href{https://doi.org/...}{doi:...}`, as
  in `paper/large-spaces`:
  - [HNP] 10.1007/s00365-010-9108-5 (old and new l. 652, before the arXiv number);
  - [Ho] 10.1080/01621459.1963.10500830 (l. 654);
  - [KO] 10.1145/175007.175019 (l. 658);
  - [Lo] 10.1007/BF01398235 (l. 660);
  - [NP] 10.1214/105051604000000549 (l. 664).
- O5 (abstract, l. 37; the same point as audit 2, O3): applied. "for consecutive degrees it fails with any fixed constant."
  becomes "for consecutive degrees this matching fails with any fixed multiple of the barrier." The constant D is not defined in
  the abstract, so "fixed multiple of the barrier" stands for the auditors' "fixed constant D". It says what Remark 7.4 shows: the
  family g_n = f_n − D B_nφ_n with a fixed D is not consistent between consecutive degrees.
- O6 (Markov's inequality, l. 310): applied in part.
  - Old l. 310, new l. 310: "By Markov's inequality for polynomials of degree at most $r+1$ on an interval of length $1$ (see,
    e.g., \cite[Chapter~4]{DL}), $|P^{(i)}_{x,1/2}|\le\dots$" becomes "By Markov's inequality,
    $\max_{[a,b]}|P'|\le\frac{2m^2}{b-a}\max_{[a,b]}|P|$ for every polynomial $P$ of degree at most $m$ (see, e.g.,
    \cite[Chapter~4]{DL}). Applying it $i$ times on $[0,1]$ with $m=r+1$ gives $|P^{(i)}_{x,1/2}|\le\dots$".
  - This is the classical inequality max_{[−1,1]}|P′| ≤ m² max_{[−1,1]}|P|, rescaled to [a, b]. The derivatives of P_{x,1/2} also
    have degree at most r + 1, so the factor 2(r+1)² applies at each step.
  - Not applied: a theorem number. The book was not accessible. The zbMATH review (Zbl 0797.41016) lists Chapter 4 as "Properties
    of polynomials", so the chapter reference is kept.
- O7 (Lemma 3.1(a), l. 243): applied. "Each such step lengthens the interval by $\min\{b-a,h_0/2\}$ on each side …" becomes
  "Each such step replaces $B_1$ by $3B_1+M_0$ and lengthens the interval by $\min\{b-a,h_0/2\}$ (or up to the endpoint) on each
  side that has not yet reached $0$ or $1$, so finitely many steps cover $[0,1]$."
- O8 (Remark 7.4, l. 583; the same point as audit 2, O2): applied. "requires $D\ge(2c+o(1))\sqrt n$." becomes "requires
  $D\ge(2c+o(1))\sqrt n$ as $n\to\infty$, for fixed $\theta$."
  - The qualifier is placed after the bound on D, not after the expansion of φ_n(m/n) − φ_{n+1}(1/2). In that expansion the term
    θ/(n(n+1)) is exact, and the o(1) of the second term does not involve θ.
  - θ enters the bound on D: D ≥ 2c√n/(1 + o(1) + 4θ√n/(n+1)), and 4θ√n/(n+1) → 0 only for fixed θ.

## Audit 2

- **R1 (l. 84).** The same point as audit 1, R1; see there. Audit 2's wording was used.
- **R2 (l. 108).** The same point as audit 1, R2; see there.
- **R3 (Lemma 4.1, l. 333 and l. 348): applied.**
  - Check. μ_{n,0}(k) = 1, while 2^{j−1} j! Δ_n(x)^j = 1/2 for j = 0, so the second inequality in (4.4) fails at j = 0. The first
    inequality holds for all j (with equality at j = 0, where the product in the denominator is empty). For j ≥ 1 the factor with
    i = 0 in Π_{i<j} n/(n−i) equals 1, and the other j − 1 factors are at most 2 when j − 1 ≤ n/2.
  - Old l. 333, new l. 333: `\qquad\text{if }n\ge2(j-1).` becomes `\qquad\text{if }j\ge1\text{ and }n\ge2(j-1).`
  - Old l. 348, new l. 348: "The second follows from $n/(n-i)\le2$ for $0\le i\le j-1\le n/2$." becomes "The second follows, for
    $j\ge1$, from $n/(n-i)\le2$ for $1\le i\le j-1\le n/2$, the factor with $i=0$ being $1$."
  - Only j ≥ 2 is used downstream. (4.4) is cited in three places:
    - the proof of Lemma 5.2 (l. 381, "For $2\le j\le q$");
    - the proof of Proposition 5.3(C) (l. 428–430), whose sum runs over 2 ≤ j ≤ q (the last term is j = q ≥ 2, since r ≥ 1
      there);
    - Section 8.1 (l. 620), where `check_lemmas.py` tests the bound only for 2 ≤ j ≤ 8 (`if j >= 2 and n >= 2 * (j - 1)`).
    The introduction (l. 111) mentions Lemma 4.1 without the bound. Nothing downstream changes.
  - Consequential edit, old l. 620, new l. 620: "the values of $\mu_{n,0},\dots,\mu_{n,3}$, and the bound \eqref{eq:mubound}, in
    $20804$ cases with $j\le8$ and $n\le256$." becomes "the values of $\mu_{n,0},\dots,\mu_{n,3}$, for $j\le8$ and $n\le256$, and
    the bound \eqref{eq:mubound} in $20804$ cases with $2\le j\le8$ and $n\le256$." A recount confirms that 20804 is the number of
    triples (n, k, j) with 2 ≤ j ≤ min(8, n) and n ≥ 2(j−1) over the script's values of n. The script's docstring (code l. 5) and
    printed line (`check_lemmas.txt` l. 9) now also say "2 <= j <= 8".
- **R4 (Λ_4, l. 621).** The same point as audit 1, R3; see there. The value is written "≈ 8.93·10⁶" (audit 1) rather than
  "≈ 8926550.3" (audit 2).
- **R5 (dyadic defect, l. 624): applied.**
  - Check. Here d_{2m,k} = f(k/2m) − Σ_j H_{2m,m}(k,j) f(j/m) for f = 1/2 + |y − 1/2|/4; for q = 1 this is the defect of
    Proposition 5.3(B). The exact scan described below confirms the audit:
    - the ratio max_k |d_{2m,k}|/Δ_{2m}(k/2m) is at least 0.2 for exactly the 118 odd m ≤ 235;
    - it is below 0.2 for every even m ≤ 512 and every odd m with 237 ≤ m ≤ 511.
    A prototype of the same computation in /tmp also reproduces the audit's sample values: 0.2138 at m = 9, 0.2007 at m = 101,
    0.200002 at m = 235 and 0.199998 at m = 237.
  - Old l. 624, new l. 624: "The dyadic defect $\max_k|d_{2m,k}|/\Delta_{2m}(k/2m)$ stays below $0.2$ for $m\le512$." becomes
    "The dyadic defect $\max_k|d_{2m,k}|/\Delta_{2m}(k/2m)$ equals $0.190$, $0.197$, $0.199$, $0.199$ for $m=8,32,128,512$, and
    lies between $1/6$ (at $m=2$) and $1/4$ (at $m=1$) for all $m\le512$."
  - Code. The dyadic-defect part of section 6 of `check_lemmas.py` (new code l. 262–307) keeps the direct computation for
    m = 8, 32, 128, 512, whose printed values 0.1904, 0.1971, 0.1989, 0.1993 are unchanged. It adds an exact scan of all m ≤ 512:
    - it uses d_{2m,k} = c(|k−m| C(2m,k) − S_k)/(2m C(2m,k)) with S_k = Σ_j C(m,j) C(m,k−j) |2j−m| and c = 1/4;
    - the squared ratio is rational, so every comparison is exact, and floats are used only for printing;
    - the script asserts that the scan reproduces the four direct values exactly, and that the squared ratio has its minimum 1/36
      at m = 2 and its maximum 1/16 at m = 1.
  - Output (`check_lemmas.txt` l. 58–63):
    ```
    exact scan of all m <= 512 (the squared ratio is rational, so every comparison is exact):
      it reproduces the four values above exactly
      min = 0.1667 (= 1/6 exactly) at m = 2; max = 0.2500 (= 1/4 exactly) at m = 1
      the maximum over k is attained at k = m for 512 of the 512 values of m
      ratio >= 1/5 for 118 values of m: all odd m <= 235 and no other m
      m = 2^i: 1: 0.2500, 2: 0.1667, 4: 0.1818, 8: 0.1904, 16: 0.1949, 32: 0.1971, 64: 0.1983, 128: 0.1989, 256: 0.1992, 512: 0.1993
    ```
  - Not used: the audit's "it tends to $c\sqrt{2/\pi}\approx0.1995$". This is an asymptotic statement that the paper does not
    prove, and the revision adds no new mathematical claims.
- **Optional suggestions.**
  - 1 (upper bound in Remark 8.1): not applied. The bound |B_nf − f| ≤ C(M + ‖f′‖_∞)Δ_n² log(e/Δ_n) would be a new mathematical
    claim. The remark keeps its lower bound and the sentence "We have not examined other positive operators."
  - 2 (θ in Remark 7.4): applied as audit 1, O8; see there. The estimate "the θ/(n(n+1)) term dominates until n ≈ 16θ²" was not
    added, because it is a further quantitative claim that the conclusion does not need.
  - 3 (abstract): applied as audit 1, O5; see there.
  - 4 ([KKLS] dates): applied as audit 1, O3; see there. The label "unrefereed" for [KKLS] was not added.
  - 5 (bibliography details): applied.
    - [DL]: the zbMATH record Zbl 0797.41016 gives "Grundlehren der Mathematischen Wissenschaften. 303. Berlin … (1993)", and
      the Crossref record of 10.1007/978-3-662-02888-9 gives the series (ISSN 0072-7830). Old l. 650, new l. 650:
      "\emph{Constructive Approximation}, Berlin, 1993." becomes "\emph{Constructive Approximation}, Grundlehren Math. Wiss. 303,
      Berlin, 1993." The publisher is still omitted, as for [Mac].
    - [Lo]: Crossref gives issue 3. Old l. 660 "(1963), 239--251." becomes new l. 660 "(1963), no.~3, 239--251,
      \href{https://doi.org/10.1007/BF01398235}{doi:10.1007/BF01398235}." (together with audit 1, O4).
  - 6 (`\pdfsuppressptexinfo=-1`): not applied. The revision must keep the PDF metadata unchanged, and the command would remove
    the /PTEX.* keys from the Info dictionary. The writing rule does not require it: the banner names no company, and Creator and
    Producer are empty.
  - 7 (n_0 ≥ max{16, 4q}): applied. Old l. 506 "Note that $n_0\ge\nu_q$, so Proposition~\ref{prop:ABC} applies to every
    $n\in\mathcal L$." becomes new l. 506 "…applies to every $n\in\mathcal L$; the condition $n_0\ge\max\{16,4q\}$ is used only in
    this way."
    - n_0 occurs at l. 113, 502–506, 537–547 and 571.
    - The lower bound max{16, 4q} enters only through n_0 ≥ ν_q (Proposition 5.3 at the levels of L).
    - Lemma 7.2 uses n_0 only as the first dyadic level and in C′ = max{n_0^α, …}; l. 571 lists n_0 among the constants;
      Lemma 7.3 does not use it.
  - 8 (Remark 8.1 bullet, l. 625): applied. "stays between $0.04$ and $0.18$" becomes "stays between $0.038$ and $0.178$". The
    values in `check_lemmas.txt` run from 0.0387 (n = 128) to 0.1777 (n = 16) and are unchanged by the rerun.

## Files
- Changed:
  - `main.tex`, and `main.pdf` (recompiled).
  - `code/check_lemmas.py` (md5 `88c225178a8f08632c871679801a9366` → `5bb9c2138786dc4240905f2075fbc6b3`; 283 → 322 lines). It
    prints Λ_q exactly, states the j-range of the μ bound in the docstring and in one printed line, and scans the dyadic defect
    exactly.
  - `code/check_lemmas.txt` (md5 `fed9a16870777d89898c0876775944db` → `70a67e2d38950d6c2e3e7fa64b3e7b43`), regenerated by running
    `python3 check_lemmas.py > check_lemmas.txt` from a copy in /tmp (Python 3.12.3; exit 0, 16.9 s). A second run is identical
    apart from the timing line. Compared with the audited output, only l. 9 (j-range), l. 23 (Λ_4), the new l. 58–63 (scan) and
    the timing line differ.
  - `STATUS.md`: the status line; "three passes"; the Theorem 1.1 summary (f is in C^r[0,1]); the Lemma 4.1 summary (j ≥ 1); the
    date of [KKLS] in the novelty note; the description and runtime of `check_lemmas.py`; one line appended to the Audits log.
- New: `REVISIONS.md`.
- Unchanged (byte-identical): `code/bfexact.py`, `code/check_factory.py`, `code/check_factory_r0.txt`, `code/check_factory_r1.txt`,
  `code/check_factory_r2.txt`. The `check_factory` outputs do not depend on `check_lemmas.py`.
- Kept in /tmp only: the fetched arXiv:0808.1936v3 source and PDF, the arXiv API, Crossref and zbMATH records, the independent
  sympy computation of Λ_q and the prototype of the defect scan.

## Round 2 (after the re-reviews; 18:58 PT)
Paper audit 2 re-review: PASS (md5 7bb4bb3d…). Paper audit 1 re-review: PASS WITH MINOR REVISIONS, one required change RR1.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| round 1 | `7bb4bb3da4d710c255bd8bdad71b770b`, 672 | `3e910bc8dec192580d5c42997437454d`, 14 pp. |
| round 2 | `9a815943d5f890c36c7b65781b80a061`, 672 | `62d6b9b74ab1bb8db557623ee5beb618`, 14 pp. |

**RR1 (l. 620).** Applied verbatim as specified in `AUDIT_paper_1.md`: "… for $j\le8$ and $n\le256$, and the bound … in $20804$ cases with
$2\le j\le8$ and $n\le256$." → "… for $n\in\{1,\dots,64,100,127,128,255,256\}$, all $k$ and $j\le\min\{8,n\}$, and the bound … in the $20804$
of these cases with $2\le j\le8$ and $n\ge2(j-1)$." Nothing else changed. Three pdflatex passes: no warnings, no over/underfull boxes, no '??';
auxiliary files removed; metadata unchanged (Author 'Curated by Paata Ivanisvili', Creator/Producer empty); 14 pages, 672 lines.

## Version 1.1 (03:09 PT, 22 December 2026): a later manuscript with the same theorem (Z. He); the paper stays FINAL

Reason: Z. He, *Integer-Zygmund Bernoulli factories with the full endpoint rate*, version 1.0, 10 December 2026, 8 pp. (unrefereed; DOI 10.5281/zenodo.25034628, record removed from the repository, text on the author's site). Its Theorem 1 is the sufficiency part of Conjecture 34 for every integer order (`catalog/recheck/sweep3_C.md`, Section 1.1; `catalog/recheck/sweep3_F.md`, Section 1.3). The first version of this paper is of 6 December 2026. The proof in the manuscript was not checked.

1. Section 1, "Novelty", new sentences at the end: "An unrefereed manuscript of He \cite{He}, dated 10~December 2026 and thus later than the first version of this paper (6~December 2026), also states that Conjecture~34 holds for every integer order. It uses a different construction; we have not checked it."
2. Bibliography, new entry [He].
3. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
4. Version line "Version 1.1, 22 December 2026" on the first page.

No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.**

md5: `main.tex` f345aa5d72266b4d59d91bfe0b150246, `main.pdf` 112d679c8609f5b6758057dedb4cd047 (14 pages). Version 1: `main.tex` 9a815943d5f890c36c7b65781b80a061, `main.pdf` 62d6b9b74ab1bb8db557623ee5beb618. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
