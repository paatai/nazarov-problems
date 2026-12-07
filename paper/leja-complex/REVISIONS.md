# Revisions — paper/leja-complex

## Round 1 (2026-12-07 13:11 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/lc_before_rev.tex (md5 ec66bcd9bb0309b8a33145205486b6a7); after: `main.tex` md5
c2799049607de4b4d50018b4d792a810, `main.pdf` md5 ae7d9ceee2080013c28cbc339395312f (15 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required) | Prop. 5.2(a) | the chain split into two separate bounds (the middle inequality fails for D > 2r) |
| Audit 1 R2 (required) | introduction, "A missing lemma …" | hedged: separation from y_0 does not suffice for the Key Lemma's conclusion, and under a lower bound for Sudler products not for any C(D/Δ)^A |
| Audit 1 R3 = audit 2 R1 (required; audit 2's fuller minorant text) | Remark 7.9; `STATUS.md` | Hauke v1 numbering: §2.2, (19)–(21); minorant (29) with Corollary 5(i), pseudo-concavity (28); proof of (32) |
| Audit 1 R4 + audit 2 R4 (required; merged) | introduction, "Novelty" | restricted to Leja and τ-Leja sequences; Calvi–Phung and Irigoyen [Thm 1.3, Cor. 1.4] credited for polynomial bounds on conformal images of disc Leja sequences (not Leja sequences of K) |
| Audit 1 R5 + audit 2 O3 (required; merged) | related work, "The real line" | the AN example: I_τ grows exponentially in q, and D/Δ also grows exponentially; cited [AN, §§3, 5] |
| Audit 2 R2 (required) | §1 (Pouchol) | "stated in the unrefereed preprint … is admissible …; this is conditional on [Po]" |
| Audit 2 R3 (required) | bibliography; `STATUS.md` | [Ha] Acta Arith. 204 (2022) 41–82; [Ir] Ann. Polon. Math. 119 (2017) 23–47; [Ch15] LNCS 9213 (2015) 109–128 |
| Audit 2 O1, O2, O4, O5; audit 1 O2, O6 (optional) | Remark 4.2; §9; Remark 6.1(2); related work; [AN] bibitem; §1.3 | "is at most … times the factor"; "already for τ = 1 and four points"; τ < 1 admissibility by continuity; "states the lower bound"; "Page references"; "started at an arbitrary point of the open disc" |

Not applied (optional): audit 1 O3 (longer [Ir] title; audit 2 reports the current title is the published one), O5/audit 2 O6 (code docstring).
Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 15 pp.; metadata unchanged.
