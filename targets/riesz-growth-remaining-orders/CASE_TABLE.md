Curated by Paata Ivanisvili

# N055: do the blind statements imply Theorems 1.1 and 1.2 of paper II? Case by case

State: 30 December 2026, 7:45 AM PT. Question 10.4 of Jaye and Nazarov asks for some eps > 0 with mu(B(0,R)) >= R^{s/2+eps} for all large R. "Growth above R^g": R^{-g}mu(B(0,R)) -> infinity for every nonzero nice reflectionless mu. A blind reader is named by the file of the report (EX/n055_..., in the target folder blind_reconstruction_...). *Level 1*: the reader had only the statement. *Level 2*: also the statements of the key lemmas, without proofs. *Hint*: more than that. VWF = valid with fixes, all of them carried out.

## 1. The cases

| | order s | dimension | growth above R^g for all g < | statement used | hostile audit | blind: report, level, hint | paper |
|---|---|---|---|---|---|---|---|
| 1 | 1 < s <= 4/3 | d >= 3 | (there is no such mu) | paper reflectionless-cubic-identity, Theorem 1 | done | done (records of N052) | quoted |
| 2 | 4/3 < s < 3, s not 2 | d > s+1 | g_1(s) | G-S1; R2-S2 | VALID | G: 1; R2: 1. No hint | I |
| 3 | s = 2 | d >= 4 | 1+eps(d) | G2 | VALID (after F1) | G2 (2nd reader): 2. No hint | I |
| 4 | s = 3 | d >= 5 | 41/27 | R7, given S3; and S3 | VALID; VWF | R7: 1. S3 (1st reader): 1, with a computer for one inequality; S3 (2nd reader): 2. F1, F1' (Part I): n055_F1_blind_reconstruction.md, PROVED, by a reader who knew Part I, see Section 3. No hint | II, 12-16 |
| 5 | 3 < s < 4 | d > s+1 | (2s-1)/3 | H2-S1 | VALID | H2: 1. No hint | I, II |
| 6 | s = 4 | d >= 6 | 2+eps(d) | H2-S2 | VALID | H2: 1. No hint | I, II |
| 7 | 4 < s < 5 | d > s+1 | (2s-1)/3 | H3-S1 | VALID | H3 (2nd reader): 1. No hint | II, 11 |
| 8 | s = 5 | d >= 7 | 8/3 | R3-S1 = H3-S2 | VALID | R3: 1; H3 (2nd reader): 1. No hint | I, II |
| 9 | integers s >= 6 with s >= d-3 or d <= 19 | | 2(s-1)/3 | R3-S1 | VALID (text d <= 15; d <= 19: paper audits of Part I, audit of H4) | R3, Theorem 1: 1. No hint | I |
| 10 | integers 6 <= s <= d-4 | d >= 20 | s/2+3/(s^2-7) | H4-S1; R4; R4b; H4-S2 | VALID; VWF; VWF; VALID | H4 (1st reader): 1 for S1 and S2; R4b: 1; R4 (B7): 2. No hint | II, 9 |
| 11 | non-integer s > 5 with s >= d-3 or d <= 11 | | (2s-1)/3 | R2-S2; H3-S3 | VALID | R2: 1; H3 (2nd reader): 1. No hint | I |
| 12 | non-integer 5 < s < d-3 | 12 <= d <= 15 | (2s-1)/3 | H3-S3 | VALID | H3 (2nd reader), Theorem 9.5: 1. No hint | II, 11 (smaller g) |
| 13 | non-integer 5 < s < d-3 | 16 <= d <= 19 | (2s-1)/3 | H3 with d <= 19 | audit of H4, F6 | H3 (2nd reader), 4.1 and Remark (1), with Theorem 1 of R2: 1. No hint | II, 11 (smaller g) |
| 14 | non-integer 5 < s < d-3 | d >= 20 | s/2+3/(2(s-2)) | H5-S1; H5-S2; R4; H4-S2 | VALID; VALID; VWF; VALID | see Section 2: S4-thin by three readers, 2 (two without a hint, one with a hint for one lemma); L7: 2, no hint; S1 from L7: 2, no hint | II, 10-11 |

Every s in (1,d-1), d >= 3, is in a row.

**Is the chain closed?** Rows 1 to 3 and 5 to 13: yes. Row 4: yes (F1, F1' for s = 3: blind reconstruction PROVED, n055_F1_blind_reconstruction.md; the reader knew Part I, see Section 3). Row 14: yes; every step has a blind proof, see Section 2.

*Two remarks on exponents.* (a) Row 6: the blind report gives 2+eps(d) with a number that depends on d. That eps_4 in Theorem 1.2 of paper II does not depend on d is covered by the two paper audits only; the question does not need it. (b) Rows 12 and 13: the blind reports give a larger exponent than paper II.

## 2. Row 14 step by step (non-integer s > 5, every d > s+1)

| step | statement | who proved it blind | level, hint |
|---|---|---|---|
| 1 | first level of thinness, all radii up to T^{1-eps} (R4, Theorem B, B7) | n055_R4_blind_reconstruction.md | 2, no hint |
| 2 | S2 of H4, energy does not concentrate in thin clusters | n055_H4_blind_reconstruction.md | 1, no hint |
| 3 | S2 of H5 = L1, weighted energies do not concentrate | n055_H5_blind_reconstruction.md only | 2, no hint; the second H5 reader has only a reduction |
| 4 | L2, weak limits of flat measures | n055_H5_blind_reconstruction.md, 2.2; n055_H5_blind_reconstruction_2.md, Section 3 | 2, no hint |
| 5 | S4-thin, no planes in thin clusters | n055_H5_blind_reconstruction.md, T1 to T6 | 2, hint of the coordinator for L3 (used in T1, T2, T6) |
| | the same | n055_S4thin_blind_reconstruction_1.md | 2, no hint |
| | the same | n055_H5_blind_reconstruction_2.md, Sections 4 to 10 | 2, no hint |
| 6 | S4-thin => L7, growth on flat scales | n055_L7_blind_reconstruction.md (the S4-thin reader) | 2, no hint |
| 7 | L7 => S1 of H5 | n055_H5_blind_reconstruction_2.md, Section 2; it quotes H4-L4, H4-L5, H4-L6 | 2, no hint |
| 8 | H4-L4, H4-L5, H4-L6 for s > 5, and the complete step L7 => S1 | n055_S1fromL7_blind_reconstruction.md (the second H5 reader) | 2, no hint |

*What the three readers of S4-thin quote.* All three use S2 of H5; it has one blind proof, by the first H5 reader (step 3), and I have read this proof line by line, together with T1 to T6: correct. The first and the second H5 reader derive L2 themselves (step 4), the S4-thin reader quotes it. The second H5 reader and the S4-thin reader quote S2 of H4. The three proofs of the key point are different: a square function with the excluded exponent b = 2g (first H5 reader); a theorem that zero-field measures on R^m have a density in L^3_loc (S4-thin reader); a frequency function at a contact point (second H5 reader). *Not treated by them:* L7 (all three; see step 6), S2 of H5 (the last two; see step 3). The line "in work" in the table at the top of the second H5 report is out of date; its Section 11 says PROVED.

*Interfaces of row 14.*
- *Class of measures.* S4-thin, L2, L7 and S1 speak about the same class: nonzero nice measures that are reflectionless for the s-Riesz transform, with any constant of niceness (which may depend on the measure). It is invariant under translations, rotations, dilations and multiplication by constants. This is used in every blow-up.
- *What L7 needs from S4-thin.* The approximating measures there are blow-ups of one measure. Their densities are at most T_j^{C_0}, their supports are T_j^{-c_0}-close to a k-plane in a ball of radius T_j^{c_0/4}, with fixed c_0, C_0; the tails and the energies on fixed balls are bounded. These are the hypotheses (1), (2), (3). S4-thin gives no quantitative statement; none is needed, because L7 is proved by contradiction with sequences.
- *Condition on (s,d).* S4-thin: s > 5 (the proofs need only s > 3), s not an integer, s < d-1, nothing else. The same for L7. S1 needs s > 5 because of the form with the exponent 4.
- *Exponent.* L7 is available for every al > 0. So the exponent is s/2+3/(2(s-2)), as in Theorem 1.2 of paper II.
- *L7 as it was proved* (n055_L7_blind_reconstruction.md, finished 7:30 AM PT). The statement is L7 of n055_H5_level2.md: every nonzero nice reflectionless mu with theta_mu <= 1 and 0 in supp mu, every non-integer s > 5, every d > s+1, all eps, eps_4 > 0, all al in (0,1), a sequence T -> infinity, "for large T". S4-thin is used once, in Lemma 2.1, for blow-ups of the approximating measures: hypothesis (1) holds with C_0+1 (C_0 = s+2), (2) with c_0/2 (c_0 = min(eps,1/2)), (3) by its steps (ii), (iii), (iv). L2 is used for al in (0,1), as it is proved in both H5 reports. Positivity is needed only in R^{k+1}, so no condition on (s,d) enters. I have read this proof line by line: correct.
- *S1 from L7 as it was proved* (n055_S1fromL7_blind_reconstruction.md, finished 7:32 AM PT). Lemmas 1, 2, 3 there are H4-L4 (at the scale t), H4-L5, H4-L6 for every s > 5, integer or not, and every d > s+1; Section 4 is the complete deduction. L7 is quoted in the words in which it was proved: the same FF, the same definition of flat scales, theta_mu <= 1, 0 in supp mu, 1 <= h <= t' <= T^{1-eps}, dim L <= floor(s)+1, "for large T" along a sequence. It is used once, with eps = eps_4 = al = sig, between h = max(1,T^{4sig-1}t^2) and t. I have read this proof line by line: correct.
- *What the second report quotes.* Theorem A (A3), Theorem B (B7) and P6 of the R4 list: all proved in n055_R4_blind_reconstruction.md, level 2. (The bound T^{eps_1-1}r^2 for T^{eps_1}t <= r <= T^{1-eps_1} follows from B7 with a smaller eps_1; P6 is proved there in a stronger form, without logarithms.) The form with the exponent 4: paper reflectionless-all-dimensions, Theorem 1.3 and Corollary 3.6 (final, two paper audits).
- *L2 of the level 2 list* has two blind proofs by different readers, both level 2: n055_H5_blind_reconstruction.md, 2.1 and 2.2 (it rests on S2 of H5 and on the growth theorem on R^k, which the same reader proves in his steps (5a) to (5f)), and n055_H5_blind_reconstruction_2.md, Section 3 (it rests on S2 of H4 and quotes the growth theorem as H4-L1).

REDUCTION_row14.md is a page of the integrator, not blind and older than the last two blind reports. It contains the same two connections (S4-thin => L7, and H4-L4, H4-L5, H4-L6 for all s > 5) by a partly different way. In paper II the same steps are Lemmas 10.13, 10.14, Proposition 10.1, Lemmas 8.1, 8.2 and Section 11. Theorem 10.12 of the paper is the statement L6 of the level 2 list; S4-thin gives Lemma 10.13 directly.

## 3. Row 4 (s = 3): S3 as it is proved, and S3 as it is used in R7

R7 uses the hypothesis (S_gamma) once, in Lemma B of its blind report, for one limit measure nu on R^4, with gamma = 3/4, m = 1-gamma = 1/4.

| | what R7 provides for nu | what the proofs of S3 need |
|---|---|---|
| equation | (S1), all Lipschitz X with compact support | (i): the same |
| growth | (S2): nu(B(p,r)) <= C_1rho^{-gamma}(rho/r)^A r^3 for abs(p) <= rho, 0 < r <= rho, rho >= 1, A = 1-beta | (ii): the same formula, any A < 1; the bounds need not be uniform in p |
| square function | (S3): integral over 0 < r < infinity, <= C_1rho^{3-3gamma} for all rho >= 1 | (iii): integral over 0 < r < 1, finite for every R >= 1; this is weaker |
| (F) | not among the hypotheses of (S_gamma) | second reader: theta(p,r) <= C D_p(R)(R/r)^{1-beta} for all p, r <= R; first reader: not used |

(F) holds for this nu. By F1, k^{-1}theta(Rp,Rr) <= C k^{-1}D^e_{Rp}(Rr_1)(r_1/r)^{1-beta} for r <= r_1. In k^{-1}D^e_{Rp}(Rr_1) the part of the far field tends to 0, the terms with 2^jr_1 > J are at most C(r_1/J)J^{-w}+Cr_1/N, and the others converge up to a constant factor to 2^{-j}theta_nu(p,2^{j+1}r_1). Let T -> infinity, then J -> infinity. The constants do not change under dilations of nu, and (F) is used only for the rescaled measures. So there is no gap. The proof of the first S3 reader does not need (F).

*Inputs of R7 for s = 3.* F3: B7 of the R4 report (2). F4: (C2) of the R4b report (1). F5: Theorem 2 of the R3 report (1). F2 follows from F1. F1, F1' (small gain and square function with an effective far field): Part I, Theorem 4.1(b) and Corollary 4.9 (two paper audits); in the blind reports the inequality behind F1' is proved for 1 < s <= 3 (n055_s2_blind_reconstruction.md, Proposition 3), and the version with an effective far field for s = 2 (second G2 report, Sections 2, 3).

*F1, F1' for s = 3: blind reconstruction PROVED* (n055_F1_blind_reconstruction.md, Propositions 6 and 5, final verdict 7:43 AM PT): for every centre p, |p| <= T/2^{13}, with an effective far field, without a condition on the growth of mu. The reader says: before this task (about 6:10 AM PT, for the H5 task) the reader had read the density theorem and its proof in the paper reflectionless-growth-all-radii, which contains the same two facts for s in {2,3}; the scheme is the one of his own G2 report, which he had written before that. It quotes only Proposition 3 of n055_s2_blind_reconstruction.md (1 < s <= 3), and its Section 5 checks the end point s = 3 there. I have read this proof line by line: correct.

*Comparison with Part I.* F1 is the inequality (4.1) of Theorem 4.1(b) for s = 3, theta(z,r) <= C E(R)(R/r)^A with A = 1-beta (gamma there is beta here), and F1' is the first estimate of Corollary 4.9 in case (b) (b = 0); (4.2) and the other two estimates there are derived from it in Part I. The same centres, the same range 0 < r <= R <= T^{1-eps}, the same functions U_r (phi = 3Phi+tPhi') and Lipschitz cut-offs; the constants depend on d, eps and the constant of the far field only, and T is large depending on mu. Two differences, both harmless. (1) The last term of D_T is (r/T)theta(0,T/2) in the report and r mu(B(0,T))T^{-4} in Part I; the first one is at most 8 times the second one, so the bounds of the report are the stronger ones. (2) The report has the far field at the centre 0 and uses f(max(|p|,r)) at p; its proof needs only |q+F-q'| <= C D^e_p(R) on the support of chi_{p,R}, and this is the definition of an effective far field at the centre p in Part I. In paper II these two estimates are (16.1).

## 4. Row 10 (integers s >= 6, d >= 20)

The first H4 reader needs first-level thinness for all radii t <= r <= T^{1-eps}. This is B7 of the R4 report. In his (T2) the radius T^{eps_9/100}t' has to be read as T^{eps_2}t' with the eps_2 of R4b, and his eps_8 has to be chosen after it. Nothing else changes.

## 5. What no blind reader has seen in paper II

Proposition 5.6 for a general far field, Theorem 6.1 in one form for both levels, Step 3 of Section 6.4, eps_4 independent of d, Lemma 3.3 for measures of finite energy, Proposition 16.2 (blow-up by Section 7). These points go beyond the constructors' texts; they are covered by the two paper audits. None of them is needed for the answer to the question if the constructors' texts R4, R4b, H4, H5, R7, S3 are correct.
