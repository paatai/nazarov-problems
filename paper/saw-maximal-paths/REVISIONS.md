# Revisions — paper/saw-maximal-paths

## Revision 1

This revision responds to the two paper audits of revision 0. Both returned PASS WITH FIXES:
- `AUDIT_paper_1.md`: required Fix 1 and Fix 2, plus two optional suggestions;
- `AUDIT_paper_2.md`: required F1 and F2, plus optional suggestions O1–O5.

- Audited version (revision 0):
  - `main.tex`: md5 `5c31c733159e8ee905f95747d78e1606`, 951 lines, 101840 bytes;
  - `main.pdf`: md5 `618825c75d409b6e9ddd50380af7bc6a`, 19 pp., 499555 bytes.
- Revised version (revision 1):
  - `main.tex`: md5 `1dbbd7794ca89ec00846f2ab12c8ccb0`, 951 lines, 101977 bytes;
  - `main.pdf`: md5 `2098c6ab4a5c947960aea04965b8824f`, **19 pp.**, 499831 bytes.
- What changed:
  - Six passages, each changed to the auditor's exact text: the three required fixes and three optional suggestions of
    audit 2.
  - No theorem, lemma, proposition, proof or constant changed. A word-level diff against revision 0 shows only the six
    changes below.
  - The numbering of results, sections and equations is unchanged. Every page ends with the same line as in revision 0, so
    each result is on the same page.
  - The author line, the acknowledgment, the bibliography and `code/` are unchanged.
- Line numbers: every change lies within one source line, so the line numbers are the same in both versions. Pages refer to
  the revised `main.pdf`.
- Build:
  - Four pdflatex passes in a fresh scratch directory, each exiting with code 0.
  - The log has no warnings, no undefined references or citations, and no over- or underfull boxes. The PDF has 19 pages,
    and page 19 ends with the last bibliography entry.
  - `pdftotext` shows no `??` and contains each new sentence.
  - PDF metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty; no engine banner.
  - No auxiliary files were created in the paper directory.

### Required changes

**1. §1.1 "The question", l. 98, p. 2. Audit 1, Fix 1.** This is the description of [DKNPS, Theorem 1].
- Old:

  > In the directed setting, the analogue of \Sat{} is the case of Bernoulli weights of \cite[Theorem~1]{DKNPS}; the
  > point-to-point version is \cite[Lemma~9]{DKNPS}.

- New (audit 1's text):

  > In the directed setting, the analogue of \Sat{} is the case of \cite[Theorem~1]{DKNPS} with Bernoulli weights,
  > restricted to the event that an open path exists; the point-to-point version is \cite[Lemma~9]{DKNPS}.

- Reason: for Bernoulli weights, DKNPS Theorem 1 is stronger than the directed analogue of (Sat), so the old sentence
  wrongly equated the two.
  - DKNPS Theorem 1 (source line 236) bounds P(|Π_max| ≤ 2^{δn}) without any restriction. In particular, it covers the
    event that no open path exists, where the maximal paths are those with the fewest closed sites.
  - The directed analogue of (Sat) is its restriction to the event {N_n ≥ 1}.

**2. §9.2 "Exact enumerations", last paragraph, l. 848, p. 19. Audit 1, Fix 2, which is the same point as audit 2, F2.**
- Old:

  > On the other hand, at a fixed number of holes the minimum in Table~\ref{tab:enum} grows with the box.

- New (audit 1's text):

  > On the other hand, for a fixed number $h\le2$ of holes the minimum in Table~\ref{tab:enum} grows with the box; for
  > $h=3$ it is $1$ in both the $5\times5$ and the $6\times6$ box.

- Reason: in the h = 3 column of Table 1 every 5×5 and 6×6 entry is 1, and the 7×7 entry is blank, so "grows" was false
  for h = 3.
- Choice of text. Audit 2 proposed a different text with the same content:

  > On the other hand, for $h\le2$ and a fixed source the minimum in Table~\ref{tab:enum} grows with the box, while for
  > $h=3$ it equals $1$ in both box sizes.

  Audit 1's text was used, for two reasons.
  - It names the two box sizes of the h = 3 comparison. Table 1 has three box sizes, so "both box sizes" is less explicit.
  - Its first clause is true without audit 2's qualifier "a fixed source". It holds for each source, and also across the
    two sources. In each column h ≤ 2, every 6×6 entry exceeds every 5×5 entry: 12088 > 824, 396 > 90 and 36 > 4. The 7×7
    entries for h = 0, 1 exceed the 6×6 ones: 1510446 > 22144 and 24648 > 590.

**3. Remark 8.2, last sentence, l. 742, p. 16. Audit 2, F1.**
- Old: `is smaller than $\ln\varphi$ for every $\mu<0.94537$.`
- New (audit 2's text): `is smaller than $\ln\varphi$ for every $\mu\le0.94536$.`
- Reason: the old bound was rounded the wrong way.
  - The root of ln 2 − H(μ) = ln φ in (1/2, 1) is μ* = 0.9453676488…, and I = ln 2 − H is increasing on (1/2, 1).
  - So the old sentence was false on (μ*, 0.94537).
  - Recomputed with 30-digit arithmetic: I(0.94537) − ln φ = +6.7·10⁻⁶ and I(0.94536) − ln φ = −2.2·10⁻⁵.
  - The range of μ is (Eω_0, 1) = (1/2, 1), as set in the first sentence of the remark.
- The same rounding in `STATUS.md` (item 3 of "Items flagged for the paper auditors") was corrected as well.

### Optional suggestions applied

Each of these is a wording change that corrects an inaccuracy, made with the auditor's exact text.

**4. §1.1, first sentence, l. 67, p. 1. Audit 2, O1.**
- Change: "whose common law $\nu$ is supported on a finite set $\Theta\subset\R$ with at least two elements" → "whose
  common law $\nu$ has a finite support $\Theta\subset\R$ with at least two elements".
- Reason: with Θ = supp ν, the normalisation q = ν({1}) ∈ (0,1) follows, as the "therefore" of the next paragraph says, and
  c_Θ is the gap of ν itself. With a set Θ larger than the support, q ∈ (0,1) would be an extra assumption.
- The class of laws is unchanged: every non-degenerate law with finite support. Examples 7.3, 7.5 and 7.8 take
  Θ = {0,1}, which is consistent.

**5. Lemma 3.4, l. 323, p. 7. Audit 2, O2.**
- Change: "; equivalently, if $|\Pimax|\le2^{\delta n}$" → "; in particular, if $|\Pimax|\le2^{\delta n}$".
- Reason: the second statement follows from the first. The converse loses the ceiling in 2^{⌈k/(2d+1)⌉}, so the two are
  not equivalent.

**6. §1.4 "Related work and novelty", first sentence, l. 162, p. 3. Audit 2, O5.**
- Change: "when the weight distribution has an atom" → "when the weight distribution is useful and has an atom".
- Reason: Nakajima's theorem on the number of optimal paths assumes that the distribution is useful and has an atom, so the
  old sentence overstated the result.
  - Checked in the source of arXiv:1709.03647v3 (theorem `thm:number`), read from a copy in /tmp that is not stored in the
    repository.
  - "Useful" is the condition of van den Berg and Kesten [vdBK93], which is cited in the same sentence.

### Optional suggestions not applied

- Audit 2, O3 (Remark 6.1). It proposes adding the sharper bound Σ_{j≤K} C(n+1, j) ≤ (e(n+1)/K)^K, and with it the
  statement that any exponent larger than 1/2 in Theorem C(c) would suffice. This is not a wording change: it adds a
  mathematical statement. Audit 2 notes that the remark is correct as written.
- Audit 2, O4 (§6, first line). It proposes changing "n ≥ 3" to "n ≥ 4". This changes a constant in a proof, which this
  revision does not allow, and both audits call it immaterial.
  - The display concerned is asserted only for n ≥ n_2: the sentence before it begins "For $n\ge n_2$ with
    $t_n\le n/1000$".
  - For such n the step (√n/ln n)(2/n) ≤ 1 holds.
- Audit 1, optional (say once that `code/` is the directory distributed with the source files). This adds information but
  corrects nothing: every cited path is exact, and audit 1 found all seven cited files.
- Audit 1, optional (add "bond" to "supercritical percolation" in §1.4). Audit 1 rates the present wording as accurate, so
  this is not a correction of an inaccuracy.

## Version 1.1 (23:26 PT, 21 December 2026): credit

Reason: `catalog/recheck/paper_credit_updates_B.md`.

1. Section 1.4. Inserted: "Jacquet \cite[Theorem~1.4]{Jac23} has a stronger form of Nakajima's theorem, with the kind of probability bound that Question~\ref{q:Q1} asks for. Under mild conditions on the law and on a given local pattern there is $\alpha>0$ such that, outside an event whose probability is exponentially small in $\|x\|_1$, every optimal path from $0$ to $x$ crosses at least $\alpha\|x\|_1$ translates of the pattern; if the pattern is a unit square whose four edges have the same passage time, each crossing allows a switch. In \cite[Theorem~1.5]{Jac25} the moment condition on the passage times is removed, and infinite passage times are allowed. These theorems do not answer Question~\ref{q:Q1}: an optimal path of first-passage percolation has no prescribed number of steps and all its subpaths are optimal, whereas a maximal path in $\SAW_n$ has neither property."
2. Acknowledgments. Old: "This work was done with Grok Bot and Cursor agents." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
3. Version line "Version 1.1, 21 December 2026" on the first page; bibliography as described in `STATUS.md`.

md5: `main.tex` f8a626daa21ea436d89d84e510b60af9, `main.pdf` d6df87623ae171631f86bf527fda4d00. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
