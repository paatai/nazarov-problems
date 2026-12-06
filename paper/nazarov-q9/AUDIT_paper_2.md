# Paper audit 2 (independent referee) — `paper/nazarov-q9/main.tex`

Verdict: PENDING (report under construction).

## 0. Independent plan (written before reading the paper's proofs; only the problem text of W001 Problem 9 had been read)

Notation: f_k = 1_{B_k}, {B_k} a partition of [0,1); I_m(x) = dyadic interval of length 2^{-m} containing x; E_m = conditional
expectation on the dyadic sigma-algebra of level m; P(B | F_m)(x) = E_m 1_B(x).

(i) Counterexample through a dyadic model with offsets (lambda_k = 2^{-k}).
- Dyadic model: S(x) = sup_{n in Z} Z_n(x), Z_n(x) = sum_k E_{n+k} 1_{B_k}(x) (colour k read at level n+k; n is the common offset).
- Transfer: I_m(x) is contained in [x-2^{-m}, x+2^{-m}] (length 2^{1-m}), so A(f, x, 2^{-m}) >= E_m f(x)/2; with t = 2^{-n},
  lambda_k t = 2^{-n-k}, hence M(x) >= S(x)/2 pointwise. To check: open/closed endpoints (measure zero), levels n+k < 0
  (interval longer than [0,1)), points near the ends of [0,1).
- Obstruction to keep in mind: for a FIXED offset n, Z_n = sum_m P(C = m-n | F_m) (C = colour of x) has E[Z_n] <= 1 and
  E[Z_n - (part up to level m) | F_m] <= 1 for every m; by the Garsia-Neveu (John-Nirenberg) lemma Z_n has an exponential
  tail with absolute constants. So no single offset can give a weak-(1,1) counterexample; the offset must be chosen in
  hindsight (sup over n) and the counterexample needs many offsets with (nearly) independent chances, each of probability
  about e^{-Cy} of giving Z_n >= y.
- Construction I would try: B_k built from blocks of binary digits so that the colour read along a diagonal moves one colour per
  level on a run of "good" digits (density about 1/2 of the next colour in the sibling half), restart in a new block/phase after a
  bad digit, colours cycled so that different blocks use different offsets; then a positive proportion of x have a long good run
  in some block.
- Points to verify in any such construction: the colour sets must form a partition (no colour is used twice in one interval at
  conflicting densities); sum ||f_k||_1 = 1 exactly; the good event is a union of dyadic intervals of the claimed measure.

(ii) The log K lower bound and the matching upper bound.
- Lower bound: with ~K^c offsets/phases and independent-looking chances P(Z_n >= y) >= e^{-Cy}, choose y = c' log K so that a
  set of measure >= c'' has S >= y; then y |{M > y/2}| >= c log K while sum ||f_k||_1 = 1, so C(K) >= c log K. The
  probabilistic input would be a CLT/large-deviation or longest-run estimate for i.i.d. digits plus a second-moment or
  disjointness argument across phases. Anything giving more than log K must be wrong (see upper bound).
- Upper bound: M <= sum_k M f_k (centred Hardy-Littlewood maximal function, weak (1,1) with an absolute constant) and the
  Stein-Weiss lemma ||sum_{k<=K} g_k||_{L^{1,inf}} <= C (1 + log K) sum_k ||g_k||_{L^{1,inf}} give C(K) <= C (1 + log K).
  Dyadic sanity check: the integral of S over [0,1) is at most sum_k |B_k| (1 + log(1/|B_k|)) <= 1 + log K.
- Things to check in the paper: the exact form of the probabilistic inequalities used (constants, lattice vs non-lattice,
  third-moment ratio), whether the "good" sets for different offsets are handled by disjointness or by a union bound, and
  that the final constant is absolute and the dependence on K is exactly log K (not log K / log log K, not sqrt K).
