# Hostile audit (with literature duty) — target `bellman-bump` (N022 / P087-Q3)

Role: hostile auditor with literature duty (protocol `targets/ROLES.md`). Date: 2026-12-07.
Audited versions: `constructor_A.md` v2 (Theorem A, Lemma 1.1, §3 dyadic configuration, Proposition C, Theorem B,
§6, Propositions D, E), `NOTE.md` (interpretation (W), claims ledger C1–C9), `code_A/chain_check.py`,
`code_A/cycle_check.py`. Source: arXiv:1306.2653 v4 (NRV), TeX `data/src/P087/main.tex`; for B_1 also the TeX of
arXiv:1202.2406 (NRTV, J. Anal. Math. 121 (2013)), read in /tmp, not stored in the repository.
Audit code (independent of `code_A/`): `code_audit/audit_chain.py`, `code_audit/audit_cycle.py`,
`code_audit/audit_propD_B2.py`, `code_audit/audit_propC_B1.py`. `AUDIT.md` was deliberately not read.

## 1. Summary

* **Theorem A is correct.** I re-derived every step by hand and checked the chain in exact arithmetic, including
  an LP that uses only the inequalities the proof invokes. It shows that no function satisfies the weak form (W)
  of (27) for any δ, P, c > 0 and 0 ⩽ δ_1 < 2c.
* **Theorem A answers P087-Q3 as posed: no.** The range δ_1 < 2c contains the whole range δ_1 < c in which (27)
  can be used in the proof of Theorem 6.1. That is the only use the authors make of (27), and it is what "for
  sufficiently small δ_1" means there.
* **Lemma 1.1 has a minor gap.** Lemma 1.1 passes from smooth (27) to (W). It asserts that all segments used lie,
  apart from their endpoints, in int Ω̂. This is false for one segment: the (d)-segment of the last charged step
  lies entirely in the face A = 0. Several compared points (D_{mk}, and the tops of the (c)-legs) lie on the face
  A = 1.
  * Under the lemma's own hypothesis B ∈ C(Ω̂), one sentence closes the gap (Fix A1′).
  * An interior (θ-perturbed) chain removes every boundary issue and covers B ∈ C²(int Ω̂) with no boundary
    regularity (Fix A1, verified exactly).
* **Proposition C (any threshold K ⩾ 1 works in Theorem 6.1): the reading of the paper is right, but B_1 is wrong
  as written.** The function B_1 = M(C_0N − N∫_0^{N/A}ds/(sΨ)) on A ∈ [0,1] tends to −∞ as A → 0, because Ψ is
  decreasing, so ∫^∞ ds/(sΨ(s)) = ∞. This defect is copied from §8 of the paper (TeX l. 1043). That section
  mis-transcribes the NRTV function, which is evaluated at A + 1 ∈ [1, 2]. The NRTV form repairs the proof with
  explicit constants (Fix C1).
* **Theorem B is correct as stated (for (W)_K).** The relations, memberships, cycle inequality, iteration and the
  limit 3K/(K+½)² were all re-derived by hand. The Γ formula was checked symbolically, and the limit with
  high-precision numerics.
* **Proposition D** is correct except for its Hessian criterion, which omits the case F_s = 0 (Fix D1).
* **Proposition E** is correct.
* **Literature: NEW AS FAR AS WE CAN TELL.** NRV was never published beyond arXiv. Its 7 citing works and the later
  papers of the authors and of the bump community never treat (27) or its nonexistence. The conjecture itself is
  open in the refereed literature (Lerner 2022: "still open"). It is claimed by an unrefereed 2026 preprint, whose
  method is unrelated to (27).
* **Caveats that any write-up must state.**
  * (i) By Proposition C, the Bellman route of §9 is not refuted: (27)_K for K > 1 + √3/2 with ρ_K ⩽ δ_1/c < 1 is
    open (C9).
  * (ii) The authors' stronger "almost" statement (Theorem 9.1 without hypothesis (31)) is not settled (C5).
  * (iii) δ_1 ⩾ 2c is open (C4). It is irrelevant for the application.

## 2. FINAL VERDICT per claim

| claim (constructor_A / NOTE) | verdict | fixes |
|---|---|---|
| Theorem A as stated (no B on Ω̂ with (a),(c),(d),(e) of (W); δ_1 < 2c) — A1 first half, C1 | **VALID** | none |
| A1 second half: "hence no smooth (or locally concave, continuous) function satisfies (27)", via Lemma 1.1 | **VALID WITH FIXES** | Fix A1 (interior chain, recommended) or Fix A1′ (one sentence in Lemma 1.1) |
| A1 third sentence: "the answer to P087-Q3 is no in the range δ_1 < c" | **VALID** (given A1 second half) | wording caveat W1 (§5) |
| A2 ((b) not used; only finitely many instances of (a),(c),(d),(e)) | **VALID** | none |
| A3 / §3 dyadic configuration (L_J = u_Jv_J = s on charged J, Σ a_J\|J\|u_JL_J = s(n(1−2^{−m})+1)) | **VALID** | none |
| A4 / C7 Proposition C (threshold freedom K ⩾ 1) | **VALID WITH FIXES** | Fix C1 (correct B_1), Fix C2 (wording "verbatim") |
| A5 / C8 Theorem B (no (W)_K solution for δ_1 < 3Kc/(K+½)²) | **VALID** | optional Fix B1 (only for a smooth/interior reading of (27)_K) |
| §6 necessary condition and Lemma 6.1 | **VALID** | none |
| A6 / C9 (heuristic limits of satellite cycles) | not a claim (tagged heuristic/open); tags are correct | — |
| A7 / C2 Proposition D (scaling reduction B* = uF(uv,L,A)) | **VALID WITH FIXES** (minor) | Fix D1 (F_s = 0 case of the Hessian criterion) |
| A8 / C3 Proposition E (no B = Cu − h(L,A)/v) | **VALID** | none |
| NOTE §2 interpretation (W) and "(smooth (27)) ⟹ (W)" | **VALID WITH FIXES** | Fix N1 (wording, refers to Fix A1/A1′) |
| Novelty of Theorems A, B and Propositions C–E | **NEW AS FAR AS WE CAN TELL** | — |

## 3. Detailed checks

### 3.1 Interpretation (W) versus the source

*Source.*
* §9 (TeX l. 1049–1079) matches NOTE §1 word for word.
* The display `hypoB` is (27), with Ω̂ = {0⩽A⩽1; u,v,L⩾0; uv⩽δ; L⩽P√(uv)}.
* The derivative condition on B'_L is required "for sufficiently small δ_1 in the whole of Ω̂".
* Remark 5 reads "we are inconclusive whether B as in (27) exists. We 'almost' prove below that it does not exist".
* Theorem 9.1 (l. 1093–1109) concerns a different function. It is defined only on Ω = {uv ⩽ L ⩽ P√(uv), uv ⩽ 1}.
  It satisfies (28) 0 ⩽ B ⩽ u, (29) B'_A ⩾ cuL and (30) −d²B ⩾ 0, plus the extra hypothesis (31) that
  B_0 = sup_L B is concave on Ω_0. Conditions (b) and (d) are not assumed.
* The (b)/(d) lines in the theorem's display are commented out in the TeX.

*Each element of (W).*
* **(a), (b).** These are literal.
* **(c).** "B'_A ⩾ cuL when P√(uv) ⩾ L ⩾ uv" is a closed condition. The region does not involve A, so the
  integrated form "A ↦ B − cuLA nondecreasing" follows from the pointwise form on every A-segment.
  * If one insists on the open region L > uv, then L = uv follows by continuity of B'_A in int Ω̂.
  * This continuity argument is in Lemma 1.1, and it is all that Fix A1 needs.
* **(d).** For u, v > 0, uvB'_L ⩾ −δ_1uL is equivalent to (B + δ_1L²/(2v))'_L ⩾ 0. This holds "in the whole of Ω̂",
  including L < uv, so it is literal.
* **(e).** Ω̂ is not convex: (2√δ, √δ/2) and (√δ/2, 2√δ) both have uv = δ, while their midpoint has uv = 25δ/16.
  So "−d²B ⩾ 0" can only mean local concavity, and (e) (concavity on every segment contained in Ω̂) is the natural
  weakest reading. Any stronger reading implies (e), for example concavity of an extension to the convex hull.

*Boundary.* This is the one place where NOTE/Lemma 1.1 overclaim.
* Lemma 1.1 assumes B ∈ C(Ω̂) ∩ C²(int Ω̂) and (27) in int Ω̂.
* Its last sentence says: "All segments used in §2 have relative interior in int Ω̂". This is false for the
  (d)-segment of the last charged step j = M. With a_M = 1 that segment is {(2^M, s2^{−M}, L, 0): 0 ⩽ L ⩽ s},
  which lies in the face A = 0.
* Several compared points lie on the boundary and enter only as endpoints of legs or segments:
  * D_{mk} at A = 1, and with them the tops of the (c)-legs;
  * D̄_M = H and Y_M at A = 0;
  * R_j and H at u = 0 or L = 0.
* My exact check lists them (`audit_chain.py`, "boundary points compared").
* Under the lemma's hypothesis B ∈ C(Ω̂), the only real gap is the face-A = 0 segment. Apply (d) on the parallel
  interior segments at A = A′ ∈ (0,1) and let A′ ↓ 0 (Fix A1′).
* The interior chain of Fix A1 avoids the boundary completely. It also handles readings in which B is only defined
  or regular in int Ω̂.
* Verdict on the interpretation: (W) (restricted to the finitely many instances used) follows from every reasonable
  reading of (27), once Fix A1 or A1′ is added.

*What the authors' intended use needs.* Proof of Theorem 6.1, TeX l. 841–934:
* The Taylor step gives B(x_I) − ½(B(x_{I+}) + B(x_{I−})) ⩾ a_I(B'_A + uvB'_L)(x_I).
  * Above the threshold, the bound "by the property of B_2" becomes (c − δ_1)a_Iu_IL_I under (27).
  * Below it, (b) and (d) give ⩾ −δ_1a_Iu_IL_I, and this is paid for by the B_1-term through the bump. After
    rescaling v ↦ tv the bump constant can be made as small as needed.
* So (27) is usable exactly when δ_1 < c. This is how "sufficiently small δ_1" must be read.
* Theorem A excludes δ_1 < 2c ⊃ [0, c). Hence **Theorem A answers P087-Q3 as posed (negatively)**.

*Comparison with Remark 5, the "almost proof" and (31).*
* Theorem 9.1 is the authors' stronger target: no (b), no (d), and B undefined for L < uv. The non-convexity
  obstacle (Remark 6) is what forces them to pass to B_0 = sup_L B and to assume (31).
* Theorem A never takes a supremum in L. Instead it uses (d) to move inside the fibre L < uv, at the midpoints D̄_j,
  which do not lie in Ω.
* Hence Theorem A neither uses nor settles Theorem 9.1 without (31). The constructor says so correctly (Remark (5)
  of §2; ledger C5 open).
* The authors' remark that their argument would show "the set of functions having properties (27) is empty" is
  consistent with Theorem A. Theorem A proves that emptiness for (27) directly.

*Robustness remark (verified, not needed for the verdicts).*
* What the proof of Theorem 6.1 actually uses is the combined inequality ∂_eB := B'_A + uvB'_L ⩾ c′uL at Bellman
  points of the gain region {uv ⩽ L ⩽ P√(uv)} (c′ = c − δ_1). Here e(x) = (0,0,uv,1).
* Suppose B satisfies (a) and (e), and the left derivative along e satisfies this inequality at the points
  D_{mk} = (2^{mk}, s2^{−mk}, s, 1). That holds, for example, for B ∈ C¹ up to the face A = 1.
* Since D̄_j = D_j − a_je(D_j), concavity along e gives B(D_j) − B(D̄_j) ⩾ a_jc′2^js.
* Telescoping exactly as in Step 4 gives B(D_0) ⩾ c′s(n(1−2^{−m})+1) → ∞, with no condition on δ_1 at all.
* So with threshold K = 1, no function can serve the scheme of Theorem 6.1, whichever way (27) is read. Only the
  range c ⩽ δ_1 < 2c needs the two-leg argument of Step 3.

### 3.2 Theorem A, line by line

*Constants.*
* Choose m ⩾ 1 with δ_1(1+2^{−m}) < 2c. It exists iff δ_1 < 2c.
* Put κ = (1−2^{−m})(c − δ_1(1+2^{−m})/2) > 0.
* Take 0 < s < min(8δ/9, P²) and (n+1)κs > 1, and set M = mn.
* No lower bound on P and no smallness of δ is used. Correct.

*Step 1 (membership).*
* D_j: uv = s ⩽ δ; L = 2^{j−j*}s ⩽ s ⩽ P√s because s ⩽ P²; A = 2^{j−j*} ∈ (0,1]. The point D̄_j has L = (1−a_j)s
  and A = 1−a_j, which also satisfy these bounds.
* R_j, H: L = 0 and uv ∈ {0, s}.
* Segment Z_j(t) = (1−t)R_j + tD_{j+1}:
  * u = t2^{j+1} and v = s2^{−j}(3−2t)/2, so uv = ts(3−2t), with maximum 9s/8 at t = 3/4.
    `audit_chain.py` checks this as an exact polynomial identity (sympy) and finds max uv/s = 9/8.
  * L² ⩽ t²s² < P²ts ⩽ P²uv for t ∈ (0,1], because 3−2t ⩾ 1. Exact check: (P²uv − L²)/t > 0 on [0,1].
  * For t ∈ (0,1): u, v, L > 0 and A ∈ (0,1). So the open segment lies in int Ω̂, and the closed one in Ω̂.
* Correct.

*Step 2 (midpoint relations).*
* u-coordinate: ½·2^{j+1} = 2^j.
* v-coordinate: ½(s2^{−j−1} + (3/2)s2^{−j}) = s2^{−j}.
* L and A for m ∤ j: (j+1)* = j* gives the coordinates of D_j.
* L and A for j = mk: (j+1)* = j+m gives 2^{−m}s and 2^{−m}, i.e. (1−a_j)s and 1−a_j for a_j = 1−2^{−m}.
* D̄_M = H holds because a_M = 1.
* All relations were checked in exact rational arithmetic. Correct.

*Step 3 (charged step).* Here u = 2^j and v = s2^{−j}.
* (d) on the L-leg at A = 1−a, from (1−a)s to s, gives ⩾ −δ_1(s² − (1−a)²s²)/(2v) = −δ_1·2^js·a(2−a)/2.
* (c) on the A-leg [1−a, 1] at (u,v,L) = (2^j, s2^{−j}, s), where L = s = uv (gain region, closed), gives
  ⩾ c·2^js·a.
* Sum: 2^jsa(c − δ_1(2−a)/2). For a = 1−2^{−m} this is 2^jsκ.
* For a = 1 the sum is 2^Ms(c−δ_1/2), and c − δ_1/2 ⩾ κ: indeed κ = c − δ_1/2 − 2^{−m}(c − 2^{−m}δ_1/2), and
  c − 2^{−m}δ_1/2 > 0.
* The penalty factor (2−a)/2 → ½ as a → 1 is exactly why the threshold is 2c. Correct.

*Step 4 (telescoping).*
* With T_j = 2^{−j}B(D_j), concavity on [R_j, D_{j+1}] and B(R_j) ⩾ 0 give B(midpoint) ⩾ ½B(D_{j+1}), i.e.
  2^{−j}B(midpoint) ⩾ T_{j+1}.
* Hence T_j ⩾ T_{j+1} for m ∤ j, and T_j ⩾ sκ + T_{j+1} for j = mk < M.
* T_M ⩾ s(c−δ_1/2) + 2^{−M}B(H) ⩾ sκ.
* There are n + 1 charges (k = 0,…,n), so B(D_0) = T_0 ⩾ (n+1)sκ > 1 = u(D_0). This contradicts (a).
* `audit_chain.py` computes the minimal B(D_0) allowed by exactly the inequalities used, by exact forward
  recursion. It equals nsκ + s(c − δ_1/2) ⩾ (n+1)sκ ("closed_form=True" for all cases).
* An independent LP (HiGHS) over the raw constraint list gives the same minimum, e.g. 0.0010903320 for
  m = 5, n = 3, δ_1 = 1.9c.

*Remarks (1)–(5) of §2.*
* (1)–(3) are correct. In particular (b) is never used, and the bound is quantitative: B ⩽ Ku fails for every K.
* (4) is correct: §7's B_2 gains only above L ⩾ uv/ε(1/(uv)) > uv.
  `audit_propD_B2.py` evaluates the paper's B_2 for ε(t) = t^{−γ}, γ ∈ {¼, ½}, at the charged steps:
  B_2(D_j) − B_2(D̄_j) < 0 (−2.4·10^{−4}, −5·10^{−7}), and the effective ratio δ_1/c of B_2 on L = uv, A = 1 is
  14 resp. 6, i.e. > 2. This is consistent with Theorem A.
* (5) is correct (see §3.1).

*§3 dyadic configuration (claim A3).*
* Averages: ∫_{[0,2^{−j}]} v = (3/4)sΣ_{i=j}^{M−1}4^{−i} + s4^{−M} = s4^{−j}, so v_{D_j} = s2^{−j}; and u_{D_j} = 2^j.
* L-value on a charged J = [0,2^{−mk}]: L_J = 2^{mk}Σ_{k′=k}^{n}a_{mk′}s2^{−mk′}
  = s[(1−2^{−m(n−k)}) + 2^{−m(n−k)}] = s. Likewise A_J = 1.
* So Σ_J a_J|J|u_JL_J = s(n(1−2^{−m})+1), while u(I_0) = 1.
* `chain_check.py` reproduces this: dynamics/domain ok = True and max uv/s = 9/8 for m ∈ {1,2,3,5}, n ∈ {3,10}.
* Its negative "telescoped lower bounds" for m ⩽ 3 are expected, since δ_1 = 1.9c needs m ⩾ 5. They are not an
  error.
* The configuration does **not** violate the bump hypothesis of the conjecture. ‖u‖_{L^Φ_{D_j}}⟨v⟩_{D_j} ≈ s(M−j)^{1+σ}
  for Φ = t log^{1+σ}t, which is unbounded when s ≈ 1/n and M = mn. This is consistent with Proposition C: B_1 pays
  for such points once K > 1.

*Fix A1 verified.* This is the interior chain specified in §5.
* All compared points are interior (the list of "boundary points compared" is empty).
* The exact minimum matches (n+1)sκ_θ.
* With m = 6, θ = 0.999, δ_1 = 1.9c and s = 0.01: κ_θ = 0.0336226, and n = 2975 gives exact minimal B(D_0) = 1.000607 > 1.

### 3.3 Proposition C versus the TeX

*The reading of the proof of Theorem 6.1 is right.*
* B's role in the proof: TeX l. 841–934 use only:
  * concavity along the dyadic segments and along [x − a e(x), x];
  * the pointwise derivative conditions at x_I;
  * 0 ⩽ B ⩽ u.
  Changing the threshold from uv to Kuv changes only where the case split is made.
* Case L_I < Ku_Iv_I: the B_1-gain dominates. By Cauchy–Schwarz and Lemma 2.1 (TeX l. 392),
  ∫N_I/Ψ(N_I) ⩾ u_I²/∫N_IΨ(N_I) ⩾ u_I·u_Iv_I/(C_ΦB_{u,v}) > u_IL_I/(KC_ΦB_{u,v}).
* The B_1-term carries the factor M = K, so the gain beats δ_1u_IL_I after rescaling v ↦ tv. That rescaling also
  gives u_Iv_I ⩽ δ/2, which keeps the dyadic segments in Ω̂ (NOTE §5: uv ⩽ max(u_−v_−, u_+v_+, 2u_mv_m)).
* Case L_I ⩾ Ku_Iv_I: (c)_K and (d) give (c − δ_1)u_IL_I.
* Lemma 6.4 (L_I ⩽ P_0√(u_Iv_I), P_0 = 400) needs u_Iv_I ⩽ 1, which holds after rescaling.
* The hypothesis P ⩾ P_0 is harmless. If B satisfies (27)_K on Ω̂(δ,P) with constants (c, δ_1), then
  B(u, v/t, L/t, A) satisfies (27)_K on Ω̂(tδ, P√t) with constants (c/t, δ_1/t). This preserves K and δ_1/c.
  (Remark only, not a required fix.)

*The defect: B_1 as written is not admissible.*
* The constructor takes B_1 = K(C_0N − N∫_0^{N/A}ds/(sΨ(s))) on Ω_1 = [0,1]². This is the paper's §8 formula
  (TeX l. 1043: "We present the function from [NRTV]", with upper limit N/A).
* By TeX l. 389, Ψ is decreasing and sΨ(s) is increasing.
* The upper limit N/A leaves the domain (0,1] of Ψ as soon as A < N. Any decreasing extension has Ψ ⩽ Ψ(1) on
  [1,∞), so ∫_1^{N/A}ds/(sΨ) ⩾ log(N/A)/Ψ(1) → ∞.
* Hence B_1(N,A) → −∞ as A → 0, for every C_0. "0 ⩽ B_1 ⩽ MC_0N" is false.
* This matters because the telescoping needs 𝓑 ⩾ 0 at the leaves, where A can be 0.
* Concrete instance (`audit_propC_B1.py`): with Ψ(s) = k_0(2 + log(1/s))^{3/2}, normalized so that
  ∫_0^1 ds/(sΨ(s)) = 1, and C_0 = 2, the value is B_1(1, 1.8·10^{−3}) = −0.576 < 0.
* NRTV (TeX of arXiv:1202.2406, §"An auxiliary function") define T(A,N) = N∫_0^{N/A}ds/(sΨ(s)) only for
  A ∈ [1,2]. They prove −∂_AT = N²/(A²φ(N/A)) ⩾ ¼N²/φ(N) with φ = sΨ increasing, and convexity of T. They use T at
  A = M + 1, M ∈ [0,1] (𝐮 = 2𝐰 − 𝐓(M+1, N)).
* So the paper's §8 dropped the shift by 1. Fix C1 restores it.
* With the corrected B_1 the proof of Proposition C goes through. The constants are 1/(4C_ΦB_{u,v}) in place of
  1/(C_ΦB_{u,v}) and 0 ⩽ 𝓑 ⩽ (1+2K)u_I.
* `audit_propC_B1.py` checks the corrected B_1 on a grid of [0,1]²:
  * N ⩽ B_1 ⩽ 2N;
  * (B_1)'_A ⩾ N/(4Ψ(N)), with minimum ratio 1.28;
  * the Hessian is negative semidefinite (max eigenvalue/scale 1.1·10^{−16}, i.e. 0 up to rounding; it is singular
    by 1-homogeneity in (A+1, N)).
* The same correction is needed, harmlessly, in the paper's own proof of Theorem 3.1.

*Consequence.* The constructor's reformulation is correct: the question behind P087-Q3 is whether (27)_K is
solvable for some K ⩾ 1 with δ_1 < c. Theorem A answers the literal case K = 1, and Theorem B covers
K ⩽ 1 + √3/2. Large K remains open (C9).

### 3.4 Theorem B: constants and the cycle

*Parameters.*
* q = (2−λ)(2−1/λ) ∈ (0,1] for λ ∈ (½,2), and 4^dq > 1.
* a_E = (K−1)(2^d−½)/(4^dq−1). The requirement a_E ⩽ ½ is part of the parameter choice. In the limit regime
  (q = t2^{−d}, t > 2(K−1), d large) it holds.
* α = ½ + a_E, a = (1−2^{−d}α)/2 ∈ [¼,½), κ = 2^{d+1}(2−λ).
* E_R has v = 2v_E − σ/κ ⩾ 0, because 4^{d+1}q ⩾ 1.

*Relations.*
* (R1): X̄ = ½(g_λX + Y_0).
* (R2): Y_i = ½(Y_{i+1} + O).
* (R3): Ē = ½(g_κX + E_R). This uses a_E·4^dq = (K−1)(2^d−½) + a_E, which is the definition of a_E. It gives
  L(Ē) = (K/2)σ.
* All three were verified by hand and exactly in `audit_cycle.py` for six parameter sets, three choices of
  (c, δ_1) each.

*Membership.*
* Products: uv ∈ {0, σ, 4^iqσ} ⩽ δ/2.
* L ⩽ P√(uv): for Y_i this is K²σ ⩽ P²q; for X and Ē it is implied.
* A-coordinates: A(Y_i) = 2^i·2^{−d}α ⩽ 1.
* Segments: the product along each segment is ⩽ 2s_E ⩽ δ. Exact sympy check: max uv/δ = 0.5000, or 0.5001 for
  K = 1, d = 2. The other constraints are convex.
* g_μ preserves everything.

*One cycle.*
* (i) The leg (d) followed by (c)_K at L = Kuv gives γ_1σ, with γ_1 = a(cK − δ_1(K − a/2)).
* (ii) The leg (d) at A = ½ followed by (b) up to A = α gives the penalty u_Eγ_2σ, where
  L_E − a_Es_E/2 = σ[(2^d(K−1)+α)/2 + K/4]. This uses (b) only here.
* (iii) Concavity on the three segments, with B ⩾ 0 at O and E_R.
* Chaining: B(X) ⩾ γ_1σ + ½B(g_λX) + ½·2^{−d}(½B(g_κX) − u_Eγ_2σ). Since ½·2^{−d}u_E = (2−λ)/2, this gives
  Γ = γ_1 − ((2−λ)/2)γ_2 and the weights λ/2 and κ2^{−d−2} = (2−λ)/2, which sum to 1.
* The formula for Γ agrees with the raw inequalities, and Γ − (caK − δ_1·Den) = 0 symbolically.

*Iteration.*
* Equivariance under g_μ gives β(μ) ⩾ Γσ + pβ(λμ) + (1−p)β(κμ) for all μ > 0.
* Rigorous form: if Γ > 0, induction on r gives β(μ) ⩾ rΓσ for all μ (base case β ⩾ 0, from (a)). This
  contradicts β(1) = B(X) ⩽ 1.

*Limit.*
* With q = t2^{−d} and λ ↑ 2: a → ½, a_E → (K−1)/t, (2−λ)/q → 2/3, and ((2−λ)/2)a_E·2^{d−1}(K−1) → (K−1)²/6.
* Hence ρ → (K/2)/((K−¼)/2 + (K−1)²/6) = 3K/(K² + K + ¼) = 3K/(K+½)², independently of t.
* mpmath check for d = 10, 20, 40, 80 agrees with the target to 8 digits: 1.3333333, 1.125, 1.0, 0.96, 0.59259259,
  0.27210884 for K = 1, 1.5, 1+√3/2, 2, 4, 10.
* `cycle_check.py` rerun: grid optimum equals 3K/(K+½)² to 4 digits for K ∈ [1,20].
* ρ_K ⩾ 1 ⟺ K² − 2K + ¼ ⩽ 0 ⟺ K ⩽ 1 + √3/2. Correct.

*Smooth reading (optional).* Theorem B is stated for (W)_K on the closed domain, so no fix is required. For a
smooth (27)_K that is only assumed in int Ω̂, the same boundary remark as for Theorem A applies: X and g_μX lie at
A = 1. Fix B1 handles it.

### 3.5 Propositions D, E and §6

*Proposition D.*
* T_λ preserves Ω̂, the gain region and segments.
* The checks (a)–(e) for B_λ are correct. For (d): B_λ + δ_1L²/(2v) = λ(B + δ_1L²/(2λv))∘T_λ, and λv is the new
  v-coordinate.
* An infimum preserves monotonicity after adding a λ-independent term. It also preserves concavity and 0 ⩽ B* ⩽ u.
* B* ≢ 0 is automatic from (c).
* B*_μ = B* gives B* = uF(uv,L,A).
* F and sF are concave on D: the slices {u = 1} and {v = v_0} are convex subsets of Ω̂.
* The identity d²B[w] = u(d²F[ŵ] + 2αg·ŵ − 2sα²F_s) was verified with a general symbolic 2-jet
  (`audit_propD_B2.py`: lhs − rhs = 0). The map w ↦ (α, ŵ) is bijective when u, v > 0.
* **Gap in the criterion.** Maximizing the quadratic form over α gives the stated condition only where F_s > 0.
  Where F_s = 0, the form 2αg·ŵ + d²F[ŵ] is ⩽ 0 for all α iff g·ŵ = 0 for all ŵ, i.e. F_L = F_A = 0, together with
  −d²F ⪰ 0.
* Counterexample to the "⟺" as stated: F = A satisfies "F_s ⩾ 0" with F_s ≡ 0, so the stated condition holds
  vacuously. But B = uA has d²B[w] = 2du·dA, which is indefinite.
* This is minor and does not affect any other claim (Fix D1). Under (c), F_A > 0 in the gain region, so a concave B
  has F_s > 0 there.

*Proposition E.* Each step checked:
* h(0,A) = 0, from (a) at u = 0.
* h ⩽ CL²/P², from (a) at uv = L²/P².
* h ⩾ 0, from concavity of −h/v in v.
* The segment (u,v_0,0,0)–(u,v_1,L,1) lies in Ω̂: (tL)² ⩽ t²P²uv_1 ⩽ P²u((1−t)v_0+tv_1). Convexity of
  t ↦ h(tL,t)/((1−t)v_0+tv_1) with value 0 at t = 0 gives h(tL,t) ⩽ t²h(L,1) as v_0 → 0.
* (c)_K at uv = L/K is admissible for L ⩽ min(P²/K, Kδ) and gives h(L,A_1) − h(L,A_2) ⩾ (c/K)L²(A_2−A_1).
* Bootstrap: κ ↦ κ + c/K, so h(L,1) ⩾ jcL²/K for all j. This contradicts h ⩽ CL²/P².
* Only (a), (c)_K and (e) are used. Correct.

*§6.*
* The tree inequality Σ|J|ℓ_J ⩽ u(x_root)|root| follows from the two-leg bound
  B(x) − B(x − a e(x)) ⩾ au[cL·1(L ⩾ Kuv) − δ_1(L − auv/2)], using (b) below the threshold, together with concavity
  and B ⩾ 0 at the leaves.
* Lemma 6.1 is immediate: L_J = |J|^{−1}Σa_{J′}u_{J′}v_{J′}|J′| ⩽ σA_J.
* The heuristics (A6/C9) are tagged as such and are not audited as claims.

### 3.6 Code reruns (2026-12-07)

* `code_A/chain_check.py`: output as reported in constructor_A §3. dynamics/domain ok = True and max uv/s = 1.125
  in all eight cases. Per-step gain is 3.46·10^{−4} for m = 6, δ_1 = 1.9c, with "n needed > 2890".
* `code_A/cycle_check.py`: relations exact = True for the four parameter sets, with ρ = 1.0436, 0.9309, 0.7180,
  1.2800. The best-ρ table agrees with 3K/(K+½)² to 4 digits for K ∈ [1,20].
* `code_audit/audit_chain.py`: constructor chain and Fix A1 chain, with all checks True and the LP equal to the
  exact recursion. Values are quoted in §3.2.
* `code_audit/audit_cycle.py`: six parameter sets, all exact checks OK, the symbolic Γ identity, and the mpmath
  limits. Values are quoted in §3.4.
* `code_audit/audit_propD_B2.py`: the Hessian identity and the B_2 sanity check.
* `code_audit/audit_propC_B1.py`: the failure of the §8 form of B_1 and the properties of the corrected B_1.

## 4. Literature

*Searches.* These were done 2026-12-06/07. Third-party sources were read in /tmp only.

1. **NRV itself.**
   * OpenAlex W1573396845 is of type preprint, with locations arXiv and a citeseer mirror only and cited_by_count 7.
   * arXiv:1306.2653 runs v1–v4; v4 is the last (January 2014) and has no journal-ref.
   * zbMATH Open has only the preprint record (id 900163577, source "Preprint, arXiv:1306.2653 [math.CA] (2013)").
   * No published version found.
2. **The 7 citing works** (OpenAlex `filter=cites:W1573396845`). All 7 sources were obtained from arXiv and searched
   for "1306.2653", "one-sided bump" and author names.
   * Treil–Volberg 2016 (Adv. Math., arXiv:1408.0385): they compare their entropy-bump result with NRV's
     theorem. "If one could eliminate the exponent 2 at α, then it would give the one-sided bump conjecture … at the
     moment we are inclined to think that this is essential."
   * Anderson–Cruz-Uribe–Moen 2015 (Publ. Mat., arXiv:1308.2026).
   * Lacey 2016 (Hokkaido Math. J. 45, arXiv:1310.3507): bibliography only.
   * Beznosova–Chung–Moraes–Pereyra 2017 (arXiv:1602.02084): quote NRV's Theorem 3.2.
   * Anderson 2015 (Proc. AMS, arXiv:1310.6236).
   * K. Li 2015 (J. Math. Anal. Appl., arXiv:1412.0483).
   * Slavíková 2016 (Proc. AMS, arXiv:1509.08958).
   * **None mentions §9, (27), or the existence or nonexistence of such a B.** All references are to NRV's main theorem.
3. **Neighbouring citation graphs.** About 85 works were scanned by title and abstract: citers of NRTV
   (arXiv:1202.2406), CURV (arXiv:1112.0676), Lacey 2016, Treil–Volberg 2016, Lerner 2022 and the 2026 preprint
   below. None treats (27) or a nonexistence statement for one-sided Bellman functions.
4. **Later work of the named authors.**
   * Volberg:
     * Treil–Volberg 2016, as above.
     * "A bump theorem for weighted embeddings and maximal operator: the Bellman function approach" (2017, book
       chapter). Not on arXiv; its OpenAlex reference list of 21 items does not contain NRV.
     * Vasyunin–Volberg, *The Bellman Function Technique in Harmonic Analysis* (Cambridge Studies in Advanced
       Mathematics 186, 2020). Not openly accessible; OpenAlex does not list it as citing NRV.
   * Reznikov: later work is in potential theory and energy problems.
   * Nazarov, Treil: nothing on (27) found.
   * Cruz-Uribe: Anderson–Cruz-Uribe–Moen 2015; Cruz-Uribe–Moen–Tran 2022 (commutators); Cruz-Uribe–Myyryläinen 2026
     (parabolic fractional maximal functions). None of them about (27).
   * Lerner: "On separated bump conditions for Calderón–Zygmund operators" (Proc. AMS 2022, arXiv:2008.05866);
     Lerner–Ombrosi–Rivera-Ríos 2021. Neither is about (27).
5. **Keyword searches.**
   * arXiv API:
     * `all:"one-sided bump"` → NRV and Treil–Volberg only.
     * `all:"separated bump(s)"` → 6 mathematics hits: arXiv:2008.05866, 2006.11896, 1908.02867, 1511.07250,
       1310.3507, 1308.2026.
     * `au:Volberg AND ti:bump` → CURV, NRTV, NRV.
     * `abs:Bellman AND abs:bump` → NRV and arXiv:1001.4254 (sharp weighted estimates for classical operators).
   * zbMATH Open:
     * "one-sided bump" → 7 hits, 3 relevant: NRV, Treil–Volberg, Lacey; the rest are unrelated.
     * "separated bump" → Lacey 2016, Lerner 2022, Kakaroumpas 2022, Rahm 2023, K. Li 2017,
       Anderson–Cruz-Uribe–Moen 2015, the 2026 preprint, and unrelated hits.
     * "Bellman function bump conjecture" → 6 known papers.
   * General web search: nothing on (27).

*Residual risk.* The 2020 monograph and the 2017 chapter could not be read. Neither cites NRV according to OpenAlex.
A remark on (27) in them, or in an unindexed note, cannot be excluded.

*Verdict.* **NEW AS FAR AS WE CAN TELL** for Theorems A and B and Propositions C–E. Specifically:
* the nonexistence of (27), in any reading usable for Theorem 6.1;
* the threshold-K obstruction;
* the remark that §8's B_1 must be taken at A + 1.

*Status of the one-sided (separated) bump conjecture (context only).*
* The conjecture is Conjecture 1 of Cruz-Uribe–Reznikov–Volberg (Adv. Math. 2014). In L²: the two separated
  conditions ‖u‖_{L^Φ_I}⟨v⟩_I ⩽ B and ⟨u⟩_I‖v‖_{L^Φ_I} ⩽ B, with ∫^∞dt/Φ(t) < ∞, imply the two-weight bound for
  Calderón–Zygmund operators.
* Refereed partial results:
  * CURV 2014: logarithmic and some iterated-logarithmic bumps.
  * NRV (arXiv): bumps with the ε-condition (9), e.g. t log^{1+σ}t and t log t (log log t)^{1+σ}.
  * Lacey 2016: separated bumps with an extra penalty.
  * Lacey–Spencer 2015 and Treil–Volberg 2016: entropy bumps, separated with an α² penalty.
  * Rahm–Spencer 2017 (sparse operators).
  * Lerner 2022, which states: "This conjecture is still open."
* Kakaroumpas 2022: sparse-square-function bounds do not imply the Hilbert transform bound, nor both separated
  bump conditions.
* An unrefereed 2026 preprint (arXiv:2610.35949, "The Separated Orlicz Bump Theorem in L²") claims the separated
  Orlicz bump theorem in L². Its method uses principal sequences, a good-λ estimate and a weighted Carleson
  embedding; its only Bellman ingredient is the embedding function of Treil–Volberg, Lemma 4.3. It lists NRV only
  through `\nocite{*}` and never discusses §9.
* That preprint is not audited here. Theorem A neither supports nor contradicts it: Theorem A is about one proof
  device, not about the conjecture.

## 5. Required fixes (fully specified)

**Fix A1 (recommended; Lemma 1.1 and the corollary in claim A1).** Replace the chain by its interior version.
Everything else in §2 stays as it is.
* *Choice of parameters.* Choose m as before. Choose θ ∈ (δ_1(1+2^{−m})/(2c), 1), which is possible iff
  δ_1(1+2^{−m}) < 2c. Put κ_θ := (1−2^{−m})(cθ − δ_1(1+2^{−m})/2) > 0. Take 0 < s < min(8δ/9, P²) and n with
  (n+1)κ_θs > 1.
* *Points.*
  * D_j^θ := (2^j, s2^{−j}, 2^{j−j*}s, θ2^{j−j*}) for 0 ⩽ j ⩽ M.
  * R_j as before.
  * Use a_j := 1−2^{−m} for **all** charged j = mk, 0 ⩽ k ⩽ n, including j = M. H is no longer needed.
  * D̄_j^θ := (2^j, s2^{−j}, 2^{−m}s, θ2^{−m}) and Y_j^θ := (2^j, s2^{−j}, s, θ2^{−m}).
* *Relations.* The midpoint relations of Step 2 hold verbatim, with D̄_j^θ = ½(D_{j+1}^θ + R_j) for j = mk < M:
  A-coordinates scale by θ and R_j has A = 0.
* *Charged step.*
  * (d) on the L-leg {(2^j, s2^{−j}, L, θ2^{−m}): 2^{−m}s ⩽ L ⩽ s} gives ⩾ −δ_12^js(1−2^{−m})(1+2^{−m})/2.
  * (c) on the A-leg {(2^j, s2^{−j}, s, A): θ2^{−m} ⩽ A ⩽ θ}, where L = s = uv, gives ⩾ c2^jsθ(1−2^{−m}).
  * Hence B(D_j^θ) − B(D̄_j^θ) ⩾ 2^jsκ_θ.
* *Concavity step.* Z_j(t) := (1−t)R_j + tD_{j+1}^θ lies in int Ω̂ for t ∈ (0,1]. This is the Step 1 computation,
  with A = tθ2^{j+1−(j+1)*} ∈ (0,1).
  * Hence g(t) := B(Z_j(t)) is concave on (0,1] and g ⩾ 0.
  * For t_0 ∈ (0,½), concavity gives g(½) ⩾ λg(1) + (1−λ)g(t_0) ⩾ λg(1), with λ = (½−t_0)/(1−t_0). Letting
    t_0 ↓ 0 gives g(½) ⩾ ½g(1).
* *Telescoping.* As in Step 4, with T_M ⩾ sκ_θ + 2^{−M}B(D̄_M^θ) ⩾ sκ_θ. This gives B(D_0^θ) ⩾ (n+1)κ_θs > 1 = u.
  Here D_0^θ = (1, s, s, θ) is an interior point.
* *Interiority.* Every point at which B is evaluated, every leg and every open segment lies in int Ω̂. The only
  exceptions are R_j, which are endpoints and are handled by the limit just described.
* *Resulting statement.* The corollary then holds for every B ∈ C²(int Ω̂), with no regularity at ∂Ω̂, satisfying
  (27) in int Ω̂. It also holds for every B that is locally concave on int Ω̂ with (c), (d) in integrated (a.e.) form.
* *Verification.* Exact check in `code_audit/audit_chain.py`: all compared points are interior, the closed form
  (n+1)sκ_θ holds, and the LP agrees. Numbers are in §3.2.
* *Text change.* Replace the last sentence of the proof of Lemma 1.1 by: "All points, legs and open segments used
  in the interior chain (Fix A1) lie in int Ω̂, except the endpoints R_j, which are handled by the limit argument."

**Fix A1′ (minimal alternative, keeps the original chain and Lemma 1.1's hypothesis B ∈ C(Ω̂)).** Replace the last
sentence of the proof of Lemma 1.1 by:

"All segments used in §2 have relative interior in int Ω̂, except the (d)-segment
{(2^M, s2^{−M}, L, 0): 0 ⩽ L ⩽ s} of the last charged step, which lies in the face A = 0. For it, apply the
interior statement on the parallel segments at A = A′ ∈ (0,1): B(2^M, s2^{−M}, s, A′) − B(2^M, s2^{−M}, 0, A′) ⩾
−δ_1s²/(2s2^{−M}). Then let A′ ↓ 0, using B ∈ C(Ω̂). Points on the faces A = 1 (D_{mk}, ends of the (c)-legs) and
u = 0 or L = 0 (R_j, H) occur only as endpoints, where continuity suffices."

**Fix N1 (NOTE §2 wording).** Replace "(smooth (27)) ⟹ (W), so nonexistence for (W) implies nonexistence for every
reading" by:

"(smooth (27)) implies every instance of (W) used in Theorem A (Lemma 1.1 with Fix A1′; with Fix A1 no regularity at
∂Ω̂ is needed), so Theorem A excludes every reading of (27)."

**Fix C1 (Proposition C, definition of B_1).**
* *Normalization.* Normalize Ψ by a constant factor so that ∫_0^1 ds/(sΨ(s)) = 1. This changes C_Φ in Lemma 2.1 by
  the same factor.
* *Definition.* Define, for (N, A) ∈ [0,1]²,
  B_1(N, A) := K·(2N − N∫_0^{N/(A+1)} ds/(sΨ(s))).
* *Properties.* Here N/(A+1) ∈ [0,1], so only Ψ on (0,1] is used. This is NRTV's 2𝐰 − 𝐓(M+1, ·) pointwise, with
  M = A. Then:
  * KN ⩽ B_1 ⩽ 2KN;
  * B_1 is concave (NRTV, convexity of T on [1,2] × ℝ_+);
  * (B_1)'_A = KN/((A+1)Ψ(N/(A+1))) ⩾ (K/4)·N/Ψ(N), because s ↦ sΨ(s) is increasing (TeX l. 389) and
    N/(A+1) ⩽ N.
* *Text changes in the proof.*
  * Replace "(B_1)'_A = M(N/A)/Ψ(N/A) ⩾ M·N/Ψ(N) because s ↦ s/Ψ(s) is increasing" by the last inequality above.
  * Replace "u_IL_I(M/(KC_ΦB_{u,v}) − δ_1) = u_IL_I(1/(C_ΦB_{u,v}) − δ_1)" by "u_IL_I(1/(4C_ΦB_{u,v}) − δ_1)".
  * Replace "0 ⩽ 𝓑 ⩽ (1+MC_0)u_I" by "0 ⩽ 𝓑 ⩽ (1+2K)u_I".
* *Remark to add.* "The paper's §8 formula (upper limit N/A with A ∈ [0,1]) is unbounded below as A → 0 since Ψ is
  decreasing; the shift A ↦ A+1 is the one used in NRTV."

**Fix C2 (claim A4 wording).** Replace "works verbatim with the threshold … replaced" by "works with the threshold
… replaced, and with B_1 as in Fix C1; only constants change".

**Fix D1 (Proposition D, Hessian criterion).** Replace "local concavity of B ⟺ F_s ⩾ 0 and, where F_s > 0,
−d²F ⪰ gg^T/(2sF_s)" by:

"local concavity of B on {u, v > 0} ⟺ at every point: F_s ⩾ 0; where F_s > 0, −d²F ⪰ gg^T/(2sF_s); where F_s = 0,
F_L = F_A = 0 and −d²F ⪰ 0."

The stated version fails for F = A (B = uA).

**Fix B1 (optional; only if Theorem B is to be quoted for smooth (27)_K assumed in int Ω̂).**
* Multiply the A-coordinates of all points of §5 by θ ∈ (0,1). The relations (R1)–(R3) are unchanged; O and E_R have
  A = 0.
* Choose σ with K²σ < P²q strictly.
* Then γ_1 becomes γ_1(θ) = a(cKθ − δ_1(K − a/2)), γ_2 is unchanged, and Γ_θ → Γ as θ → 1.
* Concavity segments with endpoint O or E_R (u = 0) are handled by the limit argument of Fix A1. All other compared
  points are interior.

**Wording caveat W1 (any write-up of the result; not a proof fix).** State explicitly:
* Theorem A answers P087-Q3 as literally posed (threshold L ⩾ uv) negatively, for all δ, P, c and all δ_1 < 2c.
* By Proposition C the Bellman route of §9 survives with thresholds L ⩾ Kuv. The problem is open for
  K > 1 + √3/2 and ρ_K ⩽ δ_1/c < 1 (C9).
* The authors' Theorem 9.1 without (31) (C5) and the range δ_1 ⩾ 2c (C4) remain open.
* No statement about the bump conjecture itself follows.
