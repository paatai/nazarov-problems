# Paper audit 2: factory-moments (`paper/factory-moments/main.tex`, `main.pdf`)

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Version audited: `main.tex` md5 `d7664c69673134439cd2e4ec64d5e8df` (788 lines), `main.pdf` md5
`486e39e7a9869f47c0602cbccaa877f8` (18 pages). Both checksums verified at the start of the audit.
Scratch code: `paper/factory-moments/code_audit2/`.

**Verdict: (in progress)**

## Progress log
- Read `targets/ROLES.md` (writing rule), `STATUS.md`, the whole paper.
- Compile, metadata, literature checks done (sections A, B below).
- Hand re-derivation of Sec. 2-5 and 7 done (no error found so far; section C to be written). Own numerics in progress.
- [Oc] quote checked verbatim against saved copies of the notes ("This version of the document is dated
  2026-12-05"). All five DOIs resolve (Crossref) to the cited title, journal, volume, issue and pages.
- Section 6 of the paper vs the shipped outputs in `code/`: every number quoted (1.134, 0.142, 1.018; margins
  0.079-0.608 and c_0 thresholds; c = 4, 4, 2 and 1; 79 and 640-1430; 5.333, 4.267, 4.000, 5.392; 0.0173,
  0.0050, 0.0023, 0.087, 0.075; smooth control 0) matches the output files; script parameters (40 random
  polynomials of degree 2-9, 1500 grid points, the smooth control function, w and xi values) match the text.

## A. Build, metadata, author line, acknowledgment

- Fresh copy of `main.tex` in `/tmp/audit2_compile/`, four `pdflatex` passes, all exit 0. The log contains no
  `Warning`, no `Overfull`/`Underfull` box, no undefined reference or citation (the only match of "warning" is the
  package banner line of `infwarerr`).
- The rebuilt PDF has 18 pages and the same byte size (480932) as the shipped `main.pdf`; `pdftotext -layout` of
  the two files is identical. The md5 differs only through the creation date. This matches STATUS.md (18 pages,
  no warnings, four passes).
- `pdfinfo`: Title = the paper title; Author = `Curated by Paata Ivanisvili`; Creator and Producer empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 47) and `pdfauthor={Curated by Paata Ivanisvili}`
  (l. 6): as required by the writing rule; no affiliation, address or e-mail.
- Acknowledgment (l. 752): exactly the required sentence, and it is the only place in `main.tex` where the two
  names in it occur (checked by search; see section E for the full name scan).

## B. Literature, quotation, credit

- **HNP question, verbatim.** Compared with the arXiv v3 source (`data/src/P047/smooth.tex`, l. 1831-1837): the
  quote in Sec. 1 is verbatim, including the duplicated "that that" of the original and the parenthetical
  identity. Location: Section 7 "Further questions and remarks" (the last section), last paragraph, p. 28 of the
  v3 PDF (checked with `pdftotext`, page 28). The reading of the identity (off by one power; (1.1) via Tonelli)
  is correct.
- **HNP result numbers** (v3 PDF): Definition 2 and Result 3 on p. 3; (ii'), rounding with the added gap
  2^{1-n} on p. 4; Theorem 8 and Lemma 9 on p. 6; Result 11 (= Lorentz, Theorem 3) on p. 7; Theorem 13 on
  p. 9; display (47) is the barrier theta_alpha n^{-alpha} + (x(1-x)/n)^{alpha/2} (Step 5, p. 21). All as cited.
- **[NP]** (`/tmp/fm/np.txt`): Proposition 22 (open S in (0,1), finite k-th moment with uniformly decreasing
  moment tails => C^k(S)), Proposition 23 (sup over a closed I of E_p N finite => Lipschitz on I), Question 3
  (uniformly bounded k-th moment iff k continuous derivatives): paraphrased accurately in Sec. 1 and Remark 5.3.
  Their model uses p-tosses only: correct.
- **[Ta] = arXiv:2610.38964v1 (28 Oct 2026)**, read in `/tmp/fm/taylor.txt`.
  - Theorem 1.1: for continuous f with values in (0,1) and q > 0, some enterprise has
    sup_p P_p(N > n) = O((1+n)^{-q}) iff E_k(f) = O(k^{-2q}); attained by an oblivious enterprise; for q > 1
    sup_p E_p N < infinity. The query count N counts rolls only; fair flips are not counted (p. 2). The paper
    states all this correctly (Sec. 1 Context, Novelty).
  - Proposition 4.3 (necessity) holds for arbitrary adaptive enterprises and [0,1]-valued targets (proof of
    Theorem 1.1, p. 10): the transfer to HNP factories (number of p-tosses = N) and the landscape (1.6) are
    correct.
  - Section 3: Lemma 3.1 (Bernstein inversion, constant C_m >= 2), Lemma 3.2 (mixing; branch j with probability
    2 gamma_j, budget n_j), Proposition 3.3 with alpha_j = C 4^{-qj}, gamma_j = 2(alpha_j + alpha_{j-1}),
    budgets L 4^j, L >= 2 C_m. Remark 3.1 of the paper (substitute alpha_j := E_{2^j}(f); branch j with
    probability 4(E_{2^j} + E_{2^{j-1}}) = 2 gamma_j and budget L 4^j; law of N independent of p; the displayed
    moment bound) matches exactly. Taylor states no alpha-th moment result under a Besov-type hypothesis, so
    "routine consequence of the mixture construction" (not "a theorem of Taylor") is the accurate credit.
  - The HNP-counting transfer in Remark 3.1 (branch digits needed with probability O((1+t) 2^{-t}), geometric
    fair tosses for the output coin) is correct: I re-derived it (the boundary points b_j with tail mass
    > 2^{-t} number O(1+t) because the tail mass is o(4^{-j alpha}); each lies in one dyadic interval of length
    2^{-t}; the rest lie in the last interval). The paper calls it a sketch inside a remark; Theorem A has a
    full independent proof. Acceptable.
- **[BF]** (companion paper, compiled PDF of `paper/bernoulli-factory/`): Lemma 2.1 (hypergeometric elevation,
  mean), Lemma 2.2 (a)-(c), Lemma 2.3 (binomial and hypergeometric moments), Proposition 2.4 (fair-coin Result
  3, both directions, on a set S), Definition 5.1 / Lemma 5.2 ((R), (Loc), (Lambda), n >= max{q, 2q-2}, q = 1
  gives B_n), (6.1) and Lemma 6.1 (theta >= theta_0(alpha) >= 1, gamma = (2^{alpha/2}-1)/2, valid for every
  alpha > 0), Lemmas 7.2 and 7.3 (filling, rounding with + 2^{1-n}), Theorem 1.1 (integer order, Zygmund): all
  numbers and statements as used in the paper.
