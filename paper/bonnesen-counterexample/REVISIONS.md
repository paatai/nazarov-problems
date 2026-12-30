Curated by Paata Ivanisvili

# Revisions — paper/bonnesen-counterexample

## 29 December 2026, 15:25 PT: dead link marked

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 20.

1. reference: the public repository is no longer accessible (line 1178 of the text before)
   Old:
```tex
bonnesen-analytic-bodies-of-revolution-joint-rigidity.md}.
```
   New:
```tex
bonnesen-analytic-bodies-of-revolution-joint-rigidity.md} (no longer public on 29~December 2026).
```

md5 before: `main.tex` b99d7e27b87eba004a108906e74583ee; after: `main.tex` 89c753434d1b3295a5de9385e37c265c, `main.pdf` 788b3d74a4355a33656607e824120b9d, 26 pages. Every old string occurred exactly once.

## Credit added (22 December 2026, 16:48 PT)

Before: `main.tex` md5 14e473a34598260af85bf7d28d8c3361, 25 references. After: `main.tex` md5 b99d7e27b87eba004a108906e74583ee, 26 pages, 26 references.

1. Section 1.5, last sentence
   - Old:
```
As far as we know, Theorem~\ref{t:lower} for even $k$ and Theorems~\ref{t:equator} and~\ref{t:three} are new.
```
   - New:
```
As far as we know, Theorem~\ref{t:lower} for even $k$ and Theorems~\ref{t:equator} and~\ref{t:three} are new, with one exception: for two bodies of revolution with parallel axes the statement of Theorem~\ref{t:equator} on real-analytic boundaries was proved before us by A.~V\'azquez Velasco \cite{Vaz26} (19~December 2026; not refereed, not checked by us). He needs the equality of the two functions only for directions in a sequence that tends to the axis.
```
2. Bibliography: new entry [Vaz26].

## Independent reading of the complements (22 December 2026, 05:37 PT)

Before: `main.tex` md5 cc2110650223f7510a40534371220230, 26 pages, 24 references. After: `main.tex` md5 14e473a34598260af85bf7d28d8c3361, 26 pages, 25 references.
`AUDIT_paper_3_complements.md` (Sections 1.5 and 9): ACCEPT WITH FIXES, fatal 0, major 0, minor 7, all applied. No theorem and no number of a statement, equation or section changed; in the proofs only two letters (points 6, 7) and one reference (point 5). Exact text: `code_audit3/fixes.diff`.

| Point | Place | Change |
|---|---|---|
| 1 | abstract, last sentence | the condition d ≥ 3 added (for d = 2 the sentence is false: bodies of constant width) |
| 2 | Section 1.5, consequence of Theorem 4 | the same condition added |
| 3 | Section 1.5, k = 1 | "another body of the same constant width" |
| 4 | Section 1.5, after Corollary 2 | "oscillate more and more" explained: a quotient ‖·‖_k/‖·‖₀ is unbounded along the sequence of pairs; convergence in C^∞ said |
| 5 | Section 9, first paragraph; before (9.7) | a smooth even function of ϱ is a smooth function of ϱ²: said and cited, new entry [Whi43] |
| 6 | Lemma 9.1(ii) and its proof, Section 9.3 | the function Γ is now Ω, because Γ is the gamma function in Lemma 9.2 |
| 7 | Section 9.3, Conclusion | the body is called K; i was an exponent in the same lines |

## Final version (22 December 2026): paper audits 1 and 2 merged, complements added

Before (draft 1, the audited text): `main.tex` md5 0b28e9a02698fd707e4c5ccc960ee24e, 19 pages, 23 references. After: `main.tex` md5 cc2110650223f7510a40534371220230, 26 pages, 24 references.
Audit 1: ACCEPT WITH FIXES, fatal 0, major 0, minor 9 (m1–m9). Audit 2: ACCEPT WITH FIXES, fatal 0, major 0, minor 11 (1–11). All 20 points are applied, also the optional title and the optional remark on notation. No theorem and no proof of draft 1 changed in substance. The numbers of Theorems 1 and 2, of Corollary 1 and of everything in Sections 2–8 are the same; Section 1.5 is new, so the old Sections 1.5–1.7 are now 1.6–1.8.

**Fixes** ("1-m1" is point m1 of audit 1, "2-1" is point 1 of audit 2)

| Request | Place | Change |
|---|---|---|
| 1-m1, 2-1 | abstract | "the bilinear form on odd functions … has non-trivial zero divisors among smooth functions" (text of audit 2) |
| 1-m2 | proof of Lemma 2.1 | at the poles: the eigenvalues p_H, q_H are bounded from below, then continuity |
| 1-m3, 2-7 | Figure 1 | the picture shows an example in ℝ³ |
| 1-m4 | Lemma 3.1, Section 7.3 | 𝒰₀ and 𝒰 are open |
| 1-m5, 2-8 | Section 4.2 | from (4.5) on only those x for which y_±(x) ∈ J (sentence of audit 2, because it covers (4.5) as well) |
| 1-m5 | Section 4.3 | reason for T(z) ∈ J: T(z) > z − 1/40 ≥ 3/8 |
| 1-m6 | proof of Lemma 7.5 | 𝒩 was chosen so small in Proposition 2.4 |
| 1-m7, 2-9 | Section 7.3, not congruent | why the orbits are open (text of audit 1, which is shorter; checked, also for points in the plane of the two axes) |
| 1-m8 | title, short title, `pdftitle`, Corollary 1 | "Bonnesen's uniqueness question", because his question on constant functions is open; the reference [BQ] of `paper/bonnesen-klee-uniqueness` is updated |
| 1-m9, 2-11 | source, after Section 1.4 | the internal comment is removed; its place is taken by the new Section 1.5 |
| 2-2 | after Theorem 1 | what the proof of Theorem 2 of [NRZ13] gives: smooth, positive curvature, close to the ball |
| 2-3 | Section 1.3, Projections | reworded ("even" was ambiguous); the idea is credited to [GV94], [GSW97], as in [RY13] |
| 2-4 | Section 1.3, Even dimensions | the maximal sections agree for directions close to the axis; the general idea of [NRZ13] is from [RY13] |
| 2-5 | Section 1.4 (a) | version 1.1 of [Iv] says itself that Lemma U is false |
| 2-6 | Section 1.4 (a), c_L → 0 | the linear parts of a and b are subtracted first |
| 2-10 | Section 7.3 | 𝒲 may be assumed open |
| 2-11 | Section 1.7, questions (1), (2) | Theorem 5 is a partial result for (1); in (2) no body can be a body of revolution, by Section 1.5 |
| 2, optional | Lemma 4.1 to Section 8 | the kernel ϰ is now 𝒦 (one macro), because κ is the volume of a ball |

The facts in 2-2, 2-3 and 2-4 were read again in [NRZ13] (Section 4 with (8), (9) and Proposition 3), [RY13] (Section 2) and [ANRY23] (Section 6).

**Additions: the complements of the target `bonnesen-complements`** (check of the printed text: `SECOND_CHECK_optional.md`)

| Place | Content |
|---|---|
| Section 1.5, Section 9.1 | Theorem 3: maximal sections and projections of every dimension k |
| Section 1.5, Sections 9.2, 9.3 | Theorem 4: equal M and P for two bodies of revolution about one axis force equality to infinite order at the equator; congruence for real-analytic boundaries of positive curvature, also if only one body is a body of revolution |
| Section 1.5, Sections 9.4, 9.5 | Theorem 5, Corollary 2: equal central sections in addition, odd d, near the ball |
| abstract, after Theorem 1, Section 1.8, references | one sentence each; new entry [Gro96] |

These sections were not in the draft that the two paper auditors read. Audit 2 (finding 11) says that their proofs need a new reading if they are added. This reading is done, see the section above.

**Files.** `complements/` (the draft of these sections, 04:27 PT) is removed, because its text is now in `main.tex`; its test program is in `code_second_check/`.
