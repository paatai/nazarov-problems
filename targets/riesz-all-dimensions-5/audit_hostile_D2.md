Curated by Paata Ivanisvili

# Hostile audit of n050 D2: integer n, all codimensions, measures with comparable ball masses (N050)

**Verdict: VALID.** Theorems 5 and 6 and Lemma 1.1 are proved, with [D1] = n041_D2_audit_version.md (Sections 1, 3, 4, 5, (5.2), 6.1(b); my audit: VALID) and two quoted theorems whose exact statements I checked in the sources. No fatal error, no gap, no counterexample. Ten small points with complete texts (Section 6; one incomplete sentence in 2.1(b), one double notation, the rest cosmetic, optional or credit).

**The AD-regular case.** Yes: for h(r) = r^n the text proves "R_μ bounded ⇒ μ n-rectifiable" for all n < d, and it does not use the preprint DOI 10.83295/x64v-efgw, neither directly nor through [D1]. But the *mechanism* is the one of that preprint (a flat ball stays flat at smaller scales). For AD-regular sets nothing new is claimed or proved; the text says so in 7.2. New are the sets whose density has dips, under (G2) and (L). Section 1 contains my own complete proof of the AD-regular case, because this is the place where an error would matter most.

Text audited: n050_D2_audit_version.md, md5 0d10ebc386c87b3f55457e4f242b2dd5 (frozen). n050_D2_blind_reconstruction.md was not opened. Automated reader. Start and end: see the log and the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| Lemma 1.1 (no (n+1)-dimensional ranges: exponent <= n+1-k_2), (1.4), class K_int | VALID (cosmetic: C2, C3) |
| Lemma 2.1 (lower exponent n; flat limits; a limit in an n-plane is flat; non-degeneracy) | VALID (C1: one sentence of (b) to be completed) |
| Lemma 3.1 (i), (ii) (decay of the heights, error in the dual norm) | VALID |
| Lemma 4.1 (the error is square summable) | VALID (cosmetic: C5) |
| **Theorem 6** (reflectionless + growth + (G2) + (L) ⇒ AD-regular) | **VALID** |
| **Theorem 5**, general form and for μ = H^n\|_E | **VALID** (C4: double notation t_0) |
| Theorem 5 for AD-regular μ, all 1 < n < d | VALID, not new (preprint; sheet N051, Theorem S) |
| Quoted: Edelen–Naber–Valtorta, Corollary 2.13(U); Azzam–Tolsa, Theorem 1.1 | exact, hypotheses satisfied (Section 5) |
| 7.1 (k_1 = 0 not covered), ledger | correct |

## 1. The AD-regular case: own proof, and where the difficulty disappears

μ finite, cr^n <= μ(B(x,r)) <= Cr^n for x ∈ supp μ, r <= r_0; R_μ bounded; 1 <= n < d. g = weak L²-limit of R_εμ, so ½int int K(x-y)(φ(x)-φ(y))dμdμ = int φg dμ for Lipschitz φ (absolutely convergent, since int_{|x-y|<t}|x-y|^{1-n}dμ <= Ct).

**(A) Limits.** x a Lebesgue point of g in L²(μ), r_j → 0, ν_j = r_j^{-n}μ(x+r_j·). For int φdν_j = 0: |<Rν_j,φ>| <= C_φ(mean of |g-g(x)|² on B(x,ρr_j))^{1/2} → 0. Pairs |y-z| < δ give <= C_φδ, |z| > R gives <= C_φ/R. So the limits are AD-regular for all radii and reflectionless.

**(B) A flat piece at a comparable scale** (Vihtilä). Take a zoom-limit λ whose support spans a space V of the least dimension. If supp λ ≠ V: z ∈ V∖supp λ, nearest point p, e = (p-z)/a, v = (y-p)·e >= -|y-p|²/(2a). Test with ψ_τ-ψ_{r_1} (normalized tents at p): |int_{4τ<|y-p|<2r_1}v|y-p|^{-n-1}dλ| <= C for all τ < r_1/8. The negative part gives <= Cr_1/a. So int_{|y-p|<2r_1}v_+|y-p|^{-n-1}dλ < ∞, its dyadic pieces tend to 0, and every tangent measure at p lives on V ∩ e^⊥: against the minimality. So supp λ = V, dim V = n, and at a Lebesgue point of the density the zooms tend to cH^n|_V. Hence near x, at a scale comparable to r_j, there is a ball B_j that is as flat as we like, on as many larger scales as we like.

**(C) Flatness persists (Lemma 3.1): the decisive step.** Suppose H(λ_j,2^i) <= 1/j, 0 <= i <= I_j → ∞, but H(λ_j,1/2) > S_j/2, S_j = max(sup 2^{-i/2}H(λ_j,2^i), 2^{-I_j/2}, j sup 2^{-i/2}o(2^i)) → 0.
1. λ_j → λ_* reflectionless, on an n-plane X; g R_i(φg) has integral 0 for all φ ⇒ (-Δ)^{1/2}g = 0 ⇒ g constant. So λ_* = cH^n|_X.
2. v = the component of x-W normal to the best plane W of scale 1, V = v/S_j. Neighbouring best planes are close, so int_{B(0,2^i)}|V|²dλ_j <= C8^i2^{in}.
3. *Exact identity:* the normal component of K(x-y) is (v(x)-v(y))|x-y|^{-n-1}, for all pairs, also for points that lie above each other. So ½int int(V(x)-V(y))·(φ(x)-φ(y))|x-y|^{-n-1} = S_j^{-1}int φ·g_j^⊥ = O(C_ρ/j)N(φ), int φ = 0, N(φ)² = int φ²+½int int|φ-φ'|²|x-x'|^{-n-1}.
4. Tails: |y| > R_j: S_j^{-1}C_ρR_j^{-1} <= C_ρR_j^{-1/2}. For 8ρ < |y| < R_j subtract the value at a bump χ_1: the kernel becomes O(|V(x)-V(x')||y|^{-n-1}+(|V(x')|+|V(y)|)|y|^{-n-2}), the sum over |y| ~ 2^i is Σ2^{i(3/2-2)}. The order of the operator is 1 and the growth is 3/2, so this subtraction is necessary; it is in the text.
5. φ = Vζ²-bχ_1: (V-V')·(Vζ²-V'ζ'²) = |Vζ-V'ζ'|²-V·V'(ζ-ζ')². So G = ½int int|Vζ-V'ζ'|²|x-x'|^{-n-1} <= C_ρ(1+G^{1/2})+(C_ρ/j)(1+G^{1/2}): G is bounded.
6. int_{B(0,ρ)}|V-A_δV|²dλ_j <= Cδ^{n+1}δ^{-n}G <= C_ρδ: strong L² convergence of the heights, to *one* function V on X.
7. int_X V(-Δ)^{1/2}φ = 0 if int φ = 0; growth 3/2 < 2 ⇒ V affine. So H(λ_j,1/2) = o(S_j): contradiction.

**(D) Square function.** Lemma 4.1 (4.2 below) gives Σ_k o(y,2^k)² <= η for most y ∈ B_j; the recursion H^_{k+1} <= 2^{-1/2}max(H^_k, A_*o^_k) gives Σ_k H(y,2^{-k}ρ_j)² < ∞ on Y_j, μ(Y_j) >= ½μ(B_j). So μ|_{Y_j} is rectifiable (Pajot; Azzam–Tolsa), and a density point of the unrectifiable part cannot exist. []

**Where the difficulty disappears.** In codimension 1 Nazarov–Tolsa–Volberg also have flat balls everywhere; the maximum principle is used to bound the transform from below on families where flat cells are followed by non-flat ones. By (C) this does not happen unless the transform oscillates, and oscillation is square summable (D). The only property of the kernel in (C) is step 3: for each direction ω normal to W, ω·K(z) = (ω·z)/|z|^{n+1} has the sign of ω·z; so the form in step 5 is positive for each normal coordinate separately, and the codimension does not matter. No estimate from below on non-flat balls is needed. I looked at this step twice, by hand and with a numerical test (Section 7): it is correct. The same step is in the preprint (its Lemma 4.1, Proposition 6.3, Theorem 6.4) and in Theorem S of the sheet N051.

**Kernel test.** For K(z) = z̄/z² (n = 1, d = 2) the analogue is false for sets with (G2): Jaye–Nazarov (arXiv:1307.3678) give a purely unrectifiable E, H^1(E) < ∞, with a bounded transform; their set has comparable ball masses, D has dips, (L) holds only with k_1 = 0. The proof fails for this kernel exactly where it should: the normal component is -v(3x²-v²)/|z|⁴, which changes its sign for |v| > √3|x| (step 3), and the field of a uniform disc is 0 inside the disc (instead of πz), so the divergence argument of Lemma 1.1 is void.

## 2. Order of the constants (Theorem 5): no circle

n, d, C_0, k_1, c_1 → C, k_2, k (1.4) → class K_int (slightly worse C_0, c_1) → c_* (Theorem 6), c_3 (from the ENV constant c(d) and the lower mass bound) → c_2 with Cc_2 < c_3. Then μ: Λ, D^* → ε_1 = cD^* → ε_0 = c_2ε_1 → K_0, δ_1, r_*, A_* (Lemma 3.1(ii), compactness, for this ε_0) → e_0, I (depending on Λ/ε_0, A_*, δ_1) → x, (r_j), ν → z, ρ (Lemma 2.1(b) for ν, e_0, I) → j → η_j, j', dip scale. c_3 does not depend on A_*, δ_1; ε_1 does not depend on ρ (this is Theorem 6). The dip scale is chosen last.

## 3. Step table

| Step | What I checked | Result |
|---|---|---|
| (L), (1.1') | P(r) <= c_1^{-1}(r/r')^{k_1}P(r'), so u <= CP; no atoms. AD-regular: (L) with every k_1 ∈ (0,1). | OK |
| 1.1(a) | [D1, 3.1] with u(2^{-M}) <= C4^{-M}δT; dim W_0 <= (n+1)/(1-g) < n+2; counting gives b^* <= n+1. | OK |
| 1.1(b) | bad scales have proportion 0 for each η; the neighbourhood condition is closed; cocycle q = f+q∘S a.s.; S is invertible on H_1, so h ~ r^{n+1} at *all* scales; hence dim W = n+1, λ = gH^{n+1}\|_W, g bounded (holes allowed). | OK (C3) |
| 1.1(c), (d) | 4.1 below. | OK (C2) |
| (1.4), K_int | T <= CE from b^* < n+1; [D1, 3.4]. | OK |
| 2.1(a) | [D1], Section 4 uses only (3.3), (4.2), and the closedness of the class; β ∈ (n-1,n] is an integer. β <= n, because planes are in M_int(0). | OK |
| 2.1(b) | needs the averaging argument C1. | OK with C1 |
| 2.1(c) | no holes by [D1, 4.4], g bounded below; {φg: φ Lipschitz, int φg = 0} is dense in the mean-zero L² functions on a ball; ΣR_i∂_i = c(-Δ)^{1/2}; g bounded, so constant. | OK |
| (3.1) | scaling factors D(t)h(t) and D(t)h(t)/t checked. | OK |
| 3.1 | limits of μ rescaled at scales between t_j and 2^{I_j}t_j have (G1) with CΛ/ε_0 for *all* radii, so they are in K_int; tail <= C(Λ/ε_0)R_j^{-1}; growth 2^{i(n+1/8)}; (3.3); (3.4); G bounded; strong convergence uses h_j(δ) → c δ^n for fixed δ, not (1.4) for μ. | OK, Section 1(C) |
| 4.1 | 4.2 below. | OK (C5) |
| Theorem 6 | (5.1) for *all* y ∈ B(x_j,r_j); cone condition; no holes by 2.1(c); packing number ~ (r_j/t)^n; (G2) carries D(t) ~ D(r_j) to all points; r_j → ∞. | OK |
| 5, Step 0 | Lebesgue points of g for the doubling measure μ; (G1) for ν with CΛ/D^*; Theorem 6 gives D(ρr_j) >= ε_1 with ε_1 independent of ρ. | OK |
| Step 1 | Lemma 4.1 with a = g(x); Chebyshev. | OK |
| Step 2 | recursion, induction on H(y,.) <= δ_1; Σ_k(o^_k)² <= CΣo². | OK |
| Step 3 | 4.3 below. | OK (C4) |
| Step 4 | β of the restriction <= β of μ; upper density of μ\|_{Y_j} positive a.e. on Y_j. | OK |
| Step 5 | after Step 3 μ is AD-regular at small scales; density point of U; ρ fixed, so B_j has a fixed proportion of B(x,C_*r_j). | OK |

## 4. The other deciding points, own derivation

**4.1 No (n+1)-dimensional pieces (Lemma 1.1(c), (d)).** ν_j → λ = gH^{n+1}|_W, g >= 0 bounded, not 0; T(ν_j) < ∞, perhaps not bounded. Far field on B(0,ρ): F_j(x) = 𝒯_jx+Q_j(x), 𝒯_j = σ_j(I-(n+1)G_j), tr G_j = 1, |Q_j|_{C³} <= C.
- If σ_j → ∞: testing with φe, e an eigenvector of 𝒯_j, gives |θ_e||e·int φx dν_j| <= C_φ; the vectors int φx dν_j (int φdν_j = 0) come close to a basis of W, so e with large |θ_e| is almost orthogonal to W, and at least n+1 eigenvalues are bounded. A bounded θ_e means that the eigenvalue of G_j is (1+o(1))/(n+1), so there are at most n+1. They span W_j → W, and P_{W_j}F_j stays bounded in C². If σ_j is bounded, W_j = W.
- Trace of DK(z) over a p-dimensional space W': |z|^{-n-1}(p-(n+1)|P_{W'}ẑ|²). It is >= 0 for *all* z exactly if p >= n+1. So div_W F >= 0 for the limit, wherever the far masses are.
- Small scales: u_j(δ) <= Cδ^{k_1} by (L), so no stress term of the small scales survives in the limit. This is where (L) is needed.
- Self-field: Φ = K*(g1_{B(0,R_0)}) on R^{n+1}; K is there the Coulomb field, div Φ = c_ng, Φ ∈ W^{1,p}. The equation says Φ+F+b = 0 a.e. on {g > 0}; there ∇(Φ+F) = 0 a.e., but div(Φ+F) >= c_ng > 0. Contradiction. Holes and rough g do no harm. Correct, and a nice argument.

**4.2 The error is square summable (Lemma 4.1).** ψ_{y,k} = φ_{y,k}/h(2^k), φ_{y,k} ∈ Te(y,2^k). For k' <= k: int ψ_{y',k'}ψ_{y,k}dμ = int ψ_{y',k'}(ψ_{y,k}-m(y'))dμ, m(y') = mean over B(y',2^{k'}). Poincaré on that ball: ∫|ψ-m|² <= Cμ(B)^{-1}int int_{B×B}|ψ-ψ'|², and int int_{|x-x'|<=2^{k'+1}}|ψ_{y,k}-ψ_{y,k}'|² <= C2^{k'(n+1)}D(2^k)2^{-k}/h(2^k). Together ||T_kT_{k'}^*||² <= C(D(2^k)/D(2^{k'}))2^{k'-k} <= C(Λ/ε_0)2^{-|k-k'|}. Schur's test for the matrix of norms, then ||(T_k)_k||² <= C(Λ/ε_0)^{1/2}. So half a derivative is enough for almost orthogonality; this is the reason why the large test class Te (needed for V_jζ², whose Lipschitz constant is 1/S_j) is allowed. The lower bound D(2^{k'}) >= ε_0 is used here.

**4.3 No dips (Step 3).** Let t_* be the first dyadic scale below ρ_j with D(t_*) < ε_0. For y ∈ Y_j the sum of H(y,t)² over 2t_* <= t <= ρ_j is <= δ'. For μ' = μ rescaled to the unit ball, with total mass >= c, and covering radius τ = 2t_*/ρ_j: ENV gives c <= μ'(B_1) <= c(d)(b+M)+Γ, b = CD(2t_*)/D(ρ_j), M = C(Λ/ε_0)δ', Γ = η_j^{1/2}. So D(2t_*) >= c_3D(ρ_j) >= c_3ε_1, but D(2t_*) <= CD(t_*) < Cc_2ε_1 < c_3ε_1. In words: the good centres stay near an n-dimensional surface of bounded area, so the density cannot drop. (G2) then forbids the dip everywhere, not only near y_j.

## 5. Answers to the other points of the task

- **(L).** Automatic for AD-regular sets (every k_1 ∈ (0,1), c_1 = C^{-2}). In general it is used for: no atoms; u <= CP, that is, uniform smallness of the near-diagonal part in *every* passage to the limit and in 3.1; Lemma 1.1; β > n-1, so κ < 1 in [D1, 4.2]. It is not used in Lemma 4.1 and in Steps 3–5. For k_1 = 0 the first missing fact is u <= CP (an (n-1)-flat range has the same energy at each scale), as 7.1 says.
- **Compactness, reflectionless limits.** At the scales of 3.1 D >= ε_0, so the limits have growth CΛ/ε_0 for all radii; the tail of the finite measure μ beyond R_j is bounded by (G1), not by (1.4). Correct.
- **Ergodic/minimality argument.** Only in [D1], Section 4, now for the compact class K_int with s = n. Nothing there needs non-integer s: the result "β is an integer in (n-1,n]" gives β = n. For AD-regular sets it reduces to the elementary argument (B).
- **"Many flat balls" ⇒ square function.** Many flat balls are *not* needed, and they would not be enough: one flat ball B_j near almost every point (in the scale sequence D(r_j) >= D^*/2), then (C) and (D) inside B_j. (6.2) gives exactly Σβ² < ∞, not more; for flat sets with angles β_k, Σβ_k² = ∞, int|R_εμ|² ~ Σβ_k² is unbounded, and the proof stops at g ∈ L², as it must.
- **Quoted theorems.** ENV, Corollary 2.13(U): Borel measure in B_1, C closed with C ⊇ supp μ, r_x > 0 on C, μ{z: int_{r_z}^2 β²dr/r > M} <= Γ, μ(B(x,r_x)) <= br_x^k ⇒ μ(B_1) <= c(b+M)+Γ, c depending on the ambient dimension; β with r^{-k-2}, truncation parameter 0 allowed (Remark 2.2). Used with C = supp μ', r_x = τ <= 1, k = n: correct. Azzam–Tolsa, Theorem 1.1: finite Borel measure, 0 < Θ^{n,*} < ∞ and int_0^1β_{μ,2}²dr/r < ∞ a.e. ⇒ rectifiable: correct.
- **limsup D > 0** is used in Step 0 only (growth constant CΛ/D^* of the limit, ε_1 = cD^*). It cannot be dropped: h ~ r^{n+a}, a > 0, has finite Wolff energy, a bounded transform and is not rectifiable. For μ = H^n|_E it holds by the density theorem.
- **Test cases.** (a) C×[0,1]^{n-1}, C the four-corner set: R unbounded, consistent. (b) gH^n on an n-plane, 1/c <= g <= c rough: R bounded, rectifiable; the zooms are flat only at Lebesgue points of g, and the text uses only such points (g constant in K_int is 2.1(c)). (c) Finite unions of n-planes, Lipschitz graphs: (G2), (L) hold, conclusion true. (d) Unions of planes of different dimension: (G2) fails (r^n against r^m), so they are not covered. (e) An (n+1)-dimensional range between two n-dimensional ones: excluded in the limit by 1.1, costs a fixed energy per dip (Section 7). (f) Equally spaced parallel n-planes in an (n+1)-plane: reflectionless, (G2), (L), but T = ∞ (h ~ r^{n+1}), so not in M_int(k0), k0 <= 1/2; no conflict with 1.1 and Theorem 6. (g) Products E×[0,1]^m, E of dimension k: (G2) and (L) pass to the product with n = k+m and the same k_1; on functions of the first variable the transform is that of E (up to a constant and the ends), so the statements for E and for the product agree.

## 6. Issues with complete texts (none fatal)

- **C1 (2.1(b); one sentence to be completed).** After "h(2^{2N})/h(2^N)<=Lambda 2^{2nN}C_eps2^{-(n-eps)N}h(1)^{-1}" add: "Fix N' and divide [2^N,2^{2N}] into windows of length N' (in log2). The mean of log2 of the mass ratio over these windows is at most (n+eps)N'+o(1), N->oo, so there is a window [2^k,2^{k+N'}], k>=N, with h(2^{k+N'})/h(2^k)<=2^{(n+2eps)N'}. The limits N->oo of nu rescaled at 2^k are in C_oo(nu) and have h_lambda(2^{N'})/h_lambda(1)<=C2^{(n+2eps)N'}. As N' and eps are arbitrary, the lower exponent of C_oo(nu) is <=n."
- **C2 (1.1(c), (d); cosmetic).** (i) Replace "|w.e|<=C|w|/|theta_e|" by "|w.e|<=(C/|theta_e|+o(1))|w|, o(1) independent of e" (int phi x dnu_j is only close to int phi x dlambda); accordingly "distance <=(C/Lambda_0+o(1))|w|". The conclusions dim W_j>=n+1 and W_j->W are the same. (ii) X o P_W has no compact support: multiply it by (1-dist(x,W))_+, which is 1+o(1) on supp nu_j cap B(0,rho).
- **C3 (1.1(b); cosmetic).** Add "S is invertible on H_1 (S^{-1}lambda=lambda_{0,2})"; this is used for the scales above 1.
- **C4 (Section 6; notation).** t_0 is the dip scale in Steps 1 and 3, but t_k=2^{-k}rho_j in Step 2 gives t_0=rho_j. Call the dip scale t_*. (If B_1 in ENV is the open ball, use B(y_j,rho_j/3) in Step 3.)
- **C5 (Lemma 4.1; cosmetic).** For the measurable choice: "For Lipschitz phi in Te(y,t) the function (|phi|-s)_+sgn phi, minus a small multiple of a fixed bump, times 1-s', is in Te(y',t) for y' near y; so o(.,t) is lower semicontinuous on supp mu, and phi_{y,k} can be chosen constant in y on the sets of a countable Borel partition."
- **C6 (Section 2, first line; cosmetic).** M_int(0) is never empty: it contains H^n on an n-plane. This also gives beta<=n.
- **C7 (Theorem 5; optional, stronger).** Boundedness of R_mu is used only for (G1) and for g in L^2(mu). So one may write: "It is enough that mu(B(x,r))<=Lambda r^n for all balls and liminf_{eps->0}int|R_eps mu|^2dmu<oo."
- **C8 (credit; to be added in 7.2).** "The decisive step (Lemma 3.1: exact formula for the normal component of the kernel, positive energy of the normal heights, strong convergence of the heights, affine limit for the half-Laplacian) is the one of the preprint, Lemma 4.1, Proposition 6.3 and Theorem 6.4 there; the cylindrical blow-up of Jaye-Nazarov-Tolsa (Adv. Math. 339 (2018), Section 11) is close to it. In this project the AD-regular case is also Theorem S of the sheet N051. New in Lemma 3.1 is the linear dependence on the error, measured in the dual norm of N(phi) (the preprint asks for |<R mu,phi>|<=delta^3 for 1-Lipschitz phi); this gives the square function directly." I compared with these places of the preprint and with the sheets N046, N050, N051.
- **C9 (Steps 3, 4; credit).** The order "quantitative Reifenberg theorem ⇒ positive lower density, then Azzam-Tolsa" is also used on the sheet N050 (there with ENV, Theorem 2.11). In Step 4 the lower density is already positive, so Pajot's theorem (Badger-Schul for measures) is enough.
- **C10 (n = 1; optional).** The restriction n>=2 is used only in K=-(n-1)^{-1}grad|z|^{1-n}; for n=1 replace |z|^{1-n}/(1-n) by log|z|.

## 7. Numerics (only for the decisive step and for the dips; n050_D2_audit_code/)

- check_flatness_decay.py (n = 1, d = 2; 1536 points on [-16,16]; H by least squares, o(0,t) computed *exactly* as a dual norm by a linear system). 22 height functions, amplitudes ε = 0.05 and 0.005: sines, corner, |x|^{3/2}, parabola, two sheets, random signs, Cantor-type and random series. Whenever H(½) > ½sup2^{-i/2}H(2^i), H(½) <= 0.48·sup2^{-i/2}o(2^i), with the same constant for both ε. So Lemma 3.1(ii) holds in these examples with A_* about 1. For rough heights H ~ ε but o ~ ε^{1/2}: vertical structure is punished, as step 3 of Section 1 says.
- check_dips_integer.py (n = 1, d = 2, homogeneous hierarchical measures). Energy int|Rμ|²dμ/(max D)²: 1.13, 2.26, 3.39, 4.53, 5.66 for 1 to 5 dips of depth 2 (k_1 = 0), 2.1, 4.3, 6.4 for 1 to 3 dips with k_1 = ½, and 1.1 to 1.5 for one dip of depth 2 to 32. So each dip costs a fixed energy, also for k_1 = 0, where the text proves nothing. For z̄/z² the energy stays <= 0.13 for the dips with k_1 = 0: the example of Jaye and Nazarov.

## 8. N050: what is answered, what is open; novelty

**Sheet.** N050 asks: 0 < H^n(E) < ∞, R bounded on L²(H^n|_E), 1 < n < d-1 ⇒ E n-rectifiable? By N046 and Nazarov–Tolsa–Volberg's reduction the open case is d >= 60, n >= 15, d-n >= 15 with vanishing lower density. Theorem 5 answers it, for all n < d, for sets with (G2) and (L): then the lower density is positive and E is rectifiable. In terms of the sheet: ingredient (b) (no bounded transform with vanishing lower density in codimension > 1) is proved for this class. This is a real new case, but **not** an answer to N050. Open: sets with light and heavy parts at the same scale (without (G2)); (G2) with k_1 = 0; everything is qualitative (no uniform constants; Theorem 6 has them). Suggested sentence: "For sets whose balls of equal radius have comparable measure, and whose measure satisfies (L), the answer is yes in every codimension."
**Novelty.** AD-regular case: not new. New as far as I can tell (search of 30 December 2026: preprint and its reviews on the sheets, Tolsa's survey arXiv:2607.16457, arXiv:2606.24461 on square functions of weakly flat sets, seen as abstracts): Theorem 6, Theorem 5 for sets with dips, Lemma 1.1, Lemma 4.1 with half a derivative. Credit is fair after C8.

**Not checked.** The proof of ENV and of Azzam–Tolsa (only the statements; of ENV also the derivation of 2.13(U) from its Theorem 2.6); the whole of the preprint (I read its plan, the statements of its Lemma 4.1, Proposition 6.3, Theorem 6.4 and the beginning of their proofs); Vihtilä's and Nazarov–Tolsa–Volberg's papers (from memory and from the sheets). Standard facts: David's theorem (growth), density theorems, decomposition into rectifiable and purely unrectifiable part.

## 9. Log
- 04:00 PT. Whole text read once, first derivation in the head: no fatal error seen. For h(r) = r^n the text does contain the AD-regular case (all n < d) without the preprint. Next: exact statements of the quoted theorems, then every step again with paper.
- 04:03 PT. **Quoted theorems: exact.** Edelen–Naber–Valtorta, arXiv:1612.08052v3, Definition 2.1 (β with r^{-k-2}, the truncation parameter may be 0, Remark 2.2), Definition 2.5 (C closed, r_x > 0 on C_+), Corollary 2.13(U): if μ{z: int_{r_z}^2 β²dr/r > M} <= Γ and μ(B(x,r_x)) <= b r_x^k on C = C_+, then μ(B_1) <= c(n)(b+M)+Γ (n = ambient dimension). Used with C = supp μ', r_x = τ <= 1, k = n: hypotheses satisfied. Azzam–Tolsa, arXiv:1501.01572, Theorem 1.1: finite μ, 0 < Θ^{n,*} < ∞ a.e., int_0^1 β_{μ,2}²dr/r < ∞ a.e. ⇒ n-rectifiable: exact. (In Step 4 the lower density is positive, so Pajot / Badger–Schul would be enough.)
- 04:06 PT. **Second derivation of all steps finished (Lemma 1.1, 2.1, 3.1, 4.1, Theorems 5, 6): no error.** The preprint DOI 10.83295/x64v-efgw is accessible; compared: same mechanism (a flat ball stays flat at smaller scales unless the transform oscillates; positive energy of the normal heights; affine limit), but the text here is self-contained and measures the error in a different norm. Next: numerical test of Lemma 3.1(ii) (the error norm), test cases, writing.
- 04:07 PT. check_flatness_decay.py (n = 1, d = 2; graphs, corners, two sheets, random and Cantor-type heights, eps = 0.05 and 0.005; the error is computed exactly as a dual norm): whenever H(1/2) > (1/2) sup 2^{-i/2}H(2^i), one has H(1/2) <= 0.48 sup 2^{-i/2}o(2^i), with the same constant for both eps. The key Lemma 3.1(ii) is confirmed, with A_* about 1 in these examples; for rough heights o ~ eps^{1/2} is much larger than H ~ eps.
- 04:09 PT. Kernel test: for K = conj(z)/z² in the plane (n = 1) the analogue is false in the class (G2) (Jaye–Nazarov, arXiv:1307.3678: purely unrectifiable, bounded, D has dips, (L) only with k_1 = 0). The proof fails there at exactly two places (positive form in 3.1, divergence in 1.1), so it uses the Riesz kernel where it must. check_dips_integer.py: for the Riesz kernel every dip costs a fixed energy (1.1 to 2.2 per cycle, linear growth), for conj(z)/z² almost nothing.
- 04:13 PT. Compared with Lemma 4.1, Proposition 6.3, Theorem 6.4 of the preprint. Report closed.

**Final verdict: VALID (Lemmas 1.1, 2.1, 3.1, 4.1, Theorems 5 and 6; the AD-regular case included, but not new).** Started directly after part 1 was closed (03:55 PT), finished Wed Dec 30, 04:13 PT 2026.
