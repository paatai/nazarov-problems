Curated by Paata Ivanisvili

# AUDIT — target `congruent-pieces-small-n` (N230; 22 December 2026, PT)

**Verdict: VERIFIED** (hostile audit and blind reconstruction positive for every recorded statement). N230 stays partial and STILL OPEN: the source allows pieces that are not convex or not connected.

## Recorded statements (sheet N230, "Congruent convex pieces")

(a) For no n can an equilateral triangle be divided into n congruent convex pieces with five or more sides. (b) For a prime p ≥ 5 it cannot be divided into p or into 2p congruent convex pieces. (c) Congruent convex quadrilaterals have, up to reflection, the angles (60,θ,120,180−θ), 0 < θ ≤ 90, or (60,90,90,120), or (60,30,150,120), or one of the sets {30,90,120,120}, {20,80,120,140}, {15,90,120,135}, {30,45,120,165}. Reflections are allowed; the pieces need not meet edge to edge. So for n ≤ 20: possible for 1, 2, 3, 4, 6, 8, 9, 12, 16, 18; impossible for 5, 7, 10, 11, 13, 14, 17, 19; undecided for 15 and 20.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` (part 1: Claims 1–3) | 980244abb0e38ec913f5ccf5c432987d | audited version c4c5ce80d097a78f03227f585fcfa7e2; since then only the section "Errata after the audit" was added |
| `constructor_A2.md` (part 2: Claims 4–6) | 8a5dfcee638662c3480b6477d112de98 | audited version 41e6600818e8206ccfb0e282da92a7ce; the same |
| `audit_hostile_A.md` (part 1) | 05b1ca0e1f4edac51a56513d5d4e1f46 | final 08:05 PT |
| `audit_hostile_A2.md` (part 2) | 8d48365af9a3755f054f6f7ab3995d42 | final 09:47 PT |
| `blind_reconstruction_A.md` (part 1) | dbe63465424cb4e41799e8093ca94178 | final 09:42 PT |
| `blind_reconstruction_A2.md` (part 2, first reader) | 2dda0ccab7412ade56993a24d71a5d8c | final 10:47 PT |
| `blind_reconstruction_B2.md` (part 2, second reader) | 3274f816c6de05b291c161a8b4eb6bec | 11:36 PT |

Programs: `code_A/`, `code_A2/` (constructor), `code_audit_A/`, `code_audit_A2/` (audit), `code_blind_A/`, `code_blind_A2/`, `code_blind_B2/`.

## Checks

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| Claim 1: n = p, triangles and quadrilaterals | VALID (part 1) | VALID (A, level 2; triangles by quotation of Beeson) |
| Claim 1: n = p, pentagons | VALID (part 1) | contained in Claim 4 (A leaves three families of pentagons to part 2) |
| Claim 2: at most five sides, sets of angles | VALID (part 1) | VALID (A, own exact enumeration) |
| Claim 3: second proof for n = 7 (and 5) | VALID (part 1, own program, same counts) | VALID for n = 7 (A, another method) |
| Claim 4: no pentagons, every n | VALID (part 2) | VALID (A2, level 2; B2, level 2) |
| Claim 5: n = 2p | VALID (part 2) | **VALID (B2, level 2)**; A2: triangles and pentagons only, the rest NOT RECONSTRUCTED |
| Claim 6(a): three kinds of quadrilaterals never occur | VALID (part 2) | VALID (A2, B2) |
| Claim 6(b): n ≡ 2 mod 4 | VALID (part 2) | VALID (A2, B2) |
| (c), sets {45,60,105,150}, {60,75,90,135}, {60,72,96,132}: never (Lemma 4.1) | VALID (part 1) | VALID (A, 6.2; A2, 6(a); B2, 3.3(a)) |
| (c), trapezoids only for θ = 30, 60, 90 (Lemma 4.2(b)), no parallelograms (6.1) | VALID (part 1) | VALID (B2, 3.3(f), (g)) |

*How blind.* The readers started from the statements. A opened the hints for part 1 after about half an hour. A2 opened the hints for part 2 after about one hour. B2 worked with the hints from the start and had read part 1 and the report A2, but neither `constructor_A2.md` nor the audit of part 2; its proof of Claim 5 is its own. A and B2 are by the same reader.
*Recorder.* I read B2 line by line, checked again the integer equations of its Sections 3.5–3.11, and found no gap. The recorder is also the author of the two hostile audits.

## Required fixes

All are credits and wording; no proof changes. They are in the errata of the two reports and on the sheet: part 1, R1–R4; part 2, R1–R3. **One more credit was missed by both hostile audits** and was found by the first audit of the paper (issue M1): the sum of χ(direction)·length and its additivity are in M. Laczkovich, Discrete Comput. Geom. 48 (2012), 330–372, Section 4, formula (14). I compared this with the source; it is now on the sheet and in the errata.

## Known and new

*Known:* triangles, n = p (Beeson, arXiv:1812.07014, preprint) and, in substance, n = 2p (Laczkovich 2012 with Beeson's Corollary 1); n = 5 (Z. He, December 2026, unrefereed); at most five sides (Mahlo 1908; Bernheim–Motzkin 1949); convex pieces are polygons (question 3922559 on Mathematics Stack Exchange, 2020); the additive function (Laczkovich 2012).
*New as far as we can tell:* (a) for five sides (a question of P. Majer, 2025, here for the equilateral triangle); (b) for quadrilaterals and n ≠ 5; (c).

## Not recorded on the sheet

- *The angles {30,45,120,165} never occur, for any n* (B2, Section 3.3(e)). There is one proof; I read it and found no gap. My corner search (floating point) ends for all three orders. It also ends for |ae| = |ec|, where the search of B2 does not decide: at the half vertex at the corner c of T₁ a corner a lies next to the side cb; its side ab is longer than cb, whose end b lies on ∂Δ, and its side ae is shorter than cb and has a high end. So the area argument of B2 is not needed in this case. No hostile audit.
- For n = 15 a floating-point search leaves only the angles (60,θ,120,180−θ) (`audit_hostile_A2.md`, Section 4). This is not a proof.

## Open

7 ∈ S for pieces that are not convex or not connected. For convex pieces: n = 15, n = 20 and further composite numbers; there N₁N₋₁ = 3n has admissible solutions (5·9, 6·10).

## Paper

`paper/congruent-convex-pieces` (draft 1; two paper audits, ACCEPT WITH FIXES, fixes not yet merged). Its `STATUS.md` still says that Theorem 1(a) and the case n = 2p have one check only; this is out of date since `blind_reconstruction_B2.md`. The sheet does not cite the draft. *Update (22 December 2026, 23:18 PT):* the paper is final since 11:47 PT. All fixes of both audits are applied, its `STATUS.md` lists a hostile audit, a blind reconstruction and both paper audits for every statement, and the sheet N230 cites it.

Recorded on the sheet N230 at 11:48 PT (label unchanged: verified, partial).
