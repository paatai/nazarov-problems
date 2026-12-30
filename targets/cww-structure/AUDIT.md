Curated by Paata Ivanisvili

# AUDIT: complete description of the Bellman function B on (1, √3) (problem N034)

**Verdict: verified (passed hostile audit and blind reconstruction).** Both checks were made on 29 December 2026 by automated readers. The paper `paper/cww-structure` is final (version 1.1, 29 December 2026, 23:02 PT; two independent paper audits). It contains a proof that is put together from three proofs (constructor, hostile auditor, blind reader), with new programs; see section 4.

## 1. What was claimed

*Theorem A.* There are disjoint compact arcs I_s, s ≥ 0 dyadic, I_0 = {1}, with dense union in (1, √3). (1) Order, density, q_s < r_s, positive measure of the complement. (2) Every point of an arc has exactly one extremal splitting; its ends lie in the arcs of the two dyadic neighbours of s (for integers: in I_{s-1} and beyond √3); the other points have none. (3) Recursion, analyticity on the arcs, finite sum. (4) Error 16^{-n}, gaps 2^{-n}, arcs 8^{-n}. (5) B is C¹ on (1, ∞), corner at 1, L = log(-B'e^{x²/2}) absolutely continuous. (6) c = 1/(2(Φ(1)-V_0)), the value of Eriksson. A1-A8: the steps of the proof.

Files: `constructor_A.md` (md5 7da2197c4acc82afdd66ea6dc1283dbb), `blind_statements_A.md` (md5 281c5bd79e44089652b2907173ae61c2), `code_A/`.

## 2. Verdicts of the two checks

Hostile audit: `n034_audit_hostile_A.md` (md5 3817fa92b22fbad7e13ebcf8f32689c8), started 17:26 PT, no fatal error, twelve fixes F1-F12. Every certified inequality was run again and certified a second time with own programs. Blind reconstruction: `n034_blind_reconstruction.md` (md5 838d56eaf9f476fad59dea7ca3c92fb0), level 1 (only the statements were read), started 17:26 PT, last revision 19:24 PT; own proof and own programs for all items.

| item | hostile audit | blind reconstruction |
|---|---|---|
| Theorem A (1), (2) arcs and extremal splittings | VALID WITH FIXES (F1-F6, F8) | PROVED (certified computation) |
| Theorem A (3) recursion, analyticity, finite sum | VALID WITH FIXES (F8) | PROVED |
| Theorem A (4) rates | VALID | PROVED |
| Theorem A (5) regularity | VALID WITH FIX (wording, F12) | PROVED |
| Theorem A (6) constant c | VALID WITH FIXES (F1-F5); credit F11 | PROVED (certified computation) |
| positions of I_1, I_2, I_3 | VALID | confirmed (sharper) |
| A1 density of the gain | VALID | PROVED |
| A2 four points | VALID | PROVED, another reduction |
| A3 contact chain, c ≥ c_* | VALID | PROVED |
| A4 functions H_i | VALID WITH FIX F1 | PROVED WITH CHANGED CONSTANTS |
| A5 trees, strong inequality | VALID WITH FIXES (F7, F9) | PROVED (other domains) |
| A6 arcs in one zone | VALID WITH FIXES (F3, F4, F6, F8) | PROVED |
| A7 global function, B = B-hat, c = c_* | VALID WITH FIXES (F1, F2, F5) | PROVED (monotonicity instead of the minimum principle) |
| A8 fine structure | VALID WITH FIX F8 | PROVED |

*Corrections of statements.* (a) The slope of λ at a_1 is -682.3·T_1³, not about -635·T_1³ (blind reader; the second value belongs to another point of the arc). (b) The numerical limits in section 11 of the constructor were wrong in the third digit (F10): the correct ones are 0.31604 for q_{i+1}, 0.20016 for r_{i+1}, 0.12648 and 0.09281 for the two scaled λ-values. (c) "B'(1-) ≥ -1/2" must read "every limit of (B(1)-B(x))/(1-x), x ↑ 1, is ≥ -1/2".

## 3. Where the fixes of the audit were carried out (numbers of the paper)

| fix | content | in the paper |
|---|---|---|
| F1 | range of sup abs(g_a) | Proposition 4.4: the bound K_i - sup abs(g_a) > 0 is checked for every b of the range ½ ≤ ζ ≤ ζ_E; beyond ζ_E only R < 0 for all a in N_i is used (part (d)) |
| F2 | unproved constant for all zones i ≥ 10 | replaced by integral formulas for the remainder: Section 10.2 (2), `scaled.py` (`rem`) |
| F3 | monotonicity in r of a chain | no longer needed: Lemma 6.2 and Proposition 6.3 use a criterion at a fixed slope |
| F4 | tails of the chains | new tail estimate in the proof of Proposition 6.3 |
| F5 | undefined values skipped in minima | `scaled.py` (`fin`): every undefined value raises an error; Section 10.2 (3) |
| F6 | case q_{i+1} = right end of the domain; continuity there | Corollary 5.7 (a jump is only possible at e_{i+1}), Proposition 6.3 (d), Corollary 6.4 (b), (d) |
| F7 | "one concave corner" | avoided: Section 5 works with the inverse functions X_s, which may be constant on intervals |
| F8 | interior points, analyticity | Corollary 6.4 (d); Section 9.2, part (iii) |
| F9 | uniqueness of the maximizing pair | Lemma 5.3, condition (5.3), checked on every level (C4) |
| F10 | wrong digits | Section 11, new values |
| F11 | credits to Eriksson and to Nazarov-Vasyunin-Volberg | Section 1.5; also Sections 4.2 and 5.3 |
| F12 | wording | Theorem 1.1 (v), Section 9.2, part (v), and the text of Sections 4-6 |

## 4. Which proof was taken for which step

- Section 2: weights and facts as in the constructor; signs and the proof for the density from the blind reader.
- Section 3 (four points): blind reader. The reduction uses two mixed second derivatives and one certified lemma (C1). The three inequalities (A'), (B'), (FI) of the constructor are not used. The certificate exists twice: `four_points.py` (new) and `second/four_point.py` (blind reader).
- Section 4: contact chain by the fixed point argument of the constructor; the windows N_i by the quotient λ/(√3-x)⁴ from the blind reader.
- Section 5: blind reader (profiles, composition formula (5.4), (5.5)), shortened: "a < b" follows from part (d); the statement on ratios of neighbouring gaps is dropped. The strong inequality is the same in both proofs.
- Section 6: optimal labels and the criterion of Lemma 6.2 from the blind reader. New: enclosures of the solutions by iteration. That an arc is not a single point: idea of the constructor (comparison of both sides of the arc), written in the dual form with a shorter argument.
- Section 7: minimum points as in the constructor, four cases instead of five; lower bounds by tangents and Case IV from the blind reader.
- Section 8: constructor. Section 9: Step 1 and the absolute continuity of L from the constructor, analyticity and positive measure from the blind reader, the discussion of equality from both.
- The hostile auditor's own derivations were used for the scaled formulas and for the program library.

## 5. What is new in the paper and not covered by the two checks

1. The combination itself (constants of one proof are used in another one). 2. The first set of programs (`code/*.py`), written for the paper; the blind reader's programs are kept in `code/second`. 3. Corollary 1.3: for no x > 1 is the supremum in the definition of B(x) attained (short proof in Section 9.3). 4. The bound with T⁵ in Theorem 1.1 (iv) (in both checked texts the proof gives it, the statement did not say it).

Tests of the new programs: all enclosures of (C5) contain the values of `evaluate.py`; with Λ_i^+ lowered, or Λ_i^- raised, by 0.0005 beyond the true values the program (C5) fails, as it must; the bounds for G used in (C6) hold for the numerical function at 39 points in each of the zones 0, 1, 2; the formulas of (C1) agree with second differences (50 digits). End points of the arcs from `evaluate.py` agree with those of the constructor and of the audit to 10^{-9}.

## 6. Credits

Nazarov-Vasyunin-Volberg: setting, characterization of B, majorant 1/(1+x²), B = cΦ beyond √3, scheme of the induction over dyadic labels. Eriksson (working paper, 26 December 2026): logarithmic slope, weights P and R, contact points a_i, value of c, limit ratio 0.2005. Bobkov-Götze-Houdré: Bellman inequality for Φ beyond √3.
