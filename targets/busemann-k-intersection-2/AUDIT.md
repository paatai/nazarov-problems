Curated by Paata Ivanisvili

# AUDIT — target `busemann-k-intersection-2` (N118; second constructor, 22 December 2026, PT)

Problem N118: is |I_kK| ≤ |I_kB_K| for origin-symmetric star bodies K, 1 ≤ k < n/2? Known in the project (target `busemann-k-intersection`): yes if k divides n; asymptotically for all k.
Notation: B_K = centred ball with |B_K| = |K|, V_k(K) = |{|(‖·‖_K^{−n+k})^| > 1}| (a constant times |I_kK| if I_kK exists), d(K) = inf |K △ E|/|K| over centred ellipsoids E.

## Parts 1 and 2: VERIFIED (recorded 05:56 PT)

| File | md5 | |
|---|---|---|
| `constructor_A.md` (part 1; frozen 05:13 PT) | 8f9791760284d94a0505cd8af79c22b7 | with errata: c750ae5ececf5966e0d8c2249447266f |
| `constructor_A2.md` (part 2; frozen 05:34 PT) | 10cbe15ab5498b9b090df5bc4bcdce1c | with errata: 76794ceaf3ca176c059f210f7dd2c3ce |
| `audit_hostile_A.md` (05:51 PT) | 4b0e91cc01660e046073d99dd4947dfc | VALID WITH FIXES (text only) |
| `audit_hostile_A2.md` (05:51 PT) | b3ccb99a8778a742f1a4f16d20313e7c | VALID WITH FIXES (text only) |
| `blind_reconstruction_A.md` (level 1; 05:23 PT) | ee4f43c4555e8f8303271fd15406ebc6 | C1–C5 PROVED, no correction |
| `blind_reconstruction_A2.md` (level 1; 05:44 PT) | 4e8fc53e9dec9bc89d71590244833256 | C1–C3 PROVED, exponent 2 optimal, no correction |

**Part 1.**
- *Theorem A* (0 < β < 2, k = (n−β)/2, n ≥ 2): V_k(K)^{2k}·|{y : ∫_K|x·y|^βdx ≤ 1}|^β is largest for centred ellipsoids, and only for them. For n = 2k+1, in particular (5,2): (|I_kK|/|I_kB_K|)^{n−1} ≤ |Γ°B_K|/|Γ°K|, Γ°K the polar centroid body.
  Two proofs: a localized fractional energy (constructor); translations y ∈ Γ°K and Plancherel's formula (blind; this short proof is on the sheet).
- *Moment bound for all 0 < k < n/2* (extends A2 and A3): (V_k(K)/V_k(B_K))^{2k/n} ≤ min_{A∈SL(n)}∫_K|Ax|^{n−2k}/∫_{B_K}|x|^{n−2k}, equality only for centred ellipsoids; for k = n/2−1 this is (L_K/L_B)². Audit and blind reader, independently, from the sharp inequality on the sphere (Lieb, Beckner).
- *Theorem B for all 1 ≤ k < n/2*: I_{n−2k}(I_kK) exists and has at most the volume for B_K, equality only for centred ellipsoids. Constructor: n = 2k+1. Audit and blind reader, independently: all k.

**Part 2.**
- *Theorem C, C′*: V_k(K) ≤ exp(−c·d(K)²)·V_k(B_K) if d(K) ≤ δ(n,k), all n ≥ 2, 0 < k < n/2; the same for functions in L^{n/(n−k)}(S^{n−1}), also signed. The exponent 2 is optimal.
- *Corollary D*: the conjecture holds if L_K ≤ (1+η)L_B, η = η(n,k) > 0. Direct proof with d(K)² ≤ C_n((L_K/L_B)²−1) (audit and blind reader).

**Fixes** (all applied: `Errata after the audit` in both constructor files; the sheet uses the corrected statements). Part 1: A3 and the right half of A2 are consequences of a known inequality; the last remark of Section 6 needed another argument; n ≥ 2 and equality without smoothness; two credits; one wrong lemma number.
Part 2: the case dist = 0; one phrase in Lemma 2; two credits.

**Known and new.** Known: the polar centroid inequality (Lutwak–Zhang), the affine fractional L² argument (Haddad–Ludwig), the sharp inequality on the sphere (Lieb, Beckner), the local theorem in the Banach–Mazur distance (Yaskin), the scheme of the stability proof (Bianchi–Egnell, Christ). New as far as two readers can tell (searches of 22 December 2026):
Theorem A for k ≥ 2, the moment bound as a statement on I_kK, Theorem B for k ≥ 2, Theorem C and Corollary D for n ≥ 3 and k ≠ 1. (Corrected 06:42 PT; the first version had Theorem C and Corollary D without a restriction. For k = 1 Theorem C is known, even for all star bodies: a central projection turns it into an inequality for the Radon transform on ℝ^{n−1}, and A. Drouot proved this inequality with a quadratic remainder, J. Funct. Anal. 268 (2015), 1241–1276, arXiv:1205.3251, Theorem 2; found by paper audit 1, read in the source by the recorder.)

**Open.** The conjecture for k < n/2, k ∤ n, first case (5,2). Theorem C is local; δ and η are not explicit.

**Numerics (evidence only).** Three independent sets of programs (`code_A2/`, `code_audit_A/`, `code_audit_A2/`, `code_blind_A/`, `code_blind_A2/`): no violation of any claim, nor of the conjecture.

## Part 3: Theorem E and Proposition G VERIFIED (recorded 06:12 PT); Theorem H: hostile audit and both paper audits, no blind reconstruction

| File | md5 | |
|---|---|---|
| `constructor_A3.md` (part 3; version of 05:46 PT) | 870a209839660632e9e9d3ac586eab38 | with errata: 54853561568a936be551e53e5c650da1 |
| `audit_hostile_A3.md` (06:00 PT) | dc0578bd26c45043ddff39c380eb066b | VALID WITH FIXES |
| `blind_reconstruction_A3.md` (level 1; 06:02 PT) | 8c3f7b1fc1bd45f4152a1f4bbe6745a5; final version of 06:16 PT: a068ca11b11fdf9e568d12927d9db355 | C1 (Theorem E) and C2 (Proposition G) PROVED, no correction. The final version adds the literature section, an alternative for one step, one test and two short explanations; the proofs are the same (compared word by word, 21:47 PT) |

- *Theorem E.* For n ≥ 2 and even m ≥ 4 there are ε, c > 0 with V_k(K) ≤ exp(−c·d(K)²)·V_k(B_K) for all origin-symmetric star bodies K and all real k with |k−n/m| ≤ ε, without a condition on the sign of the transform. The constructor's text has V_k(K) ≤ V_k(B_K) with the equality cases; the
  remainder was added by the audit and by the blind reader independently.
  For odd m ≥ 3 the same for all K with nonnegative transform: proof by the blind reader (Section 6), checked by the recorder; for m > n, where the condition always holds, also in the audit.
  Two proofs of the stability at k = n/m: with Christ's theorem on almost equality in Riesz's inequality (constructor); elementary for star-shaped sets, with compactness and Burchard's theorem (blind).
- *Proposition G.* |I_k(I_kK)|/|I_kK|^{(n−k)/k} ≥ |I_kK|/|K|^{(n−k)/k}, with equality only if I_k(I_kK) is a dilate of K; the same for the iteration on functions.
- *Theorem H* (the ellipsoids attract every K with small d(K) under K → I_kK, if all iterates exist): audited (VALID with fix 1), not part of the blind reconstruction. Since then both paper audits have checked the proof line by line (Theorems 6(b) and 7.3(b) of the paper) and found it correct. It is in the paper; the sheet only says that the paper treats it, and it is not in the index. (06:42 PT)
- The remark in Section 2 (Radon transform form of the conjecture) was checked by the auditor and by both paper audits (Remark 7.5 of the paper).

**Fixes** (applied: `Errata after the audit` in `constructor_A3.md`): a false pointwise bound in the proof of Theorem H (the norm bound that is used is true), a sign in the same proof, two credits (Christ, arXiv:1506.00153, Theorem 2.6, for the scheme of E; class reduction of Schneider and Lutwak for G), the name of one inequality in Lemma 6.
**New as far as two readers can tell:** Theorem E for n ≥ 3, except for the inequality V_k(K) ≤ V_k(B_K) with k < 1 if n is a power of 2; Proposition G for k ≥ 2 as a statement on I_kK. (The version for functions is known: it is the monotonicity in the power method of D. W. Boyd, Linear Algebra Appl. 9 (1974), 95–101, with the same proof; found by the blind reader, added here and in the paper at 21:47 PT.) (Corrected 06:42 PT. For n = 2^j and all real 0 < k < 1 the inequality was known: `paper/busemann-k-intersection`, Remark 7.3; for n = 2 it is Lieb's inequality on the circle. So the sentence "for n ≥ 3 these are the first real k with n/k not an integer" in `constructor_A3.md` is false for n = 4, 8, 16, …; found by paper audit 2.) **Open:** ε is not explicit; no pair of integers (n,k) with k ∤ n is reached; the first open case is still (5,2).

## Paper (22 December 2026, 06:42 PT)

`paper/busemann-k-intersection-local`, *Volume inequalities for k-intersection bodies near the middle dimension and near ellipsoids*: FINAL, 12 pages, `main.tex` f13bda29499191f064e7698a262c300b. Both paper audits: ACCEPT WITH FIXES (0 fatal; 3 and 1 major points, all about the abstract, credits and priority; 17 and 18 minor), all fixes applied. No theorem or proof was found wrong.
It contains Theorems A, B, C, C′, Corollary D, the moment bound, Theorem E for even m (the inequality with its equality cases, without the remainder), Proposition G, Theorem H and the remark on the Radon transform. Not in the paper: the remainder in Theorem E and the case of odd m; both are on the sheet N118, item (9).
The proof of Theorem E in the paper uses a theorem of Christ from an unrefereed preprint (arXiv:1506.00157), and the introduction says so. The proof on the sheet does not need it.
