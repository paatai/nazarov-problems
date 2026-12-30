Curated by Paata Ivanisvili

# STATUS: paper/multilinear-llogl

**Status: DRAFT, paper audit pending** (version 0.1, 29 December 2026, 21:28 PT).

"An m-linear L log L theorem and sparse operators on a weighted space". 8 pages, 13 references. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14), part A2: one weight, all components, p < 2. Record: `targets/sparse-information-loss-5/AUDIT.md`, section "Part A2".

| | |
|---|---|
| `main.tex` | md5 facd9390dd9eb59922006f3e10b264f1 |
| constructor | `constructor_A2.md`, md5 af538a486fa1a83abbbf6b4660fe3648 |
| hostile audit | `EX/n028_A2_audit_hostile.md`: all claims VALID (of the constructor's proofs) |
| blind reconstruction | `EX/n028_A2_blind_reconstruction.md`, md5 ddfa40f2710b4dd64f379d40c74f1f8a: Claims 1-5 PROVED, level 1 |
| used without proof | `paper/sparse-information-loss-multilinear`, version 1.0, md5 a7fe03fe42e3dea4f53a186463b12eaf: Lemma 2.3, (5.6), proof of Theorem 2(b), Proposition 5.3, (5.2), Theorem 2(c), Corollary 4(b), Lemma 5.1 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes.

## Which proofs are in the paper

The proofs of Theorems 1 and 3 and of Proposition 5.1 are those of the **blind reconstruction**, because they are shorter and give more. The constructor proves Theorem 1 with three area integrals and has a larger interval on the right side. **So the hostile audit does not cover the proofs in Sections 2 to 4.** They were read line by line by the integrator only. The statements are confirmed twice (constructor and blind reader, with different proofs). Corollary 2 is confirmed a third time, with the same interval on both sides: the blind reader of part B proved it by another argument (Claim 8 there, `EX/n028_B_blind_reconstruction.md`, Section 15). The integrator derived all proofs in Sections 2 to 5 a second time after writing them (21:56 PT) and found no error.

From the constructor and the audited text: Theorem 4 (upper bounds), Corollary 5. From the hostile auditor: Remark 5.2.

## Points that a paper auditor should attack

1. Lemma 2.1: the difference of the two kernels is odd; the bound of v(.,t) in L^2, uniformly in t.
2. Lemma 2.2: the algebra, and the sign of the sum over i, k with i different from k.
3. Proposition 3.1, Step 1: the power t^(m+2), and the path from (x,t) to (0,1).
4. Step 2: the part of f far away. Only |V(x)-v(0,1)| is small; v(0,1) itself is part of Z.
5. Step 3: the sign of the divergence, the outward normal vector on the graph, the limit s to 0.
6. Step 4: the order of the constants: C_2, C_3 depend only on m; then eps(m,delta); then c(m,delta).
7. Proof of Theorem 1: the sets E_J cover I and are disjoint; the same interval I on both sides.
8. Lemma 4.1: (i) needs beta^m <= tau P; the exponent e in (iii) is positive also for n = 1; the order eta, then tau.
9. Theorem 3(b): E is any cube in J of comparable size, not only a gap of f. This is stronger than the constructor's gap lemma.
10. Section 5: (5.2) and (5.3) are quoted from the one-weight paper. Check that they hold for p < 2 in the form in which they are used, and that nothing there needs p >= 2.
11. Theorem 4(c): the families in the examples of the one-weight paper are 1/8-porous.
12. Remark 5.2: the condition passes to subfamilies (needed for the splitting into thin families).
13. Section 1.3: the attribution for m = 1. Stein's note (1969) was read at the source; the paper of Jodeit, Kenig and Shaw was read in the introduction and Section 2 only.

## Changes against the audited statements

* Theorem 1: the same interval on both sides (constructor: the double interval on the right side).
* New: Theorem 3 (local lower bound), stated for its own sake; Corollary 2 (maximal function).
* The remarks C1 to C5 of the hostile audit are taken into account: f not identically zero (C1), credits for m = 1 (C2), no thinness in the packing (C3), "on the line" and p > 1 (C4), the exact range of the older result (C5).
