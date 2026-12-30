Curated by Paata Ivanisvili

# Hostile audit A of N234 (small exceptional sets in Turán's lemma)

Audited: `constructor_A.md`, md5 5f74b4980ed176cd2f65898b7b61f081 (checked), claims `blind_statements_A.md`, md5 d5484e1c480b5ea652915e1aff1d7863.
Started 29 December 2026, 3:17 PM PT; first version with verdicts on P4 and P5 3:27 PM PT; complete version 4:04 PM PT. The files `blind_reconstruction_*` were not opened.
Letters: P0–P10, Lemma numbers and constants are those of the constructor's file. "Own"/"mine" marks what is not in his file and therefore needs a separate check.

## 1. Verdict per claim
| Claim | Verdict |
|---|---|
| **Theorem 1** (for every β: x(β), n(β); factor e^{5βn}) | **VALID** |
| **Theorem 2** (the question of the sheet: B(0+) = 0, error ε_nn) | **VALID** |
| **Corollary 3** (L^q form) | **VALID** |
| **Remark** (rate C(log log(1/x)/log(1/x))^{1/2}) | **VALID** |
| P4 (filters, levels, Lemma 3) | VALID |
| P5 (Lemma 4, all parts (a)–(e)) | VALID |
| P6, P7 (Lemma 5, Proposition 6) | VALID |
| P1, P2, P3, P8 (Lemmas 1, 1′, 2, 7, constants, ends of I) | VALID |

I found no gap and no wrong inequality; no fix is necessary. Hence, if (N) = Nazarov's Theorem 1.5 is accepted, Problem N234 has the answer YES. I read the proof twice line by line and derived the three decisive points again
(Sections 5.1–5.3). Three additions of mine (Sections 5.4, 5.5): (1) the inequality holds for all n ≥ 1 with ε_n = 0, so not even the term o(n) of the question is needed; (2) the L^q form also holds without an error term;
(3) Halász's theorem and the Nikolskii inequality can be replaced by short self-contained proofs, so that everything rests on (N) alone.

## 2. Table: step – what I checked – result
| Step | What I checked | Result |
|---|---|---|
| (0.1) | (N) on [−T, T+1], T = max(1, abs t), E = I∖G, measure ≥ 3/4: (A(2T+1)·4/3)^{n−1} ≤ (4A(1+abs t))^n for abs t ≥ 1 and for abs t < 1 | correct |
| Lemma 1 | Poisson bound for e^{±iWz}F in the two half planes; mean of abs y over the disc = 4R/(3π); Tonelli (log⁺ bounded, log⁻ integrable against dv/(1+v²)); k_R ≤ 2/(πR); k_R ≤ 0.55R/v² for abs v ≥ 2R; half moment 3.77+11.32 = 15.09 ≤ 16; tail 8R/(32R) | correct |
| (1.1) | 8R(2/r+2(2/r)^{1/2}) ≤ 8R·4.83/r = 38.7R/r | correct |
| Lemma 1′ | subtraction of log abs F(s) (finite), E ⊂ [0,1], outside [0,1] one has abs v ≥ r/2; a·∫_{[0,1]∖E}k_R ≤ a/4; 1 − 1/4 − 1/4 − 1/4 = 1/4 | correct |
| Lemma 2(i) | φ̂ = 1 on [−e,e], = 0 beyond e^{q−1}; the three ranges of τ; ∫_0^∞η = 1/2 | correct |
| Lemma 2(ii) | b_M is the characteristic function of a law on [−π²/48, π²/48]; largest i with a_i·abs u ≥ e; i+2 ≤ log₂v; 16e·19 = 826.4 ≤ 827; H ≥ 2^{21} > 2·827²; max log₂²v/v^{1/4} = (8/ln 2)²/e² = 18.03 ≤ 19; trivial range v ≤ κ²H/2048 = 1024 | correct |
| (3.1) | N ∈ [n,2n), w ≥ Kn; (2K·abs τ/H)^{1/2} ≥ 2(C_2+1)(abs τ/r)^{1/2} ≥ 2log(16A)+2log(2+abs τ)+8; log(1+x²/2) ≤ x; n ≥ 2 | correct |
| (4.1), quantiles | e^{L(log v)} is the least m ≥ 0 with measure{v > m} ≤ ρ; {v′ > m+δ} ⊂ {v > m}; for λ < L(u) the measure is > ρ (used in (6.1)) | correct |
| (4.2), (4.3) | symbol = average of φ̂ over a law on [ω/w−1/2, ω/w+1/2]; 2.5 < e; e^q−1/2 ≥ e^{q−1}; 2^iM_0 ∈ (M/2, M], 2^{i+1}M_0 ∈ (M, 2M] | correct |
| Construction | s ↦ ν^{[s]} is piecewise linear in L¹ and matches at integers; P_{j+1} is bounded on ℝ; h_j is continuous into [−∞,∞), h_j → −∞; a smallest zero exists if h_j(0) > 0 (at inf{h_j ≤ 0} the value is 0 by continuity) | correct |
| Lemma 3(i) | m_j = symbol of ν_j because m_{j+1} = 1 on its support (w_{j+1} < 2w_{j+1}); z_j = 0: no frequency in (2w_j, w_{j+2}); growth: (1+abs t+abs τ) ≤ (1+abs t)(1+abs τ), 2^n·‖φ‖_1 ≤ 4^n | correct |
| Lemma 3(ii) | jump ≤ M_j in both cases of the choice; M_j ≤ 2z_j + jump; each ω is counted at most twice (open interval of length 2 − (log 2)/q); ΣM_j ≤ 4n + λ_0 | correct |
| Lemma 3(iii) | P_{j+1}−P_j has at most z_j terms; bound 2e^{λ_j} on a subset of [0,1] of measure ≥ 1−4r−2ρ ≥ 1/2; (N) with exponent z_j−1, 2 ≤ 2A | correct |
| Lemma 4(a) | near part: κM/16 − κM/4 = −3κM/16, factor e^{κ/16} ≤ e^{κM/16}; far part by (3.1); the kernel of step j is the one with M = M_j (by construction of s_j) | correct |
| Lemma 4(b) | maximum exists; A ≥ p(w·abs(t−s)); (5.1) by subadditivity; A ≤ C_3n; A/M ≤ C_3De^j from the second half of (G) | correct |
| Lemma 4(c) | (α), (β), (γ), all five conditions on R; 8192·4/(3κH) ≤ 1; abs(t−s) ≤ 8e^{2q}HD_1R | correct |
| Lemma 4(d) | l ≥ 2, (5.3), (α)–(γ) for F = P_{j−l}, all conditions on R, (5.4) in the two cases (l the integer part; l = j) | correct |
| Lemma 4(e) | the points of E∩[s−32R,s+32R] lie in Y′∩I_t; 5r-covering lemma needs only bounded lengths (no measurability of t ↦ R_t) | correct |
| (6.1) | λ_0 ≥ βn > μ ≥ 0 = λ_J, so 0 ≤ j_* < J; λ_{j_*} > λ_{j_*+1} forces z_{j_*} ≥ 1 and L_{j_*} = λ_{j_*} > μ; the strict inequality "measure > ρ" for levels below the quantile | correct |
| Lemma 5(i) | for j_* ≤ i < b: λ_b ≤ λ_{i+1} ≤ λ_{j_*+1} ≤ μ, so S_b ≤ m([λ_b, μ]); weak type bound 2σ_0·C_2n = βn/16 (one-sided maximal function; atoms give only a null set of degenerate intervals) | correct |
| Lemma 5(ii) | for fixed b the μ in question lie in [λ_b, λ_b+C_4M_b]; Chebyshev: C_2C_4n/N_0 = βn/16 | correct |
| Lemma 5(iii) | X_b for b = j_* and b > j_*, length ≤ (1+C_4)M_b (this uses jump ≤ M_b); a poor b satisfies M_b ≤ Σ_i(2/D)e^{−i}E_{b,i} + e^{−b}n/D; telescoping gives (i+1)λ_0; Σ(i+1)e^{−i} = 2.503, Σe^{−i} = 1.582; total ≤ 13.1·C_1n/D ≤ 15C_1n/D; (1+C_4)·15C_1n/D = βn/16 | correct |
| Lemma 5, total | the exceptional sets have total measure ≤ 3βn/16 < βn/2 = length of X | correct |
| Prop. 6, start | Y_{j_*} ⊂ Ω, measure > ρ, H = 0 | correct |
| Prop. 6, good step | Θ_b ≤ μ − (3/4)y_b ≤ ℓ_b − y_b/2 (uses z_b ≤ M_b < y_b/C_4, C_4 ≥ 4C_0, H_b ≤ y_b/4); 1−x ≥ e^{−2x} for x ≤ e^{−2} | correct |
| Prop. 6, bad step | (G) from Lemma 5(iii) and H_b ≤ C_4M_b/4 ≤ (D/2)M_b; ℓ_b ≥ 3μ/4 > 0; r_b ∈ [r,2r] since Σ_jη_j ≤ (r/8)/(1−e^{−3}) | correct |
| Prop. 6, H_{b+1} ≤ y_{b+1}/4 | bad: κS_{b+1} ≤ y_{b+1}/8; good: k-th good index has y ≥ max(C_4, σ_0k) (S_i contains M_{j_*} and k−1 earlier good M's, all ≥ 1); the sum is ≤ (8/σ_0)e^{−C_4/4} ≤ σ_0/8 ≤ y_{b+1}/8 | correct |
| Prop. 6, end | Y_J ⊂ [r,1−r], abs f > 1 there, so Y_J ⊂ G; measure ≥ c^{1+N_0}ρ = 2x(β) | correct |
| Lemma 7 | maximal point s with abs(s−t) < r/2, all four conditions on R_0, 32R_0 < r/2, so the set of Lemma 1′ lies in Ω∩{u_0 > βn}, measure ≤ ρ ≤ R_0/5 < R_0/4 | correct |
| P8, all centres | χ̂ = 1_{[−1,1]}∗β_N, partition of unity, support 5/4 < 2 so m_0 = 1 there; each ω lies in at most two of the intervals; (8.1); far part by (3.1) with w = w_0 = Kn | correct |
| P8, ends | a = (4r−t)/(1−8r) ∈ (0, 8r]; 6(8r)^{1/2} = β/2; reflection keeps the class | correct, given (H) |
| P9 | a_n nondecreasing; the three cases for n; B nondecreasing because log A ≥ 5 ≥ 5β_1; small n by (N) | correct |
| P10, L^q | both cases of the size of G; measure of G′ ≤ measure of G by Chebyshev; G∪G′ has measure ≤ 2·measure(G) < 1 | correct, given (Ni) or any polynomial Nikolskii bound |
| P10, rate | log(1/x(β)) = (1+N_0)log(1/c)+log(2/ρ), N_0 ≤ Cβ^{−1}log(e/β), log(1/c) ≤ 2q+C·log(e/β) ≤ C/β; solving for β is allowed because log log(1/x) ≥ 0.83 for x ≤ 1/10, and for β ≥ 1 (N) gives the claim | correct |

## 3. Order of the constants (no circle)
Absolute: A (from (N)) → C_0, C_1, C_2, C_3; C_6 (from the fixed function η of Lemma 2). Then, for given β:

| Constant | depends on | used for |
|---|---|---|
| r = β²/1152 | β | ends of I, tails |
| σ_0 | β, C_2 | slope in Lemma 5(i) |
| κ, then H | σ_0; κ | loss per bad step; decay of the kernels |
| C_4, then N_0 | C_0, σ_0; C_2, C_4, β | "good" and "bad"; number of bad steps |
| D, then D_1 | C_1, C_4, β; C_3, D | growth condition (G); division into (c) and (d) |
| q | C_3, H, D, C_6, κ | ratio of the scales; ‖φ‖_1 ≤ e^{κ/16}, (5.4) |
| K | H, D, C_2, C_3, r | w_0 = Kn; tails |
| C_5, then c | q, H, D_1; C_5 | factor per bad step |
| R_0, then ρ | β, K, q, r, C_3; R_0 | Lemma 7; quantile |
| x(β) | c, N_0, ρ | |
| n(β) | κ, K, H, β | (n1)–(n4) |

N_0 does not depend on q, K, c, ρ. c does not depend on K, R_0, ρ, x, n, J, f, G or the centre. ρ enters neither Lemma 4 nor c; it is used only in the definition of the levels (Lemma 3 needs
only 4r+2ρ ≤ 1/2) and in Lemma 7. So ρ can be chosen after K and q. The quantities that depend on f and on the centre (J, z_j, s_j, M_j, λ_j, j_*, μ) never enter a constant.
`audit_code_A/check_constants.py`: all 29 inequalities between the constants that I use in my reading, for A ∈ {2, 4, 316, 10⁶}, C_6 ∈ {0.3, 5, 100}, β ∈ {0.999, 0.5, 0.1, 10⁻², 10⁻⁴}
(1740 checks, 80 digits): no failure. The same run shows n(β) ≍ β^{−1}log(e/β); this is used in Section 5.4.

## 4. Issues
**Fatal:** none. **To be fixed (logic or statements):** none.

**Cosmetic / optional (no influence on the validity):**
- K1. One letter, several meanings: A (constant of (N) and the excess in Lemma 4), H (constant of Lemma 2, theorem (H), and H_b in P7), E (set in Lemma 1′ and Lemma 4, numbers E_{b,i} in P6), N (power of 2, N_0, N_q). In the paper use
 different letters, above all for the excess in Lemma 4, because (c)(γ) uses both meanings of A in one line.
- K2. P10: say that m = ‖P‖_{L^q(I∖G)} = 0 implies P ≡ 0 (then nothing is to prove); only for m > 0 does Chebyshev's inequality give |G′| < |G|.
- K3. Lemma 5(i): a one-sided covering argument gives the factor 1 in place of 2; the factor 2 is correct as well. The set of these μ is a finite union of intervals, because m has finitely many atoms; so measurability is clear.
- K4. P3: n(β) ≥ 2 is understood (convention in P0; it is used in (3.1)); list it with (n1)–(n4).
- K5. P7: b < J is needed for "bad" in order to apply Lemma 4; this is contained in the definition (b ∈ {j_*,…,J−1}), but is worth a word.
- K6. (H) and (Ni) can be dropped (Section 5.5), and n(β), ε_n, ε_{n,q} can be dropped (Section 5.4). I recommend both for the final text; the theorem then reads: sup_I|P| ≤ e^{B(|G|)n}sup_{I∖G}|P| for all n ≥ 1.

## 5. The points that decide the validity, own derivation
### 5.1 Why the scheme cannot leak (persistence)
Fix the centre and put u_j = log abs P_j. All filters of one centre have symbols that are nested (m_j = 1 on abs ω ≤ 2w_j, = 0 for abs ω ≥ w_{j+1}), so P_{j+1}−P_j is a sum of at most z_j terms
with frequencies in (2w_j, w_{j+2}). It is ≤ 2e^{λ_j} off a set of measure ≤ 1/2, so by (N) it is ≤ e^{Θ_j}, Θ_j = λ_j+C_0z_j, on *all* of [0,1]. This is the only place where the number of terms enters.
Consequence: a level μ above Θ_j (with a margin) is not changed by the step j → j+1, *whatever the number of such steps is*, because the relative error is e^{−(μ−λ_j)/2} and these numbers have
a convergent sum. The levels λ_j are quantile levels for one fixed measure ρ; nothing is lost in ρ from scale to scale. This removes the usual obstacle (a loss per scale).
A given level μ meets the noise (μ − λ_j ≤ C_4M_j) only at a bounded number of steps on the average over μ, because ΣM_j ≤ C_2n while μ runs through an interval of length βn/2.

### 5.2 The step lemma (Lemma 4), own derivation
Let t ∈ [r,1−r], abs P_j(t) > e^ℓ, ℓ ≥ 0, M = M_j, w = w_j, p(X) = (MX/H)^{1/2}, g = P_{j+1}, u = log abs g.
*(1) One formula for (a).* Let m = max_{s∈[0,1]}(u(s) − p(w·abs(t−s))), attained at s. From P_j = g∗ν_j and abs ν_j(τ) ≤ w·abs φ(wτ)·exp(κM/16 − p(w·abs τ)) (and ·abs b_N(wτ) for the part outside
[0,1]) we get e^ℓ < abs P_j(t) ≤ e^{κ/16}e^{κM/16+m} + 2e^{−7n}. As e^{−κM/8}+2e^{−7n} ≤ 1, this forces m ≥ ℓ − κM/4. The same M occurs in the kernel and in p because
the filter that *produces* P_j from P_{j+1} is ν_{j,M_{j,0}}^{[s_j]} with M_j = 2^{s_j}M_{j,0}; this is what the recursive choice is for. No other property of s_j is used in Lemma 4.
*(2)* With A = u(s) − ℓ + κM/4: p(w·abs(t−s)) ≤ A, that is abs(t−s) ≤ HA²/(Mw), and u(s′) ≤ u(s) + p(w·abs(s−s′)).
*(3) How large is E = {u > ℓ−κM} near s?* For an exponential sum F of type W and a radius R the mean value inequality with the kernel k_R gives: if log abs F ≤ log abs F(s) − a off E and
log abs F ≤ log abs F(s) + b + h·abs(s′−s)^{1/2} on E, then a·k_R(E^c) ≤ WR/2 + b + 16hR^{1/2} + tails. So E has k_R-measure ≥ 1/2 as soon as WR, b, hR^{1/2} ≤ small·a, and then measure(E ∩ [s−32R,s+32R]) ≥ R/4.
The penalty allows R up to a constant times HA²/(Mw), the same order as the distance abs(t−s). The type allows only R ≤ small·A/W.
– *A ≤ D_1M.* Take F = g, W = e^{2q}w, R = a/(8W): then abs(t−s) ≤ HD_1A/w ≤ 8e^{2q}HD_1·R. Bounded ratio.
– *A > D_1M.* The ratio of HA²/(Mw) and A/(e^{2q}w) is unbounded, so g has to be replaced by a sum of smaller type. By (G), for e^l ≤ A/(8DM) all corrections of the steps j−i, 0 ≤ i ≤ l, are
≤ exp(ℓ+A/8), so F = P_{j−l} differs from g by ≤ (l+1)e^{ℓ+A/8} ≤ e^{ℓ+3A/16}, which is far below e^{u(s)} = e^{ℓ+A−κM/4} and harmless off E. The type of F is e^{−q(l−1)}w. The condition W·R ≤ small·A becomes
e^{q(l−1)} ≥ small·H·A/M. The largest admissible l has A/M ≤ C·C_3De^l (if l = j is forced, then because A ≤ C_3n ≤ C_3DMe^j: this is the second half of (G)). So one needs e^{q(l−1)} ≥ C·HDe^l, which
holds for l ≥ 2 if e^{q−2} ≥ C_3HD. *The levels may grow like e^i, the types fall like e^{−qi}: the ratio of the scales wins.* Here q is chosen after H, D, C_3, and D does not depend on q.
*(4)* In both cases there is R(t) with measure(E ∩ I_t) ≥ R(t)/4 for the interval I_t of radius C_5R(t) around t, where C_5 = C_5(β). R(t) may be extremely different for different t; the covering lemma does not care.
Result: measure(Y′) ≥ measure(Y)/(40C_5). I tried to make c depend on n through A/M (which can be of order n): it does not, because in the second case the ratio is the number 2^{18}+32.

### 5.3 The choice of μ (Lemma 5), own derivation
For b = j_* and for the later bad b one needs (G): λ_{b−i}+C_0z_{b−i} − μ ≤ (D/2)M_be^i. Let T_b = λ_b−λ_{b+1} ≤ M_b be the jumps. A bad μ of the index b lies in an interval of length ≤ (1+C_4)M_b that starts at λ_{b+1}. So it is
enough that the indices b which violate M_b ≥ (2/D)e^{−i}(T_{b−i}+…+T_b+C_0z_{b−i}) for some i carry little mass ΣM_b. By Chebyshev and Fubini this mass is ≤ (2/D)Σ_ie^{−i}((i+1)ΣT_b+C_0Σz_b) ≤ Cn/D, and similarly
for M_b < e^{−b}n/D. With D ≥ C(1+C_4)/β this is ≤ βn/16. The weight e^{−i} costs nothing in 5.2 because of the ratio e^q. Here it is essential that jump ≤ M_b (length of the interval) and that ΣM_b ≤ C_2n
(counting); both hold by the construction of the filters, and they are the reason for it.

### 5.4 Own addition: the theorem holds for all n ≥ 1, and no error term is needed
**Theorem 1⁺ (mine; it uses the constructor's Theorem 1 with its rate).** There is an absolute constant C such that for all β ∈ (0,1), all n ≥ 1, all n-term sums P and all measurable G ⊂ I with
|G| ≤ exp(−Cβ^{−2}log(e/β)): sup_I|P| ≤ e^{5βn}sup_{I∖G}|P|. So Theorem 2 holds with ε_n = 0 for all n, and B(x) = C′(log log(1/x)/log(1/x))^{1/2} for 0 < x ≤ 1/10.

*Proof.* (a) *Large n.* 1/κ, H, K are ≤ Cβ^{−C}. So (n1)–(n4) hold for n ≥ n_β := C_{10}β^{−1}log(e/β): (n1) needs n ≥ C log(e/β), (n2) n ≥ C log K, (n3) βn ≥ log(2n(7+2log(2Hn))), (n4) βn ≥ 2log(30n²).
For these n use Theorem 1 and x(β) ≥ exp(−Cβ^{−2}log(e/β)) (P10).
(b) *n < n_β.* Let sup_I|P| = 1 and suppose |P| < e^{−βn} on I∖G. For k ≥ 1 the function P^k is a sum of at most C(n+k−1, n−1) = Π_{i<n}(k+i)/i ≤ (k+1)^{n−1} exponentials with real frequencies. By (Ni),
1 = sup_I|P^k| ≤ (π/2)(k+1)^{n−1}‖P^k‖_{L²(I)}, so (4/π²)(k+1)^{−2(n−1)} ≤ ∫_I|P|^{2k} ≤ |G| + e^{−2kβn}. Take k = ⌈6β^{−1}log(e/β)⌉. As log(e/β) ≤ 1/β, k+1 ≤ 8β^{−2} and log(k+1) ≤ 2.1 log(e/β). Therefore
2kβn ≥ 12n·log(e/β) ≥ log(π²/2) + 2(n−1)log(k+1), that is e^{−2kβn} ≤ (2/π²)(k+1)^{−2(n−1)}, and |G| ≥ (2/π²)(k+1)^{−2(n−1)} ≥ exp(−6n·log(e/β)) ≥ exp(−6C_{10}β^{−1}log²(e/β)) ≥ exp(−6C_{10}β^{−2}log(e/β)).
For smaller G this is a contradiction, so sup_{I∖G}|P| ≥ e^{−βn}.
(c) *The function B.* Let x ≤ 1/10, ℓ = log(1/x), m = log ℓ ≥ 0.83, β² = C″m/ℓ with C″ ≥ 2C+2. If β < 1, then Cβ^{−2}log(e/β) ≤ C(ℓ/(C″m))(1+m/2) ≤ 1.71Cℓ/C″ ≤ ℓ, so (a), (b) apply with this β. If β ≥ 1, use (N),
with C′ large. For x > 1/10 use (N). (To have B nondecreasing on (0,1/10] replace it by its nondecreasing majorant; this changes it by a factor < 1.02.) ∎

So the question of the source is answered in a stronger form than asked: e^{−B(|E|)n} instead of e^{−B(|E|)n+o(n)}.

**Corollary 3⁺ (mine).** For every q ∈ (0,∞) there is a nondecreasing B_q : (0,1/2) → (0,∞) with B_q(0+) = 0 such that ‖P‖_{L^q(I)} ≤ e^{B_q(|G|)n}‖P‖_{L^q(I∖G)} for all n ≥ 1, all n-term sums P and all measurable G ⊂ I,
0 < |G| < 1/2. One can take B_q(x) = B(2x) + C_qx^{1/max(q,2)}log(e/x) (its nondecreasing majorant), with B from Theorem 1⁺.
*Proof.* Let x = |G|, p = max(q,2), so N_q^q = (πn/2)^p in P10. *If xN_q^q ≤ 1/2*, then ∫_G|P|^q ≤ xN_q^q∫_I|P|^q, so ‖P‖_{L^q(I)} ≤ (1−xN_q^q)^{−1/q}‖P‖_{L^q(I∖G)}, and −log(1−t) ≤ 1.4t for t ≤ 1/2 and
xN_q^q ≤ (xN_q^q)^{1/p} = (π/2)x^{1/p}n give the factor exp((2.2/q)x^{1/p}n). *If xN_q^q > 1/2*, then n > n_x := (2/π)(2x)^{−1/p}. The second case of P10 with ε_n = 0 gives the factor e^{B(2x)n}·2^{1/q}N_q, and
log(2^{1/q}N_q) ≤ C_q(1+log n) ≤ C_q·n·(1+log t)/t at t = max(1,n_x), because (1+log t)/t is decreasing for t ≥ 1; this is ≤ C_q′x^{1/p}log(e/x)·n. ∎
This is the interval analogue, with a weaker B, of Nazarov's theorem of 2000 on the circle (there B = Ax, q ≤ 2), so also remark (i) of his 1995 preprint is answered without an error term.

### 5.5 Own addition: (H) and (Ni) are not needed; the proof rests on (N) alone
**Lemma H′ (mine).** Let A ≥ 2 be the constant of (N), C_8 = 2log A+4, C_9 = C_8/2+2C_8^{1/2}. For n ≥ 1, 0 < a ≤ 1 and every n-term sum f with real frequencies: |f(0)| ≤ C_8^{1/2}n^{3/2}e^{C_9n√a}max_{[a,a+1]}|f|.

*Proof.* Let ω_1,…,ω_n be the frequencies, σ = C_8n. On [0,∞) consider the measures Q_k = δ_0 − σe^{−(σ+iω_k)y}dy and R_k = δ_0 + σe^{−iω_ky}dy. Their Laplace transforms are (ζ+iω_k)/(ζ+iω_k+σ) and (ζ+iω_k+σ)/(ζ+iω_k), so Q_k∗R_k = δ_0.
Let U = Q_1∗…∗Q_n = δ_0+u(y)dy, V = R_1∗…∗R_n, and let V_a be the restriction of V to [0,a). *Size of V_a:* |V| ≤ (δ_0+σdy)^{∗n}, so ‖V_a‖ ≤ Σ_kC(n,k)(σa)^k/k! ≤ Σ_k(nσa)^k/(k!)² ≤ e^{2√(nσa)}.
*Annihilation:* on [0,a) the finite measure Γ = U∗V_a coincides with U∗V = δ_0; so Γ = δ_0+g(y)1_{y≥a}dy with g(y) = ∫_{[0,a)}u(y−v)dV_a(v). As ∫e^{iω_ky}dQ_k(y) = 1−σ/σ = 0, also ∫e^{iω_ky}dΓ(y) = 0 for all k. Hence f(0) = −∫_a^∞g(y)f(y)dy.
*Size of g:* on the line ζ = −σ/2+iτ each factor (ζ+iω_k)/(ζ+iω_k+σ) has modulus 1, and its difference from 1 has the L²(dτ)-norm (2πσ)^{1/2}. A product of n numbers of modulus 1 differs from 1 by at most the sum of the
differences. By Plancherel ‖u(y)e^{σy/2}‖_{L²} ≤ nσ^{1/2}, and by Minkowski ‖g(y)e^{σy/2}‖_{L²(a,∞)} ≤ nσ^{1/2}e^{σa/2}‖V_a‖. *Size of f:* let m = max_{[a,a+1]}|f|. By (N) on [a,y], |f(y)| ≤ (A(y−a))^nm for y ≥ a+1. With v = y−a ≥ 1,
(Av)^{2n}e^{−σv} ≤ exp(2n·log A·(1−v) + 2n(v−1) − 4nv) ≤ e^{−2nv−2n}, so ∫_a^∞|f|²e^{−σy}dy ≤ m²(1/σ + e^{−4n}/(2n)) ≤ m². By Cauchy–Schwarz |f(0)| ≤ nσ^{1/2}e^{σa/2+2√(nσa)}m, and a ≤ √a. ∎
With A = 316 this is |f(0)| ≤ 4n^{3/2}e^{16n√a}max|f|. If (H) is replaced by H′, put r = β²/(32C_9²) (then C_9√(8r) = β/2) and in (n4) C_8^{1/2}n^{3/2} ≤ e^{βn/2}. Everything else in P3–P8 uses r only through r ≤ β²/1152,
0 < r ≤ 1/16, 4r+2ρ ≤ 1/2 and the definitions of K, R_0; so nothing else changes. (Checked numerically for n ≤ 5: `audit_code_A/check_H_replacement.py`.)

**Lemma Ni′ (mine).** sup_I|P| ≤ 8n^{3/2}‖P‖_{L²(I)} for n-term sums with real frequencies. *Proof.* Let S = sup_I|P| = |P(t_0)|; by reflection t_0 ≤ 1/2. Put h(y) = P(t_0+y/2). With U, u as above (for the frequencies of h), ∫h dU = 0 gives h(0) = −∫_0^∞u h, so S² ≤ n²σ∫_0^∞|h|²e^{−σy}dy ≤ n²σ(2‖P‖_2²+S²e^{−4n}/(2n)) by
(N) on [0,y]. With A = 316: C_8 ≤ 15.6 and C_8n²e^{−4n}/2 ≤ 0.15, so S² ≤ 4C_8n³‖P‖_2². ∎ This is enough for Corollary 3 (N_q changes by a power of n) and for 5.4 (replace (π/2)N by 8N^{3/2}, N = number of terms of P^k).

## 6. Tests against possible counterexamples
**6.1 Lower bound.** Q(t) = T_{n−1}(2t/(1−x)−1), G = [1−x,1], has gain ½e^{2√x·n(1+o(1))}. The claimed B(x) = C(log log(1/x)/log(1/x))^{1/2} is much larger than 2√x, and in the constants of the proof x(β) ≤ e^{−1/β²} ≪ β². No conflict. For this sum
all frequencies are in one cluster, all z_j vanish for the centre 0, P_0 = Q, λ_0 = 0; the whole gain comes from the last scale (Lemma 7) and from the end (H).
**6.2 Where a counterexample would have to live.** By the proof a family with gain e^{cn} and |G| → 0 needs a centre with λ_0 ≥ c′n, and then for most levels μ an unbounded number of critical steps. This would need ΣM_j ≫ n. But ΣM_j ≤ 2Σz_j+λ_0 ≤ C_2n
always. I tried the following types by hand; each is consistent with the theorem.
- *Products (Riesz products, tensor powers).* P = Π_iP_i(Λ_it), Λ_i very lacunary, P_i with n_i ≥ 2 terms, sup|P_i| = 1: by (N) the mean of −log|P_i| is ≤ Cn_i, so −log|P| ≤ 2CΣn_i on a set of measure ≥ 1/2. Hence the logarithm of the gain is ≤ 2CΣn_i,
 while P has n = Πn_i terms. This is o(n) unless one factor has n_1 ≥ cn terms, and then it is the problem for P_1. (Riesz products with n = 3^m terms: gain ≤ n^C.)
- *Two scales, p(t)+g(Λt), Λ → ∞.* On a window where p ≈ p_0 is large, |p_0+g| ≤ 1 for most phases; p_0+g has n_2+1 terms, so the constant term p_0 is ≤ e^{Cn_2}, and on the circle even ≤ √n·e^{C|G′|n_2} (Nazarov 2000). The gains of p and g do not add.
- *Many scales, F(t,θ) = Σ_jp_j(t)e^{ijθ}.* Fubini and the bounds for one variable give a rate that tends to 0 with |G|, but lose |G| → |G|^{1/2} per variable. With S scales this is |G|^{2^{−S}}; so the danger is an unbounded number of scales. The levels λ_j of the proof
 use one measure ρ for all scales; this is why nothing is lost there.
- *Lacunary sums with one term per scale and a jump of size β at each scale* (n scales, λ_0 = βn): here M_j ≍ 1, y_b ≍ β(b−j_*), so about C_4/β steps after j_* are bad. This is the extreme case for N_0, and the proof covers it: the price is c^{C_4/β}, independent of n.
- *G with density x at all scales around a point* (many components at many scales): the size and the structure of G enter only once, at the end of Prop. 6 (Y_J ⊂ G). No property of G at small scales is used, so there is no place where such sets could hurt.
**6.3 Numerical search (evidence only; `audit_code_A/gain_search.py`).** For given frequencies I maximized the gain over the coefficients and over G (|G| = x) by an alternating method, for one cluster, 2–6 clusters at several spacings, arithmetic progressions,
squares, lacunary and log-uniform sequences, sums of subsets, a cluster with lacunary outliers, random sets. *Results,* log(gain)/(n−1), against L(x) = log((1+√x)/(1−√x)). x = 0.1, L = 0.655, n = 8, 16, 24: one cluster (G at the end) 0.404, 0.515, 0.560; the best other type 0.251 (cluster with outliers), 0.433, 0.524 (two clusters at distance 30, comparable
to n, so nearly one cluster). x = 0.03, L = 0.350, n = 8, 16, 24, 32: one cluster 0.134, 0.216, 0.256, 0.281; the best other type 0.081, 0.176, 0.239, 0.267 (same types). Families with structure at many scales (lacunary, squares, log-uniform, sums of subsets, progressions
with step 7 or 40) stay far below; the smallest values lie between 0.004 and 0.043. No type exceeded L(x), and no type beat the single cluster. This says nothing about n → ∞, but there is no sign of a second mechanism.
*Hill climbing over the frequencies* (`audit_code_A/freq_climb.py`, x = 0.1, logarithm of the best gain): n = 5: tight cluster 1.204, best climbs 1.209/0.631/0.532 for frequencies in a window of length 15/60/200, and the best one contracts to a cluster of width 2.5;
n = 7: 2.208 against 2.101/1.479/0.695. Spread-out frequencies do not help.
**6.4 Combinatorial part.** `audit_code_A/check_level_choice.py` tests Lemma 5 and the induction H_b ≤ y_b/4 with the literal index conventions of the text on random and structured sequences (z_j, M_j, λ_j) with arbitrary parameters.
No violation: 37614 paths, H_b ≤ y_b/4 always; the measured sizes of the three exceptional sets are at most 0.45, 0.41, 0.02 times the bounds of the proof.

## 7. Quoted theorems
- **(N), Nazarov 1993/94, Theorem 1.5.** The text quoted verbatim in this project from the archived English file of the paper (`targets/zygmund-exponent/constructor_B.md`, Section 0) is: p(t) = Σ_{k≤n}c_ke^{iλ_kt}, c_k ∈ ℂ, λ_1 < … < λ_n ∈ ℝ,
 E a measurable subset of I = [−½,½]: sup_I|p| ≤ (316/μ(E))^{n−1}sup_E|p|. So: complex coefficients, real frequencies, arbitrary measurable sets, exponent (number of terms) − 1, for every interval by a linear substitution. This is what is used,
 with "at most m terms" (monotone in m because A|J|/|E| ≥ 1). The original could not be opened today (the web archive refused access). I compared with three texts opened today: Friedland–Yomdin, arXiv:1107.0039, Theorem 1.1;
 C. Marx, summary of Nazarov's paper, Theorem 1; Friedland, arXiv:2606.24823, Corollary 1.3 (a new complete proof). All three state it for complex exponents with the factor e^{|I|max|Re λ|}, measurable (Borel) sets and the exponent
 (number of terms) − 1. Only the existence of some absolute A is used.
- **(H), Halász 1983, Theorem 1.** An earlier audit of this project (22 December, `targets/turan-small-sets-3/audit_hostile_A.md`) read the page image (p. 259): the statement agrees with the quotation. I could not open the original. It does not matter: Lemma H′ of Section 5.5
 is a complete substitute. (R. Zhang, arXiv:2607.10501v2, Theorem 1.1, |g(1+δ)| ≤ Ck·e^{4k√δ}‖g‖_{L²[−1,1]} for real frequencies, would do as well.) In P8 it is applied to g with imaginary exponents, 0 < a ≤ 8r ≤ 1: hypotheses satisfied.
- **(Ni), Erdélyi.** Opened: arXiv:1602.02315, Theorem 2.3: ‖f‖_{[0,1]} ≤ (πn/2)‖f‖_{L²[0,1]} for all f ∈ T_n, where T_n is the set of Σ_{j≤n}a_je^{iλ_jt}, a_j ∈ ℂ, λ_1 < … < λ_n real. Quoted correctly; also replaceable (Lemma Ni′).
- *Standard facts used without citation:* log|g| ≤ Poisson integral for bounded holomorphic g in a half plane (proved in the text by log max(|g|,ε)); 5r-covering lemma; weak type (1,1) on the line. Correct.

## 8. Does it answer the question of the sheet? Novelty and credit
**(1) The question.** Nazarov's problem 6 asks for a function B(x) → 0 (x → 0) such that for every linear combination P of n arbitrary purely imaginary exponentials and every measurable E ⊂ I of very small measure
max_{I∖E}|P| ≥ e^{−B(|E|)n+o(n)}max_I|P|. Theorem 2 is exactly this, for all complex coefficients, all real frequencies and all measurable E, with o(n) uniform in P and E. With Section 5.4 the term o(n) disappears. So the question is answered: YES.
Corollary 3 (3⁺) also answers remark (i) at the end of the 1995 preprint, in L^q for all 0 < q < ∞, with an unspecified (weak) rate. *Still open:* the order of the best B (between 2√x and C(log log(1/x)/log(1/x))^{1/2}); the linear order for sets in the middle in this
generality is known only for E ⊂ [2/5,3/5] (item (vii) of the sheet); complex exponents; the best constant A (N129).
**(2) Novelty and credit.** Search of 29 December 2026 (web search and arXiv, terms: Turán–Nazarov, Turán lemma + small measure, Remez + exponential sums, Fourier-sparse + outliers/extrapolation, sharp constant): no result with B(0+) = 0 for general measurable sets. Nearest: Friedland,
arXiv:2606.24823 (new proof of (N), constant C); Zhang, arXiv:2607.10501 (interval at the end; its introduction says that the Turán–Nazarov bound loses exactly the regime of nearly full measure); Yu–Huang, arXiv:2607.17505 (sets of fractional dimension);
Nazarov 2000 (circle, B = Ax); Halász 1983 (interval). The theorem appears to be new. Credit: question, (N) and the periodic theorem to Nazarov; the ends of I to Halász; de la Vallée-Poussin and sinc-product filters, area means of log|f| and
the 5r-covering are standard. New are the persistence of level sets with one fixed quantile, the filters with decay adapted to the jump, and the counting of critical levels.

**Suggested final statement (with the additions of Sections 5.4 and 5.5, which need their own check).** *There is an absolute constant C such that for all n ≥ 1, all P(t) = Σ_{k≤n}c_ke^{iρ_kt} with c_k ∈ ℂ, ρ_k ∈ ℝ, and all measurable E ⊂ [0,1] with 0 < |E| ≤ 1/10:
sup_I|P| ≤ exp(C(log log(1/|E|)/log(1/|E|))^{1/2}·n)·sup_{I∖E}|P|. For every q ∈ (0,∞) the same holds for the L^q norms with a function B_q(|E|), B_q(0+) = 0, for |E| < 1/2.*

## 9. What was not checked
- The originals of Nazarov 1993 and Halász 1983 (not reachable today; see Section 7 for the substitutes). - The section "Ideas tested" and `code_A/cascade.py` of the constructor (motivation only, not used in the proof).
- The optimality of any rate. - The additions in Sections 5.4 and 5.5 have been checked by me only.
