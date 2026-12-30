Curated by Paata Ivanisvili

# STATUS: "The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse", version 0.9

**Status: DRAFT, paper audit pending** (two independent paper audits to follow)

Version 0.9, 30 December 2026, 12:16 PT. Problem N104 (Bobkov and Nazarov 2007, Section 1, p. 55): solved, the answer is yes. Every text on this result has to repeat the limits: (1.1) is used for half-space cuts of convex bodies in all higher dimensions and not for the set A; for the volume alone the Brunn–Minkowski inequality can take the place of (1.1); the reduction to segments is the known proof (Nazarov, Sodin, Volberg; Bobkov, Nazarov; Fradelizi); "necessary" and "needed in unboundedly many dimensions" are proved for the class of homogeneous measures only.

| | |
|---|---|
| Pages | 15, `amsart`, 17 references |
| md5 | `main.tex` 2c83b779692312d7c8f127e3a461ef99 (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Target | `targets/dilation-self-improvement-3/` (AUDIT.md there) |
| Sources | `constructor_v1_audited.md` (819f63e610b14709c93263ee77160b27), `constructor.md` (version 2, ce9dae84768f5ee277deea57ae40d74f), `audit_hostile.md` (8ef6847ea368e2ca9f573cad8105b694), `blind_reconstruction.md` (e94126d8b08e271837d18913fa224b51) |

A new folder was chosen, because `paper/dilation-from-dimension-free/` holds a final paper with other theorems, which other texts quote by number.

## Numbers here, in the target and on the sheet

| Paper | Target | Sheet |
|---|---|---|
| Theorem 1.1 (volume, weak hypothesis) | Theorem 1, Corollary 1 | Theorem 1 (with (1.1) as hypothesis; the weak form in a remark) |
| Theorem 1.2 (homogeneous measures, equivalence) | Theorems 1, 2, 2', Corollary 2 | Theorem 2 |
| Theorem 1.3 (weaker hypotheses) | Theorem 3 | Theorem 3 |
| Proposition 1.4 (number of dimensions) | Proposition 3 | text after Theorem 3 |
| Theorem 1.5 (log-concave measures) | Theorem 4 (i) to (iv) | Theorem 4 |
| Remark 7.1 | Theorem 4 (v), (vi) | not on the sheet |

## Which proof is taken from where, and who has read it

"Both checks" means: hostile audit of the constructor's proof and independent proof by the blind reader. All proofs were also derived again by the integrator.

| Place | Proof | Read by |
|---|---|---|
| Proposition 2.3, first case | constructor, with the single limit c = m^(1/4) of the blind reader | both checks |
| Proposition 2.3, second case | blind reader (Section 2 there), shorter than the constructor's | blind reader, integrator |
| Lemma 3.2 (densities on thin slabs) | constructor's Lemma B, moved from the limit measure to each body | the computation: hostile audit; **the arrangement: integrator only** |
| Lemma 4.1 (inequality on a segment) | shorter version of Lemma 3 of the blind reader, with one point y in place of the levels | the statement: both checks; **this proof: integrator, and the reader of `check_sheet_proof.md` (for α = n)** |
| Proposition 5.1, Step 1 | constructor's Lemma A | hostile audit; the blind reader has a variant |
| Proposition 5.1, Step 2 (limit) | concave densities converge, no discussion of atoms | **integrator; for the volume also the reader of `check_sheet_proof.md`** |
| Proposition 6.2 (smooth densities) | constructor | hostile audit; the blind reader has other tubes |
| Lemma 6.3, Proposition 6.4 (general densities) | constructor's Appendix, with C2 | hostile audit; the blind reader has another proof |
| Theorem 1.3 (a), (d), (e) | constructor | both checks |
| Theorem 1.3 (b), (c), Lemmas 8.1, 8.2 | constructor | hostile audit; the blind reader has other lemmas |
| Proposition 1.4, second part | blind reader (Section 11 there) | blind reader, integrator; the constructor's variant: hostile audit |
| Theorem 1.5 | constructor, with C1 | both checks |
| **Section 10, last remark** (exponentially small sets) | constructor's remark after Proposition 1*, with a written proof by the integrator | **integrator only** |
| Remark 7.1 | constructor's Theorem 4 (v), (vi) | hostile audit |
| Remark 9.1 | heuristic argument of the hostile auditor | marked as heuristic |

## Points that a paper auditor should attack
1. Lemma 4.1: the choice of y, the inequality z ≤ e', the case in which only one end point of the gap J₀ belongs to C, and the choice of b.
2. Proposition 5.1, Step 2: no loss of mass, the case a = b, and the use of Lemma 3.2 for every K_j when p vanishes on a part of the cone.
3. Lemma 6.3, Step 1 (differentiability at the point of contact), and Step 4 of Proposition 6.4 (gluing of the slices, also for Γ = ℝⁿ).
4. The last remark in Section 10.
5. Credits: is the passage from (1.1) for caps to the log-concave form of the Brunn–Minkowski inequality known in another form?
6. The wording of Sections 1.6 and 10 (what is claimed and what is not).
