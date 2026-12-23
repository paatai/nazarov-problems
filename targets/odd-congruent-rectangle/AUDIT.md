Curated by Paata Ivanisvili

# AUDIT — target `odd-congruent-rectangle` (by-product of N230; 22 December 2026, PT)

**Verdict: VERIFIED** (hostile audit and blind reconstruction of level 1 positive). The result is not about the question of N230; it stands as a by-product on the sheet N230.

## Statements

1. If a rectangle is divided into an odd number of congruent convex polygons (reflections allowed, not necessarily edge to edge), then the polygons are rectangles.
2. Let Ω be a polygon in which opposite directions have the same total length, divided into an odd number of polygons congruent to Q, convex or not. Call two sides of Q equivalent if their directions differ by ± a root of unity of odd order. Then the signed sum of the lengths is 0 in every class.
3. A square can be divided into n ≥ 2 congruent convex polygons that are not rectangles if and only if n is even.
4. For a prime p ≥ 3 the p parallel strips are the only division of a square into p congruent convex polygons.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | f9142a1ad667565ab5bb5fb80eb90ac5 | audited version cb05b766a2ceba3a3733bc6aa6a40927; since then only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | af98f09e86f50fc90634719b3eab72bb | final 08:48 PT |
| `blind_reconstruction_A.md` | 91cd934465e1d03e1c8dede803a48f5a | level 1 (hints not opened), proofs 08:36 PT, literature 08:43 PT |

Programs: `code_A/` (constructor, a control), `code_audit_A/` (audit). No proof uses a computation.

## Checks

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| 1 | VALID | VALID, own proof (group ring of the directions modulo roots of unity of odd order; four kinds of pentagons) |
| 2 | VALID | VALID, own proof |
| 3, 4 | VALID | VALID, own proofs |

*Recorder.* I read the report, the audit and the reconstruction, and checked again the step modulo the prime over 2, the separation of the classes and the case of quadrilaterals. I did not repeat the case analysis for pentagons.

## Required fixes

F1–F4 of the audit (credits and wording; no proof changes) are in the errata of `constructor_A.md`. One more credit is added there: the additive function of Laczkovich (Discrete Comput. Geom. 48 (2012), Section 4, formula (14)).

## Known and new

*Known:* 3, 5, 7, 9 pieces in a square and 3, 5, 7 in a rectangle (Maltby; Yuan, Zamfirescu, Zamfirescu; Maldonado, Roldán-Pensado); triangles (Monsky); right trapezoids in a square, and at least six sides (Rao, Ren, Wang, who announced the case of pentagons).
*New as far as we can tell:* Statements 1 and 2, and Statement 4 for p ≥ 11. Statement 1 answers Conjecture 1 and Question 2 of Rao, Ren and Wang (2020), Statement 4 answers Problem 4 of Yuan, Zamfirescu and Zamfirescu (2016).

## Open

Danzer's question for five pieces that are not convex; which convex pentagons and quadrilaterals can divide a rectangle into an even number of pieces.

Recorded on the sheet N230 (section "Finite results, and a by-product") at 11:48 PT. There is no paper yet.
