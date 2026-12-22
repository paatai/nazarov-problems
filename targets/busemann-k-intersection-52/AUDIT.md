Curated by Paata Ivanisvili

# AUDIT — target `busemann-k-intersection-52` (N118; 22 December 2026, PT)

**Question.** Koldobsky, Paouris, Zymonopoulou (J. Funct. Anal. 261 (2011), Section 6, Question 3), stated as a conjecture by Alfonseca, Nazarov, Ryabogin and Yaskin (survey of 2023, Section 4, inequality (5)): let 1 ≤ k < n/2, let K ⊂ ℝⁿ be an origin-symmetric star body whose k-intersection body I_kK exists, and let B_K be the centred ball with |B_K| = |K|. Is |I_kK| ≤ |I_kB_K|? Yaskin (J. Funct. Anal. 287 (2024), Question 1): the same for real 0 < k < n, with the reversed inequality for k > n/2.

## Verdict (22 December 2026, 09:05 PT): VERIFIED — solved, the answer is **yes**

**Theorem 1.** Let n ≥ 2, 0 < k < n/2 real, p = n/(n−k), q = n/k, S = S^{n−1}. For every complex F ∈ L^p(S), extended to ℝⁿ∖{0} with the degree −n+k, the distribution F̂ is a locally integrable function, homogeneous of degree −k, and ‖F̂‖_{L^q(S)} ≤ A_{n,k}‖F‖_{L^p(S)}, where A_{n,k} is the constant that gives equality for |x|^{−n+k}. For F ≠ 0 equality holds if and only if F(x) = c⟨Mx,x⟩^{−(n−k)/2} almost everywhere, c ∈ ℂ∖{0}, M positive definite.
**Corollary 2** (the conjecture). |I_kK| ≤ |I_kB_K| for all integers 1 ≤ k < n/2, whether or not k divides n; the first open case was (n,k) = (5,2).
**Corollary 3.** |I_kK| ≥ |I_kB_K| for n/2 < k ≤ n−1.
**Corollary 4** (Yaskin's question). ∫_S|F̂_K|^{n/k} ≤ c_{n,k}|K|^{n/k−1} for real k < n/2, and ≥ for k > n/2, F_K = ‖·‖_K^{−n+k}, without a condition on the sign of F̂_K.
In Corollaries 2–4 equality holds if and only if K is a centred ellipsoid.
**Corollary 5.** The spherical Radon transform R_k has norm 1 from L^{n/(n−k)} to L^{n/k} on even functions, 1 ≤ k < n/2 an integer.

The literature status stays STILL OPEN (for 1 < k < n/2); the status of the project changes from partial to **solved**.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 29ba841028e9985446702696125483c2 | first proof (convex functional on rays); frozen 08:04 PT, not changed since; errata below |
| `audit_hostile_A.md` | 39ee51eece1a056db01ad5e80161c5db | hostile audit, 08:06–08:38 PT |
| `blind_statements_A.md` | e52dc60600d9fcbded621f1ad491064e | Theorem 1 and Corollaries 2–4, given to the blind reader (level 1: statements only) |
| `blind_reconstruction_A.md` | f7e09c168a6259c7b56903a511918dcc | second proof (bilinear form); complete at 08:16 PT, final 08:24 PT |
| `blind_hints_A.md` | 350cf3456e6c54890f5cfe5a28ef4656 | level 2; not opened by the blind reader |

`code_A/check_sphere.*`, `code_audit_A/`, appendix of the blind reconstruction: numerical tests; no proof uses them. `constructor_A2.md`, `ADDENDUM_A2.md`, `blind_statements_A2.md`, `code_audit_A2/`: second part (stability for all star bodies, polar centroid bodies for exponents −1 < p < 2, Fourier mean bodies, Radon transform); not covered by this record.

## Checks

| Statement | Hostile audit | Blind reconstruction (level 1) | On the sheet |
|---|---|---|---|
| Theorem 1, inequality | VALID | VALID, different complete proof | theorem with proof |
| Theorem 1, equality cases | VALID (with Lieb's theorem) | VALID, without Lieb's theorem | theorem with proof |
| Corollaries 2, 3, 4 with equality cases | VALID | VALID | corollary (a), (b), (c) with proof |
| Relation of I_kK and F̂_K (Lemma D) | VALID with E1 | VALID, own proof (its Lemmas 3–5) | with proof, E1 included |
| Corollary 5 | VALID with E2 | not among its statements; immediate from its (3.2) and Lemma 3 | remark (e), E2 included |

- **Third reading.** The recorder is the author of the hostile audit. He opened the blind reconstruction after his verdict had been sent, and read its Sections 1–7 line by line (08:50 PT): correct.
- **The two proofs.** *First:* on almost every ray a(r) = f̂(rθ), f = sgn F·exp(−π|F|^{−2/(n−k)}), is compared with the Gaussian by a convex functional J; J contains the quadratic forms ⟨a, a(√s·)⟩, s < 1, whose integrals over all rays depend only on ‖F‖_p, and the powers |a|^Q, Q ≥ 2, for which the sharp Hausdorff–Young inequality holds. *Second:* ∫_S F̂G is a multiple of ∫j(t)e^{κt}dt, κ = n/2−k, j(t) = ∫f̂·U_tg; for t ≥ 0 the sharp Hausdorff–Young inequality gives |j(t)| ≤ (2cosh t)^{−n/2}, and the remaining part e^{−κ|t|} of the weight is positive definite, so that Cauchy–Schwarz and Plancherel suffice. Both use k < n/2 in the same places, and both use the sharp Hausdorff–Young inequality for all exponents Q ≥ 2.
- **The proof on the sheet** is a shortened version of the second proof, written by the recorder (the factor γ is half of the one in the source). Every step is a step of the checked text; this arrangement itself has not yet been read by a second person.
- **Cited theorems.** Sharp Hausdorff–Young inequality (Babenko 1961, Beckner 1975), both proofs; Lieb's theorem on its maximizers (1990), first proof only. All readers checked the exact form in two papers of Christ (arXiv:1406.1210, arXiv:1506.00153), not in the originals.
- **Numerics (evidence only).** Three independent programs: more than 6000 functions (complex, without symmetry, with thin spikes; also along monotone iterations), more than 20 pairs (n,k), among them (5,2), (7,3), (3,1); no quotient above 1 beyond rounding errors; ellipsoids give 1.

## Errata to `constructor_A.md` (the file itself is not changed; the sheet uses the corrected statements)

- **E1** (fix R2 of the audit; Section 4.7, Lemma D(b)). After "The spherical Radon transform is injective on even continuous functions" the identity (F_K)_η^ = ((n−k)/k)(‖·‖_L^{−k})_η is known only outside the origin. Add: "The difference of the two sides is a distribution supported at 0 and homogeneous of degree −k > −n, so it vanishes."
- **E2** (R3; Corollary 5). For f only in L^{n/(n−k)} the relation that defines R_kf holds for almost all k-dimensional subspaces H. Read: "for smooth f and all H; then by density, and for general f for almost all H".
- **E3** (R1; Sections 3 and 8). "The derivative of J at G" is wrong as worded: J = +∞ arbitrarily close to G. Read: "J has at G the supporting functional Re∫r^{k−1}a dr". Section 4.3 uses only the two tangent inequalities and is correct.
- **E4** (R4; Section 5; also in `ADDENDUM_A2.md`). The result on several bodies (former item (2) of the sheet) follows from Corollary 2 and Hölder's inequality if all k_i ≤ n/2; it gives more only if one k_i is larger than n/2.
- **E5** (R5; Section 8). The line "Literature status" of the sheet describes the literature and stays STILL OPEN for 1 < k < n/2.

## Known and new

- **Known.** k = 1: Busemann 1953. 0 < k < 1 with integer n/k: Adamczak, Paouris, Pivovarov, Simanjuntak (J. Eur. Math. Soc. 2024, Theorem 2.3); they write on p. 9 about this condition: "we make no claim that it is a necessary condition and hope our work attracts interest in resolving the non-integer values". Bodies close to a ball, all real k, and hence the negative answer for k > n/2: Yaskin 2024, Theorem 5. k = 2 and 4 for bodies with complex and quaternionic symmetry: Saroglou, Wannerer 2025. k = n/2: Parseval. The inequality of Theorem 1 without the best constant: Gressman, Stein 2006, Theorem 1; for even functions with the constant (n/2k)^{k/2} Yaskin 2024, Theorem 2; for one-sided fractional derivatives of the Radon transform Rubin 2023 (arXiv:2208.09080), Theorems 1.1 and 6.1. By this project before: k | n, and the other results of the two earlier targets.
- **New as far as four readers can tell** (constructor, auditor, blind reader, and the separate priority check `catalog/recheck/priority_check_1222.md`, Section 1; searches of 22 December 2026): the best constant and the equality cases in Theorem 1, the conjecture for k ∤ n, and Yaskin's question for all other real k. Langharst, Manui, Zvavitch (arXiv:2601.20117v3, 17 November 2026) still name the neighbouring inequalities for non-integer n/|p| and for p > 1 as open.

## Open
Nothing in the statement of N118.

## Outdated statements (not changed)
- `paper/busemann-k-intersection/main.tex`: l. 39 (abstract, "for even n the inequality for the remaining k < n/2 would follow ..."), l. 144 ("remains open ... first open case is n = 5, k = 2"), l. 174 (no earlier proofs), l. 844–866 (Section "What remains open"). Its theorems are not affected. The affine inequality (M)_{N,k} for N/2 < k < N, from which the case of even n would follow, is still open as far as we know, but it is not needed any more.
- `paper/busemann-k-intersection-local/main.tex`: l. 41 (abstract, "the first open case is (n,k) = (5,2)"), l. 57, l. 94 and l. 116 ("the conjecture"), l. 146, l. 184 ("The conjecture for k ∤ n remains open"), l. 519.
- `targets/busemann-k-intersection/AUDIT.md` and `targets/busemann-k-intersection-2/AUDIT.md` (state before this target).

## Recorded
22 December 2026, 09:05 PT: sheet N118 (theorem, corollary and full proof first; the earlier results as a short summary; new references; `problem.tex` md5 22fb8b1eaf015e73398ce4fd24d68008, 9 pages), `/tmp/coord/log/N118.md`, `/tmp/coord/progress/N118.md`, `/tmp/coord/yaml/N118.yaml`, `catalog/openness/D_convex.md` (one line in P137-Q7). The paper `paper/busemann-k-intersection-full` is in preparation; the sheet does not name it yet.
