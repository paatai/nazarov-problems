# Paper audit 1 — `paper/nodal-concentration/main.tex` (independent referee report)

Status: IN PROGRESS (saved incrementally).

## Checked so far (line by line)
- Sec. 2 (notation, cap areas, M(r) values 22/61/199/890, (Hmink)/(Hshift)/(Hnorm), (sumH), (Ind) incl. E|grad f|^2 = n(n+1),
  (smallvalues), (Iso) with c_L = 1/2 incl. the numeric case split, (GC)): correct.
- Lemma 2.1 (regular harmonics): correct.
- Lemma 3.1 (local stability) and Corollary 3.2: correct.
- Lemma 4.1 (disk), Lemma 4.2 (counting, C_N = 9/(4c_FK) + C_1/2; k >= n^2 case; (s+2)^2 <= 9 s^2), Lemma 4.3: correct.
- Proposition 5.1 (exceptional set): all constants re-derived (k_0, Psi 1-Lipschitz, E Psi <= sqrt2 e^{-5/4} delta' <= 0.41 delta',
  |J_1| < c_2 delta n^2/4, |J_2| <= c_2 delta n^2/4, A <= lambda^2/K, B <= 2 lambda, AB^2 <= (2/9) c_3 delta s_0^2): correct.
- Lemma 6.1 (concentration from one-sided stability; 4e^{-c_L rho^2 n/4} + 4P(E)), Lemma 6.2, proof of Theorem 1.2 (prefactor 16): correct.
- Lemma 6.3 (median -> a): correct.
