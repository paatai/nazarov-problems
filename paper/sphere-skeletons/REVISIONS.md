# Revisions — paper/sphere-skeletons

## Round 1 (2026-12-07 12:57 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/ss_before_rev.tex (md5 5f52cbdcbf8932a19133e6c3e270a29b); after: `main.tex` md5
3851a49defb7aaf65a716a345df516d3, `main.pdf` md5 e79b5b8604f8082e5cddf3437ef22ce3 (21 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required) | Theorem 1.7(b); Lemma 5.2 | "if and only if" for both the maximum and the saddle criterion |
| Audit 1 R2 + audit 2 R7 (required; merged) | proof of Corollary 3.2 | a compact real-analytic arc Σ in the interior of 𝓑, with q in its relative interior, transversal to Y_{A_1}; for A near A_1, Y_A is transversal to Σ and forward orbits from Σ leave 𝓑 through the exit side without meeting Σ again |
| Audit 1 R3 (required) | after Conjecture 3.1 | the expectation about a first-variation proof replaced by an honest statement (Melnikov-type integral; finitely many conditions; not shown) |
| Audit 1 R4 (required) | §1.4 | Kidambi's three-vortex counts: Proposition 4.3 of [Kid99] |
| Audit 2 R1 + audit 1 R5 (required; merged) | §1.4 | KhN06 Proposition 1 (2n − 2 zeros with |r′| ≤ 1; 3n − 3 when no zero has |r′| = 1); LSL15 Thm 1.1 pointed out the gap (w = 1/z can create zeros with |r′| = 1), gave a new proof, and stated 3n − 3 for every r |
| Audit 2 R2 (required; = audit 1 O2) | §1.4 | "(and, for every configuration, the bounds in Remark~\ref{rem:general}(a))" |
| Audit 2 R3 (required; = audit 1 O3) | §1.4 | Platonic configurations are equilibria of identical point vortices; their stagnation points are the critical points of U_A |
| Audit 2 R4 (required) | §8 | clustered samples have FEWER maxima (N = 5: M ≥ 2 in 280/9999 clustered vs 2104/15000 uniform) |
| Audit 2 R5 (required; = audit 1 O5) | (P1) | Hatcher Prop. 2B.1(b) for the first statement; derivation of the boundary statement from Prop. 2B.1(a) |
| Audit 2 R6 (required; = audit 1 O6) | (P3); proof of Thm 1.4(e) | Euler's formula V − E + F = 2 for connected multigraphs [Die17, Thm 4.2.9]; "2 − 3 + 3 = 2" |
| Audit 2 R8 (required; = audit 1 O7) | §9 | "when A is Morse--Smale" |
| Audit 1 O1 (optional) | §1 | "a linear bound …, attained for $N=3,4,6,12$" (instead of "sharp") |

Not applied (optional): audit 1 O4, O8; audit 2 O1–O9. Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 21 pp.; metadata unchanged.

## Round 2 (2026-12-07 13:05 PT), after the round-1 re-reviews (audit 2 PASS; audit 1: one remaining change)
`main.tex` md5 7f1e0d2d97ff5b2b4bcfe9795b0962e6, `main.pdf` md5 9057780d406a64a4547025e7fa73d496 (21 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 re-review (required) | §1.4 | "when no zero has $|r'|=1$" → "when no zero has $|r'|=1$ and $r(\infty)\ne\infty$" (Khavinson–Neumann's proof gives 3n − 3 only when deg q ≥ deg p) |

