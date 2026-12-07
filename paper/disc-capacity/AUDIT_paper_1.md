STATUS (2026-12-07 23:20 UTC): paper audit 1 IN PROGRESS (interim save). Duties 3–5 essentially done; duties 1–2 being written up. Provisional verdict: PASS WITH MINOR REVISIONS (R1–R3 below).

# Paper audit 1 — `paper/disc-capacity/main.tex` (md5 be9c19e6c1839627949bbcb626470a06)

Author: Curated by Paata Ivanisvili. Role: paper auditor 1 of 2 (independent; `AUDIT_paper_2.md` not read, in this or any other paper directory).

Scope: `main.tex`, the committed `main.pdf`, `STATUS.md`, `code/` (two scripts and their committed outputs), checked against the verified record in `targets/disc-capacity/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `blind_statements.md`) and against the cited sources. All scratch work was done in `/tmp` (build copy, code copy, downloaded sources). No git write command was run.

## Duty 5 — build and metadata (done)

* Three `pdflatex` passes in a scratch copy (`/tmp/audit1_build`): no warnings, no undefined references or citations, no overfull or underfull boxes. 11 pages.
* The md5 of `main.tex` is be9c19e6c1839627949bbcb626470a06, as stated in `STATUS.md`.
* The committed `main.pdf` (md5 27f37439fd31ff0a261ffbcd2a53a0a3, as in `STATUS.md`) matches the source. The fresh PDF has a different md5. After removing `/CreationDate`, `/ModDate` and `/ID`, the two files are byte-identical, and `pdftotext` gives identical text.
* PDF metadata (committed file):
  * Author is "Curated by Paata Ivanisvili".
  * Creator, Producer, Subject and Keywords are empty.
  * Title is the paper title.
* The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. No other author, affiliation or e-mail appears.
* The prescribed one-sentence acknowledgment is the only text in an unnumbered "Acknowledgments" subsection, and it is directly before `\begin{thebibliography}` (`main.tex` lines 525–528).
* A case-insensitive search for names of companies, labs, products, agents and e-mail domains found nothing else. It covered `main.tex`, the PDF text, `STATUS.md` and `code/`. The only other hits are a false positive (a product name inside the word "Mathematical") and arXiv identifiers.

## Duty 4 — numerics (done)

* Both scripts were rerun from a copy in `/tmp/pa1_dc`, single-threaded: `check_numbers.py` takes about 1 s and `lemma_S_lp.py` about 7 s. Both outputs are identical to the committed `*_output.txt`.
* `check_numbers.py` passes 19/19 checks.
* The LP values \(\theta_m\) are 0.210, 0.345 and 0.398 for \(m=0.2, 0.05, 0.01\). The paper rounds them to 0.21, 0.35 and 0.40.
* The "within 1%" claim holds: the relative gaps are 0.14%, 0.34% and 1.0%.
* The runtimes stated in the paper are right.
* Two label slips in `check_numbers.py` (not in the paper):
  * the check labelled "Remark 6.3 inclusion and ratio bound" belongs to Remark 6.4;
  * a comment says "(6.1)" where (6.2) is meant.

  See O8.

## Duty 3 — citations (done except as noted)

* **[BNS]**
  * The quoted §6.2 text ("Potential theory approach") matches the arXiv v2 PDF: p. 15, item 6.2, and lines 732–757 of the source (downloaded to `/tmp` only).
  * The comparison lemma of §3, as recalled in §1.1, matches: hypotheses \(\delta\ge\delta_0\), \(0<t_0\le t<1\), \(0<\gamma<1-t\), the smallness depending on \((\delta_0,\gamma,t_0)\), and the conclusion \(|\mathcal E_P(t\delta)|\ge|\mathcal E_P(\delta)|^{t+\gamma}\).
  * The \(N\)-adic stopping-time rule cited in §8 is in the proof in §3.
  * Journal data match the publisher page: Math. Scand. 95 (2004), no. 1, 44–58, with the DOI given.
* **[BGZ]**
  * Corollary 2.5 and inequality (2.1) are as quoted in Remark 4.3 (checked in the arXiv source, `/tmp` only).
  * The attribution "for test functions it is due to Kołodziej [Ko]" matches BGZ, which refers to Kołodziej's memoir for psh test functions.
  * The entry gives only the arXiv number; the paper also appeared in a proceedings volume (O4).
* **[Ra]**
  * Theorem 2.3.1 (maximum principle) and Theorem 3.8.3 (a connected set with more than one point is non-thin at each point of its closure) match their use in (F1) and Remark 3.2(b).
  * The section references are consistent with the table of contents: §3.7 (generalized Laplacian, Riesz measure), Ch. 5 (capacity).
  * On the convention "the constant \(-\infty\) is allowed": Ransford's later theorems carry the hypothesis \(u\not\equiv-\infty\), which supports it. The convention is not used in any proof (Theorem A treats \(u\equiv-\infty\) separately).
* **[ST]** The 1997 edition has Ch. II "Recovery of Measures, Green Functions and Balayage", with §II.5 "Green Potentials" on pp. 123–136. This is the right place for (F3).
  * `STATUS.md` calls Ch. II "Weighted Potentials", which is the title of Ch. I. This is a slip in `STATUS.md` only (O7).
* **[La], [AG]** These are cited only as "see also" for (F3).
  * Landkof Ch. II is "Capacity and equilibrium measure" (for Riesz kernels in \(\mathbb R^p\)).
  * Armitage–Gardiner Ch. 5 is "Polar Sets and Capacity" (reduced functions, capacity of compact sets). The zbMATH review notes that the book does not discuss energy, so [AG] does not support the energy identity \(I_G(\lambda)=V_\D(K)\) in (F3).
  * Harmless, but see O5.
* **[Iv]** (companion preprint `paper/mini-observations/main.tex`)
  * The title, §2, Theorem 2.2 (loss \(e(2m)^{1-c}\)) and Corollary 2.3 match (theorem counter shared, so the numbers are right).
  * "As far as we know, the bound \(|E|^{c+\epsilon}\) has not been proved" is in [Iv, §2, "Scope and novelty"].
  * Two small mismatches:
    * Corollary 2.3 says the ideal bound fails "by a factor at least of order \((\log(1/|E|))^{1-c}\)", but §1.1 says "by a factor of order".
    * Remark 6.3 says the interval loss "is \((2m)^{1-c}\)", but the theorem has \(e(2m)^{1-c}\), as an upper bound.

    See O6.
* **[Ko]** The memoir is cited only through BGZ, and the attribution is as in BGZ.

## Duty 1 — statements, credit, proofs, NOTE C3(ii), fixes 1–14 (write-up in progress)

* Every proof in §§2–7 was checked line by line. No mathematical error was found.
* The false NOTE C3(ii) form is not used.
* All fixes 1–14 are applied in the body. The only remnant is in the abstract (R1).

Details follow in the final version.

## Required changes (provisional)

* **R1 (abstract, equality case of Theorem A; fix 14 / blind P1).** Replace "with equality for multiples of Green functions" by "with equality when $u$ is a negative multiple of a Green function and $E=\{u\le-\delta\}$".
* **R2 (§1.3, last paragraph, line 93).** Replace "and up to the sharp factor $\frac c23^{-c}\eta^{1-c}$ for $E\subset\overline D(a,\eta/2)$, $\eta=1-|a|$." by "and up to the factor $\frac c23^{-c}\eta^{1-c}$ for $E\subset\overline D(a,\eta/2)$, $\eta=1-|a|$, whose order $\eta^{1-c}$ is sharp."
* **R3 (§1.3, "One atom" bullet, line 91).** Replace "If $m\log|z-a|+U_{\mu'}-M\le0$ on $\T$ and $\mu'(\C)\le1$, then" by "If $0<m\le1$, $m\log|z-a|+U_{\mu'}-M\le0$ on $\T$ and $\mu'(\C)\le1$, then". Without \(m\le1\) the displayed bound (ii) is false: take \(\mu'=0\), \(M=m\log(1+|a|)\) and \(m>e(1+|a|)\).
