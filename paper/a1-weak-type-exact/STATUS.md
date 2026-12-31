Curated by Paata Ivanisvili

# STATUS — paper/a1-weak-type-exact

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**30 December 2026, 20:52 PT: dated note (version 1.01).** Section 12, “Open questions”, item (1): for dyadic intervals the function Q ↦ C(Q) is not definable in an o-minimal expansion of the real field on any interval (1, 1+ε). Source: `paper/a1-weak-type-definability`, Theorem 1.1 (final, version 1.0, two independent paper audits). One reference is new, [NF]. No theorem, no proof and no number of a statement or formula of this paper was changed. The note was not read by the auditors of this paper. The md5 of `main.tex` of version 1.0 is `61f8bcff6158e92f387ccba4d79762e7`.

Version 1.01, 30 December 2026, 20:52 PT; version 1.0: 07:07 PT. "On the exact Bellman function of the weighted weak-type (1,1) estimate for martingale transforms". 60 pages, 22 references, `amsart`. Problem N027, source (b): Nazarov–Reznikov–Vasyunin–Volberg, Anal. PDE 11 (2018), arXiv:1612.03958, §3.2. Target: `targets/a1-weak-type-exact`.

| File | md5 |
|---|---|
| `main.tex` | `5e2fa0bc2d7207db0efab59d665291f2` |
| `main.tex` of version 1.0 | `61f8bcff6158e92f387ccba4d79762e7` |
| `main.pdf` | `325c3f153c803211a37f71f5f861f21c` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | `526852157328ad3f61be765af4be754e` |
| `AUDIT_paper_2.md` | `ed63872af65d227fdfd00c24326d5db4` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes.

## The two paper audits (30 December 2026)

Both auditors read version 3 of the draft (md5 c64aac485a3e6ef1573ce55bab8fcb91) completely and derived every proof again: no fatal and no major issue; all theorems, propositions and lemmas VALID. No statement became weaker. One constant is better now: 66 in place of 486 in Theorem 1.11(a), as the proof gives it. All numbers of theorems, lemmas and equations are unchanged. Merger: paper auditor 1. Exact old and new texts: `REVISIONS.md`.

| No. | Place | What | From |
|---|---|---|---|
| 1 | Lemma 2.1(d), proof | ε = 0 is not allowed for signs, and it is not needed. | Audit 1, issue 2 |
| 2 | Lemma 2.1(e), proof | For signs U is not known to be concave in x for fixed y; concavity in a and in b is enough. | Audit 1, issue 1 |
| 3 | Section 1.9 | [Os17] treats the Brownian filtration and regular trees, not general filtrations; his constant contains 2^d. Checked by the merger in the author's copy (Theorem 1.2, Definition 5.2, Theorem 5.3). | Audit 2, issue 2 |
| 4 | Section 1.9 | Credit: Lerner, Nazarov, Ombrosi. | Audit 1, issue 4; Audit 2, issue 3 |
| 5 | References | New entry [LNO]. | Audit 1, issue 5; Audit 2, issue 3 |
| 6 | References | DOI of [LOP] (record checked). | Audit 2, optional 2 |
| 7 | Theorem 1.11(a) | The proof (Proposition 3.6) gives 66 in place of 486. | Audit 1 and Audit 2, optional 1 |
| 8 | Proof of Theorem 1.11(a) | The same. | Audit 1 and Audit 2, optional 1 |
| 9 | Section 2.10, taut string | The mesh was not used. | Audit 1, issue 7 |
| 10 | Section 3, first paragraph | A separately concave function is bounded below on rectangles; so an upper bound gives continuity (used in Lemma 3.1(b)). | Audit 1, issue 9 |
| 11 | Remark 5.8 | (1.21) also for a = b. | Audit 1, issue 6 |
| 12 | Section 12, lower bounds | The number used for Q = 1.2. | Audit 1, issue 8 |
| 13 | Section 12, upper bounds in decimals | Where the error δ enters, the bound for U, and the reason for the constant with the factor Q. Both texts joined. | Audit 2, issue 1; Audit 1, issue 3 |

Where the reports have different texts for one place (changes 4 and 13), the texts were joined. In change 13 the reference to Lemma 3.9 is replaced by a direct reason, because Lemma 3.9 gives the bound without the factor Q. The author's copies of [Os17] and [Os21] were opened during the merge: change 3 and the constant 1/432 are correct.

Not applied (optional items of audit 2): deleting two unused macros; a short abstract for the listing at the arXiv (it is in `AUDIT_paper_2.md`, O4); a sentence on Domelevo–Petermichl; sharper upper bounds from runs without an audit. Optional items 2 and 3 of audit 1 (two short remarks) were not applied either.

The programs of audit 1 are in `code_audit1/`. Audit 2 left no program files.

## Records of the earlier versions

Version 3 of the draft: 30 December 2026, 05:16 PT, 60 pages. Version 2: 01:01 PT, 52 pages, md5 7d936b0a7a3c8ce7a83fd667c3bdaeff.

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
| `n027_S2_audit_version.md` | `985f87ba522633464f595b6261626cb2` |
| `n027_S_audit_hostile.md` | `8d1f51836c7f724b28f2c5729c4ac1b7` |
| `n027_S_blind_reconstruction.md` | `c7c2e129efce394d688ee0f9de53d48e` |
| `n027_E2_audit_version.md` | `54617a4c045d660a0a830b0d9a871d81` |
| `n027_E2_audit_hostile.md` | `e6d76aeb3ca9b8d3dc6408abbe9bfbd6` |
| `n027_E_cert_blind_reconstruction.md` | `f4dba3f2e5d8837ac7d7ceae24c55ed6` |
| `targets/weak-type-supersolution/constructor_A_asymptotics.md` | in the repository, commit 801b507b2 |

## How often the statements were checked

| Theorem of the paper | Source | Hostile audit | Blind proof |
|---|---|---|---|
| 1.1, 1.2 (all finite trees) | constructor, Theorem 3 | auditor 1 | reader 1 |
| 1.3 (size of C*) | Theorem 4 | auditor 1 | reader 1; his proof is in the paper |
| 1.4 (all dimensions, strict inequality) | Theorem 5; (b) in the stronger form of reader 1 | auditor 1 (weaker form of (b)); the integrator read the stronger form | reader 1; his proof is in the paper, except Lemma 7.7 |
| 1.5 (values on a part of the domain) | Theorem 1 | auditor 1 | reader 1 |
| 1.6(a), (b) (C > 2Q; Q → 1) | Theorem 2 | auditor 2 | reader 2 |
| 1.6(c) (Q → ∞) | d = 1: target weak-type-supersolution; d ≥ 2: Theorem 8 | d = 1: own audit; d ≥ 2: auditor 2 | d = 1: yes; d ≥ 2: reader 2 |
| 1.7 (least solution ordered by the slope) | recursion file, Theorem 10 | auditor 3 | reader 3 (with K + ⌈Q−1⌉ steps in place of K) |
| 1.8 (the constant for every given Q) | target a1-weak-type-constant, Theorem 1, Corollaries 2-4 | constant auditor (VALID) | constant reader (all four claims, level 1, other method); he takes the error bound of Theorem 1.7(b) as given |
| 1.9 (certified bounds, d = 1) | same target, constructor_D.md (Theorem D1), constructor_F.md (Theorems F1, F2) | auditor of D and F (VALID, five small issues, carried out) | reader of D and F (all statements, level 1) |
| 1.10, d = 1 | auditor of D and F, his Section 4; uniqueness: auditor of E; formula: `n027_S2_audit_version.md`, Proposition 3.1 | auditor of E: VALID WITH FIXES; auditor S (formula): VALID WITH FIXES; fixes built in | reader of E (existence, formula C = 2Q+2C²Var, converse); reader S (existence, uniqueness, formula (1.20)); his proof is in the paper |
| 1.10, d ≥ 2 | blind reader S (existence, uniqueness, formula); converse: proof for d = 1 without change | no | one proof only |
| 1.11(a) (boundedly many jumps) | `n027_S2_audit_version.md`, Theorem 1; Lemma 3.2: auditor S (his Lemma A) | auditor S: VALID for the recursion with saturated jumps, Issue I1 for all weights | reader S for the recursion with saturated jumps (also with 66); the step to all weights has one proof (auditor S) |
| 1.11(b) (exponents) | the same, Theorem 2 | auditor S: VALID, every d | reader S, every d, other method; his proof is in the paper |
| Remark 2.15 (C(Q) computable for rational Q) | integrator | no (both paper audits: VALID) | no |
| Upper bounds in Section 12 | `constructor_E.md` | auditor E2: VALID, own program | not reproduced; the paper says that it does not prove them |
| 1.12 (boundary value problem) | Theorem 7 | auditor 2 | reader 2 |
| 1.13(a), (b) (no finite formula) | Theorem 9 | auditor 2 | reader 2; his proof is in the paper |
| 1.13(c) | auditor 2, Section 6, Issue 3 | read by the integrator | no |
| Proposition 2.7 for d ≥ 2 or \|ε\| ≤ 1 | auditor 1 and reader 1 for d = 1, signs; extension by the integrator | no | no |

The integrator of this paper was hostile auditor 1 of the target. He is not an independent reader of the parts that he audited.

## Places where the paper differs from the audited texts

All twelve were derived again by both paper auditors: VALID.

1. **Lemma 7.7** (∫₀^Q dm/(c*−r) = ½, also for the smaller function): new short proof by the integrator. It replaces Lemma 19.2 of blind reader 1. Read by nobody else.
2. **Lemma 7.4, Proposition 7.5:** the argument of blind reader 1 (his 18.1, 18.2), written for one jump and with Lemma 2.5 in place of his general splitting.
3. **Theorem 1.7(b), proof in 2.6:** K steps come out directly from the choice k(p) = K for small p. Auditor 3 (Issue 4) has another proof for K steps; blind reader 3 has K + ⌈Q−1⌉ steps.
4. **Section 9:** one proof for all d ≥ 1. The sources have the case d = 1 (audited and reconstructed on 22 December) and changes for d ≥ 2. Constants in (9.10)–(9.12) and the three cases of Lemma 9.7 were written again. Numerical test of Lemma 9.7 and of the concavity (C4) for d = 1, 2, 3 (random points, four choices of parameters): no violation.
5. **Section 11:** the proof of blind reader 2, with Lemma 2.4 in place of his general splittings; so only one jump has to be considered. Numerical test of (11.5) for d = 1, 2, 3: no violation.
6. **Proposition 2.7:** stated and proved for all d and for both classes of multipliers; the condition g(b,b) ≥ 0 for b ≥ 2 is included (without it the statement is false).
7. **Lemma 10.2:** the link between the problem in five variables and the problem in three variables (from audit 2, Section 3).
8. **Section 2.7:** the barrier proof of the constructor, with the short argument of the constant auditor (his Section 3.1) for the splittings that leave the quadrant. Lemma 2.11 is from Section 5 of the blind report. The integrator re-derived this proof and the proof of the blind reader line by line. The text of Section 2.7 itself was read by nobody else.
9. **Sections 2.8, 2.9:** the proofs of constructors D and F in the notation of the paper, with the corrected sentence of the auditor (his issue 1) in the proof of (a), and with Lemma 2.8 in place of a separate proof for the box problem. The text was read by nobody else.
10. **Section 2.10:** the converse part of Theorem 1.10, now stated for every d (the proof uses only concavity in a and in b, g(0,b) = Q − b/2, g(b,b) ≥ 0 and Lemma 2.13), and the taut string for d = 1. The formula λ′ = q² and the form of the error estimate are by the integrator. Read by nobody else.
11. **Section 3:** the proofs of blind reader S (his Sections 1 to 5), written for the true class of weights: "data of order ≤ n" and Lemma 3.2 for n < ∞ are from Lemma A of auditor S. By the integrator: Lemma 3.2(b) in one form for all n ≤ ∞, which says that g_n is the least function among all separately concave ones (Step 2 uses the iteration of reader S with the function ĝ_{n−1} in place of g_{n−1}); Lemma 3.3(b); the form (3.10) of the gain of one jump. Read by nobody else.
12. **Remark 2.15:** by the integrator.

## Not in the paper

Formula (11) of the constructor of the constant, `constructor_A_finite.md`, `constructor_D2.md`, `constructor_D3.md`, the certificate of `constructor_E.md`, `constructor_G.md`, Sections 2 to 4 of `n027_S2_audit_version.md` (other proofs; numbers), Section 5 of `constructor_F.md`.
