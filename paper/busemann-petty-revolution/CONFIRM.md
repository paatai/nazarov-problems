Curated by Paata Ivanisvili

# Confirmation of the merged paper `paper/busemann-petty-revolution` (problems N108, N112, N113)

File read: `main.tex`, md5 `606da20d2cf222de473c9ebcf82819ae` (640 lines). Independent reader; did not write, audit or merge the paper. 21 December 2026, 17:30–17:47 PT, final version.

**Verdict: CONFIRMED.** No correction is needed. The paper agrees with the two earlier papers wherever it quotes them (Section 4).

## 1. The demanded fixes

The audited draft (md5 `e8bacca3…`) was compared word by word with the final file. The differences are the passages below and the removal of two unused theorem environments. Theorems 1–3, Proposition 4 and all lemmas are unchanged, except "δ ∈ (0,1)" for "δ > 0" in Lemma 4.2.

| Fix | Place in the final text | Correct in context | Damage |
|---|---|---|---|
| Audit 1, F1 (link targets) | line 4, `hypertexnames=false` | yes; no duplicate destination in the log | none |
| Audit 1, F2 = Audit 2, F8 (definition of body of revolution) | Section 1.2 | yes; this is what Section 2.2 uses | none |
| Audit 1, F3 (Π²K = 4K for convex bodies) | Section 1.2 | yes | none |
| Audit 1, F4 = Audit 2, F4 (Martini–Mustafaev) | Section 1.4, [MM12] | yes; same theorem number and meaning as in [Iv1] | none |
| Audit 1, F5 = Audit 2, F3 (scope of [Iv2, Theorem F]) | Section 1.4 | yes, see Section 4 | none |
| Audit 1, F6 = Audit 2, F2 (Petty's conjectured inequality) | Section 1.4, [CFLXX26] | yes; agrees with N108 and with [Iv2, §1.2]; the DOI …435 is the version, …434 the record of all versions | none |
| Audit 1, F7 = Audit 2, F5 (false sentence on curvature functions) | Section 1.4 | yes: N is an ellipsoid if N itself has the curvature function c h_N^{−n−1}, c > 0 | none |
| Audit 1, F8 = Audit 2, F10 (Remark 3.2) | Remark 3.2 | yes; for p = q = 1, S² = 1 and a(φ) = G(sin²φ); agrees with Remark 4.4 | none |
| Audit 1, F9 (strict convexity of body and meridian) | Lemma 5.2(c) | yes: ⟨X',ν'⟩ ≤ ⟨X,ν'⟩ for all rotations gives X = \|X\|ν'/\|ν'\| | none |
| Audit 2, F1 (planar case of Problem 8) | Sections 1.2, 1.4, [BMS19] | yes; agrees with N113 and with the source | none |
| Audit 2, F4 (Ortega-Moreno–Schuster, Saroglou) | Section 1.4, [OMS21], [Sar15] | yes; "with balls in place of ellipsoids" agrees with the source and with [Iv2, §1.2] | none |
| Audit 2, F6 (end of Lemma 5.5) | Lemma 5.5 | yes; ζ(R_L) = 0 because e_L = 0; the second case of the lemma is covered with K in place of L | none |
| Audit 2, F7 (δ < 1) | Lemmas 4.2, 4.3 | yes; δ = c'/(1+c') | none |
| Audit 2, F9 (opening of Section 5) | Section 5 | yes; Lemma 5.1 is for all convex bodies, n ≥ 2 | none |
| Audit 2, F11 (ω_0) | removed in Section 2.1 | yes; the indices that occur are ≥ 1 | none |
| Audit 2, F12, F13, F14 (address, wording, Theorem 4.1.5) | bibliography, Section 2.2, Lemma 2.1 | yes; the address answers | none |

## 2. Statements

Compared with `AUDIT.md`, `constructor_A.md`, `audit_hostile_A.md` with its addendum, `blind_reconstruction_A.md` and the sheets N108 (ix), N112 (viii), N113 (i), (ii).
- Theorem 1: Problem 8 in the weak sense, all p, q ≥ 1 with p+q ≥ 3 (blind reconstruction, Theorem A).
- Theorem 2: Problem 5, the same class, no smoothness (Theorem B; checked in the addendum of the audit).
- Theorem 3: all n ≥ 3, for Π²K = cK and for ΠK = TK (Theorem C; Addition A1 of the audit).
- Proposition 4: n ≥ 2, equality only for ellipsoids, stated as known in substance.

Nothing is stronger than what was verified. Abstract and introduction claim no more than the theorems.

## 3. Proofs

All changed passages were read line by line and all proofs once completely: Lemmas 2.1–2.3 and 3.1, Theorem 1 with the cases φ_0 = 0 and φ_0 = π/2; Lemmas 4.1–4.3, Theorem 2; Lemmas 5.1–5.5, Theorem 3 with the three cases of u_*; Proposition 4. Every step is justified. In particular:
- *Theorem 1.* The equality in (i) or (ii) that is missing for φ_0 ∈ {0, π/2} is supplied by (3.3).
- *Lemma 4.1.* Step 1 needs p ≥ 2, which is no restriction; Steps 1, 2, 3 are used in this order, no circularity.
- *Lemma 4.3, q = 1.* The equation is used first for φ ≥ φ_1 and then on the whole interval; Lemma 4.2 is applied with φ_1 > 0 before it is applied with φ_1 = 0.
- *Lemma 5.4.* C_1 does not depend on r_0; Θ(ε) is finite before it is absorbed; n ≥ 3 is used in r_0^{n−2} → 0.
- *Theorem 3.* For the normalized body κ_K ≤ 1 and κ_L ≥ 1; in the cases (ii), (iii) the new normals satisfy v > 0 and v → 0, as Lemma 5.5 requires.

Own numerical checks (evidence only): (5.2) against Cauchy's formula for n = 3, 4, 5, relative error below 3·10⁻⁴; 1/κ_{ΠN}(u) lies in the range of κ_N on (0,1/u) in all cases; (3.1), (3.3) for (p,q) = (3,1), (2,2), (1,3), (1,1).

## 4. Agreement with the earlier papers

Read in the present files `paper/busemann-petty-5/main.tex` (md5 `2b7a62ef2be6506523cec196be4fc349`) = [Iv1] and `paper/projection-body-fixed-points/main.tex` (md5 `9046125e33ae3f4c7325e7234eddb5d8`) = [Iv2].

| What the paper says | Source | Result |
|---|---|---|
| titles of [Iv1], [Iv2] | title pages | agree |
| Problem 5 for bodies of revolution, even n ≥ 4 | [Iv1, Theorem H] | agrees |
| that proof counts crossings and uses the differential inversion for even n | [Iv1, Theorems G, H, §§6–8] | agrees |
| for odd n only Radon meridians that are twice differentiable at the equator | [Iv1, Theorem E(d)] | agrees |
| the results on faces are independent | [Iv1, Theorem A] | agrees |
| (1.1), equality only for ellipsoids; it implies a positive answer to Problem 5 | [Iv1, Conjecture S, §4] | agrees |
| double cones do not solve Problem 5 | [Iv1, §1], [MM12, Theorem 8] | agrees |
| n = 3: circular cylinder or strictly convex | [Iv2, Theorem C] | agrees |
| strictly convex case only for ΠK = TK and with assumptions on the generating measure | [Iv2, Theorem F] | agrees |
| open in general there | [Iv2, Lemma S in §8, also for Π²Z = cZ] | agrees |
| ΠK = TK implies Π²K = cK | [Iv2, Proposition 3.1] | agrees |
| products of two balls solve (PΠ) | [Iv2, Corollary 3.5] | agrees |
| Π of the cylinder: radius 2ω_{n−2}a^{n−2}b, half height ω_{n−1}a^{n−1} | [Iv2, Corollary 3.3, Proposition D]: 4ab, πa² for n = 3 | agrees |
| the cylinder is not a minimizer | [Iv2, §1.2]: 8 against 3π²/4 | agrees (quotient 1.0808) |

No statement of the two earlier papers contradicts Theorems 1–3: Theorem 2 contains [Iv1, Theorem H], Theorem 3 contains [Iv2, Theorem C] up to the form of T, and the sign-changing solutions of the scalar equation in [Iv2] are not convex bodies.

## 5. Open problems, credit, form

- Section 1.5 lists Problems 5 and 8 without symmetry, the full description for Π², strictly convex bodies without symmetry, and type (p,q) with p, q ≥ 2. Neither the paper nor the sheets prove any of these.
- Credits agree with the three sheets. Strongest wording for novelty: "As far as we know … are new".
- Opened and compared: [ANRY21] (both problems verbatim, theorem, weak form, planar remark), the quotations from [FNRZ11] (arXiv version) and [MSY25, §9.2], [BMS19, Theorem 6.2 and the sentence before it], [OMS21, Theorem 1], [Sar15, Theorem 1.4, Lemma 5.6], [Iva20, §1], [SZ17, §1]. All as quoted. The data of [BMS19], [MM12], [OMS21], [Sar15] agree with Crossref, those of [CFLXX26] with DataCite.
- Author line and Acknowledgments sentence exactly as prescribed, once; no other mention of tools, companies or e-mail addresses; PDF metadata correct.
- Compiled in a copy, three passes: 0 errors, 0 warnings, 0 undefined references, 0 overfull and 0 underfull boxes, 14 pages; the text is identical with that of `main.pdf`. All 26 entries are cited. All md5 values in `STATUS.md` agree with the files.

## 6. Other findings

- The lists of open problems of the two earlier papers are overtaken by this paper: [Iv1, §10] calls Problem 5 open for bodies of revolution in ℝ³ and in odd n ≥ 5, [Iv2, §8] calls Lemma S open. Theorems 2 and 3 settle both. This is no error here, and the sheets N112 and N108 already say it.
