Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 3 (issues 1, 2, 4). Cosmetic: 2 (issues 3, 5). Every proof was read line by line and every constant recomputed; Sections 2 to 4 are right for every d >= 3. Both programs verify exactly (E1), (E2), (E3) of the text. All fixes are written out as old text / new text; with them the paper compiles without warnings (18 pages).

Paper: `integration/n047P/paper/reflectionless-every-dimension/main.tex`, md5 7c068cbb604417331f6dca51b62120c7, 18 pages, "Non-existence of reflectionless measures for the s-Riesz transform in every dimension when 1 < s <= 7/5" (N052(a), N047).
Paper auditor 1, 30 December 2026, begun 20:10 PT; last save 21:35 PT. The report of the other auditor was not opened.

# Paper audit 1 of "Non-existence of reflectionless measures ... 1 < s <= 7/5"

## Statements

| Statement (number in the PDF) | verdict | remark |
|---|---|---|
| Theorem 1.3 (non-existence, d >= 3, 1 < s < 1.4012 + eta_d) | VALID | [CI, Theorem 1], Props. 7.9, 8.1, Lemma 9.1 |
| Theorem 1.4 (maximum principle) | VALID | [MP, Theorem E], [CI, Lemma 2.2] |
| Proposition 2.2, Lemmas 2.4, 2.6 | VALID | every d >= 3; quotations of [CI] compared with the source |
| Definition 3.2, Theorem 3.5, Lemmas 3.9, 3.10, 3.11 | VALID | every d >= 3 |
| Lemma 4.5 (condition (M)) | VALID | for all lambda with (4.2), cases (I), (II), (III); 8e6 random triples, 400 parameter sets |
| Lemma 4.15 | VALID | |
| Lemmas 5.3, 5.5, 5.8, Remark 5.9, (5.10) | VALID | continuation to nu = q right; 3000 Gram matrices in dimensions 1 to 60 |
| Lemma 6.2 (rings) | VALID | two spheres and one sphere with itself |
| Lemma 6.8 (tails, energy (6.9)) | VALID | with the convention of issue 3 for sums of two test charges |
| Proposition 6.11 (criterion) | VALID | |
| Lemma 7.6 (the three ends) | VALID | uniform for eps -> 0, also at s = 4/3 |
| Proposition 7.9 (stability) | VALID | |
| Lemma 7.10 (closed forms) | VALID | |
| Proposition 8.1 (computer-assisted), table of Section 8.2 | VALID WITH FIX | both programs verify exactly (E1), (E2), (E3); issue 4: the hand estimates at the ends have to be written down |
| Lemma 9.1 (S is open) | VALID | |
| Abstract, Sections 1.1-1.6 | VALID WITH FIX | issues 1, 2 |

## Issues

(Classes: fatal / major / minor / cosmetic. Line numbers of main.tex with the md5 above. Fatal: 0. Major: 0.)

**1 (minor, abstract, line 44).** "For $d\ge4$ this was known before only for $1<s\le\frac43$ and for $s$ very close to $\frac43$, to $d-1$ or, from above, to certain integers." Not true as printed: for d >= 4 it was also known for 0 < s < 1 and d-1 < s < d (Section 1.3).
Old: `For $d\ge4$ this was known before only for $1<s\le\frac43$ and for $s$ very close to $\frac43$, to $d-1$ or, from above, to certain integers.`
New: `For $d\ge4$ and non-integer $s\in(1,d-1)$ this was known before only for $s\le\frac43$ and for $s$ very close to $\frac43$, to $d-1$ or, from above, to certain integers.`

**2 (minor, credit, Section 1.4).** The positivity of the symmetrization for 0 < s < 1 is due to L. Prat (2004); [MPV05] says so itself: "the explicit description that was found in [P] for the symmetrization of the Riesz kernel, for 0 < alpha < 1".
Old: `(Melnikov \cite{Mel95}; Mateu, Prat and Verdera \cite{MPV05})`
New: `(Melnikov \cite{Mel95} for $s=1$, Prat \cite{Pra04} for $s<1$; see also \cite{MPV05})`
and, before `\bibitem{PT15}`: `\bibitem{Pra04} L.~Prat, \emph{Potential theory of signed Riesz kernels: capacity and Hausdorff measure}, Int. Math. Res. Not. (2004), no.~19, 937--981.`

**3 (cosmetic, Section 6.2, after (S3)).** Lemma 6.8 is applied in Proposition 6.11 to sigma = beta sigma_i + beta' sigma_j. This is a charge of the form (S1)-(S3) only if both tails at 0 have the same h_0 and r (true for the data).
Old: `Test charges that are used together have the same number $T_0$.`
New: `Test charges that are used together have the same numbers $h_0$, $r$ and $T_0$; so their linear combinations with nonnegative coefficients are again of this form.`

**4 (minor, Sections 8.4 and 8.5, folder code/).** In the three end regions both programs use error constants that were derived by hand, and the second program leaves out the rings of (S2) with i >= 99 (in case (B) near 0: i >= 131). The derivations are neither in the paper nor in `code/` (only formulas in `ends.h`, `endsB.h`; for the second program not even the conclusion near 0 and infinity). So a reader cannot check Proposition 8.1 completely, and "All other steps are proved by hand" has no text for this step. I checked these constants (log, 20:38); they are right. Fix: new file `code/ENDS.md` (text in the appendix of this report), and:
Section 8.4. Old: `explicit constants are used for the errors in Lemma~\ref{l:ends}.` New: `explicit constants are used for the errors in Lemma~\ref{l:ends}; they are derived in the file \texttt{ENDS.md} of the folder \texttt{code}.`
Section 8.5. Old: `The three remaining regions are treated with own constants.` New: `The rings $(0,h_0r^i)$ with $i\ge99$ (with $i\ge131$ in case (B) near $0$) are omitted in the program; they change the normalized functions by less than $2\cdot10^{-9}$. The three remaining regions, $|y-e_1|\le\e^{-46.0625}$, $|y|\le\e^{-27.6875}$, $|y|\ge\e^{23.0625}$ in case (A) and $|y-e_1|\le\e^{-100}$, $|y|\le\e^{-40}$, $|y|\ge\e^{40}$ in case (B), are treated with own constants, which are derived in \texttt{ENDS.md}, too. Near $0$ one uses that $L(ry)=L(y)$: a lower bound for $|y|^{j_0}S_j$ on one period of $\log|y|$, which is found with boxes, holds up to a small error for all smaller $|y|$.`

**5 (cosmetic, ancillary files).** (a) The seven logs in `code/first_program/logs/` have no first line "Curated by Paata Ivanisvili". (b) `code/README.md`, section "Second program", after the first sentence; new: `It uses the instruction set AVX-512; so it can be compiled and run only on processors that have it.` (c) Comments in the programs refer to working texts that are not in the folder (`constructor_H_all_d.md`, "Text H2", "(3.2)"). New paragraph at the end of README.md: `In the programs and their comments e, Q, dl, H, K1, K_inf, F0 stand for l, lambda, delta, 2qk, L_1, L_infinity, L of the paper, x for e_1, kp1 and kp2 (second program: kap1, kap2) for kappa_0 and kappa_1, and "(3.2)" is (6.12). In the second program g1 and g2 are g_0 and g_1. The files constructor_H_all_d.md and constructor_H_all_d_2.md are the working texts for the cases (A) and (B).`

## Runs and own computations

Machine: 8 cores, g++ 13.3, AVX-512. Programs from a copy of `code/`, compiled with the published options.

| run | result | published |
|---|---|---|
| second program, `run_case_A.sh` (11 min of processor time) | 3 306 014 boxes, no failure | all result lines identical |
| second program, `run_case_B.sh` (40 min) | 9 501 652 boxes, no failure | all result lines identical |
| first program, cert_a, cert_b (43 and 46 min) | 84 + 84 tasks verified | identical |
| first program, cert_c, cert_d (45 min each) | 84 + 84 tasks verified | identical |
| first program, B3 (116 min) | 215 tasks verified | identical |
| first program, B2 (145 min, list of `runB2.sh`) | 264 tasks verified | identical |

**Do the programs verify (E1), (E2), (E3) of the text? Yes.** (i) Own program `own.h` (113 bits), written from (5.1), (5.2), (6.1), (6.9), (6.10), (6.12), (7.4), (7.5), (7.11), (7.12) only: N S_j at 720 random points of all twelve files against the second program (difference at most 4e-12, gradients too) and at 880 points against the first one (inside its intervals). (ii) 1074 samples in random boxes: never below the certified lower bound. (iii) L_1, L_0 or min L, L_oo and all M_jj, M_{j-1,j} at both ends and the centre of every s-interval: above the bounds of both programs. (iv) Table of Section 8.2 compared entry by entry with the logs: right, rounded down. (v) All of the half-plane is covered: shells or polar boxes around e_1 and 0, and three end regions; the distance of N S_j from its limit there (own values, 25 directions, 3 values of s) is below the error bounds used. (vi) The omitted rings of the second program change F by at most 5e-14.

**Attempts to refute the lemmas:** Lemma 4.5 at 8e6 random triples for 400 parameter sets, also next to the boundary of (4.1), (4.2): quotients bounded (at most 21, 77, 488 for G', Phi_0, Phi_1). Lemmas 5.5, 5.8: 3000 Gram matrices, dimensions 1 to 60, smallest eigenvalue > 0. Section 7.3 (eps = 10^-4 possible, 10^-3 not, file cert_d): confirmed with an own program.

## Novelty, credit, references

* **Question** of Jaye and Nazarov: [JN19, Question 1.2(a)] is quoted verbatim (arXiv:1507.08329 opened) and answered for the case the authors name (non-integer s, growth condition (1.1)), in the stated range of s. Conjecture 1.1 and Theorem 2.3 of [EN18] opened, quoted correctly.
* **Novelty.** Search (30 December 2026): no published result for general measures and non-integer s in (1, d-1); arXiv:1602.02821, 1604.02014, 1502.01483 call this range open. Two texts of 2026 that I found, "Riesz transforms and uniform rectifiability in higher codimension" and arXiv:2609.32179, concern integer s only. So "new for d >= 4 and 4/3 < s <= 1.4012" is right as far as I can see.
* **Companion papers** compared with the use: [CI] Theorems 1, 5, Prop. 7.3, Lemma 2.2; [MP] Theorem E (0 < s < d-1, fits d >= 3, s < 2); [MR], [NI], [BC], [CB], [MI] (the conditions on (n,d) in [NI] and [MI] are the same for d < 40): described correctly. Section 1.6: 1 < s <= 1.471 for d = 3 is in the audit record of the target folder (Part III).
* **Credit:** issue 2. [JN18, Lemma 7.1] (Cotlar) opened, right.
* **References:** all journal data agree with Crossref. Not opened: [CS07], [ENV14], [Mel95], [NTV03], [Sch42], [Vih96] (used for known facts only).

## Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; Acknowledgments sentence "The proofs in this paper were generated using Grok Bot using Grok Build." present; no other names of companies or products, no e-mail addresses in main.tex and code/. Three runs of pdflatex: 18 pages, no undefined references, no warnings, only Type 1 fonts. First lines: issue 5(a).

## Optional improvements

1. Section 1.4: the argument of the Gamma function was already used for the positivity in [CI, Section 3.3]; a reference would help the reader.
2. Section 8.1: say that the files B2_0, B3_0 have w_a = 0 and that w_T < 0 in B2_i, B3_i.
3. Lemma 6.2, last sentence "In the general case we use Riemann sums": add "the kernel is continuous on pairs of rings with h, h' >= h_* > 0".
4. Proof of Lemma 7.6(iii), after (7.8): "(b differs from b'-1, so there is no logarithm: b-b'+1 = 1-s/2 in case (A), s/2 in case (B) for eps = 0)".

## Appendix: text for code/ENDS.md (issue 4)

    Curated by Paata Ivanisvili

    # The three ends: the error constants of the two programs

    Notation of the paper, limit values (7.2). X = |y-e_1|^2, W = |y|^2, rho = |y_perp|; for a ring D = D(y,zeta), T = T(zeta); g_2 = (1-q)/(2q) = n_0/(4q).
    In case (A) H = 2qk. "Part 1" of S_j is the part with K_0, "part 2" the part with k. By (7.7)  -1/2 + p/(2q) - 2 g_2 = 0.  (*)

    ## 1. First program (ends.h, endsB.h), 2^m = size of the square

    **Near e_1 (mode X), max(|y_1-1|,rho) <= 2^m, d = |y-e_1| <= r = sqrt2 2^m.** X^q S = L_1 + X^(q-p) B(y) + X^q R(y), where B collects all terms with the
    factor X^(-p), those of (S3) and of G_0 included. B is smooth and B(e_1) = 0 by (*). So |B| <= d G_1 + d^2 G_2, where G_1, G_2 bound |dB/dy_1| and
    |dB/d(rho^2)| on the square. R is bounded by Q there. G_1, G_2, Q are enclosed with interval arithmetic. As q-p = -n_0 and n_0 = s-1,
    X^q S >= L_1 - r^(3-2s) (G_1 + r G_2) - r^(3-s) Q; in case (B) also - max(kappa_1,0) sup |y|^delta r^(s-1).

    **At infinity (mode I), max(|y_1|,rho) >= 2^m, a = 2^(-m).** For a ring let u = a|zeta|, d = 2u+u^2, x = 2a+a^2; then |D^2/W-1| <= d and |X/W-1| <= x,
    and all these numbers are below 0.003, so that the factor 1.1 bounds all powers. W^q S >= L_oo - (R1+...+R7) with
    R1 = sum |w| T^(-p) (0.55 t_1 + 2 g_2 t_2), t_1 = 1.1 (x+d+(u+a)^2), t_2 = 1.1 q (d+x): terms with T^(-p), after (*);
    R2 = 1.1 a^(2n_0) sum |w| ((0.6+p/(2q)) 1.1 a^(2q) + 2 g_2 T^(-q)): terms with X^(-p);
    R3: the factor k(y) <= 1.1 sum C_i W^(-lambda) of part 2; R4: D^(-2 lambda) in place of W^(-lambda) in part 2, relative error 1.1 lambda d;
    R5: (S3), that is |w_T| T_0^(1-q) 1.1 a^(2n_0)/q for the terms with X^(-p), and a relative error 3a in part 2; R6 = 1.1 g_0 n_0 a^(s/2) + g_1 a^(l') sum C_i tau_i^(-lambda) for G_0 and k^#,
    l' = s/2 in case (A), 1-s/2 in case (B); R7: X in place of W in the terms with kappa_0, kappa_1.

    **Near 0 (mode O), max(|y_1|,rho) <= 2^m, b = sqrt2 2^m.** Rings of the tail (S2): X-T = -2y_1+W-h^2, |(X-T)^2-4y_1^2| <= 4.01 D^3,
    X^(-p)-T^(-p) = -p z^(-p-1)(X-T) with |z-1| <= 2.01 D. In case (A) this gives |2 calA(y,(0,h)) - omega(y,h)| <= c_2 D^(1-2q) + 4.1 g_2,
    c_2 = 13.2+1.9+L_H/q, L_H a Lipschitz constant of H near 0 (13.2: first term of K_0, 1.9: second term). As D >= h, a_*+1-2q = 1-s/2 and |omega| <= c_0 D^(-2q), c_0 = 2p+(p+H(0))/q,
    ||y|^(s/2) S - L(y)| <= b^(s/2) (c_3+c_5+M) + Delta,
    c_3 = w_a (c_2 h_0^(1-s/2)/(1-r^(1-s/2)) + 4.1 g_2 h_0^(a_*)/(1-r^(a_*))), c_5 = w_a c_0 h_0^(-s/2) r^(s/2)/(1-r^(s/2)) (the rings with i < 0, which are missing in S).
    M encloses all other terms of S on the square, Delta = sum C_i |f_i^(-lambda)-1|, f_i in (1 +- |a_i| b)^2 + [0,(a_i^2+tau_i) b^2], is the variation of |y|^(s/2) k^#.
    L is evaluated on 1/2 <= max(|y_1|,rho)/h_0 <= 1; this contains a full period, because r > 1/2. The sum over i is cut at -70 and 45, with geometric remainders.
    In case (B), g_1 > 0, c = 1-s/2: ||y|^(s/2) S - L(y)| <= b^c (E_1+E_2+M_2) + b^(s-1) E_3 + b^(s/2) (M + 4.2 g_2 w_a h_0^(a_*)/(1-r^(a_*))) + g_1 Delta,
    E_1 = 2 w_a L_k h_0^(s/2)/(1-r^(s/2)) (|k(y)+k(0,h)-2k(0)| <= 2 L_k D), E_2 = 2 w_a k(0) h_0^(-c) r^c/(1-r^c) (rings with i < 0),
    E_3 = 1.1 w_a (2p+p/q) (1/(1-r^(a_*)) + 1/(1-r^c)) (part 1 of the tail), M and M_2 enclose parts 1 and 2 of all other terms. L depends on |y| only.
    In case (B), g_1 = 0: |y|^(s-1) S >= inf M_2 - b^(s-1) sup M.

    ## 2. Second program (limits.cpp, limits2.cpp; log_limits.txt, log_limits2.txt, log_period_near_0.txt, log_period2.txt)

    The program bounds F = N S_j^- from below; in S_j^- part 2 of (S3) is estimated as in Section 8.3, and the rings (0,h_i) of (S2) with i >= 99 (case (B) near 0: i >= 131) are omitted.

    **Omitted rings.** h_99 < 1.1e-25, h_131 < 1e-32. For |y-e_1| >= 1/2 we have |K_0(y,(0,h))| <= 62|y|^(-2q)+1.1 (X >= 1/4, |X-T| <= 3 max(D,D^2), |X^(-p)-T^(-p)| <= 26|X-T|),
    for |y-e_1| <= 0.51 X^q |K_0| <= 6 X^(1-s); part 2 is <= 0.3|y|^(-2q) in case (A), <= 0.034 |y|^delta h^delta |y|^(-2 lambda) in case (B). With the weights 2 w_a h_i^(a_*) the sum over the
    omitted i changes F by less than 2e-9 in all regions. As F >= 1e-7 on every box, S_j > 0 there.

    **Near e_1, d = |y-e_1| <= r_1, r_1 = e^(-46.0625) (A), e^(-100) (B).** For X <= 1e-10 T the factor of X^(-p) in K_0(y,zeta) is at most 1.6 (X/T)^(1/2) T^(-q) by (*). So
    X^q S >= L_1 - 3.21 r_1^(3-2s) sum |w| T^(-q-1/2) - 1e-6; the last number contains G_0 (1.1 n_0 l r_1^(3-2s)), part 2, k^#, the term with kappa_1 and the terms (X/T)^q. Both numbers are in the logs.

    **At infinity, |y| >= e^(23.0625) (A), e^40 (B).** Terms with T^(-p): <= 3.3 X^(-1/2) sum |w| T^(1/2-p); terms with X^(-p): <= 0.26 X^(1-s) sum |w| T^(-q); part 2: relative error
    <= 3(1+T^(1/2))/|y|, and k(y) = O(|y|^(-2 lambda)); G_0 and k^#: O(|y|^(-s/2)), in case (B) O(|y|^(-(1-s/2))) for k^#. Together X^q S >= L_oo - 1e-6 (in log_limits.txt L_oo is given without the positive term of (S3)).

    **Near 0, g_1 > 0.** Let v_0 = 1.66e-12, r_0 = e^(-27.6875), r_0' = e^(-27.125) in case (A), v_0 = 1e-17, r_0 = e^(-40), r_0' = e^(-39.4375) in case (B); so r_0' < v_0 and r_0'/r_0 = 1.755 > 1/r.
    (i) For |y| <= v_0: ||y|^(s/2) S - L(y)| <= E_0, where E_0 = 1.4e-6 in case (A), and 2e-5, 3e-5, 2e-4 for the files _a, _b, _i in case (B). E_0 is the sum of four parts: the rings i < 0
    (case (A): 2.4 w_a (v_0/h_0)^(s/2) r^(s/2)/(1-r^(s/2)); case (B): 2 w_a k(0) (v_0/h_0)^(1-s/2) r^(1-s/2)/(1-r^(1-s/2))); the difference of 2 calA(y,(0,h)) and omega(y,h) as in Section 1, in case (B)
    also part 1 of the tail, 18.4 w_a v_0^(s-1); all other terms of part 1, G_0 and phi: C v_0^(s/2), C <= 72 (A), 106 (B); all other terms of part 2 in case (B): (C_B+|kappa_1|+0.1) 1.01 v_0^(1-s/2).
    C and C_B are enclosures of sums of absolute values (C_rest, C_K, C_B in the logs).
    (ii) On r_0 <= |y| <= r_0' the program finds |y|^(s/2) S >= mu with boxes (log_period_near_0.txt, log_period2.txt): mu = 5e-4 in case (A); 0.00045, 0.0263, 0.7005 (B2), 0.00195, 0.0385, 0.7205 (B3).
    (iii) For 0 < |y| <= r_0 choose i with r_0 <= |y*| <= r_0', y* = r^(-i) y. As L(y) = L(y*), |y|^(s/2) S(y) >= L(y*) - E_0 >= mu - 2 E_0 - 2e-9 > 0.

    **Near 0, g_1 = 0 (files B2_0, B3_0), |y| <= e^(-40).** |y|^(s-1) S >= L_0 - 22 |y|^(s-1) - 1e-6 > 2.9.

## Sections (log)

**20:13 Sections 1.1 (definitions), 2, 3, 4 read line by line (main.tex l.51-65, 109-417), every exponent recomputed.**
Section 2 (every d >= 3): (2.1) converges; Prop. 2.2(a) = [CI, Theorem 5] with k = 2; (b) = [CI, Prop. 7.3] with kappa = 2(sigma-s) < 2(2-s), cut-off radius 9R; Lemma 2.4 (Cauchy-Schwarz twice, tail r > 2R); Lemma 2.6 (separation of the first integral needs e_0 = s < sigma; sign: -int f V). VALID.
Section 3 (every d >= 3): majorant symmetric (ties of moduli are harmless); (3.7), (3.8); Lemma 3.9: (I) R^{-(A-2s)} m(36R), (II) small R: -A+s+4 > 2-s, large R: max(3s, 2s+tau)-A < 0, (III); Lemma 3.10; Lemma 3.11 (bound |y-z|^{-e'}, mollification, e' < 2 < d). Theorem 3.5 VALID. The dimension enters only through sigma < 2 < d and [CI].
Section 4: degrees -A of all three terms; Lemma 4.5: the four numbers admissible exactly under (4.1), (4.2); monotonicity of the majorant; G', Phi_0 in (I), (II) (three positions), (III) (three positions); Phi_1: (4.11), T in (I), (II), (III), also |x_1| < nu/8. VALID for all lambda with (4.2). Lemma 4.15: all four parts of Q[m], P(y,e_1) = |y|^{-l} k^#(y), scaling exponent s'-s-2. VALID.

**20:14 Section 5 and Section 6 (l.424-606) read line by line, all computations redone.**
Lemma "split": symmetrization, 1/4 + n_0/(4q) = p/(4q). VALID. First positive kernel (K_0): (|Y||Z|)^{p+q} K_theta, expansion in t, (q+1)_j = (q)_j (q+j)/q, decay of F_0 (rate n_0) and F_j (rate q+j-p); (5.6); continuation from nu > p to nu = q: both sides real-analytic in nu > 0 because p <= 2 and xi > 0, the difference F_0 - {...} = sgn(w) e^{-n_0|w|}/2 has the transform xi/(n_0^2+xi^2); arg Gamma: 0 < theta(r+p)-theta(r) <= arg(r+i xi/2)+arg(r+1+i xi/2) < pi iff r > -1/2, and r >= -n_0/2 > -1/2. Limit theta -> 1 dominated by D^{-2q}. VALID. Second positive kernel (potentials; auxiliary point in R^{N+1}, b -> lambda). VALID.
Section 6: Lemma "rings": spheres S^{n-1}, energies for 2q < n-1, density c_n (1-t^2)^{(n-3)/2}, one sphere with itself: X = T, singularity (1-t)^{-q}, q < 1, value at t = 0; Riemann sums. VALID. (6.6), (6.7). Lemma "tails": tail at 0 (2a_* > 2q, a_*+delta > lambda), tail at e_1 (cancellation of tau^{-p}, exponents -n_0/2 and n_0/2-1), E_0 = (2/q) int F_0 by the cut-off eta_L. VALID. Proposition "criterion" (a), (b): expansion into M_ij, copositivity. VALID.

**20:16 Section 7 (l.608-726) and Section 9 (l.822-858) read line by line.**
7.1: A = 3s+eps, limit values, (4.2) and (6.5) for eps = 0 in (A) and (B), all strict for 4/3 <= s < 3/2 except 2 lambda = s'-1 in (A) (allowed). VALID.
Lemma "ends": (i) expansion at e_1 (needs n_0 < 1/2, that is s < 3/2), tail through -int_{T_0}^oo, coefficient (1/q) T_0^{1-p}; (ii) cancellation of T^{-p}|y|^{-2q}, exponents -s/2, -s/2 and -s/2, -(2-s)/2; (iii) k^#, omega in (A) and (B), sums over i in Z, powers 0 and -delta; terms with one more factor D: b - (b'-1) = 1-s/2 in (A), s/2 in (B), never 0, so no logarithm; missing terms i < 0: |y|^{j_0+delta}; L(ry) = L(y). Uniform in eps, also for s = 4/3, where l = eps -> 0: only | |y|^l - 1 | <= 1 near 0 is used. VALID.
Proposition "stable" VALID (neighbourhoods independent of eps; compact rest; A[sigma_i,sigma_j] continuous, E_0 dominated).
Lemma "closed": derivative of (7.11) and both integrals for E_0 recomputed. VALID.
Section 9: S open (CI, Lemma 2.2 with eps_n(T) = 0), Theorem 1.3; Theorem 1.4: normalization, Theta_n >= 1/(2C_1), |f| <= T. VALID, if [MP, Theorem E] is quoted correctly (to be checked).

**20:23 Section 8 and the second program, case (A) and (B): ball.h, jet.h, model*.h, eval*.h, verify*.cpp, limits*.cpp read line by line.**
Ball arithmetic: radius EPS |c| with EPS > 2^-53 and factor 1+1e-15 for at most 6 roundings; exp, log, log1p, expm1, sin, cos with remainder and rounding bounds; jets (u, theta, s) correct. Covering: |y-e_1| from e^-46 (e^-100 in (B)) to 0.503, |y| from e^-27.7 (e^-40) to e^23 (e^40), boxes inside |y-e_1| <= 1/2 omitted, theta in [0, 3.25]; s-parts overlap (hs enlarged). Lower bound on a box = the formula of Section 8.5. 
Own evaluation of N S_j from (5.1), (5.2), (6.1), (6.10), (7.11) with 113 bits against evalF of the second program, case (A), 240 random points in all regions: difference <= 2.6e-13; gradients agree; 360 samples in random boxes, none below the certified lower bound.

**20:26** The same comparison in case (B), all eight files, 480 points, |y-e_1| down to e^-60, |y| from e^-39 to e^40: difference <= 4e-12 (inside the error radii of the program); 714 samples in random boxes, none below the lower bound. So the second program evaluates exactly N S_j of (6.10) (in the second part of the tail (S3) with the constant that gives a lower bound).

**20:28 Runs of the second program finished** (both scripts from a copy of code/): case (A) 3 306 014 boxes, case (B) 9 501 652 boxes, no failure, all result lines identical with the published logs.
First program read (iv.h, verify_A.cpp, ends.h, verify_B.cpp, endsB.h). Mode P against the own evaluation, 880 points in all twelve files: agreement inside the interval width; for |y| < 1/16 up to the term that the program estimates separately (difference 2.24e-6 <= bound 2.48e-6, etc.). Shells |y-e_1|: 2^-24 (2^-34) to 1/2, |y|: 2^-30 (2^-40) to 2^27, square of half-side 1/2 omitted; correct.

**20:32 Ends, limits, matrices, table of Section 8.2.** Own values (113 bits, formulas (7.4), (7.5), (6.9), (6.12), (7.11), (7.12)) of L_1, L_0 / min L(y), L_oo, M_jj, M_{j-1,j} for all twelve files at the left end, centre and right end of every interval: all above the bounds of the table; the table entries are the smaller ones of the two programs, rounded down (checked entry by entry with the logs). Own values of N S_j in the end regions (25 directions, 3 values of s, all files): distance from the limit at 2^-24 / 2^-34 from e_1 at most 7.3e-5 / 1.4e-2, at the inner radius of the box computation of the second program at most 1.8e-8 / 9.5e-6 (e_1), 7e-9 / 2.9e-5 (0), 8e-8 / 4e-7 (oo): below the error bounds that both programs use, and decreasing inwards. **Proposition 8.1 VALID: both programs verify (E1), (E2), (E3) of the text on the whole half-plane and for all s in the intervals.**

**20:36** First program, file cert_a: 84 of 84 tasks, log identical with the published one (43 min of processor time). The other files are running.
Remark after Prop. 7.9 (cert_d, s = 1.3712), own test with own program (formula (6.6) in a stable form, tail integrals by Gauss quadrature, 14 000 points per eps): eps = 10^-4: M_00 = 0.0014, L_1 = 0.0014, min of N S 2.8e-4 > 0; eps = 10^-3: N S = -3.0e-4 at |y-e_1| = e^-8.3. So the remark is right.
Compiled: 18 pages, no undefined references, no warnings, only Type 1 fonts.

**20:38 Ends in the first program, constants derived again by hand:** mode O in case (A): |2A(y,(0,h)) - omega| <= C_2 D^{1-2q} + 4.1 g_2 with C_2 = 13.2 + 1.9 + L_H/q (own values 12.96 and 1.76), missing rings h_0^{-s/2} r^{s/2}/(1-r^{s/2}), truncation of the sum over i; mode I: the seven terms R1-R7 (cancellation -1/2 + p/(2q) - (1-q)/q = 0); mode X: mean value theorem for the part with X^{q-p}, exponent 3-2s. All right. Second program: argument at 0 by one period (ratio e^{0.5625} = 1.755 > 1/r = 1.667), at e_1: 2 * 1.6 X^{(3-2s)/2} T^{-q-1/2}; right.
But these derivations are neither in the paper nor in the folder code/ (see Issues).

**21:05 End-to-end test of (5.4), (5.10), (6.11) without the test charges** (own program): by (5.10) in R^{d+n}, n -> oo, the lower bounds of Proposition 6.11 hold also for nonnegative measures on the set of rings. Direct minimization of Q[m]/c^2 over m >= 0 on 657 rings (convex quadratic program, own active-set method): 0.0241, 0.0230, 0.0204, 0.0177, 0.0137 for s = 4/3, 1.3382, 1.3482, 1.3582, 1.3712 (case (A)); the certified lower bounds M_00 are 0.0013 to 0.0038. Case (B), s = 1.4012, c = 1: minimum 0.0206 at c' = 1.5, 0.0212 at c' = 1.4, 0.049 at 1.2, 0.044 at 1.7: above the bounds from M_ij, and "Q is closest to 0 for c'/c between 1.4 and 1.5" (Section 8.1) is confirmed. The kernel matrix is positive definite (smallest normalized eigenvalue 5.8e-5).
Energy of the critical tail with the cut-off eta_L, L = 100, 200, 400, directly from (6.6): extrapolated 2.7215, 2.4020, 2.1897 for s = 4/3, 1.3712, 1.4012; (7.12) gives 2.7183, 2.3996, 2.1877. Right.
First program: cert_c, cert_d: 84 + 84 tasks verified, logs identical. Checks of the integrator (`check_kernel.py`, `check_certificates.py`, `check_exponents.py`) repeated: same values (`check_exponents.py` with 36 instead of 12 random points).

**21:35 All runs are finished.** First program: 4 x 84 + 215 + 264 tasks, no failure, all result lines identical with the published logs. With the fixes of issues 1 to 4 applied to a scratch copy the paper compiles: 18 pages, no warnings.
