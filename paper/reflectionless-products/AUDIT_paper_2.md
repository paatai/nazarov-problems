# Paper audit 2 — `paper/reflectionless-products/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read). Started 2026-12-08 17:35 UTC.
Version audited: `main.tex` md5 690cad7f7e1f4907bfd15428962ac43e, `main.pdf` md5 dfa7fc120695d11d3f95f74708f55f83
(both checked at the start). Scratch code: `paper/reflectionless-products/code_audit2/`.

Status: IN PROGRESS (saved incrementally).

## Verdict

(pending)

## Required fixes

### Fix 1 (factual error, §1.2, last sentence of the paragraph defining "reflectionless")
`main.tex` l. 77 (PDF p. 3, §1.2) reads: "...(which requires, among other things, $\mu(B(x,r))\le\Lambda r^s$ for all
balls); the three examples above all violate this bound for small $r$."
This is false for the first example: $m_d(B(x,r))=\omega_dr^d\le\omega_dr^s$ for $r\le1$ because $d>s$; the Lebesgue
measure violates the bound only for large $r$ ($r^{d-s}\to\infty$). The hyperplane examples violate it for small $r$
because $s>d-1$. Also, in [JN2] (TeX l. 236) "$\Lambda$-nice" is defined as exactly this bound, so "among other things"
is inaccurate. Replace the passage from "(which requires" to the end of the sentence by:
"(that is, $\mu(B(x,r))\le\Lambda r^s$ for all balls $B(x,r)$ and some $\Lambda>0$); the three examples above all
violate this bound, the Lebesgue measure for large $r$ and the two hyperplane examples for small $r$."

(further fixes pending)

## 1. Analytic core, re-derived independently

(pending)

## 2. Framing, literature, credit, scope

Checked so far:
- Quote of [JNRT] in §1.1: verbatim against `data/src/P111/main.tex` l. 514 (the TeX `Theorem \ref{thm}` printed as
  Theorem 4.1). Location: §5 "The general scheme: Finding a large Lipschitz oscillation coefficient" begins on p. 14 of
  arXiv v2 (`data/pdf/P111.txt`), and the passage is on p. 16, as the paper says.
- Paraphrase of [JNRT, Theorem 4.1] (p. 14): accurate (finite $\mu$, $\sup D_\mu(B(x,r))<\infty$, testing condition
  (4.2) for mean-zero $f\in\mathrm{Lip}_0$, conclusion $\sum_QD_\mu(Q)^2\mu(Q)\le C\mu(\mathbb R^d)$).
- [JNRT] numbers: §2 p. 6 (measures non-atomic; $\mathrm{Lip}_0$), §3.2 p. 9 (diffuse, exponent $1-s$), (3.1) p. 9
  (pairing), §3.5 p. 13 (restricted growth, extended pairing, reflectionless): all correct, and the paper's
  definitions (1.1), (1.2) and "reflectionless" match them.
- [JN2] numbers (arXiv:1507.08329v1, `data/pdf/P104.txt`): Proposition 3.3 (p. 10) is "If $s\in(d-1,d)$, then the only
  nice reflectionless measure for the $s$-dimensional Riesz transform is the zero measure"; Lemma 10.1 on p. 25
  (removes the mean-zero restriction under uniform diffuseness at infinity and (10.1)); Proposition 10.2 (p. 27): for
  $s\in(0,d)$ the only reflectionless measure with finite energy (10.2) $\iint|x-y|^{1-s}d\mu d\mu<\infty$ is zero,
  proved by Lipschitz test functions; Remark 10.3 (p. 28): harmonic measure (arcsine density) of $[-1,1]$ in
  $\mathbb R^2$, zero principal value of the 1-Riesz transform on the support, not reflectionless. All as cited.
  In [JN2] the reflectionless class (TeX l. 307) is the same as in [JNRT] (diffuse, restricted growth).
- JNRT conjecture nothing: §1.1 says so explicitly ("it does not assert or conjecture that the list is complete.
  Accordingly, nothing in this paper disproves a conjecture of [JNRT]"); the abstract only says JNRT "list" examples
  and call the description open. No sentence of the paper claims to disprove a conjecture.
- Companion papers: [RG] title = `paper/reflectionless-growth/main.tex` l. 57; [SM] title =
  `paper/phi-symmetric-measures/main.tex` l. 45. Both match.

(more pending)

## 3. STATUS.md flagged items

(pending)

## 4. Build, metadata, author line, acknowledgment

(pending)

## 5. Minor remarks (optional)

(pending)
