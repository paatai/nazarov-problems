Curated by Paata Ivanisvili

# Status — paper/distributional-uncertainty-tail

Status: draft 1, before the paper audits (22 December 2026, 05:18 PT)

- Title: *Sharp constants in one-sided uncertainty principles*; 10 pages, 9 references.
- Problem N130 (question (a) of the sheet with one condition in distribution). The results for exceptional sets on the whole line and for intervals concern N134.
- Target: `targets/distributional-uncertainty-2`.

| File | md5 |
|---|---|
| `main.tex` | 12df677e896e23afa67562e8f088fed3 |
| `main.pdf` | 561c0c003120677dc573b3c0f847d09b |

| Source | md5 |
|---|---|
| `constructor_A.md` (with errata) | c81308be20631bb5d9bf5650b43e5a10 |
| `audit_hostile_A.md` | 3b2671cf16ba7ed946d5246efdc9b310 |
| `blind_reconstruction_A.md` | 005260eec1d61c280cb44bf6cc033940 |

## 1. Why a separate paper
The older paper `paper/one-sided-morgan-distribution` (final, 20 pages) is about the Morgan form (b) of the question: decay at all scales, proof in a sector. The new result is about form (a): one sequence of scales, other constants, other examples. It would not fit into the title or the structure of the older paper. The older paper needs only small corrections (Section 6).

## 2. What is verified, and what is new in this paper
Verified = on the sheet N130, both checks of the target passed. **New** = only the writer's proof so far. The paper audits have to check every new item line by line. Every item has a complete proof in the paper.

| Statement in the paper | State |
|---|---|
| Critical constant 4π² for α_f(a)+σ_f(b), τ_f(a)+β_f(b), τ_f(a)+σ_f(b): every C > 4π² admissible, no C < 4π² | verified |
| Admissible constants of question (a) are at least 4π² (Corollary 4(iv), first part) | verified |
| Localized sets (Corollary 5) with constant > 4π²L | verified |
| Theorem 1, (1.3), with the term K(a+b); in particular **C = 4π² itself is admissible** (open on the sheet) | **new** |
| Theorem 2, (1.5), with the term K_k(a_k+b_k) for K_k → ∞ slowly. Verified is the weaker form with constants C < 4π², also along prescribed sequences | **new** |
| Theorem 1, (1.4), and Theorem 2, (1.6): exceptional sets on the whole line, critical constant π². Without the second-order terms: proved in Section 6 of `audit_hostile_A.md`, no second check. With them | **new** |
| Theorem 3: f small off an interval, f̂ in distribution on ℝ₋, critical constant π² | **new** (not in any earlier file) |
| Corollary 4(ii), (iii), (iv) second part | **new** (follow from the above) |

If the auditors reject Theorem 3, Section 5 can be removed without changes elsewhere, except in the abstract, Corollary 4(iii) and Sections 1.4 and 1.5.

## 3. Proofs, compared with the sources
- Upper bound: Jensen's inequality and harmonic measure as in both sources, stated once for general sets (Lemma 2.1). New is Lemma 2.2(ii), which uses the hypothesis for two pairs of scales at the same time. It gives the borderline constants without further work.
- Sharpness: one construction replaces both proofs of the sources (outer function with a translation; Mellin transform). It is the outer function of the target, with a frequency cut at −β before the multiplication. It works for all large a and b, and for both problems at once.
- Theorem 3: log|φ| for a band-limited φ is estimated along a random walk with unimodal steps; a measure-preserving contraction of the exceptional set increases the estimate.

## 4. Points that a referee should check first
1. Lemma 2.2(ii): the passage k → ∞ for fixed i, and ω_z(G_k) → 0 along the bad subsequence.
2. (3.1): signs for x < 0, and the uniformity in b_k/a_k (no assumption on this quotient).
3. Section 3.2: the claim for two points, uniform in θ_k = b_k/a_k²; the conclusion that f has bounded support.
4. Proposition 4.1: f = QΓ₁, the support of its Fourier transform, and the size of β (this is the second-order term).
5. Lemma 5.2, Step 2: the map κ and the direction of both inequalities in (5.3).
6. Lemma 5.2, Step 3: inequality (5.4) and the limit c → 0 for fixed δ.
7. Section 1.3: the statement with the critical constant 2π for decay at all scales (derived from Theorem M of the older paper with p = 2).
8. The quotations from the 1993 paper (English version of 1992, Sections 2.2–2.4).

## 5. Checks made by the writer
- All proofs were read again line by line after the last change.
- `code/` (evidence only, not mentioned in the paper): `check_basic_estimate.py` (Lemma 2.2(i)), `check_harmonic_measure.py` (Lemma 3.1, 60000 random sets), `check_construction.py` (Proposition 4.1), `check_random_walk.py` ((5.3) for two sets with gaps, and the limit c → 0), `check_band_limited.py` (Lemma 5.2 for the extremal band-limited functions, by linear programming; about two minutes), each with its output. No contradiction.
- Literature: searches of the audit (seven web searches) and of the reconstruction, repeated on 22 December 2026 with two web searches and four arXiv listings for the refined statements. Nothing found. The citation index was not available (daily quota); citations of the 1993 paper were checked on 6 December 2026.
- Sources: Rudin, Theorem 19.2, was compared with the text of the book. Of Garnett, Chapter II, only the table of contents was accessible (Section 4 is on the integrability of log|f|); (2.1) and the product rule are standard. Bibliographic data: Crossref and arXiv; the data of Morgan's paper are those of the older paper.
- Build: three runs of pdflatex, no errors, no warnings, no overfull or underfull boxes; auxiliary files removed.

## 6. Changes elsewhere, only after the paper audits
**Sheet N130**, item (i): the constant C = 4π² is admissible; second-order terms; "Still open" without "the value C = 4π² itself".

**Sheet N134**: line 71 ("constant is larger than π": now at least π²), item (1) in line 72 (C > 48 log 2: now C ≥ π², best possible), line 191 ("the best constant in (1), which lies in [π,32]": now π²), and the constant for one interval (now π²).

**`paper/one-sided-morgan-distribution/main.tex`** (all statements stay true):
- line 55 (abstract) and line 155: "every admissible constant exceeds 2π": now at least 4π²;
- line 666: "We only know C > 2π": now C ≥ 4π²; with one tail condition the critical constant is 4π².

**`paper/semi-one-sided/main.tex`**:
- line 128 ("lies between π and 32") and line 438 ("lies in [π,32]. We do not know its value"): the value is π²;
- line 967 (open question on the best constants in Theorem A and in Theorem F for q = 1): both are π²; for Theorem F with q = 1 it is not known whether C = π² itself is admissible;
- line 109 (constants for Problem Q larger than π): at least π².
