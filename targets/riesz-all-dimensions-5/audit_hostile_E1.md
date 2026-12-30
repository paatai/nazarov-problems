Curated by Paata Ivanisvili

# N041/N045/N050, Theorem E1 and Lemma P (constructor E): hostile audit

Target: `n050_E1_audit_version.md`, Section 1 only, md5 e14ab9ae779d5750901c5206e248fa5d. Started: Wed 30 December 2026, 04:56 PT. No other report on this target was opened. "Lemma P" is called Lemma 1 (asymptotic positivity) in the text.

STATUS: FINAL, 05:00 PT, 30 December 2026. Verdict: VALID (seven small fixes, none changes a statement).

## 1. Verdicts

| Item | Verdict |
|---|---|
| **Theorem E1**, s not an integer, a → 0 and a → 2 | **VALID** (no gap; small fixes in Section 4) |
| **Theorem E1**, s an integer (limit laws are flat) | **VALID**; one line on (S2) for limits is missing (Fix 1) |
| **Lemma P** (= Lemma 1), rate ((1+log K)/K)^{1/2}, C = C(s,d) | **VALID** |
| Lemma 2, Lemma 3 | VALID |
| Riesz case a = 1 | not claimed, and not reached by this method |

Order of the constants: s, d, Λ → C(s,d), η(b) → a_j. The number a_0 comes from compactness and is not explicit; that is correct as stated.

## 2. Step table

| Step | What I checked | Result |
|---|---|---|
| (1.1), (1.2), A_r = −r∇²D_r | derived again and tested (`check.py`, errors 10^{−8}) | correct |
| Lemma 1, lattice | joint law of all Q_k is invariant under translations; (S2) for functions of (ν,Q) | correct |
| E_k | self-adjoint by (S2), since ν(Q_k(0)) and "y ∈ Q_k(0)" are symmetric in the two base points; E_jE_k = E_k for j ≤ k by nesting | correct |
| (i) | E[gF] = E[hE_{k−m}F]; \|∇A_r\| ≤ CΛr^{−1/2} | correct |
| (ii) | identity for f²; (f−f')² ≤ \|f²−f'²\|; the odd part vanishes by (S2), kernel even | correct |
| (iii) | ∫ψ(x)ψ(x−y)dx = (1/r)(πr/2)^{d/2}(1−(y·e)²/r)e^{−\|y\|²/2r}; Φ, n covariant; ∫M(x−y)dν(y) = n(x); result E∫MΦ²/n ≥ 0 | correct |
| (iv) | P(y ∉ Q_{k+m}(0)) ≤ C\|y\|2^{−k−m} for fixed y, Q independent of ν; Σ_k‖(E_{k−m}−E_{k+m})h‖² ≤ 2m; Cauchy–Schwarz; m = 1+[log₂K] | correct |
| Lemma 2 | both cases are averages over K consecutive scales; summation by parts; Σ_K4^{−Kb/2}(K log K)^{1/2} ~ b^{−3/2}(log(2/b))^{1/2} | correct |
| Lemma 3 | w continuous; (S1) at the random start; first (last) scale with w ≤ t | correct |

| Step (continued) | What I checked | Result |
|---|---|---|
| 1.1(a),(b),(c) | g(ν,A_j,W_j) is a Borel function of ν, so Lemma 2 applies for each j; tr A_j = (d−s)W_j−a_j(W_j−D_1); {W < t} is open, D_1 continuous and bounded | correct |
| 1.1(d) | Fubini for both parts of ⟨R_aν,φ⟩ (a < 2 near the diagonal, a > 0 at infinity); V_r = −r∇D_r, so DV_r = A_r, \|D²V_r\| ≤ CΛr^{−1/2}; parts r ≤ 1 and r ≥ 1; C' independent of a ≤ 1; the map (ν,A) ↦ A∫xφdν is continuous although φ depends on ν | correct |
| 1.1(e) | W dim ker A ≤ tr(WI−A) = sW; covering argument if dim V < s; typical points | correct (Fix 1) |
| 1.2(a) | convergence at infinity needs a > 1; R(φ) = c(ν)∫φdν; c(ν^l) = l^{a−1}c(ν) (tested); a finite random number with the law of l^{a−1}\|c\| for all l is 0 | correct |
| 1.2(b) | ∫_1^∞r^{(1−a)/2}dr/r ≤ 4 and ∫_0^1r^{(3−a)/2}dr/r ≤ 2 for 3/2 ≤ a < 2; for x outside of supp X the error is O(\|x−y\|³), too; r^{1−a/2} = r^{b/2}; tr T_j = sW_j+b_j(D_1−W_j) | correct |
| 1.2(c) | (S2) for the signed integrand; translation covariance; h_j is a Borel function of ν with values in [0,C_φΛ]; T_j(ν^l,x) = l^{−b}(T_j(ν,lx)+O(Λb\|log l\|)); splitting ν = ν_1+ν_2 | correct (Fixes 1, 4) |
| 1.2(d) | DX = χI+(q/r)χ'n⊗n; sign; d/dr of r^{−s}∫χdω; a monotone Θ_0(r) whose law does not depend on r is constant; T ≤ WI and x·Tx = W\|x\|² give Tx = Wx; change of the base point; W dim L ≤ tr T | correct |
| 1.2(e) | ω ≠ 0 if ν ≠ 0, because W > 0 ν-almost everywhere; then as in 1.1(e) | correct |

## 3. The points named in the task

**3-1. Principal values; the limits a → 0 and a → 2.** No principal value is needed. In ⟨R_aν,φ⟩ the integrand is ≤ L|x−y|^{2−s−a} near the diagonal and ≤ C|x||y|^{−s−a} at infinity, so the integrals converge absolutely, with the bounds CΛ/(2−a) and CΛ/a. These two factors are the reason why the method works: after multiplication by a/2 only the far scales survive for a → 0 (a mean over 0 < log r ≲ 1/a), and after multiplication by (2−a)/2 only the near scales survive for a → 2. All other parts are O(a), O(2−a), with constants independent of a. At a = 1 both weights live on a bounded number of scales, and Lemma P says nothing.

**3-2. Exchange of expectation and limits.** D_1, W_j, A_j, T_j are ≤ CΛ and h_j ≤ C_φΛ. All functionals that are used are bounded and continuous on compact metrizable spaces: N_Λ, N_Λ × a ball, and the triples (ν,τ,ω). So convergence in law is enough, and uniform integrability is no question. (S3) passes to the limit, because D_1 is bounded and continuous (the Gaussian tail beyond |y| > ρ is ≤ CΛe^{−ρ²/4}). (S2) is used for fixed j with Borel functions, and in the limit; the second use needs Fix 1. The only real danger is that mass sits where W_j → 0: there the limit equations are empty. Lemma 3 excludes this: this part of E D_1 is ≤ t for every t > 0.

**3-3. Integer s.** The limit measure is f H^s on an s-plane that contains 0, f ≤ CΛ. By (S2), 0 is almost surely a Lebesgue point of f if ν ≠ 0. So ν^l → f(0)H^s|_V almost surely for l → 0, and ν^l has the law of ν by (S1). This identifies the law of ν (not ν itself), as claimed. The constant c = f(0) and V may be random; c = 0 is possible with positive probability.

**3-4. Lemma P.** Short form of the argument: if f is a function of the base point, then E∫ff'k dν(y) ≥ 0 for the positive definite kernel k(y) = (1−(y·e)²/r)e^{−|y|²/2r}; for a finite measure, with the base point chosen by mass, this is just positive definiteness, and the factor M/n in the text replaces the normalization. The function h can disturb this only at scales where E_{k−m}h ≠ E_{k+m}h, and the sum of the squares of these differences over all k is ≤ 2m. This gives the error C Λ(2^{−m}+(2m/K)^{1/2}), and m ~ log K. The constant depends on s, d only (integrals of (1+|y|³r^{−3/2})r^{−s/2}e^{−|y|²/2r} against ν are ≤ CΛ). (S1) is not used, and h may depend on all scales. For Theorem E1 any bound o(1), uniform in h and P, would be enough.

## 4. Fixes (numbered; none changes a statement or a constant)

**Fix 1 (small, needed for 1.1(e) and 1.2(c)): (S2) is closed.** *Add after the definition of a stationary law:*
> If P_j → P weakly and all P_j satisfy (S2), then P satisfies (S2). For continuous h on N_Λ × R^d with compact support in y the maps ν ↦ ∫h(ν,y)dν(y) and ν ↦ ∫h(ν−y,−y)dν(y) are bounded and continuous, because N_Λ is compact and (ν,y) ↦ ν−y is continuous. So both sides of (S2) agree for such h; as they are σ-finite measures of h on N_Λ × R^d, they agree for all Borel h ≥ 0. (S1) passes to the limit, because ν ↦ ν^l is continuous. The same holds for the triples (ν,τ,ω), since T_j(ν−y,x) = T_j(ν,x+y) and W_j(ν−y,x) = W_j(ν,x+y).

**Fix 2 (cosmetic): definition of ⟨R_aν,φ⟩.** B_R must be the **closed** ball. If ν has mass on the sphere |y| = R, this mass is lost with an open ball and |y| > R, and the value depends on R.

**Fix 3 (cosmetic): signed functions in (S2).** *Add:* "(S2) is also used for signed Borel h with E∫|h(ν,y)|dν(y) < ∞." In Lemma 1(iii) this holds, since |Φ| ≤ C_rn gives ∫|h_1|dν(y) ≤ C_r∫|ψ|n dx ≤ C_r'Λ.

**Fix 4 (cosmetic): 1.2(c), last item.** *Add:* "For fixed t pass to a further subsequence such that (ν,ν_1,ν_2,ω) converges in law; the law of (ν,ω) is the same. The bound for ν_2 passes to the limit by lower semicontinuity."

**Fix 5 (cosmetic): Fubini.** In 1.1(d) and 1.2(b) *add* "by absolute convergence, since ∫_0^∞r^{−(s+a)/2}|z|e^{−|z|²/2r}dr/r = c_a|z|^{1−s−a}, and |k_r(x−y)−k_r(−y)| ≤ C|x|r^{−s/2}e^{−c|y|²/r} for |y| > 2|x|, k_r(z) = r^{−s/2}ze^{−|z|²/2r}."

**Fix 6 (cosmetic): Lemmas 1 and 2.** "0 is almost surely an interior point of Q_k(0), so ν(Q_k(0)) > 0." In Lemma 2 take r_0 = q/4 in the first case and r_0 = q4^{−K−1} in the second.

**Fix 7 (credit).** Laws with (S1), (S2) are the statistically self-similar random measures of U. Zähle; (S2) characterizes Palm distributions (Mecke). Tangent measure distributions have both properties at almost every point (Mörters–Preiss, Math. Ann. 1998). This should be cited.

## 5. Tests

`n050_E1_audit_code/check.py`: A_r = −r∇²D_r, (1.1), (1.2) and the scaling of c(ν) hold up to rounding (d = 3, s = 1.4). Lemma P for four cascades with very unequal masses (light part 0.2 to 0.02), base point chosen by mass, and the **worst** h (indicator of a negative mean): the mean over K scales is ≥ −0.0004, that is ≥ −0.0006 Λ((1+log K)/K)^{1/2}. Consistency: a flat measure on V has A_r = D(I−P_V), T = W P_V, so both limit equations hold, with equality in dim V ≤ s.

## 6. N041, N045, N050; novelty; not checked

(1) **The theorem does not answer any of the three questions**, and the text does not claim it. The questions concern a = 1 and one given measure; the theorem concerns a near 0 or 2 and random measures. There is also no direct application to bounded operators: for μ_t = t^{−s}μ(x+t·) the operator with the kernel K_a has in L²(μ_t) the norm t^{a−1} times the norm in L²(μ). So for a ≠ 1 boundedness forces the limit operators to be 0 (t → 0 if a > 1, t → ∞ if a < 1), which is much more than "reflectionless". E1 is a model result: near the end points no comparison of ball masses is needed. What can be useful for a = 1 is Lemma P (any function h, no lower density) and Lemma 3 (small densities do no harm). The status of the three sheets does not change.

(2) **Novelty.** Known for a = 1: no non-trivial reflectionless measures for 0 < s < 1 (Prat–Tolsa 2015) and for d−1 < s < d (Jaye–Nazarov, arXiv 1309.6661). A short search (30 December 2026) found nothing on reflectionless laws for the kernels K_a, a ≠ 1, or for statistically self-similar random measures. Credit for the setting: Fix 7.

(3) **Not checked:** Section 0 and the Remarks 1 to 3 of the text (Remark 3, the size of a_0, is only a sketch and is not used).
