Curated by Paata Ivanisvili

# N027, definability, part 2: hostile audit (Theorem L, Theorem L*, Section 6 of constructor_E.md; upper certificates P and E; VERIFY_S.md)

Role: hostile auditor. Started 30 December 2026, 11:50 PT on the frozen copy `n027_def_audit_version/`, finished on `n027_def_final_version/`. No other audit or blind reconstruction of this target was opened.

## 0. Verdicts (final files of 12:11 PT, md5 in MAIN_READY.txt)

| claim | verdict |
|---|---|
| Theorem L, Lemma 2, (I4) (constructor_E.md 5dc5631b…, Sections 0–4) | **VALID** |
| Theorem L*: liminf (T−Λ) ≥ 1.26918 along Λ ≡ log₂(5/4) | **VALID**; authors' run repeated (same digits); own program with directed rounding: ≥ 1.2691876 |
| Section 6 (two different limits ⇒ not definable) | **VALID**; Miller's theorem compared with the source |
| upper_certificate_E.md (5426d9cc…) with VERIFY_S.md (579baadb…): P(log₂(7/4)) ≤ 1.26915 | **VALID WITH FIXES** (C1–C5, C7): the number is correct (runs repeated; own strict certificate: ≤ 1.2691453), but the paragraph "Rounding" is not a proof as written, and one step of the program is missing in the text |
| upper_certificate_P.md (33c08fd7…), second method, 1.26944 for Q = 64 | text **VALID WITH FIXES** (C6); runs not repeated; it does not decide the inequality |
| Main claim: C(Q) on (1,1+ε) is not definable in any o-minimal expansion of the real field | **VALID, given Theorem U** (other reader); margin of the two numbers 3.9·10^{−5} (authors), 4.2·10^{−5} (own strict programs); all errors that the authors' certificates do not control ≤ 1.1·10^{−5} |

Fatal issues: none.

## 1. Log of the steps

### 1.1 constructor_E.md, Sections 0–4 (Theorem L): read line by line, everything recomputed (11:53 PT)

| step | what I checked | result |
|---|---|---|
| (U1)–(U5) | against Lemma 1 and (1.2) of [A]; the jump (U4) is Lemma 1(a) with λ = ½ | quoted correctly |
| (F1)–(F5) | x_q is a partial maximum of a jointly concave function; (F3) with w_− = s, w_+ = 2Q−s, m_+ = 2−s/Q ≥ 1, w = Q | correct |
| (F6) | f_p ≤ f+p·min(1−u,1−v); v ≤ ½ and v ≥ ½ separately; A ≤ φ, v ≤ φ(v) for v ≤ ½, u/2 ≤ v for v ≥ ½ | correct |
| (F7) | (x_q−uv)/κ is biconcave, ≥ f, ≥ q(1−u) ≥ p(1−u) on v = 0 (F4), so ≥ f_p; q = y(u,v_+) ≥ uv_+ = p and q ≤ 1 | correct, no error term |
| (F8) | S^{N+1}(u,v/2) ≥ S^N(u,v) from v_− = 0, p = uv; S^0(u,v) ≥ −A on (½,1] | correct |
| (I1)–(I3) | F* is affine in ν for η ≥ 0; all three points of (I2) are in zone b; q ≥ δρ; (I3): h_N(u,δt) = δt[S^N+A(Λ−log₂t)], κΛ = δ | correct |
| **(I4)** (i) | for g affine on [0,u], C¹, g'' ≥ −M on [u,t]: g(u)−chord = at most (u/t)Md²/2; M = t²−u² = 2ud+d² ≤ 3ud; result (3/2)Λud³ in X | correct |
| (I4) (ii) | 0 = (−w+w·1)/(1+w); values κρδ at (−w,−w) (F2 holds for t < 0) and −w at (1,−w); X(0,ν;ρ) ≥ ρ(1−δ) by κΛ = δ | correct |
| (I4) (iii) | η' = (t²−u²)/2 = td'; concavity of X(t,·;ρ) between η = 0 (value C(t;ρ)) and η_J (value ≥ f(t,η_J)) | correct |
| (I4) sum | (u/t)(1−t)+d/t−(1−u) = 0, so all terms with ρ cancel except −ρδd/(ut) = −ρδ(1/u−1/t) | correct |
| Section 3 | top octave equals −A log₂η+S^N(t,v)−ε_E; recursion is (I2)/η; k is (I4)/d; ρ(t,η) ≤ 2η < 2E below the top octave; unique solution on [t_0,1]; (M) | correct. n ≥ 1 is needed for v ≤ 1 (cosmetic) |
| Lemma 1 | B_*(H) ≤ ¼+1/(12Λ); error sum ρδ/u_1+(3/2)Λd² → 0; recursion B ← B(1+1/2η)+(1.0625+⅛log₂2η)/η: I get 1.00001 at 2^{20} and 10.4 at 1 (with the extra step) | correct |
| **Lemma 2**, Step 1 | sum of the errors = (1/η)[0.053+¼log₂η+3.501] ≤ ε_E; δw = 2^{−n−j}(1+q/R)(1+o(1)); (F8) with N_1 = N+j; uniform continuity of S^N on [0,1]×[2^{−n−1},1]; below the top octave Σ_{i≥1}2^{−i} ≤ 1 | correct |
| Lemma 2, Step 2 | coefficient of m(t): −(1−d't/η_J)−d't/η_J = −1; η_J ≥ t²/4 ≥ ud+d²/2 for small d; (1/d)·Λd³ ≤ Λ^{−1/3}; finitely many entering nodes cost O(d) each | correct; the o(1) is uniform because only finitely many octaves occur for t ≥ u_0 |
| Lemma 3 | f(t,1) ≥ −20t−1/(12Λ); L+21 is multiplied by Π(1−d't); ν_*; the corner; T ≥ Λ+6K'−½Λu_1³−o(1) with Λu_1³ = Λ^{−1/5} | correct |

So Theorem L holds: along Λ mod 1 → θ, liminf (T−Λ) ≥ 6K^LP_0(u_0)−3(|k_*|+21)u_0² for every u_0 and every admissible choice of N, n, E, R.

### 1.2 constructor_E.md, Section 6 (o-minimality)

Hypotheses of Miller's theorem (Proc. AMS 122 (1994)): ℳ is an o-minimal expansion of the ordered field ℝ; "definable" may use real parameters. Then either exp is definable in ℳ, or ℳ is polynomially bounded and every definable f: (0,κ_0) → ℝ that is not ultimately 0 satisfies f ~ cκ^r with c ≠ 0, r ∈ ℝ. T is definable from C by field operations and a square root (Q = 1/(1−κ)), and T ~ log₂(1/κ) by Theorem 2(b) of [A]; this is not ~ cκ^r for any r (r ≠ 0: power; r = 0: finite limit). So exp, hence log, is definable. δ is the only root of δ = κlog₂(1/δ) in (0,¼) for κ < 1/8 (δ/log₂(1/δ) is increasing), so δ, Λ = δ/κ and T−Λ are definable, and the monotonicity theorem gives a limit in [−∞,∞] at 0+. Λ is continuous and tends to ∞, so there are κ_j → 0 with Λ = θ_1 mod 1 and others with Λ = θ_2 mod 1. Two phases with liminf > limsup contradict the limit. **Correct**; no other form of non-monotonicity is needed. Only one point is used from both sides: T has to be the same function on both phases, with the same Λ.

### 1.3 First number: own program (12:09 PT)

Programs `own_outer.cpp`, `own_inner.cpp` (folder next to this file), written from Sections 1, 3 and 5.1 of constructor_E.md, not from E's code. Outer part: lattice with 256 points per octave, all operations rounded downwards, light child at an arbitrary height v_- = 2v−v_+ (E: lattice heights only). March: interval Taylor models of order 3 with directed rounding (interval class tested on 60000 random cases against exact fractions: no violation), a-priori enclosures of the second derivatives confirmed by inclusion, neutral mode split off, so only 10196 steps.

| phase | outer data | G_0(2^{−12}) ≥ | 6G_0−log₂b ≥ | after the loss 3(\|k_*\|+21)u_0² = 3.8·10^{−6} |
|---|---|---|---|---|
| b = 5/4 | own, 128 per octave | 0.26518140 | 1.2691603 | 1.269156 |
| **b = 5/4** | **own, 256 per octave** | **0.26518659** | **1.2691914** | **1.2691876** |
| b = 5/4 | E's file (rerun of outgen) | 0.26518478 | 1.2691806 | 1.269176 |
| b = 7/4 | own, 256 per octave | 0.34603899 | 1.2688790 | 1.268875 |

**So liminf (T−Λ) ≥ 1.26918 along Λ mod 1 → log₂(5/4) is confirmed by an independent rigorous program.** The value at 7/4 is a lower bound for the second number; a correct upper certificate has to lie above 1.268875, and the true gap between the two phases is about 3·10^{−4}.


## 2. Final files (EX/n027_def_final_version), started 12:27 PT

### 2.1 Files

All md5 sums listed in MAIN_READY.txt agree for the texts, programs and h64.bin (sha256 175fc321… as stated), except four logs (verify_full_S_M64_plain.log, _M64.log, _M96.log, certlow_rerun_S.log): these differ only by the added first line; without it the sums agree. Not in the folder although listed: code_E/outE.cpp, outE8.cpp, outE9.cpp, h32.bin; code_A/h96.bin, refineLP.py, lift_far_zone.py, outE_parallel.cpp. So the values for M = 96 and the value 1.2691452 (lpup, needs refineLP.py) cannot be repeated from the folder. Differences to the frozen copy: only result lines, as stated in CHANGES_after_freeze.md; the proofs are unchanged. The files review_*.md in the folder were not opened.

### 2.2 Repetition of the authors' runs on h64.bin (my machine, 12:39 PT)

| run | result |
|---|---|
| ./verE h64.bin 25 32 | 1,187,236,174 cases, 0 violations; same table as verE_M64.log (129 s) |
| PLAIN=1 … ./verify_full_S h64.bin 2.85 8 32 25 | 1,194,870,485 jumps, 0 violations (35 s) |
| TOPSW=1 … ./verify_full_S h64.bin 2.85 8 32 25 lp64.bin | 1,226,086,219 jumps, 0 violations and the 30 pairs (*) of size ≤ 2.2·10^{−9} p (52 s) |
| ./certup 64 14 16 lp64.bin 7 4 128 32 11 | P(log₂(7/4)) ≤ 1.2691382 (23 s) |
| ./certup … 5 4 … (the other phase, for comparison) | P(log₂(5/4)) ≤ 1.2694422 |
| ./outgen 256 12; ./certlow … 1.25 128 64 0.00025 2^{−12} | G_0 ≥ 0.265185958, 6G_0−log₂b ≥ 1.2691877 (same digits) |
| ./certlow … 1.75 … (the other phase) | ≥ 1.2688749, consistent with the upper number |

### 2.3 Finding: a step of verify_full_S.cpp that is missing in VERIFY_S.md

The program REPLACES the row u = 1 of F before the check (log line "row u=1: raise 2.05e-06 v below 2^-6, 1.88e-06 v above"). This is necessary: with the row of the file the function Φ(1,·) = F(1,·)−e(1)L is not concave (my checker: the slope increases by up to 3.9·10^{−3} at the points 2^{−7−k}, because l_V has corners there and F(1,·) has none). The replacement only increases F and is part of the function that is checked and of the datum lp64.bin, so nothing is wrong, but the text says "Input: only the node values of a file". To be fixed (text in Section 4 below).

### 2.4 Own checker for Steps 1 and 2 (own_check.cpp, 80-bit arithmetic, written from own derivations) (12:53 PT)

Function checked: Φ = B+d(u)L_c(v)+d(v)L_{c'}(u) with the blocks V(u) of the log of verify_full_S; PLAIN: Φ = F. Level functions computed from scratch (my rule for the kink at V_c: it is put into the hull; last cell: weight h² at the left end, 0 at u = 1). Before the check the file may be mixed with an explicit supersolution: F_ε = (1−ε)F+εF_2, F_2(u,v) = v[γ(u)log₂(1/v)+u log₂(1/u)] for v ≤ u (same far zone, same type of corner, c = 2.85(1−ε)).

| run | cases at nodes | curved rectangles | result |
|---|---|---|---|
| Step 1, h64.bin unchanged | 1.190·10⁹ | – | jump conditions: nothing above 10^{−12} p. Slopes: defects ≤ 5·10^{−13} (Φ), ≤ 2.1·10^{−12} p (level functions), contact at the adjacent node missed in 42 places by rounding: the file contains doubles, so "0 violations" is true only up to rounding |
| Step 1, ε = 10^{−6} | 1.190·10⁹ | – | **0 violations** in all groups |
| Step 2, unchanged | 1.221·10⁹ | 5.18·10⁸ (7122 need the bound with J0, none a subdivision) | only 42 adjacent pairs (v_−, v_+ neighbours), defect ≤ 4.6·10^{−9} p, at u ≈ 0.0093, v ≈ 0.0012 and mirrored |
| Step 2, ε = 10^{−5} | 1.221·10⁹ | 5.18·10⁸ | 36 such pairs, all in the region where no correction term occurs at z, z_+ (u ≥ max V below v_+, v ≥ V(u)); **0 other violations** |

The exceptional pairs are the pairs (*) of VERIFY_S.md. The argument given there is correct: the level function may depend on the jump; where Φ = F at z and z_+, a level function of F (it is ≥ F ≥ Φ) can be used, and Step 1 gives the inequality.

### 2.5 Own program for the limit problem from above (own_upper.cpp, directed rounding, interval Taylor models)

Datum: the function Φ checked by my own checker (not lp64.bin), E* of Proposition 2 below t*. Convexity of G_ρ in ρ, which is needed for the reduction to the nodes η_j and which certup.cpp does not check, is measured (distance to the lower convex hull ≤ 6·10^{−15}) and paid for.

| datum | ρ-nodes per octave, sub-steps | P(log₂(7/4)) ≤ |
|---|---|---|
| h64.bin, ε = 0 | 128, 16 | **1.2691379** (certup: 1.2691382) |
| ε = 10^{−6} | 32, 4 / 64, 8 / 128, 16 | 1.2691808 / 1.2691489 / **1.2691398** |
| ε = 10^{−5} | 128, 16 | 1.2691575 |

So the admixture costs about 1.96·ε in P.

### 2.6 Rounding (13:16 PT; findings; the results of my strict checker are in 2.8)

Two statements in the paragraph "Rounding" of VERIFY_S.md do not hold as written:

- (R1) with η = 10^{−8} and (R2) do not fit together: 34380 pairs in Step 1 (670345 in Step 2) have a margin < 10^{−9} p, which is smaller than the allowed change 10^{−8}(puv)^{1/2} of the level functions. So the inequalities "that are nearly active" are not covered by this argument.
- (R2) "contact at the adjacent node already for the level p(1+1/(4M))" is not true at all pairs. In the levels k = 600..648 alone 212 pairs have contact at p but not at the level next above p(1+0.002) (example u = 1.24·10^{−4}, v_+ = 0.007568). Reason in the solver outE9: the loop over v_− ends at the contact index of the level above p, so the stricter test is skipped when contact already holds there.

Repair that works: mix the file with an explicit strict supersolution (ε small, see 2.4). My strict version measures the slope defects of the computed level functions, adds a biconcave barrier, certifies contact by a strictly concave comparison function, separates exact identities algebraically, and requires a slack ≥ 2·10^{−17} p in every other case.

### 2.7 Hand check of the texts of the second number (13:33 PT)

**upper_certificate_E.md**

| place | what I recomputed | result |
|---|---|---|
| (CP), (EX) | induction on h^(n); T(v_−) = (1−L)p(1−u)+Lf(w) | correct |
| Section 1 | γ concave (drops ≥ D/2 at 2^{−q} and at the node before), γ ≥ A, slope on [s,2s]; (1.1); θ_p convex and nondecreasing in p; v~t_p is C¹ and concave in x (contact at x = lp/(y+lp)), ≥ θ(xy), scaling exact | correct |
| Prop. 1 (a) | three cases of pairs with p_b < p_1/2; in the third one the gain (u/2)[γ(v)−γ(v_+)/2−γ(v_−)/2] ≥ 0 also for midpoints v that are not nodes, because γ is piecewise linear | correct |
| Prop. 1 (b) | Z_p = min(H_p,V^_p) near y = s. "concave in y, hence ≥ 0": the lower end y_1 = lp(1−x)/x can give a negative value if y_1 < s/2; but for y ≥ s/2 in this range x ≤ 2lp/s, so y_1 ≥ (s/2)(1−x) and the value is positive | correct, one clause missing (C2) |
| Prop. 1 (c) | (√g_a+√g_b)² ≥ X/2 is exactly the condition for min over L; four corners; same cell and higher cell by contact | correct |
| Prop. 1, last claim | "h_p ≤ θ_p(uv) for p ≤ 2p_1": (L1) is checked only at the levels 2^{−j/32}. Between them one gets θ_p+(ln2/32)²/(8 ln2)·uv ≤ θ_p+10^{−4}uv. In Prop. 2 the room is 0.08uv | harmless, to be said (C3) |
| Lemma E | all formulas, g(l) = 0.0404, bracket decreasing to 0 at x = l | correct |
| Prop. 2 | (i), (ii), E*_uu ≤ 0 for v ≤ 2^{−10}, the case u_1 ≤ u < q/v | correct |
| 5.1 | chord and polygon margins (0.18/M² ≤ 1/(4M²)); min with t log₂(1/t) gives π_1 = 0 and the Lipschitz bounds needed in Theorem U | correct |
| 5.2, 5.3 | J convex between the nodes η_j, second derivatives, (5.3), a posteriori test | correct; convexity of G_ρ in ρ is used but not tested by certup.cpp (I measured a defect ≤ 6·10^{−15}) (C4) |
| 5.4 | the tail belongs to the problem WITHOUT the term −Aθη, so k_0 has the additional term Aθ ≤ 0.81t on (0,τ); the estimate of the text (3t log₂(1/t)+2t) then gives 2.81, the program uses 2.2. But J−c_0 ≤ H−t³(1−t)/2 gives the better bound k_0 ≤ A max_{x≥1}[2log₂(1/t)+2−log₂x−2/x]+Aθ+t log₂(1/t) ≤ 3t log₂(1/t)+0.9t (constructor P uses this 0.9) | the printed value 1.2691382 is correct; the text needs this reason (C5) |

**VERIFY_S.md**

| place | what I recomputed | result |
|---|---|---|
| (S1), t* | t* = x+√e(x) is the point where the tangent to A from (x,γ(x)) touches; growth function C¹ there; the slope condition at t* and at the midpoints where V changes is an identity (−e'(t*)+e(t*)/h = 0) | correct |
| (S2), (S3) | weights d_c ≤ D_c²/4, h_jM_j(u) linear in u, G_k ≥ Φ from the values at both ends | correct |
| **(S4)** | C_p biconcave, ≥ θ, C_p(x,0) = p(1−x), C_{p/2}(x,y/2) = C_p(x,y)/2+xy/2; C_p = θ_p at y = s iff p ≤ s·log₂(1/(1−s)) ≈ 1.44s²; near x = s the minimum min(C_p,C_p^T) is C_p for y ≤ x, so the scaling is exact there; for u ≤ s < v_+ the scaling (u,p) → half uses C_p^T | correct |
| (S5) | same pair condition as mine | correct |
| **(S6)** (2) | P = Φ+Ψ is a concave polygon, G+Ψ convex on each cell; D ≥ Σw_c(D_c−J0_c)+J0 | correct |
| (S6) (a) first case | E d−Var = t(1−a)−t²+a²/4 ≥ 0; second variable with step h or h/2: minimum at the ends, (α−β)²/4, (1−α−β)²/4, (α/2−β/4)²+β/8 | correct |
| (S6) (a) second case | αbL·a(h−a)/2 ≥ 0 | correct |
| (S6) (c) in the program | at the four corners of the big rectangle the reduction is set to 0; in the pair condition this is short by ≤ 0.6·h²L/(8·24²) (≈ 10^{−9} p) near such a corner | not needed: in my check every rectangle passes with the criterion "D_c−J0_c satisfies the pair condition at all four corners" (no subdivision at all) |
| (*) | 30 pairs, see 2.4 | argument correct |
| Rounding | see 2.6 | (R1)+(R2) do not form a proof (C1) |

**upper_certificate_P.md (second method, not decisive)**

| place | result |
|---|---|
| 3 (a), (b) | correct (cell 0 with weight D_0² at one end is right) |
| **3 (c)** | (Λ), (Φ), (Cr) recomputed: J−E(mid) is the exact correction; Pa(1−b)+T(1−a)b+(P+T)ab = Pa+Tb ≥ Pa(1−a)+Tb(1−b). Correct |
| **3 (d)** | (i), (ii), (iii) correct: 1.96 > 1.75 in (iii). In (1.3) "for u/16 ≤ v ≤ u/8 both formulas agree" is not true down to u/16 if only x_q² ≥ 8p is known (contact of the level 2p at (u,2v) needs 2uv ≥ 1.39p, i.e. v ≥ 0.087u when x_q² = 8p); an interval below u/8 is enough for the concavity (cosmetic) |
| **3 (e)** | the bracket 1−v−x log₂(1/v) ≥ 1−v−v ln(1/v) ≥ 0 recomputed; gluing at s, 2s, x_n correct; R ≤ 0.157uv_+² < 0.364uv_+². Correct | 
| 5, Rounding (3) | slip: (1−ε)p'+εp'' = p(1−ε/30+…) < p for p' = p(1−ε/3), p'' = 1.3p. Take p'' = 1.35p (contact for x ≥ 1.35l = 0.94) (C6) |
| commands | the commands for outT.cpp, lpT.cpp are not given in the folder; I did not repeat these runs |

### 2.8 Strict check of Steps 1 and 2, all levels (own_rigor.cpp; 14:03 PT)

Function: F_ε with ε = 5·10^{−6}, all data exact (dyadic nodes, source e = 1.0001·D²/4, e(2s) = (t*−2s)² exactly); B in 113-bit, level functions and jumps in 80-bit arithmetic. The slope defects of the computed level functions (with a bound for the rounding of the slopes) are ≤ 7.3·10^{−17} p; with the barrier ηp(uv/p)^{0.05}(1−u)(1−v), η ≤ 2.4·10^{−11}, they are admissible; every jump is evaluated with this increment. Contact is certified (Section 3.3). Required slack 2·10^{−17} p; error of one evaluation < 10^{−17} p.

| | Step 1 (levels 2^{−k/32}) | Step 2, exact growth |
|---|---|---|
| cases evaluated / pure contact / exact identities at v_− = 0 | 1,189,436,060 / 1,095,421 / 50,204 | 1,220,346,125 / 1,117,786 / 418,707 |
| curved rectangles (with J0) | – | 517,212,554 (720,036) |
| smallest slack, v_− = 0 / v_− > 0 / curved | 1.2·10^{−11} p / see below / – | 3.6·10^{−13} p / 3.4·10^{−15} p / 1.2·10^{−6} p |
| smallest corner of Φ, relative to A(u)dv/v (attained on the row u = 1, where it is put in by hand) | 2.0·10^{−12} | 4.1·10^{−12} |
| contact certificate, slope margin (rounding ≤ 3·10^{−18}) | 1.5·10^{−16} | 1.5·10^{−16} |
| violations | 1 pair: u in the last cell, v_+ = 1, v_− = 127/128. There p_b = 1 is itself a level node. With the level spacing 2^{−1/320} (levels 0..12) the pair has contact with room, 0 violations (logs/rigor_step1_top.log) | **0** (83 entries at pairs without correction term, covered by Step 1) |

So h ≤ Φ_ε on all scales is proved by this program without any tolerance. With the limit problem (own_upper.cpp, 256 ρ-nodes per octave, 32 sub-steps, directed rounding):

**P(log₂(7/4)) ≤ 1.2691453 (own certificate, strict)**; for comparison P(log₂(5/4)) ≤ 1.2694489.

Together with the own lower number (1.3): **1.2691876 − 1.2691453 = 4.2·10^{−5} > 0.** Authors: 1.2691838 − 1.2691382 (1.2691452).

### 2.9 Errors that the authors' certificates do not control, against the margin 3·10^{−5}

| source | size in P | how I know |
|---|---|---|
| rounding of the double precision in Steps 1, 2 | the repair costs 1.96·ε = 10^{−5} at ε = 5·10^{−6} (the errors themselves need far less: ε = 10^{−6} already removes all violations above 10^{−12} p) | 2.4, 2.8 |
| 30 pairs (*) | 0 (covered by Step 1) | 2.4, 2.8 |
| tail 0 < t < 2^{−11}, term Aθ | 0 (constant 2.2 ≥ 0.9) | 2.7 |
| convexity in ρ, not tested by certup | ≤ 10^{−12} | 2.5 |
| levels between 2^{−k/32} in h_p ≤ θ_p | 0 (room 0.08uv against 10^{−4}uv) | 2.7 |
| (S6)(c) at the corners of the rectangles | 0 (other criterion holds everywhere) | 2.7 |
| rounding in the march of certlow, certup | < 10^{−6} (my programs with directed rounding give a larger lower number, 1.2691914 against 1.2691877 before the loss term, and the upper number 1.2691379 against 1.2691382 for the same data) | 1.3, 2.5 |
| **sum** | **≤ 1.1·10^{−5} < 3·10^{−5}** | |

## 3. The points that decide the validity, own derivation

**3.1 (I4).** Let 0 < u < t, d = t−u, ν = u²/2, c_ρ(t) = ρ(1−t)+tK_ρ(t). On the line ν = const the point with abscissa t has η' = (t²−u²)/2 = td', d' = d−d²/(2t). Three inequalities: (i) F*(·,ν) is affine on [0,u] and F*'' ≥ −(2ud+d²) on [u,t], so F* lies above its chord by at most (u/t)(2ud+d²)d²/2 ≤ (3/2)ud³; concavity of the full function between 0 and t then costs (3/2)Λud³ in X. (ii) 0 = [1·(−w)+w·1]/(1+w) gives X(0,ν;ρ) ≥ ρ(1−δ). (iii) concavity of X(t,·;ρ) between η = 0 (value c_ρ(t)) and η_J (value ≥ f(t,η_J)). Together
c_ρ(u) ≥ (u/t)[(1−td'/η_J)c_ρ(t)+(td'/η_J)f(t,η_J)]+(d/t)ρ(1−δ)−(3/2)Λud³. Divide by u; the terms with ρ alone are ρ[(1−t)u+d−(1−u)t]/(ut) = 0. So
**K_ρ(u) ≥ K_ρ(t)+d'·[f(t,η_J)−c_ρ(t)]/η_J−ρδd/(ut)−(3/2)Λd³**: exactly one Euler step of −dK_ρ/dt = [f−c_ρ]/η. With d = Λ^{−2/3} there are ~Λ^{2/3} steps, total error O(Λ^{−1/3})+O(δ). Order of constants: first N, n, E, R, u_0 fixed, then κ → 0, then u_0 → 0, then the supremum over N, n, E, R.

**3.2 From nodes to real points.** For u = (1−t)u_a+tu_b and nodes v_± the defect is D(u) = (1−t)g_a+tg_b−t(1−t)m+(bonus ≥ 0), m = X/2−D_a²[L(v)−L(v_+)/2−M(v_−)/2]; min over t ≥ 0 iff g_a, g_b ≥ 0 and (√g_a+√g_b)² ≥ m. For fixed u let Ψ'' = 2L_{c(y)}(u) on each cell. P = Φ+Ψ is a polygon with the corners of Φ, hence concave; G+Ψ is convex on the cell of v_−, G affine in v_+. So D = {P(v)−P(v_+)/2−(G+Ψ)(v_−)/2}+J0 with {·} concave in v_+ and in v_−, J0 = ∫L_{c(y)}(u)min(y−v_−,v_+−y)dy ≥ 0. As (a,b) ↦ (√a+√b)² is concave and homogeneous, it is enough that D_c−J0_c satisfies the pair condition at the four corners c; for neighbouring cells with three contact corners J0 ≥ αβh_Jh_K min(L_J,L_K) may be added at the fourth one. This proves (b), (c) and the first case of (a) in (S6) at once.

**3.3 Contact and rounding.** Let Y be an (approximate) level function for the level P, C the set of nodes where it touches B up to rounding, p ≤ P/(1+θ), λ = p/P. The function W = B on C, = (1−λ)B+λY elsewhere is admissible for p if at each node of C the slope change (1−λ)·(corner of B) exceeds the rounding errors; so contact on C holds EXACTLY for all levels ≤ p. This needs a corner of B at the boundary of C, which F_ε has for u < 1 (≥ 1.4ε·A(u)·dv/v, from F_2) and the file has not (smallest value −6·10^{−11}·A(u)dv/v).

**3.4 Limit problem.** For the upper bound it is enough to satisfy −G_m'η_j ≥ J_j−c_m at the nodes (ρ_m,η_j): J is convex in η between nodes if H is a polygon and ρ ↦ c_ρ is convex and nondecreasing; the right side is affine in c_ρ. Same T, Λ, κ, factor 6 and phase on both sides: T² = 12(C/2Q−1)/κ² = 6(C−2Q)/(Qκ²); η = 2^θ2^e s corresponds to v = 2^{−n}s in both texts and in all programs; S_out(t,v) with log₂(1/v) = Λ−log₂η.

## 4. Issues and fixes (complete texts)

No fatal issue. **To be fixed:**

**(C1) VERIFY_S.md, "Rounding"; the same for upper_certificate_E.md, 6.3.** Replace the paragraph by: "**Rounding.** The conditions are verified with tolerances (10^{−10} p, 10^{−11} u, 10^{−9} p), because the file contains double numbers. To remove them, let F_2(u,v) = v[γ(u)log₂(1/v)+u log₂(1/u)] for v ≤ u, F_2(u,v) = F_2(v,u), and F_ε = (1−ε)F+εF_2 with ε = 5·10^{−6}. F_ε has the same far zone and the corner function with c = 2.85(1−ε); E* ≥ F_ε still holds with the room 0.0256uv; the value of the limit problem increases by about 2ε (measured: 1.96ε). For F_ε (i) the slopes decrease strictly at all nodes; (ii) the computed level functions, whose slope defects are measured, become admissible after adding η·p(uv/p)^{0.05}(1−u)(1−v), η ≤ 2.4·10^{−11}; (iii) if a level function for a level P > p touches F_ε on a set C of nodes up to rounding, then W = F_ε on C, = (1−p/P)F_ε+(p/P)Y elsewhere is a level function for p, so contact is exact for p; (iv) at v_− = 0 in the zone of exact growth, in the corner, in the cell [2s,t*], and for the slopes at t* and at the midpoints where V changes, the conditions are algebraic identities; (v) all other inequalities hold with a slack ≥ 2·10^{−17} p after the increment (ii) (program own_rigor.cpp of the audit: 1.189·10⁹ and 1.220·10⁹ cases, 5.2·10⁸ curved rectangles). The strict value is P(log₂(7/4)) ≤ 1.2691453." Delete (R1)–(R3); in particular "contact at the adjacent node already for the level p(1+1/(4M))" is not true for all pairs.

**(C2) upper_certificate_E.md, Prop. 1 (b).** After "between these two values of y it is concave in y (…)" add: "at the lower end y_1 = lp(1−x)/x; for s/2 ≤ y ≤ lp/x we have x ≤ 2lp/s, hence y_1 ≥ (s/2)(1−x) and the value there is ≥ 0".

**(C3) Same proposition, end.** Replace "h_p ≤ θ_p(uv)" by "h_p ≤ θ_p(uv)+10^{−4}uv (for levels between 2^{−j/32} the interpolation in p costs (ln 2/32)²/(8 ln 2)·uv); in Proposition 2 the room is ≥ 0.08uv".

**(C4) upper_certificate_E.md, 5.3.** Add: "The program does not test that G_ρ is convex in ρ, which is used in 5.2. In an independent run the distance of G, G+hk_a/2, G_b from their lower convex hulls was ≤ 7·10^{−15}; a distance ε_0 costs 4ε_0/t in k." (Or add this test to certup.cpp.)

**(C5) upper_certificate_E.md, 5.4.** Replace the estimate by: "For the problem without the term −A log₂b·η, J−c_0 ≤ H−t³(1−t)/2 gives k_0(t) ≤ A max_{x≥1}[2log₂(1/t)+2−log₂x−2/x]+A log₂b+t log₂(1/t) ≤ 3t log₂(1/t)+0.9t; the program uses 2.2t."

**(C6) upper_certificate_P.md, Section 5, (3).** "p'' = 1.3p" → "p'' = 1.35p" and "x ≥ 1.3l" → "x ≥ 1.35l", "l < x < 1.3l" → "l < x < 1.35l" (with 1.3 the corner value is p(1−ε/30) < p). In Section 1 after (1.3): "u/16 ≤ v ≤ u/8" → "u/11 ≤ v ≤ u/8".

**(C7) VERIFY_S.md, after (1).** Add: "Before this the row u = 1 of the file is replaced (program: "row u=1: raise …"): for v ≤ 2^{−6} let P be the polygon that interpolates F(1,·) at the points 2^{−6−k}, k ≥ 0, and δ_1 = max (F(1,v)−P(v))/v; F(1,v) is replaced by P(v)+δ_1v, and for v > 2^{−6} by the least concave majorant of the result; F increases by at most 2.1·10^{−6} v. This is needed, because Φ(1,·) = F(1,·)−e(1)L has to be concave at the corners V/2^k of L. All conditions, also in the run PLAIN=1, and the outer datum refer to this function."

**(C8) Files.** Put into the folder or remove from the list: code_E/outE.cpp, outE8.cpp, outE9.cpp, h32.bin, code_A/h96.bin, refineLP.py, lift_far_zone.py, outE_parallel.cpp. Without refineLP.py the value 1.2691452 cannot be repeated. Give the commands for outT.cpp and lpT.cpp. The md5 sums of four logs refer to the files without the first line.

**(C9) SHEET_TEXT.tex, "Which formulas are excluded".** One needs ONE o-minimal structure for the whole list. Add the references: Γ on (0,∞) and ζ on (1,∞) are definable in one o-minimal expansion with exp (Rolin, Servi, Speissegger, Multisummability for generalized power series, Canad. J. Math. 2023, Main Corollary); the Pfaffian closure of an o-minimal expansion of the real field is o-minimal (Speissegger 1999).

**Cosmetic.** (C10) "0 violations" in the tables: write "0 violations (tolerance 10^{−12} p, resp. 10^{−10} p)". (C11) VERIFY_S.md (S6)(c): the program sets the reduction to 0 at the corners of the big rectangle; say that all rectangles satisfy the criterion of Section 3.2, so that no subdivision is needed.

The two numbers in MAIN_READY.txt (1.26918, 1.26915) are correct; my earlier remark on 1.26917 (short run gives only 1.2691695) is obsolete, since 1.26918 comes from the fine run.

## 5. What was not checked

Theorem U (constructor_S.md, Sections 1–8: I used only the statement and the list of conditions on π); Section 9; the files for M = 96 (h96.bin is not in the folder); the runs of constructor P; the solvers (not part of the proof); the files review_*.md (not opened). The own programs were not read by anybody else.

## 6. Closing remarks

**(1) Does this answer the question of the sheet?** Statement (S2) of the sheet, "the function Q ↦ C(Q) is not definable in any o-minimal expansion of the real field", is proved, in the stronger form for every interval (1,1+ε), provided that Theorem U holds (other reader). It is an answer to question (b) in the negative sense: no formula of the usual kind exists for the constant. It remains open: a recursion for C(Q) as in (S1), the value of C(Q) for a given Q > 1, a description of the periodic function P, large Q, and d ≥ 2 (the theorem is for d = 1). The proof is computer-assisted in two numbers; both were confirmed here by independent programs with controlled rounding.

**(2) Novelty and credit.** Miller's dichotomy (Proc. AMS 122 (1994), 257–259) was compared with the source: o-minimal expansion of the field of real numbers, parameters allowed, every definable f not ultimately 0 is asymptotic to cx^r in the polynomially bounded case. It is applied to f(x) = T(1/x) and is used correctly. A short search (weak-type A₁ constant, Bellman function, definability, log-periodic asymptotics) found no earlier result of this kind; the papers on the weighted weak-type constant (Nazarov, Reznikov, Vasyunin, Volberg; Ivanisvili, Volberg; Lerner, Ombrosi, Pérez) give the order Q log Q for large Q; I searched four of them by key words only: no definability, no log-periodic term. One search engine wrote in its summary that this is known and cited lecture notes on o-minimal structures; the notes contain nothing of this kind.
