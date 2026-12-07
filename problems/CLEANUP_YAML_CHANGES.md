# Proposed changes to `problems.yaml` (cleanup pass of `problems/REVIEW_NOTES.md`)

`problems.yaml` was not edited. Each entry gives the problem id, the field, the old and the new value, and the evidence
with its exact location. If an entry is accepted, the sheet header (where it repeats the yaml value) must be changed to
match and the sheet rebuilt with `scripts/build.sh <id>`.

## 1. N063 — `literature_status`
- Old: `STILL OPEN`
- New: `PARTIALLY SOLVED`
- Evidence:
  - N063 groups P037-Q1 (transport to GEF zeros) with P067-Q9. P067-Q9 also asks for the Gaussian perturbations
    $\mathcal S$ of the lattice. Nazarov–Sodin, ICM 2010, arXiv:1003.4237, §2.1 after Theorem 2.1: "It seems that the
    question about the existence of a matching between the lattice and $\mathcal Z$ with tails decaying as
    $\exp(-c\lambda^4)$ remains open as well as the same question for the Gaussian perturbations $\mathcal S$ of the
    lattice points and for the limiting Ginibre process $\mathcal G$." Here
    $\mathcal S=\{\omega+\zeta_\omega:\omega\in\sqrt\pi\,\mathbb Z^2\}$ with i.i.d. standard complex Gaussian
    $\zeta_\omega$ (ICM, eq. (Gauss-perturb-lattice), §1.2).
  - The $\mathcal S$-part is solved. D. Elboim, Y. Spinka, O. Yakir, "Optimal matchings of randomly perturbed lattices",
    Int. Math. Res. Not. IMRN 2026, no. 5 (Crossref: published 9 Mar 2026), DOI 10.1093/imrn/rnag034,
    arXiv:2506.16873. §1 of arXiv v1, displayed statement: "For $\Pi$ given by (1.1) [i.i.d. Gaussian perturbations
    of $\mathbb Z^2$], there exists a translation invariant bijection ${\sf T}:\Pi\to\mathbb Z^2$ so that
    $\mathbb P(\|{\sf T}^{-1}(0)\|\ge r)\le\exp(-cr^4)$, for some constant $c>0$ and all sufficiently large $r$."
    The general form is their Theorem 1.1 ($\mathbb P(\|M(0)\|\ge r)\le h(r)^c$, with $h$ the hole probability).
  - The $\mathcal Z$- and $\mathcal G$-parts remain open. Same paper, §4.2 "Other hyperuniform point processes" (arXiv v1): "We do not know
    whether the logarithmic correction can be removed for the GEF zeros, and it would be interesting to find out."
    On Ginibre: "We are not aware of any results in this direction in the literature."
  - The openness block (`catalog/openness/C1_random_zeros.md`, "P037-Q1 / P067-Q9") gives P067-Q9 as PARTIALLY SOLVED.
    Its `- Status:` line was empty, so `scripts/build_open_status.py` parsed the block as UNCLEAR. It now reads
    "PARTIALLY SOLVED (as a combined entry …)". The yaml value STILL OPEN had been taken from the first sub-bullet
    (P037-Q1 alone).
  - Sheet N063 already lists the $\mathcal S$-part as solved and states what remains. Its header still shows the yaml
    value STILL OPEN.

## 2. N177 — `status_refs[0].label` (author list)
- Old: `A. Czemerinski, A. Mikheyenko, N. Tannas, ..., arXiv:2607.22306 (unrefereed 2026 preprint); claims a solution, with a matching lower bound`
- New: `A. Czemerinski, A. Mikheyenko, N. Tannas, P. Yao, arXiv:2607.22306 (unrefereed 2026 preprint); claims a solution, with a matching lower bound`
- Evidence: arXiv abstract page https://arxiv.org/abs/2607.22306 (v1, 24 Jul 2026), `citation_author` entries: Czemerinski, Alex;
  Mikheyenko, Alexander; Tannas, Noah; Yao, Philip (four authors). Sheet N177 (`\bibitem{CMTY}`) and
  `catalog/openness/F_operators_pde.md` (N177 block, Evidence) already list the four authors. No status change.

## 3. N125, N126, N127, N128, N129, N130 — `source` (page numbers of the English translation)
- Old: `Nazarov, On the theorems of Turán, Amrein-Berthier, and Zygmund, Journal of Mathematical Sciences (New York) 78, no. 2, 117-123 (1996)`
- New: `Nazarov, On the theorems of Turán, Amrein-Berthier, and Zygmund, Journal of Mathematical Sciences (New York) 78, no. 2, 195-198 (1996)`
- Evidence: Crossref record of DOI 10.1007/BF02366034 (https://api.crossref.org/works/10.1007/BF02366034): container
  "Journal of Mathematical Sciences", volume 78, issue 2, page "195-198", issued 1996. Pages 117–123 belong to the Russian
  original, Zap. Nauchn. Sem. POMI 201 (1992), 117–123 (Math-Net.Ru znsl5108; `catalog/papers/P004.md`, "Year, venue").
  The sheets N125, N127, N128, N129, N130 already print 195--198. No status change.
