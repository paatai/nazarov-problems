Curated by Paata Ivanisvili

# Blind reconstruction (second reader), N055, constructor H, fourth report: integers s >= 6

| statement | verdict | level |
|---|---|---|
| S1 (growth exponent s/2+3/(s^2-7), integers s >= 6, d >= s+2) | NOT DONE (stopped by the coordinator, notes only) | 2 |
| S2 (no concentration of energy in thin clusters) | NOT DONE (stopped by the coordinator, notes only) | 1 |

Input: blind_inputs/n055_H4_blind_statements.md (md5 21bd3aa92cb1001c97ea0dc03d548c7d), given facts blind_inputs/n055_R4_blind_statements.md (md5 ce0fd4781c4eaab50242e5d0417bca0e), my own report n055_R7_blind_reconstruction.md. No level 2 file opened so far.
Started: 30 December 2026, 05:13 Pacific.

## 0. Plan and notes

Working notes for S2 (heuristic, to be replaced by proofs):

- D_r(x) = r^{1-s} nu(B(x,r)), S_R(x) = int_0^R D_r(x) dr/r, Theta(z,R) = R^{1-s} (energy in B(z,R)). Radial test fields at a centre z give Theta(z,R)' >= c_n D_R(z)^2 (prime = R d/dR), so Theta is non-decreasing.
- S2 only needs an average statement: power decay of Sigma(R) = int S_R^2 dnu.
- Averaging the radial identity over centres z in nu: int Theta(z,R) dnu(z) = c' int S_R D_R dnu + O(int D_R^2 dnu), and the exact constant is c_n = 2c'. Hence log Sigma is almost convex in log R; the critical case is a measure which is nearly invariant along an (s-1)-plane P.
- The critical case must be excluded with X = x_N phi (N = normal space of P): positive form Q_P = int int |v_N|^2|v|^{-s-1} >= (1/2) mass^2.

**Level 2 file opened at 05:55 Pacific.** Until then (level 1) I had: the reduction of S1 to S2 plus a Liouville theorem on R^s (cases dim L_1 <= s; dim L_1 = s+1 with t_2 >= t_3; dim L_1 = s+1 with t_2 < t_3), the observation that only an averaged form of S2 is needed, and the critical configuration (energy near an (s-1)-plane) with the test field x_N phi; but no complete proof of S2 and none of the Liouville theorem.

Stopped at the coordinator's request (the first reader has finished both statements). This file contains notes, no proof.
