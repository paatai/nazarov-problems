# Paper audit 2: factory-moments (`paper/factory-moments/main.tex`, `main.pdf`)

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Version audited: `main.tex` md5 `d7664c69673134439cd2e4ec64d5e8df` (788 lines), `main.pdf` md5
`486e39e7a9869f47c0602cbccaa877f8` (18 pages). Both checksums verified at the start of the audit.
Scratch code: `paper/factory-moments/code_audit2/`.

**Verdict: PASS WITH FIXES** (two required wording fixes R1 and R2, no mathematical error; optional
O1, O2; exact text in section G).

## Progress log
- Read `targets/ROLES.md` (writing rule), `STATUS.md`, the whole paper.
- Compile, metadata, literature checks done (sections A, B below).
- Hand re-derivation of Sec. 2-5 and 7 done: no mathematical error (section C). Own numerics done
  (section D). Found: wrong pronoun for the author of [Ta] (l. 151) and an imprecise open-problem
  statement for the cusp at integer alpha (abstract l. 53, Sec. 1 l. 144); see section G. Audit complete.
- [Oc] quote checked verbatim against saved copies of the notes ("This version of the document is dated
  2026-12-05"). All five DOIs resolve (Crossref) to the cited title, journal, volume, issue and pages.
- Section 6 of the paper vs the shipped outputs in `code/`: every number quoted (1.134, 0.142, 1.018; margins
  0.079-0.608 and c_0 thresholds; c = 4, 4, 2 and 1; 79 and 640-1430; 5.333, 4.267, 4.000, 5.392; 0.0173,
  0.0050, 0.0023, 0.087, 0.075; smooth control 0) matches the output files; script parameters (40 random
  polynomials of degree 2-9, 1500 grid points, the smooth control function, w and xi values) match the text.

## A. Build, metadata, author line, acknowledgment

- Fresh copy of `main.tex` in `/tmp/audit2_compile/`, four `pdflatex` passes, all exit 0. The log contains no
  `Warning`, no `Overfull`/`Underfull` box, no undefined reference or citation (the only match of "warning" is the
  package banner line of `infwarerr`).
- The rebuilt PDF has 18 pages and the same byte size (480932) as the shipped `main.pdf`; `pdftotext -layout` of
  the two files is identical. The md5 differs only through the creation date. This matches STATUS.md (18 pages,
  no warnings, four passes).
- `pdfinfo`: Title = the paper title; Author = `Curated by Paata Ivanisvili`; Creator and Producer empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 47) and `pdfauthor={Curated by Paata Ivanisvili}`
  (l. 6): as required by the writing rule; no affiliation, address or e-mail.
- Acknowledgment (l. 752): exactly the required sentence, and it is the only place in `main.tex` where the two
  names in it occur (checked by search; see section E for the full name scan).

## B. Literature, quotation, credit

- **HNP question, verbatim.** Compared with the arXiv v3 source (`data/src/P047/smooth.tex`, l. 1831-1837): the
  quote in Sec. 1 is verbatim, including the duplicated "that that" of the original and the parenthetical
  identity. Location: Section 7 "Further questions and remarks" (the last section), last paragraph, p. 28 of the
  v3 PDF (checked with `pdftotext`, page 28). The reading of the identity (off by one power; (1.1) via Tonelli)
  is correct.
- **HNP result numbers** (v3 PDF): Definition 2 and Result 3 on p. 3; (ii'), rounding with the added gap
  2^{1-n} on p. 4; Theorem 8 and Lemma 9 on p. 6; Result 11 (= Lorentz, Theorem 3) on p. 7; Theorem 13 on
  p. 9; display (47) is the barrier theta_alpha n^{-alpha} + (x(1-x)/n)^{alpha/2} (Step 5, p. 21). All as cited.
- **[NP]** (`/tmp/fm/np.txt`): Proposition 22 (open S in (0,1), finite k-th moment with uniformly decreasing
  moment tails => C^k(S)), Proposition 23 (sup over a closed I of E_p N finite => Lipschitz on I), Question 3
  (uniformly bounded k-th moment iff k continuous derivatives): paraphrased accurately in Sec. 1 and Remark 5.3.
  Their model uses p-tosses only: correct.
- **[Ta] = arXiv:2610.38964v1 (28 Oct 2026)**, read in `/tmp/fm/taylor.txt`.
  - Theorem 1.1: for continuous f with values in (0,1) and q > 0, some enterprise has
    sup_p P_p(N > n) = O((1+n)^{-q}) iff E_k(f) = O(k^{-2q}); attained by an oblivious enterprise; for q > 1
    sup_p E_p N < infinity. The query count N counts rolls only; fair flips are not counted (p. 2). The paper
    states all this correctly (Sec. 1 Context, Novelty).
  - Proposition 4.3 (necessity) holds for arbitrary adaptive enterprises and [0,1]-valued targets (proof of
    Theorem 1.1, p. 10): the transfer to HNP factories (number of p-tosses = N) and the landscape (1.6) are
    correct.
  - Section 3: Lemma 3.1 (Bernstein inversion, constant C_m >= 2), Lemma 3.2 (mixing; branch j with probability
    2 gamma_j, budget n_j), Proposition 3.3 with alpha_j = C 4^{-qj}, gamma_j = 2(alpha_j + alpha_{j-1}),
    budgets L 4^j, L >= 2 C_m. Remark 3.1 of the paper (substitute alpha_j := E_{2^j}(f); branch j with
    probability 4(E_{2^j} + E_{2^{j-1}}) = 2 gamma_j and budget L 4^j; law of N independent of p; the displayed
    moment bound) matches exactly. Taylor states no alpha-th moment result under a Besov-type hypothesis, so
    "routine consequence of the mixture construction" (not "a theorem of Taylor") is the accurate credit.
  - The HNP-counting transfer in Remark 3.1 (branch digits needed with probability O((1+t) 2^{-t}), geometric
    fair tosses for the output coin) is correct: I re-derived it (the boundary points b_j with tail mass
    > 2^{-t} number O(1+t) because the tail mass is o(4^{-j alpha}); each lies in one dyadic interval of length
    2^{-t}; the rest lie in the last interval). The paper calls it a sketch inside a remark; Theorem A has a
    full independent proof. Acceptable.
  - **Author reference (required fix R1).** The preprint's title page and the arXiv record give the author as
    "Jessica Taylor"; the arXiv title "Dice enterprises and polynomial approximation: uniform query tails"
    matches the bibliography entry. Sec. 1, "Context", l. 151, refers to the author twice with the pronoun
    "his" ("In his counting ...", "His necessity part ..."). The first name is conventionally female, so the
    pronoun is very likely wrong, and a gendered pronoun is unnecessary anyway. Lines 109 and 385 already say
    "Taylor's counting"; the same neutral wording should be used at l. 151 (exact text in section G). The
    internal `targets/factory-moments/AUDIT.md` (l. 19) and STATUS.md (Results table, Theorem A row) use the
    same pronoun; they are not part of the paper.
  - Novelty spot check (arXiv API, all entries containing "Bernoulli factory", newest first, up to
    2026-11-12): no entry other than [Ta] treats moments or tails of N for a single-coin factory. The only
    recent entry that mentions an expected number of flips (arXiv:2611.17223, combinatorial factories for
    polytopes) concerns a different problem. Consistent with the novelty paragraph.
- **[BF]** (companion paper, compiled PDF of `paper/bernoulli-factory/`): Lemma 2.1 (hypergeometric elevation,
  mean), Lemma 2.2 (a)-(c), Lemma 2.3 (binomial and hypergeometric moments), Proposition 2.4 (fair-coin Result
  3, both directions, on a set S), Definition 5.1 / Lemma 5.2 ((R), (Loc), (Lambda), n >= max{q, 2q-2}, q = 1
  gives B_n), (6.1) and Lemma 6.1 (theta >= theta_0(alpha) >= 1, gamma = (2^{alpha/2}-1)/2, valid for every
  alpha > 0), Lemmas 7.2 and 7.3 (filling, rounding with + 2^{1-n}), Theorem 1.1 (integer order, Zygmund): all
  numbers and statements as used in the paper.
- **[DL] chapter citations.** The file `/tmp/fm/dl_book.html` named in STATUS.md as the table of contents is
  only a bot-challenge page, so I re-checked independently: the zbMATH review of DeVore-Lorentz lists the
  chapters (4) Properties of polynomials, (7) Central theorems of approximation, (8) Influence of endpoints in
  polynomial approximation. The citations [DL, Chapter 4] (Bernstein and Markov inequalities) and [DL,
  Chapters 7 and 8] (Jackson's theorem for algebraic polynomials) are consistent with this. HNP's Result 11
  is `\cite[Theorem 3]{Lorentz_paper}` in the HNP source, i.e. [Lo, Theorem 3]: as cited.
- [DT, Theorems 7.2.1 and 7.2.4] and [Ho, (4.16)]: the book and the 1963 paper are not available offline here.
  The numbering agrees with my knowledge of these sources (DT Ch. 7: 7.2.1 the direct estimate
  E_n(f) <= M omega^r_phi(f, 1/n), 7.2.4 the weak converse; Hoeffding (4.16) is the exponential bound for a
  bounded centred variable). Both uses are inessential: the DT equivalence is explicitly "not used", and
  Hoeffding's lemma is standard. Not a required fix.
- **Bibliography form.** Ten entries, all cited (counts: BF 22, DL 6, DT 4, HNP 33, Ho 1, KO 1, Lo 1, NP 9,
  Oc 1, Ta 15); no uncited entry. [BF] is cited as "Curated by Paata Ivanisvili", as the writing rule requires
  for the project's own papers; its title agrees with `paper/bernoulli-factory/main.tex`. [Ta] title agrees
  with the arXiv PDF. Publishers omitted throughout (consistent).

## C. Independent re-derivation of the core (by hand, line by line)

Every displayed inequality of Sections 2-5 and 7 was re-derived. Summary of what was checked, with the
points where I had to think:

1. **Moments and reformulation (Lemma 2.2, Proposition 2.5, Lemma 2.4).** Identity (1.1) by Tonelli; the
   two-sided bound a_alpha n^{alpha-1} <= (n+1)^alpha - n^alpha <= b_alpha n^{alpha-1}. In Proposition 2.5 the
   monotonicity of T_n = h_n - g_n (from (iv) and (E)) is what makes the dyadic restriction cost a factor: for
   2^{t-1} <= n < 2^t, n^{alpha-1} >= 2^{-|alpha-1|} 2^{t(alpha-1)} in both cases alpha >= 1 and alpha < 1, and
   2^{t-1} terms give 2^{t alpha} T_{2^t} <= 2^{1+|alpha-1|} sum n^{alpha-1} T_n. Correct. Lemma 2.4: the three
   cases of (iv), and the telescoping sum G_t - G_s in B^+_{lambda_t} subset B^+_n; rounding adds 2^{1-n}; the
   moment bound uses sum_{n=lambda_t}^{lambda_{t+1}-1} ((n+1)^alpha - n^alpha) = lambda_{t+1}^alpha - lambda_t^alpha.
   Correct. The "moment identity" sum n^{alpha-1}(h_n - g_n) is thus exactly equivalent (up to constants
   depending on alpha) to E_p N^alpha, pointwise and uniformly.
2. **Lemma 2.1 (a)-(d).** (b): D^2 <= d^2 + t d, the two cases d >= D/2 and d < D/2 (then D <= (4/3)(t/D) d),
   and the product form of the weight via d <= D + t. (c): Var H_{2m,m}(k, .) = m x(1-x) m/(2m-1). (d):
   Hoeffding's lemma per summand. Correct.
3. **Lemma 2.7 (weighted Bernstein).** On I = [u/2, 1-u/2], v(1-v) >= (u/2)(1-u/2) >= 3u/8, and at u,
   (u/2)(1 - 3u/2) >= u/8; hence Gamma_{s+1} = sqrt 8 (8/3)^{s/2} Gamma_s; the second form by Markov.
   Correct. **Lemma 2.8 (inverse estimate).** ||Q_i|| <= 2^{1+lambda} V 2^{-i lambda}; on [1/4,3/4] the weight is
   >= sqrt3/4; P_0 in Pi_1 is killed by r >= 2 derivatives; geometric sum. Correct.
4. **Lemma 2.9 (Bernstein inversion).** T''(theta) = x(1-x)P''(x) + (1/2 - x)P'(x) under x = (1-cos theta)/2;
   x(1-x)|P''| <= 2m^2||P||. The monotonicity of u -> (y-u)/(u(1-u)) (derivative -((u-y)^2 + y(1-y))/(u(1-u))^2)
   gives |integral remainder| <= 2m^2||P||(y-x)^2/(x(1-x)) also when y in {0,1}; Neumann series with
   ||I - B_n|| <= 1/2 for n >= 4m^2. This is the one-coin case of [Ta, Lemma 3.1] with C = 2 (Taylor:
   |c - P(a/n)| <= eta/(1-eta) ||P||, eta = C k^2/n): consistent. Correct.
5. **Lemma 2.10 (quasi-interpolant).** Node bound 1 + |z-x|/D <= (3/2)(1 + |j/n - x|/D) from (Loc) and (Delta);
   (1+s)^mu <= 2^{mu-1}(1+s^mu); (b) by (R) and (E) the polynomial part cancels; hypergeometric moments in
   Delta_n(x). Correct, with C_Q(mu) as stated.
6. **Theorem A.** (Tsum); Lemma 2.9 at degree n_j = K 4^j >= 4 (2^j)^2 gives coefficient error 8/K <= delta/4;
   coefficient range [delta/4, 1 - delta/4] for j >= j_0; consistency G_{j+1} - G_j = (Q_{j+1} - Q_j) + 4 e_j
   with |c(Q_{j+1} - Q_j)| <= 2 * 2 e_j; (4^alpha - 1)/(1 - 4^{-alpha}) = 4^alpha. Both (1.3) and (1.4) are
   reproduced exactly. Correct.
7. **Lemma 4.1 (one bump), all seven steps.** Parameters: beta c_* <= gamma 2^{-2beta-2} < 1; A >= 2*3^beta >=
   2^{beta/2+1}; |(log K)'| <= beta/2.
   - Step 0: Delta_n <= n^{-1/2} <= c_* w for n >= N_b; minimality of N_b gives sqrt(n) w < 1/c_* <= c_0 and
     1 <= rho_n < (c_* w)^{-alpha} for n < N_b. (4.4) from the 1-Lipschitz property of log(1+s).
   - Step 1: Taylor case uses W(x) >= 3^{-beta} a w^{-beta} for |x - xi| <= 2w; far case: |y-x| >= w and
     |y - x| >= |x - xi|/2 give 1 + |x-xi|/w <= 3|y-x|/w, so K_psi W(x)|y-x|^beta >= a >= |b(y)|. Correct.
   - Step 2(a): with Delta_n(x) <= c_* w, (beta/w) E[|Y-x| phi_n(Y)] <= beta(theta+1)2^{beta-1}(C_1 + C_{beta+1})
     c_* Delta_n^beta = gamma 2^{-beta-1} Delta_n^beta <= (gamma/2) Delta_{2n}^beta: margin (1 + gamma/2). Step 2(b):
     Jensen (beta/2 >= 1) and E[Y(1-Y)] = (1 - 1/n) p(1-p) >= p(1-p)/2 (n >= n_0 >= 2); gamma 2^{-beta-1} <
     2^{-beta/2}/4 because gamma < 2^{beta/2}/2. Correct.
   - Step 3: D (3/4) 2^{-beta/2} >= 3 C_Q K_psi; and C_Q K_psi = D gamma 2^{-beta-1} exactly, so the consistency
     margin of the barrier cancels the quasi-interpolant increment exactly. Correct.
   - Step 4 (unresolved; the "barriers with decreasing heights"): one hypergeometric averaging step loses at most
     the factor 1 - beta/(4c_0) (log-Lipschitz bound and E|Y - x| <= 1/(2 sqrt n)), and the height drops by
     rho_{2n}/rho_n = 2^{-alpha/2}; the choice c_0 >= beta/(4(1 - 2^{-alpha/2})) makes 1 - beta/(4c_0) >= 2^{-alpha/2},
     and K is decreasing in |u| so Phi_{2n} <= 2^{-alpha/2} Phi_n pointwise. (S1): Phi_n >= A a 2^{-beta/2} on the
     support and B_n Phi_n >= Phi_n/2. Correct.
   - Step 5 (transition n = N_b/2): c(H_n) >= Phi_n(x)/2 >= (A/2) a (1+s)^{-beta} (using rho_n = 1, c_* c_0 >= 1,
     1 + s^2 <= (1+s)^2), and |lambda_{2n,k}(b)| + D(W phi_{2n})(x) <= (3^beta Lambda_q + D(theta+1)) a (1+s)^{-beta}
     (nodes within w/2 of x; lambda(b) = 0 for s >= 3/2). Both coefficient inequalities follow. Steps 3-5
     cover all pairs (n, 2n) in L. Correct.
   - Step 6: K_2 = 5A from 4 e^{1/8} < 5 (Hoeffding with n t^2/8 = beta^2/(32 c_0^2) <= 1/8);
     **K_3 = 2^{2beta} D(theta+1)(1 + C_{2beta}) re-derived**: tau_n = 2D E[(W phi_n)(Y)], W(Y) <= a w^{-beta}
     (1+delta/w)^{-beta}(1+t)^beta, phi_n(Y) <= (theta+1) Delta_n(p)^beta (1+t)^beta, E(1+t)^{2beta} <=
     2^{2beta-1}(1 + C_{2beta}). Correct (the STATUS note that this differs from the constructor's constant is
     immaterial; the paper's value is right).
   - Step 7: resolved degrees sum n^{alpha - beta/2} from N_b >= (c_* w)^{-2}; unresolved degrees
     n^alpha rho_n = (N_b/2)^{alpha/2} n^{alpha/2}, split at sqrt n = c_0/delta, using beta - alpha > alpha; the
     first bound uses c_0 >= 1/c_*. K_5 as stated. Correct.
8. **Theorem B.** (4.6): (1 - 2^{-1/2})/4 = 0.0732 > 1/14 = 0.0714; 2^{j/2} > 28 for j >= 10 gives disjoint
   supports; at most one j with delta_j < 2^{-j/2}/28 (two such would be within 2^{-j/2}/14 of each other);
   sum_{j >= 10} 28^alpha 2^{-j alpha/2} <= (28/32)^alpha/(1 - 2^{-alpha/2}). eps_0 = (1 - 2^{-alpha})/(4 K_4)
   keeps all coefficients in [1/4, 3/4]. (b) upper: subadditivity and Jackson with r = 2 floor(alpha) + 2;
   lower: the r-th difference at step w_j centred at xi_j sees only b_j (by the choice of j_0:
   2^{-m/2}/14 > (1 + r/2) 2^{-m} for m >= j_0) and equals (-1)^{r/2} binom(r, r/2) a_j because psi vanishes at
   the nonzero integers; Lemma 2.8 with m = j - sigma, and 2^{-rj} 2^{(j-sigma)(r-2alpha)} = 2^{-2alpha j}
   2^{-sigma(r - 2alpha)}. Correct, including the passage to all k >= 1 by monotonicity.
9. **Lemma 5.1 (replacement of Lorentz's inequality).** The formula p''_{m,k} = p_{m,k}(d^2 - d(1-2x) -
   m x(1-x))/(x(1-x))^2 (I re-derived k(1-x)^2 + (m-k)x^2 = d(1-2x) + m x(1-x)); log(1+t) >= t - t^2 on
   |t| <= 1/2; 16 m u^2 = 1/4 for u = 1/(8 sqrt m); cosh z_k >= max{1, d_k^2/(8m)}; 8m + sqrt(8m) + m/4 <= 16m
   for m >= 1; K_0 = 2 (16/3)^2 8 e^{1/4} = 584.4 < 600. Correct.
10. **Proposition C.** (a) both Jackson cases (for 1 < 2alpha < 2, omega(u', t) <= 2alpha 2^{2-2alpha} t^{2alpha-1}
    from a^g + b^g <= 2^{1-g}(a+b)^g); lower bound via Lemma 2.8 with r = 2. (b) **the second-difference sign
    argument**: 2e(1/2) = e(1/2+s) + e(1/2-s) - Delta^2_s h + Delta^2_s f_0 with e = h_{2^J} - f_0 >= 0 on S, so the
    two outer terms can be dropped (this is exactly where r = 2 is needed: both outer coefficients of Delta^2 are
    +1); **the derivative bound** |h''_{2^J}| <= 2 K_0 M sum_{i<J} 2^{i(1-alpha)} <= K_9 2^{J(1-alpha)} on
    [1/4,3/4] from P_i = h_{2^i} - h_{2^{i+1}} in B^+_{2^{i+1}}, P_i <= M 2^{-i alpha} on S and Lemma 5.1 (here
    alpha < 1 is used); with s = eta 2^{-J/2}, K_9 eta^2 <= c eta^{2alpha} gives e(1/2) >= c_8 2^{-J alpha}, hence
    P_{1/2}(N > 2^J) >= c_8 2^{-J alpha} and divergence of the dyadic moment sum. (c) by Markov. Correct.
    The proof uses the algorithm only through [BF, Proposition 2.4(a)] on S = [1/8, 7/8], as Remark 5.3 says.
11. **Corollary C1.** E_0(f_1) = (1/2) eps_0 2^{-2alpha j_0}; c := min{c_1/C_0, eps_0 2^{2alpha(1-j_0)}} < 2^{2alpha-1}
    and E_0(f_0) = (1/2) c 2^{-2alpha} <= E_0(f_1); C_0 depends only on alpha, so choosing c after C_0 is legitimate.
    Correct.
12. **Section 7.** (7.1) from Lemma 2.1(b) with exponent 2q+2. Proposition 7.1: Delta_{4^i}(u) >=
    (sqrt n/2^i) D/(2(1+t)) and the Taylor remainder give (1+t)^{2q+2} exactly; Proposition 7.2(a): J =
    floor(l/2), both sums evaluated exactly; (b): the three regimes; the bound for delta >= 2w carries a
    harmless extra factor 2^alpha (my computation gives the second fraction without it), an upper bound, so
    correct; (c): kappa > 0 iff |t|^{2alpha} is not a polynomial, i.e. 2alpha not in 2N; Delta_{2^l}(1/2) =
    2^{-1-l/2} for l >= 2. Correct. (D1), (D2), Remark 7.3 are labelled heuristic: acceptable.
13. **Remark 5.3** (re-checked against [NP]): for 1/2 < alpha < 1, f_0 is C^1, N^alpha <= 1 + N, and Markov plus
    Proposition C(b) exclude sup_{[1/8,7/8]} E_p N < infinity. [NP, Question 3] reads "Is it true (possibly
    subject to some technical conditions) that a function has a simulation where the number of inputs has
    uniformly bounded kth moment, if and only if it has k continuous derivatives?"; the remark's "bears on the
    'if' direction ... for k = 1 ... without further conditions" is an accurate reading. The parenthetical
    route via [Ta, Theorem 1.1] (q = 1) on all of [0,1] is also correct.

## D. Own numerical spot checks (scripts and outputs in `code_audit2/`)

These are independent of the shipped scripts (written from the text of the paper, not from `code/`).

- **E_k for the cusp** (`cusp_Ek.py`, output `cusp_Ek_out.txt`): discretized minimax linear program in the
  Chebyshev basis (6001 uniform points plus points clustered geometrically at 1/2), for u = |x - 1/2|^{2 alpha}.
  k^{2 alpha} E_k(u) for k = 1, 2, 4, ..., 96:
  - alpha = 0.25: 0.354, 0.236, 0.244, 0.246, 0.246, 0.2465 (k = 32 to 96);
  - alpha = 0.5: 0.250, 0.125, 0.135, 0.139, 0.140, 0.1400, 0.1401 (k = 64, 96). The limit is half of Bernstein's
    constant 0.2801..., because |x - 1/2| = |2x - 1|/2 is |t| scaled: matches to 4 digits;
  - alpha = 0.75: limit 0.0630; alpha = 0.9: limit 0.0237.
  So E_k(f_0) = c E_k(u) is of exact order k^{-2 alpha}, as Proposition C(a) states, with constants bounded
  away from 0 and infinity already from k = 2. The identity Delta^2_h f_0(1/2 - h) = 2 c h^{2 alpha} used in the
  sign argument is reproduced to all printed digits for h = 0.25, 0.1, 0.001.
- **One-bump barrier inequalities, at the constants of the proof** (`barriers_check.py`, output
  `barriers_check_out.txt`, 7.7 min). Exact hypergeometric laws H_{2n,n}(k, .) (windowed at 40 standard
  deviations when the support exceeds 4000 points) and exact binomial laws; about 180 values of k per n
  (all k near 0 and 2n, 60 equally spaced, the centre), eight centres xi (0.25, 0.4, 0.5, 0.6, 0.75 and three
  random); theta = theta_0(beta) computed from the [BF, Lemma 6.1] formulas (32768, 69789, 65536 for
  beta = 2, 3, 4); C_s replaced by numerical lower estimates, which only enlarges c_* and makes the
  test harder; w = n^{-1/2}/c_*, the smallest width the proof allows; n = 2, 4, ..., 1024, 2^14, 2^17.
  - Step 2(a) minimal relative margin LHS/RHS - 1: 1.133, 0.956, 1.286 (beta = 2, 3, 4); Step 2(b): 4.33, 2.82,
    4.33. Positive, as required. Because c_* ~ 1e-7 to 1e-9, this w exceeds 1 for all tested n, so this run
    mainly tests the barrier phi_n; the width dependence is tested in the next item.
  - Step 4 (unresolved, decreasing heights), n = 2, ..., 1024, xi in {0, 0.05, 0.3, 0.5, three random}:
    consistency margin positive for alpha = 0.1, 0.25, 0.5, 0.9, 1.5, 3, both with c_0 from the first two terms
    (smallest margin 0.0345 at alpha = 0.1, c_0 = 14.68) and with the 1/c_* term; (S1) B_n Phi_n >= Phi_n/2 with
    margin >= 0.85. Note that alpha = 0.1 is not tested in the paper.
- **Width threshold of Step 2(a)** (`width_threshold.py`, output `width_threshold_out.txt`): all k, n in
  {4, 16, 64, 256, 1024}, xi in {0.5, 0.3, 0.05}, w = n^{-1/2}/c. Minimal relative margins:
  - theta = theta_0: beta = 2: +1.078, +0.571, +0.071, -0.332 for c = 1, 2, 4, 8; beta = 3: +1.722, +0.876, +0.158,
    -0.336; beta = 4: +0.697, +0.091, -0.366, -0.647 for c = 1, 2, 4, 8.
  - theta = 1: +0.049 / +0.060 / +0.060 at c = 1 for beta = 2, 3, 4, negative at c = 2.
  This reproduces Sec. 6 exactly ("c = 4, 4, 2 for beta = 2, 3, 4 and theta = theta_0(beta), and c = 1 for
  theta = 1"); the proof's c_* is far below these thresholds.
- **Step 4 over all k on the paper's grid** (`step4_full.py`, output `step4_full_out.txt`): with
  c_0 = max{beta/2, beta/(4(1 - 2^{-alpha/2}))}, my minimal margins LHS/RHS - 1 are 0.0863, 0.1727, 0.3155,
  0.6097, 1.7207 for alpha = 0.25, 0.5, 0.9, 1.5, 3. The paper's numbers 0.079, 0.145, 0.231, 0.363, 0.608 are these
  times 2^{-alpha/2} (0.0791, 0.1452, 0.2310, 0.3625, 0.6084): the shipped script normalizes by
  K((x - xi) sqrt(2n)/c_0) instead of by the right side (its header says so). The least working c_0 by
  bisection: 1.167, 0.750, 0.466, 0.473, 0.322, which matches the paper's 1.17, 0.75, 0.47, 0.47, 0.32. See
  optional O2.

Conclusion of D: every numerical claim of Sec. 6 that I re-computed independently (Step 2(a) thresholds,
Step 4 margins and c_0 thresholds, the order of E_k for the cusp) is reproduced; the barrier inequalities
also hold at the actual constants of the proof on the tested range.

## E. Name scan (writing rule)

- Case-insensitive whole-word search of `main.tex`, of the `pdftotext` output of `main.pdf`, and of every
  file in `paper/factory-moments/` (except `AUDIT_paper_1.md`, not opened), for the names of technology
  companies, AI labs, their products and e-mail domains: the only hits are the two names in the
  acknowledgment sentence (l. 752 of `main.tex`, and the corresponding line of the PDF). No hit in `code/`,
  `STATUS.md`, `code_audit2/` or this report.
- PDF metadata: Title = the title, Author = `Curated by Paata Ivanisvili`; Subject, Keywords, Creator and
  Producer empty.
- The acknowledgment section (l. 751-752) is exactly the required sentence.

## F. STATUS.md, item by item

- Header facts (788 lines, both md5 values, 18 pages, four passes, clean log, no auxiliary files in the
  directory): all confirmed (section A).
- Target, verbatim quotation, page and section, reading of the identity, counting by rounds: confirmed
  (section B).
- Scope list: matches the Scope paragraph (l. 158) and Sec. 7.3-7.4, which say "alpha >= 1 and
  2 alpha not in 2N". STATUS.md and the abstract say only "the cusp for alpha >= 1"; for integer alpha the cusp is a
  polynomial with values in (0,1), hence satisfies (B_alpha) and (U_alpha) by Theorem A. See fix R2.
- Results table: every statement agrees with the paper; the verification claims are consistent with my own
  re-derivation (section C).
- Fixes F1-F8 of the hostile audit: each is present at the stated place (C_s vs Gamma_s, Gamma'_s, C'', C_I, C_U;
  monotonicity of T_n in Proposition 2.5; credit in the abstract, Sec. 1, Remark 3.1 and Novelty; [DT]
  citations; Lemma 5.1 replacing [Lo, Theorem 3] with Proposition C(b) stated on [1/8, 7/8]; Remark 5.3 wording;
  the factor 2 sentence in Sec. 7.1; exponent 2q+2 in Sec. 7.2). The recommended note after Corollary C1 is at
  l. 144 (its first clause needs fix R2(b)).
- Code section: the five scripts and outputs are present; the numbers quoted in Sec. 6 match the outputs
  (progress log). I did not rerun the shipped scripts (217 s claimed); my own independent checks are in
  section D.
- Points for the auditors:
  - Title: accurate (sufficiency and non-necessity hold for every alpha > 0; non-determinacy by (E_k) is only
    claimed for alpha < 1, and the title does not claim it).
  - Reading of the question, credit for Theorem A, Remark 3.1 as a sketch: acceptable (section B).
  - K_3, c_0 including 1/c_*, the separation 2^{-j/2}/14 and threshold 2^{-j/2}/28, the shift m = j - sigma in
    Theorem B(b): all re-derived and correct (section C, items 7 and 8).
  - Remark 5.3 and [NP, Question 3]: correct (section C, item 13).
  - Citations: [DL] chapters verified via the zbMATH review because the saved table of contents named in
    STATUS.md is a bot-challenge page, not the table of contents (the STATUS claim "checked against the
    book's table of contents" is therefore not supported by the saved file, but the chapter numbers are right);
    [DT], [Ho] not available offline, numbering consistent with my knowledge, uses inessential; [Lo, Theorem 3],
    [NP], [Ta], [HNP] verified against the sources.
  - Bibliography: DOIs resolve; [Ta] and [Oc] correctly described.
  - Novelty: spot check consistent (section B).
  - `hypertexnames=false`: no duplicate-destination warning in the log.
  - Numerics caveats (theta = 1 outside [BF, Lemma 6.1]; M = 16 linear program not converged): both stated in
    Sec. 6 (l. 643; l. 647 "where it is still decreasing").
  - Proposition 7.2(b) (l. 704) says that Step 1 of Lemma 4.1 holds for every integer q >= 1 with beta = q + 1:
    true, since Step 1 uses only the Taylor polynomial of degree beta - 1, ||b^{(beta)}|| <= a w^{-beta}
    ||psi^{(beta)}|| and K_psi 3^{-beta} >= 1; and beta <= 2q + 2 converts |y - p|^beta into the weight of e_n.
- Note for the coordinator (not a fix of the paper): STATUS.md says "the cusp for alpha >= 1" in its Scope list
  and claims that the [DL] chapter titles were checked against the table of contents; see the two bullets above.

## G. Required fixes (exact text) and optional suggestions

No mathematical error was found. The fixes concern one credit sentence and one imprecise statement of what
is open. Line numbers refer to `main.tex` md5 `d7664c69...`.

**R1 (required; credit wording).** Sec. 1, paragraph "Context", l. 151. Replace

    In his counting only the tosses of the $p$-coin count. His necessity part \cite[Proposition~4.3]{Ta} applies

by

    In Taylor's counting only the tosses of the $p$-coin count. Taylor's necessity part \cite[Proposition~4.3]{Ta} applies

Reason: the author of [Ta] is Jessica Taylor (title page of arXiv:2610.38964v1); the gendered pronoun is very
likely wrong and is not needed. The replacement matches the wording of l. 109 and l. 385.

**R2 (required; scope statement).** For integer alpha the cusp 1/2 + c|x - 1/2|^{2 alpha} is a polynomial with
values in (0,1); it satisfies (B_alpha), hence (U_alpha) by Theorem A. So "for alpha >= 1 ... open / we do
not know" is false at alpha = 1, 2, .... The Scope paragraph (l. 158), Remark 5.4 (l. 633), Sec. 7.3 (l. 723)
and Sec. 7.4 item 2 (l. 744) already restrict to 2 alpha not in 2N; two places do not.

- (a) Abstract, l. 53, last sentence. Replace

      the conjecture, the cusp for $\alpha\ge1$, and the pointwise version of the question are open.

  by

      the conjecture, the cusp for $\alpha\ge1$ with $2\alpha\notin2\N$, and the pointwise version of the question are open.

- (b) Sec. 1, end of the paragraph after Corollary C1, l. 144. Replace

      For $\alpha\ge1$ we do not know whether the cusp satisfies \Ucond, and nothing proved here

  by

      For $\alpha\ge1$ with $2\alpha\notin2\N$ we do not know whether the cusp satisfies \Ucond{} (for $2\alpha\in2\N$ it is a polynomial and satisfies \Ucond{} by Theorem~\ref{thm:A}), and nothing proved here

  (the rest of the sentence, "excludes that, for $\alpha\ge1$, \Ucond{} is equivalent to
  $E_k(f)=O(k^{-2\alpha})$.", is correct as it stands and stays unchanged).

**O1 (optional; precision).** Abstract, l. 53. Proposition C(b) is proved for the tail hypothesis on
[1/8, 7/8]. Remark 5.3 calls this "a uniform hypothesis on a neighbourhood of 1/2", so the abstract's "uniformly
near 1/2" is defensible; the extension to an arbitrary neighbourhood is routine (Lemma 5.1 with 1/8 replaced
by a smaller constant) but not written. For exact agreement, replace

    whose tails are $O(n^{-\alpha})$ uniformly near $\frac12$ has

by

    whose tails are $O(n^{-\alpha})$ uniformly for $p\in[\frac18,\frac78]$ has

**O2 (optional; clarity of Sec. 6).** Sec. 6, paragraph "The two barrier inequalities of Lemma 4.1", l. 641.
The quoted margins are normalized by K((x - xi) sqrt(2n)/c_0), not by the right side (section D). Replace

    holds with minimal relative margins $0.079$, $0.145$, $0.231$, $0.363$ and $0.608$ for

by

    holds with minimal margins $0.079$, $0.145$, $0.231$, $0.363$ and $0.608$, measured as (left side minus right side) divided by $\cK((x-\xi)\sqrt{2n}/c_0)$, for

Test application: each of the five quoted "old" strings occurs exactly once in `main.tex`; with all of R1,
R2(a), R2(b), O1 and O2 applied to a copy in `/tmp/audit2_fixtest/`, four `pdflatex` passes succeed, the log has
no warning, overfull/underfull box or undefined reference, and the PDF still has 18 pages.

After the fixes: recompile (four passes), check that the log is still clean, and update the md5 values and
the page count in STATUS.md (and, there, "the cusp for alpha >= 1" and "in his counting").

## Verdict

**PASS WITH FIXES.** The mathematics is correct: the sandwich reformulation and the moment identity, Theorem A,
the one-bump construction with decreasing-height barriers, Theorem B (uniform moment bound and the
Stechkin-type lower bound), Lemma 5.1, Proposition C (second-difference sign argument and the h'' bound),
Corollary C1, and Sec. 7 were re-derived without finding an error, and independent numerics reproduce
Sec. 6. The build is clean, and the author line, metadata and acknowledgment follow the writing rule. Credit
to [Ta] is accurate. Required: R1 (l. 151, neutral reference to the author of [Ta]) and R2 (abstract l. 53 and
l. 144: the cusp question is open only for alpha >= 1 with 2 alpha not in 2N). Optional: O1, O2.

## Re-review of revision 1

**PASS.**

Revision audited: `main.tex` md5 `9ea6c89d47e929bfbb3892bbfb89e915` (788 lines), `main.pdf` md5
`6412808d4fa19d5398e09af09c14db3b` (18 pages), both verified. Base: commit ed90c9b, whose `main.tex` has md5
`d7664c69...` (the version audited above). `REVISIONS.md` read; `AUDIT_paper_1.md` not read.

- **Scope of the diff** (`git diff ed90c9b -- paper/factory-moments/main.tex`, compared token by token):
  9 lines changed, none added or removed: l. 53 (abstract), 109, 144, 151 (Sec. 1, outside any environment),
  384-385 (Remark 3.1), 625 (Remark 5.2), 641, 647 (Sec. 6). No changed line lies inside a theorem, lemma,
  proposition, corollary, conjecture or proof environment. No statement, proof or constant changed. The title,
  author line (l. 6, 47), acknowledgment (l. 751-752) and bibliography are unchanged.
- **My fixes, applied exactly as specified:**
  - R1, l. 151: "In Taylor's counting ... Taylor's necessity part": exact.
  - R2(a), l. 53: "the cusp for $\alpha\ge1$ with $2\alpha\notin2\N$,": exact.
  - R2(b), l. 144: exact, including the parenthesis "(for $2\alpha\in2\N$ it is a polynomial and satisfies
    \Ucond{} by Theorem~\ref{thm:A})"; the rest of the sentence is unchanged.
  - O1, l. 53: "uniformly for $p\in[\frac18,\frac78]$": exact.
  - O2, l. 641: "minimal margins ..., measured as (left side minus right side) divided by
    $\cK((x-\xi)\sqrt{2n}/c_0)$,": exact.
- **The other auditor's changes: no error introduced.**
  - Remark 3.1 (l. 384-385): the title is now "Taylor's construction; a sketch", and the opening reads "We sketch how
    Theorem A also follows from Taylor's construction [Ta, Section 3]. The sketch is not used elsewhere in this
    paper; Theorem A is proved in full above." True: the proof of Theorem A precedes it (l. 358), and the only
    reference to the remark is l. 109, which now says "(sketched in Remark 3.1)". The abstract's "routine
    consequence" credit is consistent with this.
  - Sec. 6, l. 647: the new sentence says every value is still decreasing at the largest J computed, by about
    1% per step (M = 1), 3% and 6% (M = 4; alpha = 1/2, 1/4) and 30% (M = 16). Recomputed from the shipped
    `code/lp_prop_C_out_*.txt` via min_{J}/min_{J-1} * 2^alpha: -0.98% and -0.95% (M = 1), -2.8% and -5.9% (M = 4),
    -29.4% (M = 16). Correct.
  - Its optional R2, l. 625 (Remark 5.2): "decays at the fastest power rate permitted for $f_0$ by
    [Ta, Theorem 1.1]". Correct: by that theorem a uniform tail O(n^{-q}) needs E_k(f_0) = O(k^{-2q}), and
    E_k(f_0) is of exact order k^{-2 alpha}, so q <= alpha.
  - Its optional R3, l. 641: "(for Step 2(a), $n\ge16$)". Correct: the shipped `check_lemma_4_1_barriers.py`
    calls the Step 2(a) check with n in {16, 64, 256, 1024}. My own `width_threshold.py`, which also includes
    n = 4, gives the same thresholds c = 4, 4, 2 and 1.
- **Build.** I compiled a fresh copy of the revised `main.tex` in `/tmp/audit2_rev1/` with four `pdflatex` passes, all
  exit 0. The log has no warning, no overfull or underfull box, and no undefined reference or citation; the only
  matches are informational lines of the `infwarerr` and `rerunfilecheck` packages. The rebuilt PDF has 18 pages,
  the same byte size (482076) as the shipped `main.pdf`, and identical `pdftotext -layout` output. Metadata:
  Author `Curated by Paata Ivanisvili`; Creator and Producer empty.
- **STATUS.md.** Both md5 values (`9ea6c89d...`, `6412808d...`), 788 lines and 18 pages match. My section F
  notes are corrected there: the Scope list says "with 2 alpha not in 2N", the Theorem A row says "in Taylor's
  counting" (the only remaining "his counting", l. 202, is a quotation of the old text), and the source of
  the [DL] check is stated precisely.
- **Name scan.** In `main.tex` the restricted names occur only in the unchanged acknowledgment sentence (l. 752).
  There are none in `REVISIONS.md`, `STATUS.md`, this report or `code_audit2/`.
