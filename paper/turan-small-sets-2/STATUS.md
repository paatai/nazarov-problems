Curated by Paata Ivanisvili

# Status — paper/turan-small-sets-2

Status: draft 1, before the paper audits. Hostile audit A of the target has verdicts (all statements valid, no proof changed); the blind reconstruction is running. (22 December 2026, 05:28 PT)

- **Title:** *Turán's lemma with small exceptional sets, II: exceptional sets with small neighbourhoods*. 12 pages, `amsart`, 11 references.
- **Problem:** N234 (Nazarov's page of unsolved problems, problem 6). The question stays **open**; the paper says so in the abstract and in Section 7.
- **Target:** `targets/turan-small-sets-3`.

| File | md5 |
|---|---|
| `main.tex` | 097497b32b5975c1dbdb662133514ea2 |
| `main.pdf` | 08d0d248ab8343269e19f33d851a90dc |

| Source | md5 |
|---|---|
| `targets/turan-small-sets-3/constructor_A.md` (version of 04:34 PT) | b4f4863de040f83fcbaf67657bcb0f4b |
| `targets/turan-small-sets-3/audit_hostile_A.md` (version of 05:12 PT) | b36064bef5c9dec5f3e55cd25556422b |
| `targets/halasz-gap-inequality/AUDIT.md` (lattice inequality, verified) | 9365c0e093969e5d3c033732df051bd5 |
| `targets/halasz-gap-inequality/audit_hostile_A.md` (few intervals, Section 8) | 1635129775322c532422ac2e056b6eba |
| sheet N234, item (vii) (proof of the lattice inequality) | db130a23172ff59ce2bd282745ea934f |
| `paper/turan-small-sets/main.tex` (version 2.1, revision 1; cited as [Iv1]) | 0d0c11ace74842da191b2562fb5d3b04 |

**Build:** three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`; no errors, warnings, undefined references, overfull or underfull boxes; no auxiliary files in the folder. The PDF contains a time stamp, so its md5 changes with every build. The paper relies on no computation; there is no folder `code/`.

## 1. Why a second paper
The first paper has 30 pages and is finished; the new part has its own tool (lattice inequality with holes, random dilation) and its own statements. So it is a separate paper, and `paper/turan-small-sets` is unchanged. Two later additions to the first paper would be useful, with the next revision only: a pointer to this paper in its Sections 1.5 and 12, and the better rate for few intervals (Remark 4.4 here) next to its Proposition 10.3.

## 2. Statements, sources, checks
"Audit A" = hostile audit of the target. "Blind A" = blind reconstruction, still running.

| Paper | Source | Check |
|---|---|---|
| Proposition 1.1 (central version) | Proposition R | audit A valid; blind A running. The converse for all abs(X) <= 1 is written out in the paper |
| Theorem 1.2 (small neighbourhoods) | Theorem C | audit A valid; blind A running. **New form of the factor (N1)** |
| Corollary 1.3 (number theta(E)) | Corollary C2 | audit A valid; blind A running. **New form (N1), (N2)** |
| (1.7), theta(E) and coverings | audit A, Section 5 (O3) | **new (N2)** |
| Corollary 1.4 (m intervals) | Corollary C1 | audit A valid; blind A running. **New form of the factor (N1)** |
| Theorem 1.5, Corollary 1.6 (spread) | Theorem D | audit A valid; blind A running. **New form of the factor, no upper bound on tau (N1)** |
| Theorem 1.7 (counterexamples) | Corollary D1 and Section 5 | audit A valid (with abs(E) not too small); blind A running. **For all n >= n_0 (N3)** |
| Theorems 2.1–2.4 | Halász 1983, Theorem 1; Nazarov 1993, Theorem 1.4; [Iv1], Theorem A; Erdélyi 2017, Theorem 2.1.3 | cited; the statements were compared with the sources (page images of the first two, arXiv version of the last) |
| Lemma 2.5 (sets of measure <= 1/2, very small sets) | (i) Turán–Nazarov; (ii) audit A, Remark S | (ii) **one check only (N4)**; replaces Remark 4.3 of the report |
| Proposition 2.6 (lattice inequality) | sheet N234, (vii); `halasz-gap-inequality`, Theorem 2 | verified there; full proof in the paper |
| Lemma 3.1 (ends) | Lemma 1 of the report | audit A valid |
| Lemma 4.1 (window estimate) | Lemma B | audit A valid; blind A running. Stated for complex exponents, same proof |
| Remark 4.2 (sets in the middle) | sheet N234, (vii)(b) | verified with the factor n; here n^{1/2}, short proof from Lemma 4.1 |
| Proposition 4.3 (local form) | proof of Theorem C; audit A, Section 5 (O2) | (4.2): same proof as Theorem C. **(4.3) new (N1)** |
| Remark 4.4 (few intervals, rate m·abs(E)^{1/2}) | `halasz-gap-inequality/audit_hostile_A.md`, Section 8, improvement 1 | **one check only (N5)**; derived again for this paper |
| Lemma 5.1 (dense spots) | proof of Theorem D | audit A valid; stated as a lemma in the paper |
| Remark 6.1 (the set near a maximum point) | audit A, Section 5 (O2) | **one check only (N6)**; here without the restriction on rho/delta |
| Remark 6.2 | `SKETCH.md` | heuristic, marked as such |
| Section 7.1, example | `halasz-gap-inequality`, Proposition 7 | verified there |

## 3. New in the paper (please check these first)
Every item has a complete proof in the text. (T) means the bound e^{C_0 n} for abs(E) <= 1/2, Lemma 2.5(i).

- **N1. One factor C n^{7/2}.** The report has the factors n^{5/2}(r/delta)^{1/2}, n^{5/2}m^{1/2}, (n/delta)^C and n^{5/2}abs(E)^{-1/2}. The paper has C n^{7/2} in (1.5), (1.6), (1.8) and (1.9). Reason (proof of (4.3)): for abs(E) <= 2/(pi^2 n^2) Lemma 2.5(ii) is enough; for delta < abs(E) the bound (T) is enough; in the remaining case rho/delta < pi^2 n^2/4. The conditions m·abs(E) <= c, tau <= c, abs(E) <= c of the report are replaced by abs(E) <= 1/2, because (T) is enough when they fail. So the consequences for Problem Q follow directly, with eps_n independent of E (required fix F1 of audit A).
- **N2. The number theta(E)** = inf over delta of abs(E_delta)^{1/2} + abs(E)/delta. Corollary 1.3 is Corollary C2 with the infimum over all delta > 0. (1.7) compares theta(E) with coverings by m intervals of total length l.
- **N3. Theorem 1.7** holds for n >= n_0(c_0) and 0 < abs(E) <= kappa(c_0), without the condition n >= kappa^{-1} log(1/abs(E)) (fix F3, O1 of audit A).
- **N4. Lemma 2.5(ii)**: two lines from the Nikolskii inequality on the whole interval, which is also Lemma 2.11 of [Iv1].
- **N5. Remark 4.4**: repeated use of Halász's theorem. The rate for a fixed number of intervals is m·abs(E)^{1/2}, better than Proposition 10.3 of [Iv1] and, for m <= abs(E)^{-1/4}, better than Corollary 1.4.
- **N6. Remark 6.1**: Proposition 4.3 at the maximum point over [r,1-r].
- Also new: the example after (1.7) (sets in G_delta, G compact of measure zero), the remark on finite unions in Section 7.2 (2), the explicit choice of the constants in (6.1).

## 4. Corrections of the checks that are in the draft
Audit A: F1 (N1), F2 (paragraph after Theorem 1.7 and problem (1) in Section 7.2: for quadratic and Cantor-type frequency sets only abs(E) = o((n/Lambda)^{1/2}) is covered), F3 (N3), F4 (Proposition 1.1 is proved for abs(X) <= 1, the large sets by (T)), recommended explanation of the number of lattice points (Section 1.4), O1–O3 and Remark S. Blind A: not available yet. See `REVISIONS.md`.

## 5. Checks of the writer
All proofs were derived again after writing. Proposition 2.6 was tested with 60 digits for 300 random configurations (n <= 6, real, imaginary, complex and clustered exponents, random holes): no violation. (1.7) and the bound theta(E) <= 3(m·abs(E))^{1/3} in the proof of Corollary 1.4 were tested for 400 random unions of up to 200 intervals: no violation (largest quotient 2.52). Bibliographic data: Crossref and arXiv.
