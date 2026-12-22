Curated by Paata Ivanisvili

# STATUS — paper/radial-multipliers-decoupling

**Status: draft 1, before the paper audits** (03:30 PT, Tuesday 22 December 2026).

- Title: "Radial Fourier multipliers, cone multipliers and endpoint local smoothing in dimensions three and higher". 23 pages, `amsart`.
- Target: `targets/radial-multipliers-decoupling`; problems N157, N159, N160, N219 (Heo, Nazarov, Seeger, Acta Math. 206 (2011) and J. Geom. Anal. 21 (2011)).
- Files:

| File | md5 |
|---|---|
| `main.tex` (1101 lines) | a697081fd1c329b58531625483691d0a |
| `main.pdf` (23 pages) | dc0f56fe42ffea223440231536c67955 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## THE CASE d = 3 IS NOT RELEASED YET

The case d = 3 with arbitrary coefficients (Section 6; with it Theorems 1.1–1.5 for d = 3) is complete in the text, but **it waits for the second blind reconstruction** (`blind_reconstruction_d3_C.md`, in progress, expected about 07:00 PT on 22 December 2026). This is said only here and not in the paper.
So far for d = 3: `audit_hostile_d3_C.md` (VALID, of the text on which Section 6 is based), `audit_hostile_d3_A.md` and `audit_hostile_d3_B.md` (VALID, of the parallel proof in `blind_reconstruction_A.md`, Section 11b), `blind_reconstruction_d3_A.md` (with hints).

*If a gap is found:* the case d ≥ 4 is independent of Section 6. Then replace "d ≥ 3" by "d ≥ 4" in the statements and drop Section 6. For d = 3 the results on radial multipliers would remain by another proof (product coefficients; `constructor_A.md`, `constructor_B.md`), which is not in the paper.

## What rests on what

| Range (d ≥ 3) | Inputs |
|---|---|
| p < 2(d+1)/(d+3), q > 2(d+1)/(d−1) | refereed: Bourgain–Demeter, Theorem 1.2; Heo–Nazarov–Seeger 2011 (J. Geom. Anal.), Corollaries 1.3 and 1.4 |
| 2(d+1)/(d+3) ≤ p < 2d/(d+1), 2d/(d−1) < q ≤ 2(d+1)/(d−1) | in addition two unrefereed preprints: (LS)_d = Theorem 1.2 of the manuscript of N158, rescaled; (RS)_d = Theorem 1 of F. Temur, arXiv:2611.07085 |

The paper says this in the abstract, in Section 1.2 (convention on p_♯) and, with the exact ranges, in Section 1.3. In the theorems the second range is conditional: "if (LS)_d and (RS)_d hold".

## Sources (md5)

| File in `targets/radial-multipliers-decoupling/` | md5 |
|---|---|
| `AUDIT.md` | 61a5d1714af8e1b5b1505f19fea35af7 |
| `blind_reconstruction_A.md` | 491b58e95b4522b289db2881b5c2ce3b |
| `blind_reconstruction_d3_B.md` | a4809d2961af1d524fc8a725f0fc4bc4 |
| `constructor_B.md` | 851b966a31bcd945070a8ca50bdad3d6 |
| `constructor_A.md` | 64e3bca4ab34981274157ca206710435 |
| `audit_hostile_A1.md` | 064c5fb7250ea8281ac09d33846d96ac |
| `audit_hostile_A.md` | e693a5b0faa9f22f263db30f3b08689f |
| `audit_hostile_B.md` | c432b74d935988df4146c9dff47b1441 |
| `audit_hostile_d3_A.md` | f70e47cc77f711d1cd72fe479aec678a |
| `audit_hostile_d3_B.md` | 490dc7363bdee2c9ce7ec510b0e39fef |
| `audit_hostile_d3_C.md` | c7c2c4efed47fe3cdb01d40bac815cb3 |

Priority check of the two earlier manuscripts on d = 3 (bc-04a3f297): `catalog/recheck/check_d3_priority.md` (6510f6838a1b93f12913019ea4937e4c): they contain neither an estimate without loss, nor Sph(p,3) for any p > 1, nor bounds for cone multipliers. They are cited in Section 1.3 as a second source of the inputs for d = 3.

| Section | Source |
|---|---|
| 2 (packets, scalar products, decoupling) | blind A, Sections 1, 2, 6 (Lemma 7); d3_B, Lemmas 3.1, 3.2; `constructor_B.md`, erratum F1 |
| 3 (local estimates) | blind A, Lemmas 3, 4 for the exponent 2(d+1)/(d−1); `constructor_B.md`, Proposition 4.2 for 2d/(d−1) |
| 4 (iterated density decomposition) | blind A, Proposition 5 |
| 5 (level sets, d ≥ 4, strong type) | blind A, Propositions 6, 8, 13 and Theorem 14 |
| 6 (d = 3) | d3_B, Sections 2–6 |
| 7 (applications) | blind A, Sections 9 and 11; `constructor_B.md`, Sections 12 and 14 |

## Deviations from the reports

1. *One proposition for both cases* (Proposition 5.1: passage from the local L² bounds to the whole space). For d ≥ 4 it is a computation with scalar products, for d = 3 it is the deletion of contacts. Everything else is the same for all d ≥ 3.
2. *General exponent.* Blind A works at the exponent 2(d+1)/(d−1). Sections 4 and 5 use only 1 < p_♯ < 2 and the two local estimates of Proposition 3.1, so they are written for both exponents (this was noted in all three audits of d = 3).
3. *d = 3.* In d3_B the amplitudes have the scale X^(1/4); here X^(1/2), because the cubes for L² have the side X = D² (as in blind A). This enters only through A₀ ≤ A₁/2 (Section 6.5, Step 3). The three equal numbers κ = γ = η are one number κ. The errors are V^(−2) in place of U^(−1).
4. *Scalar products.* Lemma 2.2 contains blind A, Lemma 7, and d3_B, Lemma 3.2, in one statement for all d.
5. *Consequences.* The characterization of radial multipliers and the weak type bound are deduced from the published Corollaries 1.4 and 1.3 of Heo, Nazarov and Seeger. The inequality for multipliers supported in an annulus and the endpoint of local smoothing are proved in full.
   For local smoothing the gain 2^(−εℓ) comes from interpolation with an elementary L¹ bound (as in blind A, (11.1), and `constructor_A.md`, Lemma 12.1), not from the density; the discrete inequality is applied directly to half-waves, not to spherical measures.
6. *Added:* boundedness of the cone multipliers above the critical order (Theorem 1.3, second statement). It follows from the weak type bound by interpolation with L² and a subordination formula (seven lines, Section 7.4). It is known for p < 2(d+1)/(d+3); beyond, it is claimed by D. Goel (credited). This short proof is not in the reports; please check it.
7. *Left out:* the proof for product coefficients in dimension three; Theorem G of `constructor_A.md` (from one annulus and one exponent to all radial multipliers, d ≥ 2), which is not needed here; the proof of N159(a) from local smoothing alone (`constructor_B.md`, Section 13).
8. Remark 6.1 (the L² bound is false for d = 3) has a complete proof; it was checked in `audit_hostile_d3_C.md` and is not used.

## What a referee should check first

1. Proposition 3.1(a): order of the removal of the masks, Fourier supports, cancellation of the powers of Z.
2. Proposition 4.1, Step 4: identity (4.11), and the cubes of side D², on which the third coordinate is bounded.
3. Proof of Proposition 5.2: order of the choices δ → k → B → L₀; the constants do not depend on μ, U or the set.
4. Lemma 6.3, Step 3: sizes of the error terms. Lemma 6.6: the constant 1 + 1/H. (6.17): bounds uniform in the number of steps.
5. Section 6.5, Step 10: only the amplitude of the smaller sphere is removed near a contact.
6. Section 7.4 (see deviation 6) and the use of Corollaries 1.3 and 1.4 of Heo, Nazarov and Seeger (stated there for d ≥ 2 under Sph(p₁,d), p₁ < 2d/(d+1)).
7. Credits in Sections 1.4 and 1.5, in particular to X. Lai's two preprints.

## References

Checked on 22 December 2026 with Crossref or arXiv: all journal data. Statements compared with the sources: Bourgain–Demeter, Theorem 1.2; Heo–Nazarov–Seeger (Acta), Theorems 1.1, 1.2 and the quotation (arXiv v2, p. 2); Heo–Nazarov–Seeger (J. Geom. Anal.), Hypothesis Sph, Theorem 0.1, Corollaries 1.3, 1.4 and the quotation (arXiv, pp. 2–4); Problem 10 in arXiv:1701.06637; Roos–Seeger, arXiv:2511.11283v2, p. 26; Guth–Wang–Zhang, footnote 2; Cladek, Theorems 1.2, 1.4; Kim, arXiv:1511.00019, Theorem 1.1; the two preprints of Lai (section numbers); Temur, arXiv:2611.07085, Theorem 1; the manuscript of N158, Theorem 1.2.
The journal versions of the two papers of Heo, Nazarov and Seeger were not accessible from here; page numbers of quotations are those of the arXiv versions.
The title of X. Wang's text (arXiv:2611.30274) contains the name of a company and is therefore not printed. No computation is used in the paper, so there is no folder `code/`.
