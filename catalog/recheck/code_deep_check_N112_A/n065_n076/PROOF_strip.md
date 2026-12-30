Curated by Paata Ivanisvili

# The fifth Busemann–Petty problem in the dimensions 65 ≤ n ≤ 76: interior and covariance position together

**Theorem (computer-assisted).** Let 65 ≤ n ≤ 76 and let K ⊂ Rⁿ be a convex body with 0 in its interior such that h_K(u)·vol_{n−1}(K ∩ u^⊥) does not depend on u ∈ S^{n−1}. Then K is an ellipsoid with centre 0.

The finite part is checked for each n by `check.py n`; it printed `THEOREM n=..: COMPLETE` for all twelve dimensions (Section 7).

**Texts used.** [S] = `SYSTEM.md` (interior position; Sections 1–15). [P] = `PROOF_n14_n40.md` (covariance position; Sections 0–8 hold for every n ≥ 14). [L] = `LEMMA_29_30.md`. [T] = `THEORY_53_64.md`, Sections 1 and 2. [V] = `VARIANCE.md`, Section 2. All five are in the folder `docs/` of the package. In the repository [S] is `n077_n079/SYSTEM.md` and [P] is `n014_n040/PROOF_n14_n40.md`; the later article `n014_n064/PROOF_n14_n64.pdf` contains [P], [L] (Proposition 7.4, Lemma 7.5), [T] (Proposition 7.7, Section 8.2) and [V] (Sections 7.5, 7.6). What is new is proved here: Sections 2 to 5. Section 8 lists all theorems from outside.

"Solution" means: a convex body with the property of the theorem that is not an ellipsoid. As in [P] Section 1, h_K is even, so K = −K. The proof shows that there is no solution.

## 1. Two affine invariants
m = n−1; F = Funk transform; ⟨·⟩ = mean over the sphere; ρ_K, h_K = radial and support function; κ_n = volume of the unit ball. For a solution K put

- c_K := h_K·F(ρ_K^m), a constant; A_K := ⟨ρ_K^n⟩ = |K|/κ_n; C_K := (n+2) Cov(Unif K);
- **C(K) := c_K/A_K**, **a(K) := ½ log det C_K − log A_K**.

**Lemma 1.** C(TK) = C(K) and a(TK) = a(K) for every T ∈ GL(n).
*Proof.* With v = T′u/|T′u|: h_{TK}(u) = |T′u| h_K(v) and vol_m(TK ∩ u^⊥) = |det T| vol_m(K ∩ v^⊥)/|T′u|. So c_{TK} = |det T| c_K; also A_{TK} = |det T| A_K and C_{TK} = T C_K T′. ∎

- *Interior position* ([S] 2.1): h_K z = c, z = Ff, f = t^m/I, t = ρ_K, I = ⟨t^m⟩, b = I/A. There c = c_K/I, so C(K) = bc, and log A = −a − δ with δ = −½ log det S, S = C_K, tr S = n.
- *Covariance position* ([P] Section 1): C_K = s² Id and h_K·F(ρ^m) = 1. There C(K) = 1/⟨ρ^n⟩ is the number C of [P], and

  a(K) = n log s + log C. (1.1)

- *Range.* 0 < a(K) ≤ a_n := (n/2) log(π(n+2)) − log Γ(1+n/2) − 1.2296 n. [a > 0: [S] F3, second sentence: among laws with a given covariance and density bounded by 1/|K| the uniform law on an ellipsoid is extremal, with equality only there. a ≤ a_n: [P] (2.6) = Proposition 6.2 for the uniform law on K.]

## 2. Sharper bound of the radial variance in the interior position
**Lemma 2.** Let X be an even, isotropic, log-concave random vector in Rⁿ with Var|X|² ≤ c_e n, 4 ≤ c_e < 8. Let S = Id + E be symmetric, tr E = 0, |E|² ≤ .43 n and c_e ≤ 5.568. Then
Var⟨SX,X⟩ ≤ ( (c_e n)^{1/2} + ((8−c_e)|E|²)^{1/2} )².

*Proof.* q(M) := Var⟨MX,X⟩ is a quadratic form on the symmetric matrices. By Letwin's theorem 0 ≤ q(M) ≤ 8|M|². Let e = |E| (> 0, otherwise nothing is to prove), u = Id/√n, w = E/e; they are orthonormal because tr E = 0. Put p = q(u) ≤ c_e, r = q(w), k = q(u,w). The forms q and 8|·|² − q are positive semidefinite, so k² ≤ pr and k² ≤ (8−p)(8−r). Always q(S) = np + 2√n e k + e² r.
(a) r ≤ 8−p: q(S) ≤ (√(np) + e√r)² ≤ (√(np) + e√(8−p))².
(b) r ≥ 8−p: q(S) ≤ φ(r) := np + 2√n e √((8−p)(8−r)) + e² r. For 8−p ≤ r < 8, φ′(r) = e² − √n e √((8−p)/(8−r)) ≤ 0, because (8−p)/(8−r) ≥ (8−p)/p ≥ (8−c_e)/c_e ≥ .4367 > e²/n. So φ(r) ≤ φ(8−p) = (√(np) + e√(8−p))².
The common bound increases in p on (0, c_e], since its square root has the derivative √n/(2√p) − e/(2√(8−p)) ≥ 0 ⟺ e² ≤ n(8−p)/p. For p = 0 the bound follows by continuity. ∎

## 3. The interior position for 65 ≤ n ≤ 76: what differs from [S]
[S] is written for 77 ≤ n ≤ 123. Its proofs hold for every n for which the statements proved by computer hold ([S] Section 17). For 65 ≤ n ≤ 76 these are proved by `lemmas.py` (L1–L3, L5–L7, for the actual n in every run of the checker; C(K) < 1.32 for n ≥ 66 and < 1.35 for n = 65), by `line0.py` (V ≤ 2.895 Δ) and by the assertions of the checker itself (interior maximum, parity constants, kernels of the tails, comparison of tubes, t_max < 3.2, z > 1/2, B_* > 0, p/a < 1.6 before caps). The changes are:

1. **Radial variance** ([S] 2.3(a)). The law with density ~exp(−‖x‖_K) has the covariance const·S; whitened it is even, isotropic and log-concave, and the quadratic form in question is ⟨SX,X⟩ with tr S = n, |S − Id|² ≤ d₀. By Lemma 2 the number 8(n+d₀) in V_r may be replaced by ((c_e n)^{1/2} + ((8−c_e)d₀)^{1/2})². The program takes the smaller of the two bounds and uses the new one only if d₀ < .43 n. All other steps of [S] 2.3 are unchanged; the iteration then also lowers d₀, δ₊ and V_t.
2. **Constants for even laws.** c_e = 5.568 and |cum₄|² ≤ 28.223 n for n = 75, 76 ([P] Propositions 6.6 and 6.5); c_e = 5.36 and 24.48 n for n ≤ 74 ([V] Section 2). They enter only in 1. and in [S] 5.6 and 5.8 (functions CEV, K4V of `entry.py`). Letwin's constant 8 is not changed anywhere.
3. **Sharper bound of max H** ([S] 11.3, rows "gapZ", switched on for n ≤ 75). No certificate for n ≥ 77 uses it. I derived it again. The steps: b²S_ee ≥ E_μt³X_e² ≥ l³ − (ρ_l(1+A₂))^{1/2} with ρ_l = E_μ(l³−t³)₊² (Cauchy, E_μX_e⁴ ≤ 1+A₂); max H² ≤ Z₀/max(s_m, S₁ − (1+A₂)ρ_l/(2e)) ≤ min(Z, Z₁ + sg ρ_l), because this function of ρ_l is convex until it reaches Z and constant afterwards; (S2) with this number in place of Z; the planes (11.2), proved in `plane_ok` (minimum over Z′ in three cases); ρ_l/a by the chord rule with (l³−t³)²″ ≥ −12t(l³−t³).
4. **Certificates.** Same steps and the same residual estimate [S] 14.1 as for 77 ≤ n ≤ 79 (so [S] 3.6, 13.2, 13.3, 13.4 and with 13.2 the theorem of Viana are used), and one new step "cc" (Section 4).

**Small corrections to the text [S]** (found by the hostile readers; no certificate and no bound changes).
(a) [S] 3.3, bound of C_r. The pointwise line there is right only for z ≥ 1. Correct version, with V′ = ⟨(z−1)²⟩ and 0 < r < 1: for z ≥ 1, g² ≥ z⁻²(1−8V′) ≥ 1 − 2(z−1) − 8V′, so (r²−g²)₊ ≤ (2(z−1) − (1−r²))₊ + 8V′ ≤ (z−1)²/(1−r²) + 8V′; for z < 1, g² ≥ 1/⟨z⁻²⟩ ≥ 1−8V′ and r < 1, so (r²−g²)₊ ≤ 8V′. In both cases (r²−g²)₊ ≤ (z−1)²/(1−r²) + 8V′, and the mean gives the bound of C_r in [S].
(b) [S] 5.5 uses the bound A₃ for tensors of order 3, while 5.4 names only the orders 4 to 12. The bounds A₂ and A₃ hold for every order k ≥ 3, because (5.4) for j ≤ 3 does not contain k.
(c) `entry.py`, step (f) of [S] 2.3: the end point R_c of a bisection was used without a proof of χ(R_c) < .51. The final version takes R_c + 2⁻¹⁰⁰ and asserts the inequality. The effect is below 10⁻³⁰.
(d) *Passage from smooth bodies to K in [S] 3.1–3.4.* The inequality (3.1) uses that |Y|_K and the direction of Y are independent, and this is not true for the approximating laws. Complete argument: let μ_i be good laws ([P] 6.4) that converge to the law of Y with all moments and with the entropy. Let T_i be the map with E DT_i = Id and T_i(G) = P_iY_i, Y_i ~ μ_i, and Δ_i = −E log det DT_i. Write Y_i = |Y_i|_K t(ω_i)ω_i and G = |G|θ. Then G·Y_i ≤ |G| |Y_i|_K min(h_K(θ), t(ω_i)). With g = h_K/c₀, min(g,s)² ≤ max(g²,r²) min(1,s²/r²) and Cauchy,

  tr P_i⁻¹ = E G·Y_i ≤ c₀ (n(1+C_r))^{1/2} (E|Y_i|_K² min(1, t(ω_i)²/(rc₀)²))^{1/2},

and the last mean converges to n(1−J_r), because in the limit |Y|_K and ω are independent. Since h(μ_i) → h(G) + log A, we have Δ_i = −log A − log det P_i + o(1), hence limsup Δ_i ≤ p − (n/2)(J_r−C_r) for every r, and the same with J_r = C_r = 0. Moreover Δ_i + ½ log det Cov T_i(G) → a. Let Δ be the limit of a convergent subsequence of Δ_i. Then (0.1), (0.1+), Δ ≤ p and (3.1) for all r hold for this one number Δ.
(e) [S] 13.2: the program `even.py` proves the comparison of the tubes for ρ ≥ .8 + 4.4·10⁻¹⁷ (the floating-point number .8), and it is used from .8 on. With the start .7999 the comparison is also true (hostile reader, all twelve dimensions; my own complete check for n = 74 used .7999).
(f) [S] F6 and 2.3(i): for n = 65 read 1.35 instead of 1.32. The programs do this.

**Result of a closed window** [Q,P] ([S] Section 14): there is no solution with Q ≤ a(K) ≤ P (for Q = 0: with 0 < a(K) ≤ P).

## 4. What an open window says about C
**Lemma 3.** Let K be a solution with Q ≤ a(K) ≤ P, Q > 0, a = a(K), C = C(K). In the interior position:
(i) n log C ≤ n log b + p − a − δ.
(ii) If Φ_Q(u_*) < 1 and u_* < 1 (Φ_Q from [S] (0.1+)) and n²⟨(z−1)²⟩ ≤ V_max a, then n log C ≥ −(1−u_*)a − 4V_max a/n.
*Proof.* C = bc. By definition p = (n/2)log⟨h_K²⟩ − log A, h_K = c/z and log A = −a−δ, so n log c = p − a − δ − (n/2)log⟨z⁻²⟩.
(i) By Jensen ⟨z⁻²⟩ ≥ ⟨z⟩⁻² = 1. Add n log b.
(ii) z ≥ 1/2 and ⟨z⟩ = 1 give ⟨z⁻²⟩ ≤ 1 + 8⟨(z−1)²⟩ ([S] 3.3); so (n/2)log⟨z⁻²⟩ ≤ 4n⟨(z−1)²⟩ ≤ 4V_max a/n. By [S] 3.1, 3.2, 3.4 there is Δ ≤ p with Φ_Q(Δ/a) ≥ 1; Φ_Q increases, so p ≥ Δ > u_*a. By [S] (2.1) n log b ≥ δ. Add up. ∎

**The numbers C_lo, C_hi of the checker** (`cbound.py`). Let y = p/a; the step "vol" first proves p/a ≤ u < 2, so the coordinate min(2, p/a) of the model is y. Put β := 1 − 1/b. By [S] 2.3(d) β = E_μ(t+2)(t−1)²/2, and 0 ≤ β ≤ β_m := 1 − 1/b_max with the bound b_max of `entry.py`. The function −log(1−β) is convex and vanishes at 0, so n log b = −n log(1−β) ≤ nκβ, κ := log(b_max)/β_m. With Lemma 3(i)

1 + n log(C)/a ≤ y + nκ(β/a) − δ/a. (4.1)

The right side is at most a linear form ℓ in the coordinates of the model: F(t) = (t+2)(t−1)²/2 has F″ = 3t > 0, so on a radial cell [l,h] its chord is an upper bound ([S] Section 10, chord rule); below t = .75 one has 0 ≤ F ≤ 1 and the μ-mass is at most eps, which adds nκ·eps·ζ with ζ = 1/a; δ/a is the coordinate dl. The step "cc" certifies ℓ ≤ w by the residual estimate [S] 14.1. So n log C ≤ (w−1)a, and

C_hi := exp((w−1)P/n) if w ≥ 1, C_hi := exp((w−1)Q/n) if w < 1; C_lo := exp(−[(1−u_*)P + 4V_max P/n]/n). (4.2)

All numbers are ball enclosures rounded outward; they are stored as binary numbers with a further relative allowance of 10⁻¹⁵ in the safe direction. **Result of an open window** [Q,P]: every solution with Q ≤ a(K) ≤ P satisfies C_lo ≤ C(K) ≤ C_hi.

## 5. The strip, and why everything is covered
**Records.** A record of `n<n>_strip.jsonl` consists of a cell (L, H, a₀, a₁), an interval [i₁, i₂] and a box [L′,H′] × [u,v] (all rational), and, for the type "sdp", a certificate in the format of [P] Sections 7 and 8.
**Lemma 4 (box and cell).** Let L′ ≤ L, H ≤ H′, u ≤ exp((a₀ − log H)/n) and v ≥ exp((a₁ − log L)/n). If K is a solution in the covariance position with C(K) ∈ [L,H] and a(K) ∈ [a₀,a₁], then (C, s) ∈ [L′,H′] × [u,v].
*Proof.* By (1.1) s = exp((a − log C)/n), which increases in a and decreases in C. ∎
**Lemma 5 (what an accepted record proves).** There is no solution in the covariance position with C(K) ∈ [L,H], a(K) ∈ [a₀,a₁] and ι := ⟨ρ^m⟩ ∈ [i₁,i₂].
*Proof.* By Lemma 4 such a solution has (C,s) in the box. Type "empty": [P] 7.2, with the range of ι intersected with [i₁,i₂] ([P] 8.3). Type "sdp": [P] Proposition 7.1 in the variant 8.1 with a > 0, q₀ ≥ 0, where the range of ι is intersected with [i₁,i₂] ([P] 8.3). The terms "tr" use a lower bound of sB from [L], the terms "t2" are [T] Lemma 2, more than three functions E_a are allowed by [P] 7.7 (its proof does not use their number). The a-priori bound V₁ is the one of [P] (5.8) for this box; no record refers to another one. ∎

**Theorem 6 (cover).** Suppose that for a dimension n
(A) the closed windows and the open windows, ordered by their left ends, are [Q₁,P₁], …, [Q_N,P_N] with Q₁ = 0, P_i = Q_{i+1}, Q_i < P_i, P_N ≥ a_n; Q_i > 0 for the open ones; each has been verified, and the open ones have the numbers C_lo,i, C_hi,i of (4.2);
(B) every record is accepted and satisfies the hypotheses of Lemma 4;
(C) for every open window i and every pair (C,a) ∈ [C_lo,i, C_hi,i] × [Q_i,P_i] the intervals [i₁,i₂] of those records whose cell contains (C,a) cover [0,2].
Then there is no solution in dimension n.
*Proof.* Let K₀ be a solution, a := a(K₀), C := C(K₀). By Section 1, 0 < a ≤ a_n ≤ P_N. As Q₁ = 0 and P_i = Q_{i+1}, there is an i with Q_i ≤ a ≤ P_i.
*Case 1: window i is closed.* A linear image of K₀ is in the interior position ([S] 2.2). It is a solution with the same a (Lemma 1). By Section 3 there is no such solution. Contradiction.
*Case 2: window i is open.* Then Q_i > 0. Apply Section 4 to the linear image of K₀ in the interior position: C_lo,i ≤ C ≤ C_hi,i. This is a statement about the invariant C, so it holds for every linear image of K₀. Now take another linear image K₁ of K₀, in the covariance position with h_{K₁}·F(ρ_{K₁}^m) = 1 ([P] Section 1). It is a solution, C(K₁) = C, a(K₁) = a, and 0 < ι = ⟨ρ_{K₁}^m⟩ ≤ 1 ([P] (2.3)). By (C) there is a record whose cell contains (C,a) and whose interval contains ι. This contradicts Lemma 5. ∎

*Remarks.* (1) Only the two invariants C and a pass from one position to the other; p, δ, b, z of the interior position and s, ι of the covariance position are never mixed. (2) The windows and cells are closed sets, so points on common sides cause no gap. (3) Near the ball (a → 0) no box is needed if the first windows are closed. For n = 65, 66 a window with a below 1 may stay open; there (4.2) puts C very close to 1, and the boxes there do not contain (C,s) = (1,1), because a certificate with a > 0 cannot exist for a box that contains the ball.

**How (C) is tested** (`check.py`, function cover; exact rational numbers). Let c₁ < c₂ < … be all numbers L, H and α₁ < α₂ < … all numbers a₀, a₁ of the cells. The test first requires c₁ ≤ C_lo, C_hi ≤ c_last, α₁ ≤ Q, P ≤ α_last. Then for all rectangles [c_j,c_{j+1}] × [α_k,α_{k+1}] whose interior meets [C_lo,C_hi] × [Q,P] it takes the records whose cell contains the whole rectangle and requires that their closed intervals [i₁,i₂] cover [0,2]. As C_lo < C_hi and Q < P, every point of the closed window rectangle lies in one of these closed rectangles. So (C) follows.

## 6. What the checker does
`python3 check.py n k` (k processes; no cached numbers). A solver is called in one place only, for n ≤ 75: a linear program proposes the numbers A, B, C of [S] 11.3, and the inequality (11.2) is then proved for them in ball arithmetic. So a wrong output of the solver can only make the check fail.

| part | program | verifies |
|---|---|---|
| interior | `interior/code/prove.py`, `cbound.py` (ball arithmetic, 128 bits) | every closed window (score < 1), every open window (C_lo, C_hi), and (A): union of all windows, P_N ≥ a_n |
| cov1 | `cov1/verify_cov.py` (exact rational numbers; balls around rational numbers for the pointwise test) | every record; Lemma 4 for every record; (C) |
| cov2 | `cov2/verify2_cov.py`, second program written independently | the same |

It stops at the first failure. `THEOREM n=..: COMPLETE` is printed only if all three parts have passed for the present certificate files. Both programs for the covariance position prove the four scalar lines of [L] at the start. In the final version the part interior also proves the lemmas L1–L3 and L5–L7 of [S] for the actual n and the line V ≤ 2.895 Δ (`line0.py`); L4 is not used for n < 90. (The delivered runs of the helpers used the version without this; there the lemmas were proved by the separate run `lemmas.py all 65 76`, log `lemmas_65_76.log`.)
**Second program for the interior position.** `second_interior/`, written by the hostile reader from the formulas of [S] and of this text, without a function of the first program. It verifies all 254 closed windows and gives the ranges of C on the 154 open windows (they differ from those of `cbound.py` by at most 3.2·10⁻⁵). Its own cover test accepts the strip in all twelve dimensions with these ranges. So both positions are checked by two independently written programs.

**Scalar facts that the package uses but does not prove.** a ≤ a_n ([P] 6.2, (T3), (T4)): `part2_entropy.py`; B ≥ 1 − .35e ([P] 6.3): `n014_n040/code/check_transport.py`; both again by `second_interior/transport_second.py`. The constants 5.36 and 24.48: `n014_n064/variance/verify_J.py`, `check_J_A.py` and my `verify_J_B.py`, all with `cert_J.json`. I ran all of them; every statement was proved.

## 7. Results
| n | closed windows | open windows | records | smallest a | certificates found by |
|---|---|---|---|---|---|
| 76 | 42, up to 11.2 | 3, to 12.638 | 3 | .25 | B |
| 75 | 22, up to 7.5 | 10, to 12.455 | 19 | .184 | B |
| 74 | 21, up to 7.4 | 10, to 12.272 | 20 | .25 | B |
| 73 | 21, up to 7.3 | 10, to 12.089 | 20 | .25 | B |
| 72 | 31, up to 7.2 | 9, to 11.907 | 19 | .25 | B |
| 71 | 15, up to 4.429 | 15, to 11.724 | 53 | 0.0861 | helper 71–76 |
| 70 | 15, up to 4.171 | 15, to 11.542 | 56 | 0.0883 | helper 65–70 |
| 69 | 16, up to 3.914 | 15, to 11.359 | 61 | 0.169 | helper 65–70 |
| 68 | 16, up to 3.553 | 15, to 11.177 | 62 | 0.0189 | helper 65–70 |
| 67 | 19, up to 3.212 | 16, to 10.995 | 62 | 0.0121 | helper 65–70 |
| 66 | 18 | 17: [0.05046,0.15] and [2.926,10.813] | 71 (1 "empty") | 0.0357 | both helpers |
| 65 | 18 | 19: [0.05046,0.5] and [2.177,10.631] | 73 (3 "empty") | 0.0823 | both helpers |

All records without a remark are of the type "sdp". **Final runs, 30 December 2026: COMPLETE for all twelve dimensions**, each time from the packed files `certs_<n>.tgz`: two runs of the helper for 71–76 (03:37–03:54 PT; the package with the final covariance checkers of `n014_n064/checker1` and `checker2`, and the package as delivered) and one run of the hostile reader on another machine (03:36 PT). All result lines agree. Report: `FINAL_RUN_65_76.md`.

## 8. All theorems used from outside
"Proved again" = a complete proof is in our texts, so the source is only credited. All others are used as black boxes.

| | theorem | used in | remark |
|---|---|---|---|
| 1 | **B. Letwin**, arXiv:2607.24164, Theorem 1.2: Var⟨MX,X⟩ ≤ 8 tr M² for isotropic log-concave X | both positions: Lemma 2; [S] 2.2, 2.3, 2.5, 4.5, 5.6, 5.8; [P] (5.2), (5.8), 6.5 | unrefereed preprint of 2026. Proved again from published theorems: `PROOF_n14_n64.pdf`, Appendix C (the same proof: `VARIANCE.md`, Section 3); inputs there: moment maps (Cordero-Erausquin and Klartag 2015), their regularity (Klartag 2014), the Brascamp–Lieb inequality, the Neumann problem. I read this proof line by line: right |
| 2 | **C. Viana**, J. Differential Geom. 125 (2023), arXiv:1907.09445: isoperimetric regions of real projective space are tubes about projective subspaces (Corollary 1.3), existence and regularity (Theorem 4.4) | only [S] 13.2 (steps "ose", "in", "o" of closed windows) | published; statement compared, proof not read. Needed in every one of the twelve dimensions, but only for closed windows; not used by open windows and boxes |
| 3 | Brenier map: existence, uniqueness, regularity (Brenier; Caffarelli; Cordero-Erausquin and Figalli); Caffarelli's contraction theorem | [P] 6.1–6.6, [L], [V]; [S] F2–F4, 3 | |
| 4 | weighted matrix inequality and mean position of Kipp and Milman, arXiv:2611.41211 | the same places | proved again: [P] 6.1, 6.2. The scalar inequalities behind V ≤ 2.895 Δ and the four lines V ≤ α_iΔ + β_i n are proved by computer in every run of the checker (`line0.py`, `vlemma.py`; a second time by `vlines2.py` and by the hostile reader's `line0_second.py`) |
| 5 | H⁻¹ inequality: F. Barthe and B. Klartag, *Spectral gaps, symmetries and log-concave perturbations*, Bull. Hellenic Math. Soc. 64 (2020), 1–31 (arXiv:1907.01823), Proposition 10 | c_e (5.568 and 5.36) | proved again: [P] 6.6(b); needs essential self-adjointness of the weighted Laplacian on Rⁿ and the Brascamp–Lieb inequality |
| 6 | Lévy's isoperimetric inequality on the sphere | [S] 13, [P] (5.7) | |
| 7 | Brunn–Minkowski; Prékopa (marginals of log-concave functions) | [P] (2.4), [S] 2.5, 7.2, 11 | |
| 8 | Blaschke–Santaló inequality | [P] (2.3) | |
| 9 | E x^{2k} ≤ (2k)! (E x²/2)^k for even log-concave densities on R | [S] 2.3(h), 5.3 | classical |
| 10 | weighted Reilly formula and solution of the Neumann problem on smooth convex domains | [S] 4.2 | |
| 11 | Funk–Hecke formula, completeness of spherical harmonics, Rodrigues' formula, positive definiteness of the powers (u·w)^k | everywhere | |
| 12 | Gaussian Poincaré inequality by Hermite degrees; Brouwer's fixed point theorem | [P] 6 | |
| 13 | Schur's test; Isserlis' formula; min-max principle for eigenvalues; Birkhoff's theorem (doubly stochastic matrices); coarea formula and sets of finite perimeter; Bochner's formula on the sphere; Rademacher's theorem | [S] 7, 8, 12, 13.2; [P] 3, 5 | textbook |

**Taken from the preprint** arXiv:2612.41854 (S. Shao): the ideas credited in [S] and [P] (what is used is proved there, with the corrected Section 24.1), and one table, the 21 values of the weight w(1+t) of its Section 23 (l. 2654–2670); that this weight gives V ≤ 2.895 Δ is proved by our own program `line0.py`. No certificate and no program of the author is used.

## 9. Where an error would matter most
1. **Lemma 3 and (4.2).** The only link between the two positions: C(K) = bc in the interior position; the sign of δ; n log b ≥ δ in (ii); u < 2 is proved before y is identified with p/a; (4.2) takes P or Q according to the sign of w−1.
2. **Theorem 6 (C) and `check.py`, function cover.** Negative tests by me for n = 76 (one record removed, a₀ of a cell moved by .001, a cell larger than its box, a box larger than its certificate, a doubled constant a, and others): both programs refuse every time. The helper tested n = 71 in the same way (53 single records removed). The hostile reader found that each of the 519 records is necessary for the cover.
3. **Lemma 2** and its use in `entry.py`: tr E = 0 is needed, and it holds because tr S = n. The better constant must not enter the bound of Cov(T_e², Q) in [S] 2.2(iv); it does not.
4. **[S] 11.3** (rows gapZ), used only for n ≤ 75.
5. **Program parts for n < 80**: the steps pl, ose, cb, py, ps, in of `prove.py`, and `caps.py`, `even.py`. I read them line by line against [S] 3.5, 3.6, 13, 14.2 and found no error. I did not read `slices.py`, `tail.py`, `algebra.py` and the second half of `model.py` line by line; for them the evidence is the second program.
6. **Theorem of Viana**, applied to the even closed set {t ≥ r} through the coarea formula ([S] 13.2). Without it the closed windows with the step "ose" would have to be replaced by boxes in the covariance position.

**Reviews.** `HOSTILE_strip.md` (30 December 2026): every statement of this text valid relative to the outside theorems; its remarks 0–9 are inserted. Reader A derived Lemmas 1–5 and Theorem 6 again and found them right. This version differs from the one they read (03:26 PT) only in Section 3 (d)–(f), in the descriptions of the programs, and in the remarks on sources; no statement and no number changed.

## 10. Files
`check_65_76_final.tgz`: checker, `run_all.sh`, folder `docs/`. `certs_<n>.tgz`: `n<n>_interior.json`, `n<n>_strip.jsonl`, outputs, README with md5. `second_interior/`: second program. Exact commands: `README.md` of the folder `n065_n076`. Not needed for the proof: `code_65_76.tgz` (search programs).
md5 of the covariance checkers: as delivered `verify_cov.py` 21997856dcf97239ef4c9f0b6dd54b14 and `verify2_cov.py` d335e8d3a6ccfb51b76a76f7a1def824; final versions in `n014_n064/checker1/` and `checker2/` (only additional tests of the input) 87cdafd2435867f06a7a01aba073002a and f8b937937027e0afec5263ea2adf972d. The certificates pass with both.
