Curated by Paata Ivanisvili

# N191 (packing-cantor-sums-6), hostile audit of `n191_audit_version.md`

Text audited: `EX/n191_audit_version.md`, md5 bab2e03c72535e291d78836584c613be (checked). Program: `EX/n191_code/exact_search.py`. Earlier text: `targets/packing-cantor-sums-5/constructor_A.md` ([P5]).
Started 2026-12-30 07:02 PST. No blind reconstruction file and no other audit report was opened. (Opened besides the text: the sheet, [P5], the note of the coordinator, the list of claims for the blind reader.)

## Verdict table

**Overall: VALID WITH FIXES. No fatal issue; the printed question stays open, as the text says.**

| item | verdict | remark |
|---|---|---|
| Section 1, refutation of the claim of Step 2 (Claim 7) | VALID | the 1/2 is conditional on opposite first digits, as the text says |
| Section 1, Step 3(i) | VALID | up to an additive constant |
| Lemma U | VALID | [ESS] quoted correctly; bounds the number of (J,K,c), not their size |
| Corollary U1 | VALID | |
| Corollary U2 | first sentence VALID; "super-exponentially many" NOT proved | issue 1 |
| 3.1 | VALID WITH FIX | max(i,1) |
| 3.4 | VALID WITH FIX | needs J, K >= 0; false for J, K in Z |
| Lemma 4.1 | VALID | even with 2; it is the Denjoy-Koksma situation |
| Proposition G' | VALID | |
| Corollaries G', G'' | VALID | a stronger form is proved in Section 4 below |
| logic of the final reduction, header | VALID WITH FIXES | non-resonant chains only; sufficient, not necessary (issues 3, 7) |
| sentence after 3.4 ("unit-like pairs"), untagged | FALSE as worded | (1/10, 19/100) has an exact coincidence; correct form in issue 4 |

## 1. Lemma U and its corollaries

**Source.** [ESS] Theorem 1.1 was read in arXiv:math/0409604: Gamma in (K*)^n of rank r, "nondegenerate" = no vanishing subsum over a non-empty index set, bound A(n,r) = exp((6n)^{3n}(r+1)). The quotation is correct (K is algebraically closed in the paper; a subfield is contained in this case).

| step | what I checked | result |
|---|---|---|
| (*) | a^J U_c = lambda b^K V_c is a vanishing sum of N = t(c)+2 terms with coefficients +-(1-a), -+lambda(1-b) | ok |
| (A) | smallest exponent i_0 dominates: 1 - a/(1-a) > 0 iff a < 1/2; the same for b | ok; the bound a, b < 1/2 is used only here |
| (B) | partition into minimal vanishing subsums exists (take away a minimal one, the rest vanishes again); by (A) each block has an a-term and a b-term, so \|B\| >= 2 | ok |
| signature | number of a-terms (<= N), signs (<= 2^N), partition (<= N^N): fixes all coefficients and the choice of x_0 | ok |
| (C) | the ratio vector lies in G^{\|B\|-1}, rank 2(\|B\|-1) <= 2N; no vanishing subsum, because a non-empty subset of B without x_0 is a proper subset of a minimal block; A(n,r) increases in n and r | ok; for \|B\| = 2 the equation has exactly one solution |
| (D) | a quotient (b-term)/(a-term) lies in the ratio vector, G is free on a, b (log a/log b irrational), so both exponents are determined, and then all others | ok |
| (E) | J, K are the smallest exponents of the a-terms and of the b-terms | ok, if strings that differ only by zeros at the end are identified (issue 6) |

**Is (J,K) bounded?** Its *number* is bounded by B(N), uniformly in a, b, lambda. Its *size* is not: [ESS] gives no bound for max(\|J\|,\|K\|), and there is no uniform one (choose lambda = a^J U_c/(b^K V_c) with J as large as one likes). Theorem P of [P5] needs only the number of excluded levels, so this does no harm in Corollary G''.

**Lemma U: VALID. Corollary U1: VALID** (sum over N = 2..T+2).
**Corollary U2:** first sentence VALID (it is U1 for the pair (a_i,b_i), which lies in (0,1/2)^2 for large i). The addition "super-exponentially many coincidences" is NOT proved and not true in general (issue 1).

## 2. Items 3.1 and 3.4

**3.1.** U = 1-a^P, V = 1-b^Q, t = P+Q-2: correct. If a^P = b^Q, then a^{iP}(1-a^P) = b^{iQ}(1-b^Q): correct; it is the overlap of Remark 3.3 of the first paper (read there). Irrational case, a^P = (1+e)b^Q: U-lambda_{JK}V = (1-(1+e)^{-i})-a^P(1-(1+e)^{-i-1}), so its modulus is <= C(i+1)|e| while (i+1)|e| <= 1/2. For i = 0 it is -b^Q e, not 0: in the depth formula i must be replaced by max(i,1) (as the text does in 3.2). VALID WITH THIS FIX.

**3.4.** For a prime p | beta the terms of the a-side have the different valuations -(J+1+i)v_p(beta), the smallest one at the last non-zero digit; p does not divide beta-1. For p not dividing beta the valuation is >= 0. If p divides both bases, (J+1+L)v_p(beta) = (K+1+L')v_p(gamma); if p divides only one of them, one side has a negative and the other a non-negative valuation, a contradiction. So beta^{J+1+L} = gamma^{K+1+L'}. Bases that are not coprime (4 and 6, 12 and 18) are covered. VALID for J, K >= 0.
*For J, K in Z, the range fixed in Lemma U, the statement is false:* a = 1/3, b = 1/5, lambda = 1, delta_1 = -1: a^{-2}U_c = 9·(2/3)·(2/3) = 4 = 5·(4/5) = b^{-1}V_0 (issue 2).
Exact search over all independent pairs of bases from 3 to 12, J, K <= 5, strings of length <= 5: no coincidence.

## 3. Lemma 4.1 and Proposition G'

**Lemma 4.1.** |j eta| <= (q-1)/q^2 < 1/q for 0 <= j < q, all displacements have the sign of eta, and c_0+jp/q runs once through a q-grid. Say eta > 0. A point that enters I starts in an open arc of length 1/q before I, a point that leaves I starts in a half-open arc of length 1/q at the end of I; each contains at most one grid point. The grid count differs from q|I| by at most 1. So the deviation is even <= 2. Arcs with |I| > 1-1/q and single points are covered. Exact test (60 continued fractions, all closed arcs and their complements): largest deviation 1.86. **VALID.** It is not new: with Koksma's inequality it is the Denjoy-Koksma inequality |sum_{j<q} f(x+j theta)-q int f| <= Var f (M. Herman, Publ. IHES 49 (1979), p. 73), which has the constant 1 in place of 3 and should be cited.

**Proposition G'.** (s < 1 is the standing assumption of Section 0; it is needed.)

| step | what I checked | result |
|---|---|---|
| int phi_m <= C a^{m(1-s)}, continuity for m >= m_1 | [P5], Lemma 1; every pair, every lambda | ok |
| Var phi_m <= C a^{-ms} | [P5], proof of Prop. G: G_r(mu) = P((U-r)/V <= mu)-P((U+r)/V < mu), variation <= 2; times mu^{d_b} on the compact W; periodization does not increase the variation. Finite type of theta is not used there | ok |
| index sets | for fixed m: J = n-m, q consecutive integers; J >= q-m_q > 0 for q >= q_0; terms with m <= c_1 are absent, all terms are >= 0 | ok |
| Koksma + 4.1 | sum_J phi_m(xi_J) <= q int phi_m+3 Var phi_m | ok |
| sum over m | a^{-m_q s} <= q^{1/2}; int-terms: geometric series because s < 1; m < m_1: at most C m_1 q | ok |

**VALID.** *Free improvement:* sum_{m <= m'} a^{-ms} is a geometric sum <= C a^{-m's}, so the same proof works up to depth m'_q = [log q/(s log(1/a))], twice as deep.

## 4. Corollaries G' and G''

What is used from [P5] (read line by line for this audit): Theorem P (every pair, s < 1); Lemma 1 with its last claim phi_m(xi_J) <= C_lambda(Den+Non)(J,m) for J >= J_lambda (every pair); the variation bound above; Lemma 5, Den(J,m) <= C_9 e^{-c_9 m} (a, b < 1/3, s < 1, theta irrational; this is the only place where a, b < 1/3 enters, through Shmerkin's theorem). Proposition G of [P5] itself, the only statement there with "finite type", is not used.

| step | result |
|---|---|
| H(n) = {J < J_lambda}, or this set together with I_M, cut to [0,n-c_1): at most J_lambda+C(M) elements | ok |
| n-J <= m_q: window average <= C (Prop. G'); removing levels only helps, phi >= 0 | ok |
| n-J > m_q: phi <= C_lambda(Den+Non), sum of Den over J at fixed n is <= C | ok (m_q >= c_1 for large q) |
| averages of L(n) over (q_k,2q_k] bounded along a subsequence, so L(n) <= 2 Lambda_0 for at least q_k/2 of these n (Markov); infinitely many n; Theorem P | ok |

**Both VALID**, as sufficient conditions. Remarks. (a) In G'' any fixed finite set of levels may be removed; Lemma U gives |I_M| <= C(M), but its uniformity in a, b, lambda is not used. (b) A stronger form, parallel to item (13)(iii) of the sheet, holds with the same proof:

> **Corollary G* (auditor).** Let 0 < a, b < 1/3, s < 1, theta irrational, lambda > 0, c_0 > 0, rho > 0. If liminf_k q_k^{-1} sum_{q_k<n<=2q_k} sum_{J_lambda<=J<n-c_0 log q_k} Non_rho(J,n-J) < infinity, then P^s(C_a+lambda C_b) > 0.

*Proof.* Non_rho decreases with rho, so we may assume rho <= 1/2 and (1+theta)H(rho) <= min((1/2)log(1/a), 1/(2c_0)), H the entropy function (natural logarithm). By Corollary G' only the depths m_q < m <= c_0 log q have to be added, q = q_k. If c is near-coincident at (J,K), then xi_J lies in an arc I_c of length 2C_6a^m that depends on c only ([P5], Section 6 (i); that c is sparse is not used there). By Lemma 4.1 this happens for at most 2C_6qa^m+3 of the q consecutive indices J = n-m. There are at most N_1 integers K for each J, and binom(m+m',t)2^t configurations with t(c) = t. So sum_J Non_rho(J,m) <= N_1(2C_6qa^m+3) sum_{t<rho(m+m')} binom(m+m',t) <= C(qa^m+1)e^{(1+theta)H(rho)m} <= C(qa^{m/2}+q^{1/2}). The sum over m <= c_0 log q is <= C'q. QED

So "finite type" can be dropped in item (13)(iii) of the sheet, if N runs through the denominators of the convergents.

## 5. Section 1: the refutation of the claim of Step 2 (Claim 7)

The quotation was compared with the note of the coordinator: "Bad ratios with pi >= eta: finitely many, J(eta), for l >= L(eta)"; pi_l(lambda) is there the (unconditional) probability that a random point has a partner that differs from the first level on in both coordinates and stays within e^{-l}.

- c_i: U_c = (1-a)(1+delta a^i), V_c = 1-b, so at lambda = mu*(1+delta a^i) there is an exact coincidence at (0,0): correct. The values delta a^i are different and tend to 0: correct.
- A point has this exact partner if its first digits are opposite (probability 1/2) and the digit w_i allows the change (1/2). So pi_l >= 1/4 for all l in the normalisation of the note; the text's 1/2 is conditional on opposite first digits, as it says (issue 5). For T digits: 2^{-T-1}.
- At precision e^{-l} the points with i <= (l-C)/log(1/a) are separated (neighbours differ by mu* a^i(1-a)). So the number of bad ratios with pi_l >= 1/4 is at least cl and tends to infinity. **The refutation is VALID** for every eta <= 1/4.
- "l^T disjoint intervals, one per choice of the positions": correct with all signs +; then two values differ by at least mu* a^i(1-2a)/(1-a), i the first place where they differ. (For 1/3 <= a < 1/2 different signs can give equal values.) The T-th derived set is {mu*}: correct.
- "Two levels J < J' < q_{k+1} within e^{-l}": best approximation, correct (J >= 0).
- Step 3(i): Liouville and the height bound are correct for algebraic a, b, lambda; "length >= c j" holds only up to an additive constant (a^2(1-a) = b(1-b) has a coincidence at (2,1) of length 0). The conclusion "weight is not 2^{-length}" is correct.

## 6. The logic of the final reduction (Section 5) and the tags

- Item 1 (chains of non-resonant pairs, bounded complexity): it is U1. Correct.
- *The header "way (B) as proposed is refuted for bounded complexity [proved]" says too much.* It is proved only for chains of NON-resonant pairs. For resonant approximants bounded complexity does not bound the total weight: on the curve b = 2a-a^2 the configuration delta_1 = -1 gives an exact coincidence at (0,0), since (1-a)^2 = 1-b. The points of this curve with a^P = b^Q are dense on it, and there (iP,iQ), i >= 0, are exact coincidences of the same weight 1/2: infinite total weight with complexity 1. That such chains do no harm is argued in 3.2 and in item 2 of Section 5, both tagged [heuristic] (issue 3).
- *"What a proof of (A) still needs"*: Corollary G'' is a sufficient condition. L(n) bounds the first moment E[M_n; A_n] from above; if its averages are unbounded, nothing follows about P^s. So "it would suffice to show" is correct, "needs" is not (issue 7).
- Item 3, "more than about 2^N solutions for infinitely many N": this is the correct form of (B1); it contradicts the word "super-exponentially" in U2 and 3.3 (issue 1).
- Items 2, 4, Section 7 and Sections 3.2, 3.3 are tagged [heuristic]; I found no error of principle, but did not check them as proofs. (In 3.2 "with any irrational ratio" should be "with every irrational ratio in the range of the curve": on b = 2a-a^2 always log a/log b > 1.)
- The sentence after 3.4, "exact coincidences need unit-like pairs (no prime ideal separating a from b)", is FALSE as worded (issue 4): a = 1/10, b = 19/100 (s = 0.718, multiplicatively independent, far from units, 19 divides b and not a) has U_c = (9/10)^2 = 81/100 = 1-b, an exact coincidence at (0,0) of weight 1/2. Only places with NEGATIVE valuation must be shared (issue 4).
- Section 6 (numerics): the program does what is described; the control and the searches for all eight pairs were repeated in the ranges given in the text, with the same results (5 resonant coincidences in the control, 0 for each of the eight pairs; for the second search on (w, v^9), whose positions the text does not specify, positions <= 25 and <= 12 were used). But the last sentence, "the chain mechanism of way (B) has nothing to start from", does not follow: the pair (1/10, 19/100) and every other point of such a curve carries an exact coincidence. It is a statement about eight pairs.

## 7. Issues and fixes

1. **To be fixed** (U2, 3.3): "super-exponentially many" is not proved. *Fix:* "Let n_t be the number of exact coincidences with t non-zero digits. W = sum n_t 2^{-t} = infinity requires n_t >= 2^t/t^2 for infinitely many t." (If n_t < 2^t/t^2 for all large t, the sum converges.) For a chain: "for every T, at least 2^T(K_i-C(T)) coincidences of complexity > T".
2. **To be fixed** (3.4, also the definition of W): add "with J, K >= 0". Without it the statement is false (a = 1/3, b = 1/5, (J,K) = (-2,-1)). The proof uses J+1+L >= 1. Only levels >= 0 occur in the application.
3. **To be fixed** (header, Remark 2.1, Section 5): "refuted for chains of non-resonant pairs of bounded complexity [proved]; for resonant approximants [heuristic]".
4. **To be fixed** (sentence after 3.4). *Correct statement, with proof:* let a, b be algebraic, lambda = 1, J, K >= 0, and let v be a finite place of Q(a,b). If there is an exact coincidence, then v(a) < 0 if and only if v(b) < 0, and in this case (J+1+L)v(a) = (K+1+L')v(b), L, L' the positions of the last non-zero digits. Indeed, if v(a) < 0, then v(1-a) = v(a), and the terms delta_i a^i have different valuations, the smallest one at i = L; so the a-side has the valuation (J+1+L)v(a) < 0. If v(b) >= 0, the b-side has a valuation >= 0. Places with v(a) > 0 give no contradiction.
5. **Cosmetic** (Section 1): unconditionally pi_l >= 1/4 (and 2^{-T-1}); the text's 1/2 is the conditional probability, which it says.
6. **Cosmetic:** strings that differ only by zeros at the end must be identified, otherwise every coincidence is counted infinitely often. In 3.1: max(i,1) in place of i. In Step 3(i): "length >= c j-C"; the leading digit does not count in t(c), so the example has weight 1/2.
7. **Cosmetic:** "needs" -> "it would suffice"; cite Denjoy-Koksma for Lemma 4.1.
8. *Optional:* F. Amoroso, E. Viada (Duke Math. J. 150 (2009), 407-442, Theorem 6.2, read) have (8n)^{4n^4(n+r+1)} in place of A(n,r). With n = |B|-1, r = 2n this gives B(N) <= 2^N N^{N+1}(8N)^{4N^4(3N+1)} = exp(O(N^5 log N)) in place of a double exponential; it is still far above 2^N, so Remark 2.1 stays as it is.

No fatal issue. All fixes concern wording or a missing "J, K >= 0"; no proof of a used statement changes.

*Addition to Section 6 (exact, checked modulo the minimal polynomial).* Even units do not exclude exact coincidences of small complexity. Let a = 0.147214... be the root of x^11-4x^10+x^9+11x^8-4x^7-15x^6-2x^5+14x^4+9x^3-7x^2-6x+1 in (0.14,0.15), and b = a+a^2-a^3 = 0.165696... Then s = 0.747, a and b are units, multiplicatively independent (the quotients log|a'|/log|b'| of the conjugates are different), and there are exact coincidences at FOUR levels: (0,0) with delta = (0,-1); (1,1) with delta = (1,-1), delta' = (0,1,-1,-1); (2,2) with delta' = (-1,-1); (3,3) with delta = (1,-1), delta' = (-1,-1). No further one was found for J <= 13 and strings of length <= 9. A small search on curves b = 1-U_c(a) gives several hundred such non-resonant pairs with at least two levels.

## 8. The points that decide the validity

(1) From the unit equation to configurations: the terms carry signs and exponents; blocks are minimal, so [ESS] applies in each block; a block contains both kinds of terms, so the quotients determine the exponents themselves and not only their differences. This is the only place where the freeness of <a,b> enters, and it is correct. (2) Prop. G': the variation of phi_m is C a^{-ms} for every pair, and 3a^{-ms} is summable up to q^{1/2} (even up to q); finite type is not needed because the window length is the denominator itself. (3) G', G'': Theorem P allows any H(n) of bounded size, for infinitely many n.

## 9. Answer to the question of the sheet; novelty; is it worth a paragraph?

(1) *The question.* Not answered: positivity is not proved for any explicit pair, and no irrational pair with zero packing measure is found. The text says so. What remains for a, b < 1/3 is an upper bound for the deep non-dense near-coincidences on average, now for every irrational ratio along the denominators q_k.

(2) *Novelty and credit.* Lemma U is a direct application of Evertse-Schlickewei-Schmidt (the idea is in the coordinator's note, addition 2); 3.4 is elementary; Lemma 4.1 is the Denjoy-Koksma situation (Herman 1979). Corollary G' is new for this project, short, and a real improvement of item (13)(iii): no Diophantine condition. I found no literature on exact coincidences for C_a+C_b (short search only).

(3) *Sheet.* Worth one short paragraph, as an addition to item (13); not a paper of its own. Proposed text: "*Every irrational ratio.* In (iii) the assumption that alpha is of finite type can be dropped if N runs only through the denominators of the convergents of alpha. *Exact coincidences.* If U = lambda_{jk}V holds exactly for some finite choice of digits, then j is a near-coincidence at all depths. For every pair with alpha irrational the number of these (j, k, digits) with t nonzero digits is at most a number B(t) that does not depend on a, b (Evertse, Schlickewei and Schmidt), and there are none if 1/a and 1/b are integers. By (i) these finitely many levels may be left out for each fixed t." Nothing about "way (A)/(B)" should go to the sheet.

Not checked: the heuristic Sections 3.2, 3.3, 7 as proofs; Shmerkin's theorem behind Lemma 5 of [P5] (audited earlier).
