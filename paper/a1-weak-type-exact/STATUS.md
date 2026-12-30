Curated by Paata Ivanisvili

# STATUS — paper/a1-weak-type-exact

Status: DRAFT, paper audit pending.

Version 2 of the draft, 30 December 2026, 01:01 PT (version 1: 21:51 PT, 44 pages, md5 7b651c09dfdc68345e9202a6ff951898). New: Theorem 1.8 and Section 2.7; then Theorem 1.9 with Sections 2.8, 2.9, and Theorem 1.10 in Section 2.10; the old Theorems 1.8, 1.9 are now 1.11, 1.12. "On the exact Bellman function of the weighted weak-type (1,1) estimate for martingale transforms". 52 pages, 20 references, `amsart`. Problem N027, source (b): Nazarov–Reznikov–Vasyunin–Volberg, Anal. PDE 11 (2018), arXiv:1612.03958, §3.2. Target: `targets/a1-weak-type-exact`.

| File | md5 |
|---|---|
| `main.tex` | `7d936b0a7a3c8ce7a83fd667c3bdaeff` |
| `main.pdf` | `6daa8b778dd2e6cd153013643ecc3f2b` (contains a time stamp, changes with every build) |

Sources, folder `targets/a1-weak-type-exact/` (reports of the checks: names as in the exchange folder):

| File | md5 |
|---|---|
| `constructor_A.md` | `0c3d8e5800be88e3bac03ccf0780caea` |
| `constructor_A_recursion_v1.md` (read by audit 3 and blind reader 3) | `84b318aac41d232d4d925b9244436b10` |
| `n027_audit_hostile_1.md` | `cea5246a9b2c73904745c725a0809de9` |
| `n027_audit_hostile_2.md` | `2508433d79d6cac953a05797c261261a` |
| `n027_audit_hostile_3.md` | `8e40dc14d358722d26d69370d8dfd92f` |
| `n027_blind_reconstruction_1.md` | `f23e679238cd06189eeb964fac9273da` |
| `n027_blind_reconstruction_2.md` | `339124a77872f381e92b6b5bb1938268` (final; all his claims proved at level 1) |
| `n027_blind_reconstruction_3.md` | `da78a078ac6414498580c85a627982b2` |
| `targets/a1-weak-type-constant/constructor_A.md` | `e282ed41e5acb640212ced75abb872c3` |
| `targets/a1-weak-type-constant/constructor_D.md` | `0e8132abe69f0212b3bb00c60b8b11d2` |
| `targets/a1-weak-type-constant/constructor_F.md` | `f1662a559766170d818ee1737033aa76` |
| `n027_constant_audit_hostile.md` | `d12929f9d18c7475c3ea4a372321d58b` |
| `n027_constant_blind_reconstruction.md` | `74a432810e65c44126e2e7aab0ae9026` |
| `n027_DF_audit_hostile.md` | `c3f9c93e4af60ec870e4886371fb20bb` |
| `n027_DF_blind_reconstruction.md` | `1dd290329c4c91145f0f7b78062d9fb9` |
| `n027_E_audit_hostile.md` | `c3ac22abe0461fd0a4966a2d1507fc9f` |
| `targets/weak-type-supersolution/constructor_A_asymptotics.md` | in the repository, commit 801b507b2 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes.

## How often the statements were checked

| Theorem of the paper | Source | Hostile audit | Blind proof |
|---|---|---|---|
| 1.1, 1.2 (all finite trees) | constructor, Theorem 3 | auditor 1 | reader 1 |
| 1.3 (size of C*) | Theorem 4 | auditor 1 | reader 1; his proof is in the paper |
| 1.4 (all dimensions, strict inequality) | Theorem 5; (b) in the stronger form of reader 1 | auditor 1 (weaker form of (b)); the integrator read the stronger form | reader 1; his proof is in the paper, except Lemma 6.7 |
| 1.5 (values on a part of the domain) | Theorem 1 | auditor 1 | reader 1 |
| 1.6(a), (b) (C > 2Q; Q → 1) | Theorem 2 | auditor 2 | reader 2 |
| 1.6(c) (Q → ∞) | d = 1: target weak-type-supersolution; d ≥ 2: Theorem 8 | d = 1: own audit; d ≥ 2: auditor 2 | d = 1: yes; d ≥ 2: reader 2 |
| 1.7 (least solution ordered by the slope) | recursion file, Theorem 10 | auditor 3 | reader 3 (with K + ⌈Q−1⌉ steps in place of K) |
| 1.8 (the constant for every given Q) | target a1-weak-type-constant, Theorem 1, Corollaries 2-4 | constant auditor (VALID) | constant reader (all four claims, level 1, other method); he takes the error bound of Theorem 1.7(b) as given |
| 1.9 (certified bounds, d = 1) | same target, constructor_D.md (Theorem D1), constructor_F.md (Theorems F1, F2) | auditor of D and F (VALID, five small issues, carried out) | reader of D and F (all statements, level 1) |
| 1.10 (characterization of C(Q)) | auditor of D and F, his Section 4; uniqueness: auditor of E | auditor of E: VALID WITH FIXES, fixes built in | reader of E: PROVED, level 1 (existence, formula, converse; own methods) (md5 4a991b1ae125daaab10c71e106d00e60) |
| 1.11 (boundary value problem) | Theorem 7 | auditor 2 | reader 2 |
| 1.12(a), (b) (no finite formula) | Theorem 9 | auditor 2 | reader 2; his proof is in the paper |
| 1.12(c) | auditor 2, Section 6, Issue 3 | read by the integrator | no |
| Proposition 2.7 for d ≥ 2 or \|ε\| ≤ 1 | auditor 1 and reader 1 for d = 1, signs; extension by the integrator | no | no |

The integrator of this paper was hostile auditor 1 of the target. He is not an independent reader of the parts that he audited.

## Places where the paper differs from the audited texts (read these first)

1. **Lemma 6.7** (∫₀^Q dm/(c*−r) = ½, also for the smaller function): new short proof by the integrator. It replaces Lemma 19.2 of blind reader 1. Read by nobody else.
2. **Lemma 6.4, Proposition 6.5:** the argument of blind reader 1 (his 18.1, 18.2), written for one jump and with Lemma 2.5 in place of his general splitting.
3. **Theorem 1.7(b), proof in 2.6:** K steps come out directly from the choice k(p) = K for small p. Auditor 3 (Issue 4) has another proof for K steps; blind reader 3 has K + ⌈Q−1⌉ steps.
4. **Section 8:** one proof for all d ≥ 1. The sources have the case d = 1 (audited and reconstructed on 22 December) and changes for d ≥ 2. Constants in (8.10)–(8.12) and the three cases of Lemma 8.7 were written again. Numerical test of Lemma 8.7 and of the concavity (C4) for d = 1, 2, 3 (random points, four choices of parameters): no violation.
5. **Section 10:** the proof of blind reader 2, with Lemma 2.4 in place of his general splittings; so only one jump has to be considered. Numerical test of (10.5) for d = 1, 2, 3: no violation.
6. **Proposition 2.7:** stated and proved for all d and for both classes of multipliers; the condition g(b,b) ≥ 0 for b ≥ 2 is included (without it the statement is false).
7. **Lemma 9.2:** the link between the problem in five variables and the problem in three variables (from audit 2, Section 3).
8. **Section 2.7:** the barrier proof of the constructor, with the short argument of the constant auditor (his Section 3.1) for the splittings that leave the quadrant. Lemma 2.11 is from Section 5 of the blind report. The integrator re-derived this proof and the proof of the blind reader line by line. The text of Section 2.7 itself was read by nobody else.
9. **Sections 2.8, 2.9:** the proofs of constructors D and F in the notation of the paper, with the corrected sentence of the auditor (his issue 1) in the proof of (a), and with Lemma 2.8 in place of a separate proof for the box problem. The text was read by nobody else.
10. **Section 2.10:** Theorem E with existence, converse and uniqueness, from the texts of the auditor of D and F and of the auditor of E (his Issues 1, 2, 3, 5, 6 are built in). By the integrator: the formula λ(b) = ½−∫_b^∞ q², the construction of the function F in Step 7 (polygons, equi-Lipschitz limit), and the form of the error estimate in Step 6. Read by nobody else.

## Points that a paper auditor should attack

1. Lemma 2.4: a cube with several children over w = Qm is reduced to one such child.
2. Proof of Theorem 1.7: (F2) with q*, and the shift (2.8) for small p.
3. Section 4.5: the errors in Lemma 4.9 are not amplified.
4. Lemma 6.3(ii), (iii): the smaller function stays convex where this is needed. Lemma 6.4: the position of z₊.
5. Section 7.7: the reductions (i), (ii), the bound (7.13), and Lemma 7.6 with the exact constant K_d.
6. Section 8.2: the averages over the scales, the order of the limits; Lemma 8.7, Case 2.
7. Section 9.3: Section 7 without the jump condition; Section 9.4: the convexity of α from minimality.
8. Lemma 10.5, Step 3b, and the uniformity in λ in Section 10.5.
9. Theorem 1.12(c): the use of the theorems on analytic cell decomposition, and the wording of "What Theorem 1.12 means".
10. Section 1.9, credits.
11. Section 2.7, Step 3 (the point z_* and the weight lambda) and Step 4 (children on the boundary of the quadrant).
12. Section 2.8, proof of (a), (iii): the ends of the interval for b_+; proof of (b), Step 4. Section 2.9: slopes at the nodes in Lemma 2.12. Section 2.10: Step 4 (the strip estimate), Step 6 (the errors e_k), Step 7 (the function F).

## Not in the paper

Formula (11) of the constructor of the constant, `constructor_A_finite.md`, `constructor_D2.md`, `constructor_D3.md`, `constructor_E.md`, `constructor_G.md`, Section 5 of `constructor_F.md`.
