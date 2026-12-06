Code accompanying "The fancy maximal function is not of weak type (1,1): an answer to a question of F. Nazarov".

Nothing here is used in any proof.  The checkers verify arithmetic (numerical inequalities) only; the other
scripts are numerical experiments (evidence only).  Python 3 with numpy, scipy, mpmath.

1. Constant checkers (40-digit arithmetic; each prints one OK/FAIL line per check and ends with ALL OK)

  verify_constants.py         -> verify_constants_out.txt        (371 checks, ALL OK)
      Copied unchanged from the first write-up of the construction.  Checks the numerical inequalities of
      Section 4 for m in {1, 2, 3, 10, 50} (and every phase k of these m), the constants of Lemmas 4.3 and 4.4,
      an exact evaluation of the binomial local bound for L in {2500, 10^4, 4*10^4}, and some constants of
      Corollary 5.1.  Its labels follow the numbering of that first write-up:
          (3.0)            = (4.1) of the paper   [T + 1 <= 2^(6m+29)]
          (3.4)            = (4.6)                [0.994 n_k <= sqrt V'_j <= sqrt V_j <= 1.033 n_k]
          (3.5)            = (4.7)                [sqrt L / sqrt V'_j < 0.0091]
          Lemma 3.1        = Lemma 4.3            (local lower bound)
          Lemma 3.2        = Lemma 4.4            (one phase)
          Corollary 4.1    = Corollary 5.1        (C(K) >= 6.1e-6 ln ln K - 1e-4)
      The line "C0<=1 suffices" concerns Lemma 4.3 only.  Lemma 4.4(iii) needs C0 < 0.82233...
      (checked in verify_constants_extra.py; the paper uses van Beek's C0 <= 0.7975).
      The m-dependent inequalities are proved for all m in the paper; the sampled m are a sanity check.

  verify_constants_extra.py   -> verify_constants_extra_out.txt  (37 checks, ALL OK; labels = paper numbering)
      m-independent forms of (4.1), (4.6), (4.7); sqrt(0.99) > 0.994 (and < 0.99499, so nothing stronger is
      claimed); the threshold c* = 0.82233... on the Berry-Esseen constant in Lemma 4.4(iii) and the failure
      at C0 = 1; all constants of Corollary 5.1 including the small-K cases, and the threshold
      log2 K > 1.9e7 for its right-hand side to be positive; the comparison of the two bounds of
      Theorem C(iii) (the first is below the second wherever it is positive); every constant of Section 6
      (Lemma 6.2, Theorem 6.3, Corollary 6.4).

  verify_constants_F1.py      -> verify_constants_F1_out.txt     (23 checks, ALL OK; Section 8)
      The constants of Steps 1-4 of the proof of Theorem 8.1 (Xi_k and E_k are the variable Xi_k and the
      event script-E_k of Step 2) and of Corollary 8.2 (span bound 1.56e-8 log2 log2 Lambda - 5.5e-7, also
      tested on a grid of values of log2 log2 Lambda).  Step 2: window length > 0.97, Gaussian mass
      >= 0.97 phi(1.8326) >= 0.0721, P(E_k) >= 0.0721 - 0.000802 >= 0.0712, P(Omega_k) >= 0.75 * 0.0712
      = 0.0534 >= rho = 0.05.  For information, prints the exact P(E_k) at the real parameters for
      m = 1, 2 (0.19-0.25, against the bound 0.0712 used in the proof).

2. Numerical experiments (evidence only)

  terminal_toy.py s_m m L npaths seed      -> terminal_toy_out.txt   (Section 8 remark)
      Phase construction at toy size (s_k = s_m 2^(m-k), tail of L unit digits), exact label laws, gain of the
      terminal diagonal a* in each phase.  Runs: s_m = 4, L = 256, 400 points, seed 1, m = 3, 4, 5, 6.
      The mean total gain is printed with six decimals (1.014507, 1.331977, 1.655045, 1.988501), so the
      paper's 1.01, 1.33, 1.66, 1.99 are single roundings.

  block_mc.py s1 r m L npaths              -> block_mc_rerun.txt     (Section 9)
      Phase construction with s = (32, 16, 8), L = 256, 120 points: mean of max_a sum_{j<=D} pi_j(j-a-mu_j),
      gain of the diagonal central at each phase start, frequency of ending a phase near the centre.
  block_exact.py                           -> block_exact_out.txt    (Section 9)
      Exact probabilities (rational arithmetic) of the three 'ending near the centre' events of block_mc.py
      for a central start: 0.01513, 0.03027, 0.06065; and the binomial standard errors 0.0117, 0.0214,
      0.0240 of the recorded frequencies 2/120, 7/120, 9/120.

  cascade_mc.py N c npaths [mode]          -> cascade_mc_rerun.txt (N = 64..512), mc_N1024_c1.txt,
                                              mc_N1024_c2.txt (recorded runs, N = 1024)   (Table 1)
      Square-root cascades tau = round(sum_i w_i (2 b_i - 1)), w_i = c sqrt((N-i+1)/2), weights rounded to
      multiples of 1/8; S computed exactly at random points, including the levels below the leaves.
  check_mc.py                              -> check_mc_out.txt
      Exhaustive enumeration of all leaves compared with cascade_mc.py (4000 points): N = 8 with c = 1, and
      N = 10 with c = 0.5 and c = 2 (weights multiplied by c).

  dyadic_lp.py (library), search2.py D seed, search3.py D seed   (Section 9, dyadic LP model)
      Alternating LP / argmax heuristic search for small configurations in the dyadic model.
      s2_D6.txt, s2_D8.txt, s3_D10_s1.txt, s3_D10_s2.txt, s3_D10_s3.txt : recorded runs
          (best ratios 1.691, 1.748, 1.800, 1.800, 1.797).
      s2_D6_rerun.txt, s2_D8_rerun.txt : reruns here with the same seed (best 1.704, 1.755).  The search is
          heuristic and depends on the LP solver's choice among optimal solutions, so reruns differ; the paper
          reports "about 1.70 (D = 6), 1.76 (D = 8), 1.80 (D = 10)".  The searches save their best
          configurations as .npy files; these are not kept here.
