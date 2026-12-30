Curated by Paata Ivanisvili

# AUDIT: the printed question of N082 (a C¹ or bi-Lipschitz map h in F = φ·(U∘h))

**Verdict (29 December 2026): VERIFIED. Both checks were passed on 29 December 2026: hostile audits of two written proofs, and a blind reconstruction at level 1.** This version of the record was written at 21:02 PT by the integrator; it contains the coordinator's first version.

The answer to the printed question of Nazarov, Polterovich and Sodin (Section 7.1) is **yes**: there are absolute constants ε₀ and C such that for every real q with ‖q‖ ≤ ε₀ and every solution F ≢ 0 of ΔF + qF = 0 in 𝔻 one can write F = φ·(U∘h) with U harmonic in 𝔻, h a C¹ diffeomorphism of 𝔻 onto 𝔻, h(0) = 0, φ positive, ‖Dh − I‖ ≤ C‖q‖ and |φ − 1| ≤ C‖q‖. Here φ is chosen after F and is in general not a solution.

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Main theorem, proof C: `constructor_C.md` (md5 05614838e77654568dbcdf8fa2b387fe), Theorems T1, T2, Proposition P3.3 | VALID, no gap; cosmetic points I1–I8 (`audit_hostile_C.md`, md5 6d1e2eaade752605499e8a2efd4709fd) | Statement 1 PROVED (`blind_reconstruction_C.md`, md5 014c8a1084a23d0cc2b2c680c48dd62a, 19:25–20:25 PT) |
| Weaker form (L-bi-Lipschitz h, two-sided bounds) | contained in the above | Statement 1′ PROVED |
| Main theorem, proof A: `../bilipschitz-factorization-3/constructor_A.md` (md5 c640e3510b34bd661dafa307a6670bd7), Theorems 1, 2 | VALID, no gap; eight cosmetic points (`audit_hostile_A.md` there, md5 53784141b08ebf461e7f0867f4ceef3f) | same statement |
| Addition: h ∈ C^{1,1/8} up to the circle, φ = 1 on the nodal set, all bounds in C^{1/8} | not part of the audited texts C and A (A gives C^{1,α} with some α > 0) | proved in the blind text; read line by line by the integrator |

**Times** (29 December 2026, PT): audit of B 18:47–19:22, blind reconstruction of B 18:47–20:00, audit of C 19:25–20:03, audit of A 19:25–20:04, blind reconstruction of the printed question 19:25–20:25.

**How independent are the proofs?** C was written after its author had read a working plan of A for the linear problem; so C and A share the idea of moving sources with harmonic measure as weight. The blind text is independent of both: its author saw only the statement, not the hints of level 2. Its method is different (one factor in every nodal domain, the barrier R^{1/8} with the conformal radius R, a logarithmic cut-off).

**Does this answer the question as it is printed?** Yes, in both arXiv versions and for the stronger alternative "C¹-smooth". The source writes "a positive function φ" and does not ask that φ solves the equation; the first version adds two-sided bounds; ‖q‖ is small there, too. See `source_comparison.md` and the table on the sheet. The journal version was not available.

**Not answered:** the version in which φ is a positive *solution* of the same equation, chosen after F. For it there are only negative results: `../bilipschitz-factorization-3/constructor_B.md` (md5 f74e9f42703eea57b74aa80660562a7d); hostile audit `audit_hostile_B.md` (md5 5455a258fd8cbbdbd785638c82b5d135): Theorems 1, 1′, 2, 3–6 VALID, Theorem 2′ VALID WITH FIX (F2); blind reconstruction `blind_reconstruction_B.md` (md5 fb11720ad9e388cf9ffcf954e33ebbe2): all eight statements PROVED at level 1.

## Fixes and where they were carried out
"P" = `paper/bilipschitz-factorization-perturbative` (version 1.0), "S" = sheet N082. The audited files are frozen.

| Point | Carried out |
|---|---|
| C: I1 (wrong remark on the exponent), I3, I4, I6 | in `constructor_C_errata.md` (I1); not needed in P, because P does not contain the text of proof C |
| C: I2 (what a solution is) | P, Section 1.2 |
| C: I5 (constants absolute, not explicit) | S, "How it was checked" |
| C: I7 ("up to absolute constants") | P, Corollary 1.2 with proof |
| C: I8 (sheet text) | S, "What is asked" and "What remains open" |
| A: 1 (essential supremum) | P, Section 1.2 |
| A: 2–6 (K₀, regular boundary, trivial sources, limit map, r₀) | complete text in `audit_hostile_A.md`, Section 2; not needed in P |
| A: 7 (credit Cranston and McConnell) | S, credits for Theorem P |
| A: 8 (always say "φ a positive function, not a solution") | P, abstract and Section 1.4; S, first paragraph |
| B: F1, F3, F4 (cosmetic) | the paper has other constants and another set-up at these places |
| B: **F2** (missing term κ²(1+log(1/s))²∫(∣E∣)*) | P, Lemma 7.4 (one inequality for both types of maps) and Lemma 7.2(iv) |
| B: F5 (category statement for P_C, not P₁) | P, Theorem 4.4 and Remark 6.1; S, (A8) |
| B: F6, F7 (wording) | S, (A7) and the text after (A6); P, Theorems 4.2, 4.3 |
| B: F8 (large potentials: already the dilatation) | P, Theorem 4.5 with proof; S, remark after (A10) |
| B: F9 (only a.e. bounds are used) | not used |
| B: F10 (credit [AIM, Theorem 16.2.1]) | P, Section 1.5; S, credits |

## Which proof is in the paper
The main text of P is the blind reader's proof (about four pages, better regularity), merged with the integrator's own write-up of the same method: the similarity principle in the definition of the cut-off, removal of the discrete set Z at the end, the map by reflection instead of Schauder estimates. Proofs C and A are described in one page (Section 3). For Theorem 4.1 the paper combines constructor B's boundary structures with the blind reader's limit argument; Theorem 4.6 follows the blind reader; Theorem 4.2 follows constructor B with F2. **These combinations were read by the integrator and then by two independent paper auditors; the paper is final (version 1.1, 29 December 2026, 22:57 PT).** The list of points to attack is in `STATUS.md` of the paper.

## Known and new
Known: the factorization with a quasiconformal h (Nazarov–Polterovich–Sodin; Alessandrini–Magnanini 1994; Astala–Iwaniec–Martin 2009, Theorem 16.2.1); one bi-Lipschitz map for all solutions if det A is constant (Cai–Zhu–Zhuge 2025). Bi-Lipschitz solutions of Beltrami equations under other conditions: Mateu–Orobitg–Verdera 2009. New as far as we can tell (searches of 22 and 29 December 2026, not exhaustive): the main theorem, and all results on factors that are solutions.

All checks were made by automated readers. Numerical tests are evidence only; no proof depends on them.
