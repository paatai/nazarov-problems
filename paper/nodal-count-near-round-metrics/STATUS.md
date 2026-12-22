Curated by Paata Ivanisvili

# STATUS — paper/nodal-count-near-round-metrics

Status: DRAFT 1, waits for two paper audits

- Title: *Eigenfunctions with few nodal domains for generic metrics close to the round sphere*. 25 pages, 36 references, `amsart`. Draft 1 written 22 December 2026, 05:16–06:04 PT.
- Problem N092 (Nazarov and Sodin, ICM 2010, Section 6.5), recorded as disproved for individual eigenfunctions. Target `targets/nodal-count-perturbed-metrics`: hostile audit A and blind reconstruction A, both positive (`AUDIT.md`).
- Companion paper: `paper/nodal-count-small-potentials` ("[Iv]" below; potentials in place of metrics). Its version 1.1 has dated notes that point to this paper.
- The sheet N092 does not link this paper yet; that waits for the final version.

| File | md5 |
|---|---|
| `main.tex` | a77b6c234999fbcabdb24e6df5b2b2c0 |
| `main.pdf` (25 pages) | 1d52507bc8a99e9e3fa15b41c830f26f |
| `code/near_round_metric.py` | 9d8c3a520515b001147872ec9c302d25 |
| `code/output.txt` | 36392378b5b51ca68eaa7eb9af3df9bd |
| source C: `constructor_A.md` (with the errata) | 047dcf55f565c494e24f02ceaf5fcb28 |
| source H: `audit_hostile_A.md` | 8d9954f3bcba79ccb166ad579eb0c533 |
| source B: `blind_reconstruction_A.md` | 801964876d0ee796274cfabb928de1a3 |
| [Iv]: `paper/nodal-count-small-potentials/main.tex` (version 1.1) | 1587a6b2e9f5d54b7e6596d2380a5f2d |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

## Statements: source, checks, printed proof

"Both" = hostile audit and blind reconstruction.

| Paper | Source | Statement checked by | Printed proof |
|---|---|---|---|
| Theorem 1 (almost every ε) | C Theorem 1 | both | Section 9.2, with the polynomials b_p of C 9.2 |
| Theorem 2 (open set; residual subset) | C Theorem 2 | both | Section 9.2; part (b) as in B Section 9 |
| Corollary 3 (the expected law is false) | C Corollary 6 | hostile audit; short consequence of Theorems 1, 2 | C |
| Corollary 4 (random metrics) | C Corollary 7, Gaussian case only | hostile audit; short consequence of Theorem 2(a) | C; measurability by Lemma 8.1 |
| Theorem 5 (degree four) | C Theorem 3 | both | C 9.3; uses [Iv, Lemmas 8.1(b), 8.5, 8.6] (B has another proof with explicit formulas) |
| Theorem 6 (pairs of tori) | C Theorem 5 | both | B 7.3, 7.4; general form: Proposition 6.3 |
| Theorem 7 (criterion) | C Theorem 4 | hostile audit; B proves its own criterion of the same kind (Theorem A) | see the next lines |
| Lemma 3.1 | C Lemma 4.1, B 4.1 | both | B, without the symmetry under time reversal, which is not needed |
| Lemma 3.2 | B 4.2 | B; read again by H for the record | B (C has another argument, C Lemma 4.4) |
| Lemmas 3.3, 3.4 | C Lemma 4.2, (C5) | both | C |
| Proposition 4.1 | B Proposition 1; C Proposition 4.6 | both, in two forms | B; the period 2π/m by comparison of mean actions (C 3.0(b)) |
| Proposition 4.2, Lemma 4.3 | B Lemma 2, Corollary 3; C Lemmas 3.2, 3.3, (C3), (C4) | both, in two forms | B with other exponents, because the small divisor estimate (Lemma 2.1) is proved in the paper |
| Lemma 4.4 | C (C5), (C7); B 4.5, 8.1 | both | both |
| Proposition 5.1 | C Fact F; H Section 2 | H (smooth case) | **written for the paper**: gluing with numbers κ(h), no Maslov indices |
| Proposition 5.2, Lemma 5.3 | C Proposition 5.1, Lemma 5.2; B Proposition 4 | both, in two forms | **combination**: one operator for all tori (C), change of t of size h as a term of first order (B) |
| Lemmas 6.1, 6.2, Section 6.1 | B Section 7 | B; read again by H for the record | B, **with one parameter h = 1/R_n for every energy window and dilated tori sT**; separation h⁵, quasimode error h⁷ |
| Lemma 7.1 | C Lemma 8.1; [Iv, Lemma 7.1] | both | for wave vectors of any length |
| Lemma 7.2 | B 8.4 | B | complete proof added; it gives C₀ = 2 |
| Lemma 7.3 | C Proposition 8.2, Lemma 8.3 | hostile audit; B 8.2 has another form, with a rate | C |
| Proposition 7.4 | B 8.4; C Proposition 8.4 | both, in two forms | B, which is simpler |
| Lemma 8.1 | B Section 9 | B; read again by H | B |
| Lemma 9.1 | [Iv, Lemmas 2.1, 8.2, 8.3] | paper audits of [Iv] | repeated |
| Remark 10.1 (potentials) | C Remark 2 | hostile audit only | short reason |
| Remark 10.2 | C Section 10 | – | corrected: see "Deviations", 3 |
| Remark 10.3 (Liouville metrics) | C Remark 1 | hostile audit only | complete proof; the sentences on ellipsoids are new |
| Remark 10.4 (numerics) | new computation | – | program and output in `code/`; evidence only |

## Fixes of the hostile audit
F1: [HS] is cited with Theorem 2.4 and Propositions 2.1, 2.2. F2: Asch–Knauf, Shnirelman, Lazutkin, Thomas–Wassell are credited in Section 1.5; the counting argument is not claimed as new. F3: the unrefereed manuscript on ellipsoids is mentioned; its proof was not checked. F4: the word "explicit" is not used for f.

## Deviations from the reports
1. Theorem 2(b) is stated with "residual subset" in place of "dense G_δ subset", because δ is a number in the paper.
2. The separation of the quasi-eigenvalues is that of B (all of them, for almost every t), not that of C (most of them). C Section 6 is not used.
3. C and an earlier version of the sheet said that "almost all" great circles have to meet the level set in four points. This can never hold for almost all circles ([Iv, Remark 9.3]). The paper says "except for a set of small area". The two sentences on the sheet N092 were corrected at 05:53 PT (`problem.tex` md5 c8dc7ddba080720a74dea01d245b4605).
4. References added to those of the audit: Berry 1977, Percival 1973 (abstracts and Berry's Section 3 read), Arnold 1963 (named in C).

## What a referee should check first
1. Proposition 5.1, Steps 2 and 3 (gluing of the local operators; κ depends on h in an arbitrary way, which is harmless because each energy window uses one value of h).
2. Proposition 4.2 (comparison of two tori), Step 2 (‖Y − Δ‖ ≤ C|Δ|^{3/2}) and Step 4 (means of f).
3. Proposition 5.2: the transport equation (5.6), μ₁, and the remark that finitely many derivatives of the tori are enough, so that the number k in Section 4.1 is absolute.
4. Lemma 6.1, Case 2, and the count in Lemma 6.2(b).
5. Lemma 3.2 (means of f from the derivative of the normal form with respect to ε).
6. Section 9.2 (choice of ρ, γ₀, p; condition (H2)) and Section 9.5 (use of [Iv]).
7. Theorem A against Salamon's Theorem 2 (numbers of derivatives, form of (2.3)).

Drafting rules used: `RULES_WRITER3.md`. No git command that writes was run.
