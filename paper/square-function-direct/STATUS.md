Curated by Paata Ivanisvili

# STATUS: paper/square-function-direct

**Status: draft 1, before the paper audits** (05:02 PT, 22 December 2026)

- Title: From a square function to singular integrals: a direct proof for measures of dimension at most one
- 14 pages; three runs of pdflatex without errors, warnings, undefined references or overfull boxes
- Target: `targets/square-function-sio-direct` (N058, partial: 0 < s <= 1)

| File | md5 |
|---|---|
| `main.tex` | c1622ab8d073ffb257bb3296e0a6b90c |
| `main.pdf` | 71556e7180c08c374bed0d2387be5aaf |
| source: `constructor_A.md` | 2a324db27e595aea3e5e5bb5518179c6 |
| source: `audit_hostile_A.md` | 2a44c26cbf3bb28371443baea74c8c32 |
| source: `blind_reconstruction_A.md` | 9e851169d26e81d038c8041572481c2f (the record has 388daf5fec81eddcf0975921b639318b; later only its Section 11, numerical notes and literature, was changed) |
| source: `AUDIT.md` | b58a83aede9dd7003133353aeaadf084 |

## What is proved
1. **Theorem 1.1** (0 < s <= 1, every d >= 2, mu without atoms, square function bounded with norm N): (a) growth CN; (b) testing of all odd kernels on cubes; (c) all odd kernels in K(s,M) are bounded with norm <= CN. M = 1 for s < 1, M = M(d) for s = 1.
2. **Theorem 1.2** (s = 1): if the Riesz transform is bounded, then all kernels in K(1,M) are bounded.
3. **Theorem 1.3**: the two inequalities for finite measures with growth from which 1 and 2 follow; only (c) and Theorem 1.2 use a theorem from outside (T1 for non-doubling measures).

Section 8 is one dated paragraph on 1 < s < d. `constructor_A2.md` is not used: at the time of this draft its audit was running, without a verdict, and there was no blind reconstruction. The paragraph stays true if A2 is confirmed, since A2 (by its own summary) does not prove (iii) => (ii) or (ii) => (i) in full.

## Origin of the steps, deviations from `constructor_A.md`
| Paper | Origin |
|---|---|
| Lemma 2.2 (growth; stated for 0 < s < d and also for the Riesz kernel) | blind reconstruction |
| 2.3 (use of the T1 theorem) | constructor, with fix F6. New: reduction to finite measures; the hypotheses of [Tol01, Theorem 1.3] are verified in the text |
| Lemma 2.3, Section 3, Lemmas 4.1, 4.2 | constructor |
| Proposition 4.3 | constructor; simpler lower bound: one even and one odd n for each tau. The weight is (1+abs(tau))^(-d-2) instead of (1+abs(tau))^(-d), so Lemma 5.1 needs N_1 >= d/2+2 |
| Lemmas 5.1, 5.2, 5.4, 5.5 | constructor |
| Lemma 5.3 | one-sided version of the constructor's Lemma 6.3 (compact support, only finer scales); **the decomposition in (b) was rewritten** |
| **Proposition 6.1** | **NEW PROOF by the writer; not in this form in either source.** Product rule identity (6.2) on the line, then interpolation (6.1) between the two collinear positions of a triangle with two fixed sides. It replaces the Fourier multiplier of the constructor (Lemmas 8.2, 8.3). The reconstruction (7.1, Step 4) also splits the term on the line into two parts with different base points, but by a second primitive, Gaussian decompositions and averages over directions |
| Proposition 6.2 | constructor; Step 2 and the case m <= 3 use (6.1) |
| Section 7 | constructor |

So neither the audit nor the reconstruction covers the proof of Proposition 6.1 and the decomposition in Lemma 5.3(b). They were checked only by the writer: by hand and numerically. The remark at the end of Section 3 ((1.3) for s < 1) is known [MPV05]; its proof is in the text.

Not in the paper: the second proof (reconstruction), the remark on homogeneous kernels with M = 2, `constructor_A2.md`.

## Fixes of the hostile audit
All seven are in the text: F1 in 1.3 and in the abstract (for s < 1 the density of the Wolff energy stands between the two forms); F2, F3, F5 in 1.4; F4 in 1.1; F6 in 2.3; F7 in 1.1 (page of the arXiv version).

## What a referee should check first
1. Proposition 6.1, line by line: the two vanishing integrals of N, the values D(1) and D(-1), the bound abs(D'') <= C near p = 1/8, the base points x, z of I_1, I_2, and the sum of I_3 over the scales.
2. Lemma 5.3(b): vanishing integrals of Gamma_i, and alpha^+_(-4) = 0.
3. Proposition 4.3: majorant for lambda -> 1, and the lower bound for large abs(tau).
4. Lemma 5.4: measures with varying density along the chain of scales.
5. Proposition 6.2, Steps 1 and 2: antisymmetry in x and z; e and o do not depend on n.
6. Proposition 7.1: absorption; C_2 does not depend on eps, and C_delta is finite. The order of the constants N_1, N_0, N_2, N_3, A, M.
7. All constants are uniform in the truncation delta (ranges t_j >= 16 delta, 64 delta).
8. 2.3 (T1 theorem) and the credits in 1.3 and 1.4.

## Numerical checks (evidence only; no proof depends on them; scripts not in the repository)
- Sym B = kappa^2, closed form and expansion of B: error 1e-15. Fourier transforms of beta_n.
- Proposition 6.1: abs(D - N_e - N_o gamma) <= 1.4 (1 - gamma^2) on 2*10^6 random triangles, also for angles near 0 and pi; the vanishing integrals are zero to 1e-11.
- Lemma 5.3(b), for Gamma = N_e: vanishing integrals zero to 5e-10, the pieces add up to Gamma to 1e-15.
- Proposition 6.2: Step 1 on a measure with 140 atoms, n = 1, 3, 5: 14 digits; Step 2: the constant grows about like n^2 for n <= 9 (the text needs n^6).

## References
Statements quoted from [JNT18], [Tol01], [Tol04], [Tol05], [Tol17], [AT15], [CPT16], [MV09a], [MV09b], [JN19], [GS19], [MPV05], [Far99] and [CMT20] were compared with the sources (for [Tol05]: Theorem 4). [Dav91], [DS91], [MP95] are cited as in [JNT18], and [CMPT12] as in [CMT20]; these four and [Mel95], [MeV95], [NTV97], [NTV03], [Pra04], [SW71] were not opened. Bibliographic data were compared with public databases, except [NTV97], [MeV95], [Pra04] (no usable record) and [DS91] (not compared).
