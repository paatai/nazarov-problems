Curated by Paata Ivanisvili

# Paper audit 1: `paper/lebesgue-definable-sparse-lines` (N223)

**VERDICT: ACCEPT WITH FIXES.** All theorems, corollaries and lemmas are correct; I found no gap in any proof. Fatal: 0. Major: 0. Minor: 1 in the paper (issue 1: the abstract says more than the corollaries), 1 on the sheet (issue 4, update after the audits). Cosmetic: 2 (issues 2, 3). Each has an exact replacement text; no new check is needed.

Object: main.tex, md5 a2d2cbc834c02d2c6876a71b33a2d642 (commit 839ebf735). Start: Wednesday 30 December 2026, 00:23 PT. End: Wednesday 30 December 2026, 00:35 PT. The other auditor's report was not opened.

## Table of statements

| Statement | Result | What I did |
|---|---|---|
| Theorem 1.1, proof 2.1, Steps 1-5 | VALID | every constant recomputed: |g| <= |x'|/2, -2R+1+(sqrt5/2)R < 0 for R >= 2, van der Corput for C^2 phases, 2|sin s| <= 2|s|^{1/2}, Parseval; nothing depends on b |
| Lemma 2.1, sets S°, jump points | VALID | S meets cl S' only in cl S' \ S'; two sides near p; J is open in the union of the S° |
| Lemma 2.2 | VALID | segment avoids Z also at the end point y; chi locally constant; case without jump points; P open and bounded |
| Theorem 1.2 | VALID, given [I, 1.5 and 1.7(1)] (to be compared) | case (alpha): constant 1; case (beta): counting O(N^{n-1}) |
| **Corollary 1.3** (integrator only) | VALID | both inclusions derived again; P is open; W = cl P |
| remarks after Corollary 1.3 (Podkorytov, cusps) | VALID (logic) | f = tau e^{-1/tau}: f'' = e^{-1/tau}/tau^3 > 0; finite union of cusps at distance > d from the circle has a one-sided arc |
| Lemma 3.1 | VALID | 2e^{-v}+v <= 2 on [0,1/2]; h_q continuous on the closed disc (Lipschitz); factor sqrt 2 recomputed |
| Lemma 3.2 (interaction, one truncation) | VALID | (3.3) in both cases; elements of E \ B occur only as y < y'; i >= j; 1 - 1/4 - 1/4 |
| 3.2, (3.4), (3.5) and the check of (3.1), (3.2) | VALID | 0.0228, 1/31 < 0.2425, 0.0229 <= 0.12 |
| Lemma 3.3 (one row) | VALID | 0.2425 J >= J/5; norm <= (1/2+0.03) k_1^{-1/2} |
| Lemma 3.4 | VALID | ceil(lambda) <= 2 lambda <= |B|; c_1 = 1/(15 ln 1024), C_1 = 1 |
| **Theorem 1.4** (two readers) | VALID | exponents: X^{alpha/8}; ||G_y||^2 <= X^{-1+alpha}; other rows contribute exactly <= 1; conditions on C: 16 C_1/c_1, 2, c_2 C^2 >= 2 |
| Corollary 1.5 | VALID | M >= kappa Y; Y^{eps/2} >= kappa^{-(1-eps/2)}; c depends only on eps |
| Theorem 1.6 and the example of ramps | VALID | S_y empty if A_y empty (X >= Q); floor(x) >= ceil(x)/2 for x >= 1; averaging over sigma; exponents of the example |
| Section 5, case J = 0, parameters, (5.1), conditions (3.1), (3.2) | VALID | ln rho <= C_2 l from J <= L; sums of weights <= 1/2; kappa_i >= 1/e; 1/(32 e) and 1/(32 e Lambda k_j) recomputed |
| Section 5: (5.2)-(5.4), conclusion; **Theorem 1.7** | VALID | norm of h_i equals that of u_i; e^{J^2/8+1/2} <= 2 s^{eps/8}; exponent 1/2-eps/2+eps/8-1/2+eps/4 = -eps/8; constant c_1 c_3/(256 e) |
| (6.1), Lemma 6.1 | VALID WITH FIX (issue 2) | second sentence needs N >= m; numbers recomputed: 4m >= m+2, m(N/2-1)-1 >= mN/3 |
| **Corollary 1.8** (two readers) | VALID | threshold X^{1-alpha/4} = (N/m)^{1-eps/8}; N^{2 beta} = N^{c_0 eps/4} <= X^{eps/4}; X^{eps/4} >= 15C; constant c_0^2 eps^2/32 |
| **Corollary 1.9** (two readers) | VALID | 5CN^2 (N/m)^{-2 eps} |
| Corollary 1.10 | VALID | L between (c_0/2) ln N and ln N; (2 kappa)^{-1/2} >= 2K/c |
| direction (1,1), example at the end of 1.4 | VALID | (T-1)T >= T^2/2; (2CN+1) N^{1-2 eps} <= N^{2-eps} |
| **Theorem 7.1** (integrator only) | VALID | (7.1) is used only at k = k_i >= k_1 >= M^{1-beta}; |B_i| <= Lambda k_i <= 2 Lambda n_i; W_i <= k_i^{-1/2}/2; sum_{q>=2} W_q <= 1/126; eta_i <= 0.72 rho^{-1/2} k_i^{-1/2}; (3.1): 1/80, (3.2): 1/150 against 1/32.7; ln rho <= 13 ln(2 Lambda); rows outside E at most 1 |
| **Corollary 7.2** and the last paragraph (integrator only) | VALID | 5CN^2 X^{-eps} <= N^2 X^{-3 eps/4}/(15C) for X^{eps/4} >= 75C^2; H in E; c' = beta/(4C_abs); N_0 does not depend on e |
| Sheet, items (xvii)-(xix) and proofs 15, 16 | VALID | the sheet has its own proof of (xviii)(a) (random classes): 4(XY)^{-3 eps/4}, |G_y| >= (delta/6) Q_1, probability kappa delta/144 recomputed; (b): XY >= N^2, Nm/4 rows with N/(3m) points, N^{2-c_0 eps} <= (XY)^{1-c_0 eps/3} |

## Issues

**1 (minor). Abstract, Section 1.6 and the header of the sheet: the direction must not be too long.** Corollaries 1.8 and 1.9 are for primitive e with |e| <= N^{1-c_0}. Without this restriction the sentence of the abstract is not proved: a direction may depend on N, and if |e| is about N, then every line has at most a bounded number of points, so every line that meets R contains a fixed proportion of the possible number, and the sentence would be the whole conjecture. *In the abstract replace* "if for one lattice direction all but few points of $R$ lie on lines that contain a fixed proportion of the possible number of points. So a counterexample to the conjecture in the plane must have, in every lattice direction, many points on lines of intermediate size." *by* "if for one lattice direction $e$ with $\abs e\le N^{1-c_0}$, where $c_0>0$ is fixed, all but few points of $R$ lie on lines that contain a fixed proportion of the possible number of points. So a counterexample to the conjecture in the plane must have, in every such direction, many points on lines of intermediate size." *In Section 1.6 (line 191) replace* "They leave the case that in every lattice direction $N^{2-o(1)}$ points lie on lines of intermediate size," *by* "They leave the case that for every fixed $c_0>0$ and in every lattice direction $e$ with $\abs e\le N^{1-c_0}$ at least $N^{2-o(1)}$ points lie on lines of intermediate size,". *Sheet, header (line 45): replace* "holds if, in one lattice direction, all but few lattice points lie on lines" *by* "holds if, in one lattice direction $e$ with $|e|\le N^{1-c_0}$, all but few lattice points lie on lines".

**2 (cosmetic). Lemma 6.1, second sentence.** It is false for N < m (C = 1, N = 1, m = 10, R = {0}: 1 point, but 3CN/m < 1); the hypothesis N/m >= 16 stands only in the first sentence. *Replace* "If $N/m\ge16$, then at least $mN/3$ of the lines $\ell_j$ contain at least $N/(4m)$ points of $Q_N$." *by* "Let $N/m\ge16$. Then at least $mN/3$ of the lines $\ell_j$ contain at least $N/(4m)$ points of $Q_N$."

**3 (cosmetic). Section 2.2, first line.** In [DM] the statement "finitely many components" is 4.3 (component theorem); 4.4 is the uniform bound on fibres (it implies 4.3). *Replace* "\cite[4.2, 4.4 and 4.7]{DM}" *by* "\cite[4.2, 4.3 and 4.7]{DM}" (numbers of the version of 2001 on the page of C. Miller).

**4 (minor, SHEET only). Item (xviii)(e), last sentence, and the list of papers.** After the paper audits *replace* "(This form was found by the blind reader. Besides him only the reader who wrote these items has checked it; the proof is in the third paper.)" *by* "(The proof is in the third paper.)" *and* "13~pp.; draft, paper audit pending)" *by* "13~pp.; paper final, passed two independent paper audits)".

## Quoted sources that I opened

- [I] = `paper/lattice-lebesgue`, version 4: Theorems 1.5 (factor (eps/2n)^n = (4n)^{-n} for eps = 1/2), 1.7(1), 1.7(2), 1.11 and Section 1.4: used as printed.
- Liflyand's survey (OJAC 1 (2006), #5): p. 38 (Nazarov's conjecture, "a ball is contained in a generating set"), Theorem 1.3 ([L2], 1986, smoothness [(n+2)/2]), (6.1), Theorem 6.1: used as printed.
- Hanson, arXiv:2003.01561, Theorems 1.2, 1.3; Petridis, arXiv:1110.2014, Theorem 1.2 and the question of Gowers after it: correct. Bloom-Green, arXiv:2602.16482, (2.3) with Parseval: correct.
- van den Dries-Miller (author's version of 2001), 4.2, 4.3, 4.7: correct up to issue 3.

- Not opened: Brandolini 1990, 1993 (blocked; the sentence in Section 1.5 agrees with the excerpt in `audit_hostile_ominimal.md`), Podkorytov, Liflyand-Ramm-Zaslavsky, Stein, Wilkie, Yudin, McGehee-Pigno-Smith, Konyagin, Belinsky, Baiborodov.

## Notes

- The statements with few readers (Theorem 7.1, Corollary 7.2, Corollary 1.3; Theorem 1.4, Corollaries 1.8, 1.9) were derived twice: all valid as printed. For E = H and Lambda = 1 Theorem 7.1 contains Theorem 1.4.
- Points 1 to 9 of STATUS.md: checked, see the table. Point 7: nothing in 2.1 depends on b, and small xi_n is harmless because of the factor 2|sin(4 pi R xi_n)|.
- The paper does not claim the conjecture; the abstract, 1.1 and 1.6 say that it is open. Hanson and Petridis are credited correctly, also the question of Gowers and the stronger question.
- Numerical tests (`n223_AUDIT_paper_1_code/`, one minute): Lemma 3.2 and |F| <= 2 for the blocks of Section 7 (Lambda = 1, 2; up to 32,763 rows of E) and of Section 3.2 (J = 2, 3), with random heavy-tailed, aligned and chirped data: Re sum a_y c_y is about twice the claimed bound. Lemma 3.3: 0.497 J instead of J/5. Lemma 6.1 for all e with m <= N/16, N <= 80: no violation.
- Formal points: first page and PDF author are "Curated by Paata Ivanisvili"; acknowledgment sentence present; no other product names, no e-mail address; no undefined or doubled labels, no uncited entries; 13 pages.

## Optional improvements

1. After Theorem 1.2 add: "Structures that are not polynomially bounded are listed as open in \cite[Section~1.5]{I}." So the reader sees that a question of the first paper is answered.
2. Theorem 1.6: the proof gives a constant c that depends only on eps; only X_0 depends on kappa.
3. After Theorem 7.1 add: "For $E=H$ and $\Lambda=1$ this is Theorem~\ref{t:rows}."

*Note of 30 December 2026, 00:55 PT (at the merge): one equation number in the table is corrected ((5.4) instead of (5.5)). Nothing else was changed.*
