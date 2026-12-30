Curated by Paata Ivanisvili

# INTEGRATION of `targets/large-components-flips` (problem N091), 30 December 2026, 01:21 PT

Base: branch `cursor/nazarov-48h-hunt-3ca5`; the sheet N091 is the same file at 288ab1c94 and f1def0bcc. Paths as in the repository. **N091 stays "partial"; no count changes.**

## What is settled now, and what is open
N_R = number of nodal components of f_n of diameter at least R/n. Proved without a hypothesis, for all n ≥ 1 and 1 ≤ R ≤ cn: c n² R^(−C) ≤ 𝔼N_R ≤ C n² R^(−1−c).
1. *Open: the exponent.* Conjecture: 𝔼N_R = n² R^(−2+o(1)). Known: the exponent of R lies between −C and −1−c, C large, c small, both not explicit.
2. *Open: growth for every α.* For R ≥ n^(2/C), that is, α not close to 1, the lower bound is at most 1. There only one or two components with probability close to 1 and many arcs are known (item (6)).
3. *Open: one dyadic window* [n^(−α), 2n^(−α)], for every α < 1. Known for windows [R/n, R^(C_*)/n], α close to 1.

So the question of the sheet (the order, or the exponent γ(α)) is not answered.

## (a) problems.yaml
`yaml_changes.yaml`: complete new `our_status`, `short_title`, `status_refs` (one entry more: Nazarov–Sodin 2020) for N091; `recorded`, `recorded_commit` are placeholders. `papers` does not change.

## (b) catalog/openness/C2_nodal.md, block P067-Q18, new line
- 2026-12-30, 01:21 PT: status unchanged (STILL OPEN). Power bounds from both sides at all scales (this project; sheet N091, items (9), (10); `targets/large-components-flips/AUDIT.md`; hostile audit and blind reconstruction passed): for the number $N_R$ of nodal components of diameter at least $R/n$ we have $cn^2R^{-C}\le\mathbb EN_R\le Cn^2R^{-1-c}$ for $1\le R\le cn$, without a hypothesis and without the upper bound for $\pi_4$. Open: the exponent of $R$ (conjecturally $-2+o(1)$); growth for $\alpha$ not close to $1$; single dyadic windows.

## (c) catalog/recheck/LOG.md, one entry
- 2026-12-30, 01:21 PT: **N091 stays partial: power bounds from both sides at all scales.** No label and no count changed.
  *New:* c·n²R^(−C) ≤ 𝔼N_R ≤ C·n²R^(−1−c) for 1 ≤ R ≤ cn; 𝔼N_R ≥ c·n²(π₄(4R)/R)^C − C. The growth for α close to 1 no longer needs the upper bound for four arms (N096).
  *Checks:* `targets/large-components-flips`: hostile audit VALID with two short fixes in Theorem C (`errata.md`), blind reconstruction PROVED at level 1 with other proofs.
  *Credit added:* F. Nazarov, M. Sodin 2020 (scheme of the proof). *Open part rewritten:* the exponent between −C and −1−c; α not close to 1; dyadic windows.
  *Paper:* `nodal-four-arms-projective`, version 2.0 (20 pages, draft; new main theorem; version 1.0 was not audited).

## (d) PROGRESS.md, section "Fourth run", one line
- 2026-12-30 01:21 PT — **N091 (stays partial): the number of large nodal components is bounded by powers from both sides at all scales.** For random spherical harmonics of degree n the mean number of nodal components of diameter at least R/n lies between c·n²·R^(−C) and C·n²·R^(−1−c) for 1 ≤ R ≤ cn, without a hypothesis; percolation predicts n²·R^(−2+o(1)). The lower bound follows from a lower bound for the probability that a saddle with the value 0 has four long arms: the signs of a few critical values are changed, and a large nodal domain is cut off (scheme of Nazarov and Sodin, 2020). Open: the exponent, and growth for diameters n^(−α) with α not close to 1. Hostile audit and blind reconstruction VALID. `targets/large-components-flips/AUDIT.md`. Paper `nodal-four-arms-projective`, version 2.0 (20 pages), draft. The counts do not change.

## (e) STATE.md, line "FOURTH RUN": exact replacement
Old: `` `targets/nodal-large-components-uncond` (N091): for α < 1 close to 1 the mean number of nodal components of diameter at least n^(−α) is at least n^(2−C(1−α)), without a hypothesis; the order is open. ``
New: `` `targets/nodal-large-components-uncond` and `targets/large-components-flips` (N091): the mean number of nodal components of diameter at least R/n lies between c·n²·R^(−C) and C·n²·R^(−1−c) for 1 ≤ R ≤ cn, without a hypothesis; so it tends to infinity for diameters n^(−α) with α < 1 close to 1; the exponent of R and growth for the other α are open. ``
In the same line, list of drafts: `nodal-four-arms-projective` (N091) → `nodal-four-arms-projective` (N091, version 2.0).

## (f) Files
| File | State | md5 |
|---|---|---|
| `problems/N091-mean-number-of-large-nodal-components-diameter-n/problem.tex`, `problem.pdf` (11 pp.) | changed; base ca26e6a0616385a6bf04e565028ab95e | 8b1fc0b4e4107a6d9b782ff9a612b47d |
| `paper/nodal-four-arms-projective/main.tex`, `main.pdf` (20 pp.), `STATUS.md`, `REVISIONS.md` | version 2.0, DRAFT; replaces version 1.0 (c6439dc44750b40ff77040bb3ec8cd15) | ff48eb6845d20b4af2fb1a712634a01a |
| `targets/large-components-flips/` | new folder: AUDIT.md, INTEGRATION.md (copy of this file), constructor_S.md, errata.md, blind_statements_S.md, audit_hostile_S.md, blind_reconstruction_S.md, code_audit/ | AUDIT.md dcdc0c11b97b13374437b2c943912fca |
| `targets/nodal-large-components-uncond/AUDIT.md` | changed: paragraphs "Version" and "Paper", file table, one note | 2c9d2cab41e0e8e248ab3a87fda6fc5a |
| `yaml_changes.yaml` | entry of part (a) | 64e86f82f8358bdf1e2d0897e093ef44 |

N225, N093, N096: not changed. They refer only to items (1), (2), (7) of the sheet N091. The papers `nodal-four-arms` and `large-nodal-components-lower` quote `nodal-four-arms-projective` without theorem numbers; their sentences stay true.

## (g) Deviations and open points
1. **Section 7 of the paper is not one of the two audited proofs of Theorem C.** It is a shorter version by the integrator, built from both. New: critical points with |f| ≤ s^1.12 are put into the bad set, so that no critical value changes its sign near a good face except at its corners. The integrator checked it twice; a paper auditor should read it first. The results on the sheet do not depend on it: they have the hostile audit and the blind reconstruction.
2. The bound of Corollary A for the random plane wave (Theorem 1.1(b) of the paper) is only in the paper. The sheet mentions it as a content of the draft, not as a verified item.
3. Corollary A was not among the statements for the blind reader; the hostile auditor checked it. It is a short consequence of verified results.
4. The notes in `targets/large-components-flips/old/` and `other_reader_*.md` of the exchange folder are not copied; no proof needs them (errata, F5). The heuristics in Section 6 of the constructor's text are not used.
5. The paper needs two independent paper audits (version 1.0 was not audited, so nothing is lost).
6. The note of the records of 01:20 PT is carried out: `targets/nodal-large-components-uncond/AUDIT.md` names the audited version (9925eb8b…) and says that it is not preserved. The paper does not rest on this difference: Sections 2 to 6 were written from the present text and the blind reconstruction.
