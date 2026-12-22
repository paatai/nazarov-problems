Curated by Paata Ivanisvili

# Status — paper/turan-small-sets-2

Status: draft 1, before the paper audits. Both checks of the target are finished and positive. (06:31 PT, 22 December 2026)

- **Title:** *Turán's lemma with small exceptional sets, II: exceptional sets with small neighbourhoods*. 12 pages, `amsart`, 11 references.
- **Problem:** N234 (Nazarov's page of unsolved problems, problem 6). The question stays **open**; the paper says so in the abstract and in Section 7.
- **Target:** `targets/turan-small-sets-3`. Hostile audit A: all statements valid, no proof changed. Blind reconstruction A: all statements valid, no correction of the statements.

| File | md5 |
|---|---|
| `main.tex` | 53eac7ab527e50b016cfce41ee4a9eb7 |
| `main.pdf` | 91855bc1b20981731b6b273c1d8e7f53 |

| Source | md5 |
|---|---|
| `targets/turan-small-sets-3/constructor_A.md` (04:34 PT) | b4f4863de040f83fcbaf67657bcb0f4b |
| `targets/turan-small-sets-3/audit_hostile_A.md` (05:12 PT) | b36064bef5c9dec5f3e55cd25556422b |
| `targets/turan-small-sets-3/blind_reconstruction_A.md` (06:18 PT) | c2179bda3004d8f10ef5c77f3799054c |
| `targets/halasz-gap-inequality/AUDIT.md` (lattice inequality, verified) | 9365c0e093969e5d3c033732df051bd5 |
| `targets/halasz-gap-inequality/audit_hostile_A.md` (few intervals, Section 8) | 1635129775322c532422ac2e056b6eba |
| sheet N234, item (vii) (proof of the lattice inequality) | db130a23172ff59ce2bd282745ea934f |
| `paper/turan-small-sets/main.tex` (version 2.1, revision 1; cited as [Iv1]) | 0d0c11ace74842da191b2562fb5d3b04 |

**Build:** three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`; no errors, warnings, undefined references, overfull or underfull boxes; no auxiliary files in the folder. The PDF contains a time stamp, so its md5 changes with every build. The paper relies on no computation; there is no folder `code/`.

## 1. Why a second paper
The first paper has 30 pages and is finished. The new part has its own tool (lattice inequality with holes, random dilation) and its own statements. So it is a separate paper, and `paper/turan-small-sets` is unchanged. With the next revision of the first paper, two additions would be useful: a pointer to this paper in its Sections 1.5 and 12, and the better rate for few intervals (Remark 4.5 here) next to its Proposition 10.3.

## 2. Statements, sources, checks
"Audit A" and "Blind A" are the two checks of the target. "New form" means that the paper states more than the target; every new form has a complete proof in the paper.

| Paper | Source | Check |
|---|---|---|
| Proposition 1.1 (central version) | Proposition R | Audit A and Blind A valid; the converse is written out for all X (Audit A: correct) |
| Theorem 1.2 (small neighbourhoods) | Theorem C | Audit A and Blind A valid. New form of the factor (N1) |
| Corollary 1.3 (the number θ(E)) | Corollary C2 | Audit A and Blind A valid. New form (N1, N2) |
| (1.7), θ(E) and coverings | Audit A, Section 5, O3 | new (N2) |
| Corollary 1.4 (unions of m intervals) | Corollary C1 | Audit A and Blind A valid. New form of the factor (N1) |
| Theorem 1.5, Corollary 1.6 (spread) | Theorem D | Audit A and Blind A valid, with two different proofs. The paper has the proof of Blind A (N7). New form of the factor, no condition on τ (N1) |
| Remark 5.1 (better exponents 1/4 and 1/6) | Blind A, Section 5 | proved by Blind A only; same proof as Theorem 1.5 (N7) |
| Theorem 1.7 (a) | Corollary D1 | Audit A and Blind A valid. New form for all n ≥ n₀ (N3) |
| Theorem 1.7 (b), (c) | Section 5 of the report | Audit A valid; not in the blind statements. New form for all n ≥ n₀ (N3) |
| Theorems 2.1–2.4 | Halász 1983, Theorem 1; Nazarov 1993, Theorem 1.4; [Iv1], Theorem A; Erdélyi 2017, Theorem 2.1.3 | cited; the statements were compared with the sources (page images of the first two, arXiv version of the last) |
| Lemma 2.5 | (i) Turán–Nazarov; (ii) Audit A, Remark S | (ii) one check only (N4); it replaces Remark 4.3 of the report |
| Proposition 2.6 (lattice inequality) | sheet N234, (vii); `halasz-gap-inequality`, Theorem 2 | verified there; full proof in the paper |
| Lemma 3.1 (ends) | Lemma 1 of the report | Audit A valid; Blind A has another proof of a similar bound (not used) |
| Lemma 4.1 (number of holes) | Blind A, Section 3.1 (ii) | Blind A; simpler than the count in the report, which Audit A checked |
| Lemma 4.2 (window estimate) | Lemma B | Audit A valid. Simplified: neighbourhood of width εw in place of 2εw, N ≥ 8n in place of 16n; complex exponents (N8) |
| Remark 4.3 (sets in the middle) | sheet N234, (vii)(b) | verified with the factor n; here n^(1/2), short proof from Lemma 4.2 |
| Proposition 4.4 (local form) | proof of Theorem C; Audit A, O2 | (4.2): proof of Theorem C. (4.3) new (N1) |
| Remark 4.5 (few intervals, rate m|E|^(1/2)) | `halasz-gap-inequality/audit_hostile_A.md`, Section 8, improvement 1 | one check only (N5); derived again for this paper |
| Lemma 6.1 (dense spots) | proof of Theorem D in the report | Audit A valid |
| Remark 6.2 (the set near a maximum point) | Audit A, O2 | one check only (N6); here without the restriction on ρ/δ |
| Remark 6.3 | `SKETCH.md` | heuristic, marked as such, not used |
| Section 7.1, example | `halasz-gap-inequality`, Proposition 7 | verified there |

## 3. What is new in the paper (please check these first)
- **N1. One factor C n^(7/2).** The report has the factors n^(5/2)(r/δ)^(1/2), n^(5/2)m^(1/2), (n/δ)^C and n^(5/2)|E|^(-1/2), and conditions m|E| ≤ c, |E| ≤ c, τ ≤ c. The paper has C n^(7/2) in (1.5), (1.6), (1.8), (1.9), and only |E| ≤ 1/2. Reason: for |E| ≤ 2/(π²n²) Lemma 2.5(ii) is enough; if δ < |E|, or if one of the conditions fails, the bound e^(C₀n) of Lemma 2.5(i) is enough; in the remaining case the old factors are at most powers of n. So the consequences for Problem Q follow directly, with ε_n independent of E (required fix F1 of Audit A). See the proofs of (4.3), Corollary 1.3, Corollary 1.4 and Section 5.
- **N2. The number θ(E)**: Corollary C2 with the infimum over all δ > 0, and the comparison (1.7) with coverings by m intervals of total length ℓ.
- **N3. Theorem 1.7** for n ≥ n₀(c₀) and 0 < |E| ≤ κ(c₀), without the condition n ≥ κ^(-1)log(1/|E|) (fix F3 and O1 of Audit A). Explicit choice of the constants in (6.2).
- **N4. Lemma 2.5(ii)**: two lines from the Nikolskii inequality on the whole interval, which is also Lemma 2.11 of [Iv1].
- **N5. Remark 4.5**: repeated use of Halász's theorem. For a fixed number of intervals the rate m|E|^(1/2) is better than Proposition 10.3 of [Iv1] and, for m ≤ |E|^(-1/4), better than Corollary 1.4.
- **N6. Remark 6.2**: Proposition 4.4 at the maximum point over [r, 1−r].
- **N7. Section 5** follows the proof of Blind A (local bound on two short intervals that contain the outermost lattice points). The constants were computed again with σ in [3/4, 1], N ≥ 8n and v ≤ 1/16. It is shorter than the proof in the report and gives the exponents of Remark 5.1. The theorem states the exponents that both checks proved.
- **N8. Lemma 4.2**: a hole with index k > N−8n+2 lies within εw of s ± wσ, so the neighbourhood of width εw is enough.
- Also new: the example after (1.7) (sets in G_δ, G compact of measure zero), the locality remark after Corollary 1.4 (from the sheet, Section "Previous results"), the remark on finite unions in Section 7.2 (2).

## 4. Checks of the writer
All proofs were derived again after writing. Proposition 2.6 was tested with 60 digits for 300 random configurations (n ≤ 6, real, imaginary, complex and clustered exponents, random holes): no violation. (1.7) and θ(E) ≤ 3(m|E|)^(1/3) were tested for 400 random unions of up to 200 intervals: no violation (largest quotient 2.52). Bibliographic data: Crossref and arXiv; the statements of Borwein–Erdélyi (Theorem 2.1) and Erdélyi (Theorem 2.3 of the arXiv version) were read in the sources.
