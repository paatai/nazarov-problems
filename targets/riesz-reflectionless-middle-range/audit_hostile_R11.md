Curated by Paata Ivanisvili

# Hostile audit of R11: no reflectionless measures for d = 3 and all s in (1, 7/5+eps_0) (N047, N052(a))

Frozen files: EX/n047_R11_audit_version/ (MAIN_READY_R11.txt, constructor_R_NR2.md md5 475e1e41..., constructor_R_NR1.md + ERRATA_R10.md, reduction_R9_S3.md, code_R_certificate/). Earlier audit: EX/n047_R10_audit_hostile.md.
Started 2026-12-30 11:59 PST, finished 13:23 PST. No blind report on this target was opened.

## 0. Verdict table (final, 13:23 PST)

**VALID. For d = 3 and every s with 1 < s < 7/5+eps_0 the only reflectionless mu >= 0 with mu(B(x,r)) <= r^s is 0. No gap found; only one cosmetic fix in the program and one addition to the text.**

| Part | Verdict | Remark |
|---|---|---|
| (1) dependence on s (exponents, coefficients, constants) | VALID | s is a true interval variable in the program; own values at 200 random (p,s) agree |
| (2) covering, corners 0, e_1, infinity, for all s | VALID | cells do not depend on s, the whole J is attached to each; last cells contain z = 0 |
| (3) hypotheses of Theorem R for all s in J | VALID | used for each s separately; exact test at both ends of J |
| (4) passage from [CI] (s <= 4/3) to J | VALID | 4/3 is inside J = [1.333,1.4] and included in [CI] |
| (5) openness at 7/5 | VALID | compactness; moreover my program verifies the certificate on [1.4,1.401], so eps_0 = 0.001 is possible (Step 9) |
| (6) verify_S.cpp and certificate | VALID (Fix 1 cosmetic) | complete rerun: 0 failures; own program with the variable s: **all four regions, all s in J, 0 failures** |

Uses as proved: Theorem 2 of NR1 and Theorem R (audited in R10), [CI].

## 1. Log of the steps

### Step 1 (12:01 PST). What is new against R10

* Unchanged and audited before: kernel, Lemma 2.1, (3.1)-(4.3), Lemma 4.1, Theorem 2 of NR1 (they are proved for each s separately). ERRATA_R10.md contains my fixes correctly.
* reduction_R9_S3.md (new md5 f75dbed5...): compared with the version I audited. Sections 1 to 7: only the border R/16 (my Fix 1), nothing else. New Section 8 (several weights, Theorem R'', Proposition 8.1) is **not used in R11** and not audited here.
* New: the functions (factor w^{-(s-7/5)}, w = rho|p|/G; coefficients linear in s) and the program verify_S.cpp. md5 sums of all frozen files agree with MAIN_READY_R11.txt. Full run started on one processor.

### Step 2 (12:01 PST). Attack points (1) and (3): conditions on the numbers for all s in J

* **Theorem R is applied for each s separately**, with sigma = (s+2.59)/2, D = (s+2.81)/3 depending on s. "One choice for all s" is not needed; no uniform constant is claimed. OK.
* All conditions of Theorem R and of (H1), (H2), (4.1) are linear or convex piecewise linear in s, so the ends of J decide. conditions_S.py (own, exact rational numbers) tests them at s = 1.333-1e-9 and 1.4+1e-9: all hold. Tightest: sigma < 2 (0.005 at s = 1.4), D > s (0.0033), s' < 4-s (0.01). The orders of all 305 terms and of H at x, 0, infinity satisfy (4.1), (H1) for all s in J (exponents linear in s, both ends tested; smallest slack 0, allowed).
* The coefficients of the leading terms of F_b at x: sum = n_0(s)e/2 exactly at three values of s; both sides are linear in s, so for all s.
* H_0 = w^{-(s-7/5)}|p|^{e-12/5}H*(p/|p|^2): recomputed (w -> w/|p| under inversion). On |p| = 1 H = H_0, so H-H_0 = O(rho^{1-i_0}), 1-i_0 = 0.8-s >= -s. OK. At 0 w ~ 2|p|, at infinity w -> 2: orders j_0 = s-0.86, m = 1.54. OK.

### Step 3 (12:01 PST). Attack points (4) and (5)

* **(4) OK.** [CI, thm:zero] proves (NR) directly for all 1 < s <= 4/3 (case "1 < s <= 4/3" there, without compactness). J = [1.333,1.4] contains 4/3 = 1.3333... in its interior. (1,4/3] and J overlap in [1.333,4/3]; union (1,7/5]. No gap at 4/3, and eta_3 is not used.
* **(5) OK.** The set of the s in (1,2) with (NR) is open ([CI], lem:limit with s_n -> s; Step 9 of my R10 audit), 7/5 belongs to it, so [7/5,7/5+eps_0) does. eps_0 is not explicit in the text; see Step 9 for an explicit value.

### Step 4 (12:05 PST). Own evaluation of (4.3) for s in J against verify_S.cpp

n047_R11_audit_code/matrix_S.py: my R10 program (4-dimensional jets, 160 digits, no formula of the constructor) with the s-dependent functions built from the file. 200 random points (p,s), 50 per region, z down to e^{-80}, s = 1.333, 1.4, 1.3665 and random values: all 2200 values of w^{s-7/5}M (scaled) lie in the intervals printed by verify_S (mode evali); widths <= 2.1e-8, relative difference to the midpoints <= 2.3e-11. So exponents, coefficients and the constants (s+1), n_0(s), c_z(s), i_0(s), j_0(s), k_chi(s), H_0(s) enter correctly.

### Step 5 (12:10 PST). Reading of verify_S.cpp, line by line (attack points (1), (2))

* **s is a true interval variable, no sample values.** On a box with s in [s_0-h,s_0+h] the program uses F(s) = F(s_0)+(s-s_0)F'(s_0)+(s-s_0)^2F''(xi)/2; the last term is computed as a jet with the whole s-interval as argument, so it holds for every xi. The first box is the whole J (enlarged by 1e-9, then half-length +1e-12); divisions in s overlap by 1e-15. No layer is missing.
* Everything that depends on s is carried as polynomial in s with interval coefficients: exponents (a+b(s-7/5))/1000, coefficients c0+c1(s-1.3665)/0.0335, s+1, n_0, s'+1, e, i_0, j_0, c_z, the powers of z in the scales, the exponent s-7/5 of the factor |p|/G, and the derivative of w^{-(s-7/5)} (terms -(s-7/5) grad log w). Each compared by hand with (4.3) and confirmed by Step 4.
* **Growth conditions at both ends of J:** every scaled exponent must be identically 0 or positive on the whole of J ("posex", evaluated with the interval of s-7/5); otherwise the run stops as failure. The relation "sum of the leading coefficients = n_0(s)e/2" is tested as two integer identities.
* Jets in (x,y,s) (truncated in both gradings), exp, log, 1/x recursions, differentiation of Taylor polynomials computed with one order more, last cells z in [0,e^{-80}] (suprema of |log z|^p z^g, p = 0,1,2, for all exponents of the s-interval): correct.
* **Covering:** the loops for the cells are those of verify_M.cpp (checked in R10, Step 8: 8242, 8242, 8242, 768 cells, no gap); they do not depend on s, and the full s-interval is attached to each of them.
* Positivity: affine part in (x,y,s) minus beta I at the 8 corners, beta >= row sums of all other terms; halving of the polynomials in x, y, s: correct. The tables PJ, PD have 40 places; at most 6 are used.
* **One imprecision (cosmetic, Fix 1).** hs2 is hs*hs rounded upward, and pt(hs2) is used as if it were exact. After a division in s this is an error of relative size 2^{-52} in the second-order term, i.e. below 1e-15 in the entries. My program (below) does not have it.

### Step 6 (13:04 PST). The certificate verified with my own program for ALL s in J: VERIFIED, 0 failures

indep_verify_S.cpp: my R10 program extended by the variable s. Every entry of w^{s-7/5}M (scaled) is a polynomial of degree 8 in the plane and 3 in s plus one remainder number; rounding to nearest with explicit error terms (no rounding modes); own partition of the plane; adaptive division in the plane and in s; before the test each cell is scaled by powers of 2 to a diagonal near 1. The first interval of s is the whole of J = [1.333,1.4] (enlarged by 1e-12). No line and no formula taken from verify_S.cpp.

| region | cells | cells after divisions (plane, s) | boxes | failures | time |
|---|---|---|---|---|---|
| rho <= 0.417 | 2067 | 3291 | 131762 | 0 | 7 s |
| \|p\| <= 0.417 | 2067 | 6375 | 734128 | 0 | 16 s |
| \|p\| >= 2.117 | 2067 | 124633 | 632359 | 0 | 175 s |
| the rest of [-2.25,2.25] x [0,2.25] | 452 | 13688 | 3184376 | 0 | 35 s |

Tests of this program: values at 48 random points (p,s) and models in 60 random boxes with s-intervals of half-length up to 0.0335 (2640 values of matrix_S.py with 400 digits, 9 boxes with z in [0,e^{-79}]): all inside the bounds. (A first version was very slow in the second region: the error of the truncated series in s does not shrink if only the plane cell is divided. The division in s cured this; the bounds themselves were never changed.)
Command: g++ -O3 -march=native -ffp-contract=off -std=c++17 ; ./indep_verify_S cert_S_1333_1400.txt 0 (then 1, 2, 3)

### Step 7 (13:14 PST). Margins and negative control (own program)

* Smallest eigenvalue of the scaled matrix on a grid (not rigorous), s = 1.333, 1.35, 1.3665, 1.383, 1.4: at x 2.4e-4 to 3.0e-4; at 0 7e-5 to 1.3e-4; at infinity 9e-5 to 1.1e-4; middle region (unscaled) 5e-6 to 8e-6. No weak value of s between the ends. Scaled H >= 2.9e-3.
* Negative control: for s in [1.30,1.301], [1.43,1.431] and [1.4,1.404] the same certificate does **not** pass (failing cells in several regions). On a grid the matrix is really indefinite at s = 1.402, 1.403, 1.404 (smallest eigenvalues -5e-4, -2.6e-3, -5.5e-3 at infinity), so the program fails where it must.

### Step 8 (13:17 PST). Complete run of verify_S.cpp

Options as given, one processor (20 minutes of processor time; paused while my own program ran): "VERIFIED : cells 25494 (evaluations 212792), boxes 18393115, depth 41, failures 0". Evaluations and boxes of the four regions: 16982/34597, 29898/549313, 25294/372241, 140618/17436964, identical with the table in Section 3 of the text.

### Step 9 (13:23 PST). By-product: eps_0 = 0.001 is explicit

The same certificate, with its linear functions continued to s > 7/5, passes my program for **all s in [1.4,1.401]**: 0 failures in all four regions (3439, 3351, 111157, 12524 cells after divisions; 3 minutes). The side conditions hold there: s' < 4-s and sigma < 2 for s < 1.41, D > s for s < 1.405, (H1), (H2), (4.1) as in Step 2 (tested exactly at s = 1.401+1e-9); the condition for the leading coefficients of F_b is an identity in s. So (NR) holds for every s with 1 < s <= 1.401, and Theorem 3 holds with eps_0 = 0.001, without the compactness argument at 7/5. (Checked with one program only; verify_S can confirm it if the interval in line 3 of the certificate is changed and the coefficients are rewritten for the new centre.)

## 2. Fixes (exact text)

**Fix 1 (cosmetic, verify_S.cpp, function cell).** Replace "I t=(pt(hs2)*(pt(pu[i])*pt(pv[j])))*x.c[2*NB+idx(i,j)];" by "I t=((pt(hs)*pt(hs))*(pt(pu[i])*pt(pv[j])))*x.c[2*NB+idx(i,j)];". Reason: hs2 is hs*hs rounded upward; as a point it does not contain the exact square. The effect is a relative error of 2^{-52} in the second-order term in s. The result does not depend on it: my program, which bounds this error, verifies the same statement.

**Fix 2 (addition, end of Section 3).** "(e) A second rigorous program (hostile audit, n047_R11_audit_code/indep_verify_S.cpp), written from (4.3) and (2.1) without use of the rounding mode and with another partition of the plane, verifies the same certificate for all s in J, and also for all s in [1.4,1.401]: 0 failures. So one can take eps_0 = 0.001. At s = 1.402 the matrix is no longer positive definite."

## 3. The points that decide the validity (own derivations)

1. **Why one certificate can serve an interval of s.** w = rho|p|/G is changed by the inversion into w/|p|, so H = w^{-(s-7/5)}H* gives H_0 = w^{-(s-7/5)}|p|^{e-12/5}H*(p/|p|^2). After multiplication of (4.3) by w^{s-7/5} > 0 the powers of rho, |p| at x, 0, infinity are those of s = 7/5, except in the terms with rho^{-s-1}, which get the factor (|p|/G)^{s-7/5}. The derivatives of w^{-(s-7/5)} add terms that are linear in s-7/5. All of this is confirmed by my direct evaluation, which does not use the factorization (Step 4).
2. **All s, not samples.** Both programs treat s as a third variable on [1.333,1.4] with a rigorous bound for the rest (second derivative in s on the whole interval, respectively remainder of order 4 in s).
3. **The chain in s.** (1,4/3] from [CI] (direct proof, 4/3 included), [1.333,7/5] from the certificate, openness at 7/5 (or directly [1.4,1.401], Step 9). The first two overlap.

**Order of the constants.** For each s in J: sigma = (s+2.59)/2 < 2, D = (s+2.81)/3 > s, tau_1 = s-0.54, then everything as in R10. Nothing is claimed uniformly in s, and nothing uniform is needed.

## 4. What the result answers; novelty

**Sheets.** N052(a) (Question 1.2(a) of Jaye and Nazarov) and N047 (maximum principle): yes for d = 3 and all s in (1,7/5+eps_0). This joins the known range (1,4/3+eta) with the neighbourhood of 7/5 from R10 without a gap. Open for d = 3: s in (1.401,2-eta'], where 2-eta' is the known range below 2; for d >= 4 the middle ranges are unchanged. The parameters explain the end point: with s' = 2.59, e = 0.11 the condition D > s means s < 1.405, so larger s need other parameters and a new certificate.

**Novelty and credit.** As in Section 5 of n047_R10_audit_hostile.md (search of today): no earlier result for s in the middle of (1,2), d = 3, was found. The step from one s to an interval of s with coefficients linear in s is a routine extension of R10; the factor w^{-(s-7/5)} is the useful idea.

**Not checked.** [CI] (used as proved), [MP, Theorem E] for the Corollary, Section 8 of reduction_R9_S3.md (not used here).

