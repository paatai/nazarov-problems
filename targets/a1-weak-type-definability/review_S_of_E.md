Curated by Paata Ivanisvili

# Second reading (S) of constructor_E.md, version 2 (30 December 2026, 07:22 PT)
Read line by line: Sections 0-4, 5.1 and 6. The programs and the numbers of 5.2-5.4 were NOT checked by me.
- **Section 1** (F1)-(F8): correct. (F6): for v >= 1/2 one uses v- >= 2v-1; fine. In (F7) it is important that q = y(u,v+) >= uv+ and that x_q grows with q; fine.
- **Section 2** (I1)-(I4): correct. (I4)(i): the excess of F* over its chord is (u/t)(2ud+d^2)d^2/2 <= u d^3, so 3/2 is generous.
- **Section 3**: LP with finitely many nodes; (M) correct, coefficients of K sum up to <= 1.
- **Lemma 1**: recomputed. The recursion B <- B(1+1/(2eta))+(1.0625+log2(2eta)/8)/eta over eta = 2^60,...,2,1 and once more eta = 1 gives 1.0000083 at 2^20 and 10.43 at the end (<= 10.5). Sum of the errors: rho delta(1/u-1)+(3/2)Lam d^2, correct.
- **Lemma 2, Lemma 3, Theorem L**: correct. In Lemma 3 only u_1 = Lam^{-2/5} matters (Lam u_1^3 -> 0 and Lam d^3/d = Lam d^2 -> 0).
- **5.1** (subsolutions): correct: -e' <= (t/eta_k)(D-e).
- **Section 6**: correct. Miller's dichotomy is used for x = 1/kappa -> infinity; T ~ log2 x is not asymptotic to c x^r; so exp is definable, then delta, Lam, T-Lam are definable functions of kappa, and T-Lam has a limit in [-infinity,infinity]. T-Lam bounded is not needed.
Together with Theorem U of constructor_S.md: T-Lam = P(Lam mod 1)+o(1) if pi = lim S_out is itself admissible (Lipschitz); for the final theorem only one certified value P(log2(7/4)) < 1.26916 for an admissible pi >= S_out is needed.

## Section 5 of constructor_E.md (certified lower value), 07:57 PT
**5.1-5.4 and both programs read line by line: correct.** outgen.cpp: every update is one of the admissible operations (doubling jump, chord, symmetry, jump with one horizontal chord of the light child from (0,v-), value p(1-v-)). certlow.cpp: signs of the derivatives with respect to tau = t0-t, the bound M2 for -(second derivative), the use of ANY line in S[G], and the update al += De(a+De(a2-ma)/2) agree with (5.1). The omitted term -A log2 b and EPT = 5.09e-7 >= eps_E: correct.
**Reproduced** on another machine: outgen 256 12, certlow 1.25 128 32: G_0(2^-12) >= 0.265183648, 6G_0-log2 b >= 1.2691738 (same digits).
**Independent programs (S):** code_A/low_h.cpp (own lattice code for lower bounds of h_full) and code_A/low_lp2.cpp (own scheme for (5.1): lines quadratic in t, the inequality is checked a posteriori at both ends of every step minus (D^2/8) times a bound for the convexity of the right side; no Taylor argument). Results for 6G_0(t)-log2(5/4):
 (value of 6G_0(2^-12)-log2 b; in brackets after subtracting 3(|G_0|+21)2^-24, Lemma 3 of [E])
 own lattice, 128 points per octave, 128 nodes, 32 lines per octave: 1.2691455 (1.2691417);  E's lattice (256 points), same program: 1.2691648 (1.2691610).
**So P(log2 5/4) >= 1.26914 follows from my programs alone, and E's 1.26916 is confirmed by reading, by the rerun and by my program on E's lattice.**
