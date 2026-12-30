Curated by Paata Ivanisvili

# Hostile audit of n041 D2: reflectionless measures with comparable balls, s not an integer (N041, N045, N052(a))

**Verdict: VALID.** Theorems 1, 2, 4, the corollary and Proposition 3 are proved. I derived every step again, twice; no fatal error, no gap, no counterexample. Eleven small points with complete texts (Section 5): one missing word in a remark, eight cosmetic or optional, two on credit. No estimate, exponent or conclusion changes. In addition: the same proof gives Theorem 2 *without* the term Λ²μ(R^d) and also for infinite measures (complete text in 5.2; optional).

Text audited: n041_D2_audit_version.md, md5 7c08f44964dbf8061d12b28e6c381050 (frozen second version). The first version n041_D_audit_version.md (md5 a2f07a2f66c1e1427176e7dff55e2e4b) differs only in the status line, the statement and "Meaning" of Theorem 4, Section 7a and the ledger (own diff). The blind reconstruction (n041_D_blind_reconstruction.md) was not opened. Automated reader. Started Wed Dec 30, 03:23 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| 1.1–1.5 (doubling, weak limits with a constant C_0' that does not deteriorate, energy tensor (1.2)) | VALID |
| Class S (closed under rescaling and weak limits; τ is a function on the limit measure), Lemma 2.1 | VALID |
| Lemma 2.2, Lemma 2.3 (u(r) <= A_1 r²T(r): small scales controlled by the tidal field) | VALID |
| Lemma 3.1, 3.2, **Proposition 3** (= 3.3), Lemma 3.4 (compact class K) | **VALID** |
| 4.1–4.5 (minimal exponent β = m, touching points, no holes, non-degeneracy) | VALID |
| (5.2), Lemma 5.1 (decay of the heights, order α = s+1-m > 1) | VALID |
| 6.1–6.5, **Theorem 1** | **VALID** |
| Section 7, **Theorem 2** (C depends only on s, d, C_0) and its corollary; 8.1 | **VALID** (one word missing in 8.1: "non-atomic", C7) |
| Section 7a, **Theorem 4** (local form) | **VALID** (even without (G1), C8) |
| 8.4 and the ledger (nothing claimed for integers) | correct |

## 1. Order of the constants: no circle

1. *Only s, d, C_0:* C_1, C_0' → a_0, A_0 (class S) → k1 = (m+1-s)/2 → C_* → n_0 (Lemma 2.1 with b = s-1+3k1/2) → Q_0 (compactness) → Q >= max(Q_0, 24/k1) → A_1 (> CQ, C independent of Q) → η → M, δ (3.1) → L → C_L → k2 → k in (3.3) → class K.
2. *Prop. 4.2 (ν, λ, f, the density δ of A fixed):* θ, c_f, K_f → C' = 2^{(s+2)/δ} and G(δ) → C_ε with ε = (1-κ)/2 → η → n_1 → n. C', G, c_f do not depend on η; this is what makes the last inequality false.
3. *Sections 5, 6 (ν fixed):* c_ν, ε_ν → γ = (α-1)/2 → γ_0 (made small also for h(2t) <= 2^{(m+s)/2}h(t)) → K_0, δ_1 → θ_1 (only s, d, C_0) → K_7, η_0 (compactness over *all* N) → N > C(K_7,η_0)/θ_1 → j >= j(N,K_7) → t_0(j,N). No constant depends on N, j or t_0 before N is fixed.
4. *Theorem 2:* σ → c_σ → for every n: μ_n, δ_n → Φ, L → n → ∞ (λ_σ) → σ → 0. *Theorem 4:* σ = 1/l, N = l, C = l, then δ_l, then l → ∞.

## 2. Step table

| Step | What I checked | Result |
|---|---|---|
| Definition | The value does not depend on a, R': the difference is int φ(x)dν int_{B''∖B}K(a-y)dν(y) = 0. Far part converges, because T < ∞. | OK |
| 1.1–1.4 | 5^d by volumes; (1.1) by layer cake (no atoms, since P(r) → 0). Limits of limits are limits of the original measures, so C_0' = C_0C_1³ is the same at every later passage. | OK |
| (1.2) | \|z\|^{1-s}(I/(s-1) - ẑẑᵀ) = ∇²\|z\|^{3-s}/((3-s)(s-1)); Fourier transform Cξξᵀ\|ξ\|^{s-3-d}, C > 0 for 1 < s < d+1 (s = 3: logarithm). So constructor C's text is not needed. | OK |
| Class S | T_j = τ_jμ_j >= 0 and a_0μ_j <= tr T_j <= A_0μ_j give \|T_{ab}\| <= A_0μ in the limit; so the limit is τμ with a Borel function τ. τ <= (s-1)^{-1}(tr τ)I and div T = 0 are tested with functions, both pass to the limit. | OK |
| 2.1 | Fekete; k_n >= ((b'-b_*)n-1)/b' → ∞; (2.2); at a Lebesgue point div(τ_0μ') = 0, X = φe ⇒ invariance along W = range τ_0; tr τ_0 <= dim W·tr τ_0/(s-1), so dim W >= s-1, hence >= m (**s not an integer**); c_2 does not depend on N. | OK |
| 2.2 | (2.4); trapezoid rule, error C(ε²+o(1))U_j; V = 0 with X = Vζ(x/R); bound of τ from (1.2); contradiction if 2^{k1n_0/2} > C_*. | OK, 3.1 |
| 2.3 | r_0 exists, since u(t) >= (t/r_1)^{6/Q}u(r_1) against u(t) <= C_νt^{1/2}; r_0²T(r_0/2) >= (2/Q)u(r_0) against <= CA_1^{-1}u(r_0). | OK, 3.1 |
| 3.1 | \|I_x\| <= C2^{-M}T, σ >= (c-Cδ)T, (3.1); dim W_0 <= (s+1)/(1-g) < m+2. | OK |
| 3.2 | (3.2); at a bad scale T drops by the factor 1-1/C_L, so b <= C_L'εn + C; one residue class mod L; n → ∞, ε → 0, L → ∞ in this order: b* <= m+1 < s+1 (**s not an integer**). | OK |
| 3.3, 3.4 | T <= CE, then 2.3 gives u <= CP, then geometric decay. Tails <= C_φδ^k, C_φR^{-k} uniformly. | OK |
| 4.1, (4.1), (4.2) | l continuous on C(ν); int l dP >= β for all invariant P; equality for the constructed one. C_ε depends on ν (allowed). | OK |
| 4.2, κ = 0 | (4.4); both alternatives: B_k → ∞ gives exponential growth of a_n, B_k bounded gives exponential decay of a_k; both against a_k = 2^{o(k)}. | OK |
| 4.2, 0 < κ < 1 | sign in (4.5); q(τ); (4.6); (i), (ii), (iii). | OK, 3.2 |
| 4.3 | {dim V >= j} is open, so dim V is measurable and invariant; p is a nearest point; P' ∈ Π lives on V ∩ e^⊥; so supp λ = V and β = dim V ∈ (s-1,s], β = m (**s not an integer** ⇒ κ = s-m ∈ (0,1)). dim V = 0 is impossible (no atoms). | OK |
| 4.4, 4.5 | the same in X; exponent <= m-1 on (m-1)-planes against β = m. | OK |
| (5.2) | m+1 points in general position from 4.5; barycentric coordinates. | OK |
| 5.1 (a), (b) | ε in (5.2) is C/j; (5.3); growth h_j(2^i) <= C2^{i(m+γ/2)} up to R_j. | OK |
| 5.1 (c), (d) | exponents 1-α+3γ/2 = -γ/2 and 3γ/2-α < 0; S_j^{-1} <= R_j^γ (this is why 2^{-Iγ} stands in the lemma); identity for V·(Vζ²); \|a_j\| <= C(1+e_j(4)^{1/2}) closes the energy bound. | OK |
| 5.1 (e), (f) | strong L² convergence from the energy and (3.3); (-Δ)^{α/2}V = const, V̂ supported at 0, growth 1+γ < α < 2 ⇒ V affine (**α > 1, i.e. s > m**). | OK |
| 6.1 | (a): at most (2K_0+1)N+K_0 steps without decay, between them geometric sums; (b): angles summable; (c): compactness and 4.4. | OK |
| 6.2, Lemma 6.2 | parents stay in Tr^w; (6.2) with constants independent of K_7, N; mass balance alive/not alive with θ_1(s,d,C_0). | OK, 3.3 |
| Lemma 6.3, 6.4 | N_l arbitrary, then j_l; limit grids; g constant; stopped martingale; number of (y,t) for one cube. | OK, 3.3 |
| 6.5 | one good centre for each t; h_j(t) >= ct^{(m+s)/2} against Ct^s. (G1) is used only here and in β <= s. | OK |
| 7 | degree 3 ⇒ Λ = 1; Kc; Bessel by Schur; one pair (x,k); limit; σ → 0 by 3.4. | OK, 3.4 |
| Corollary, 8.1 | a_k → 0 uniformly by (G2); covering of E; W^μ <= CA² at *all* points of supp μ. | OK (C7) |
| 7a | (7.3) if the lower limit is > 0 and if it is 0; Schur in both cases r' <= r, r' > r; limit. | OK, 3.4 |

## 3. The deciding points, own derivation

**3.1 Small scales cannot dominate (Lemmas 2.2, 2.3).** Suppose u_j(t) >= jT_j(t)t² for t ∈ [1/j,j], h_j(1) = 1, U_j = u_j(1). Then P_j(2t) = 4t²E_j(2t) <= 4t²T_j(t) <= (4/j)u_j(t): the energy of every fixed scale is o(U_j), and U_j sits in scales → 0.
- *Balance.* Test the equation with X_j (integral 0). Exterior part <= C_XT_j(4ρ) = o(U_j); pairs 1 < |x-y| <= 16ρ: C_XΣP_j(t) = o(U_j); pairs |x-y| <= 1: X(x)-X(y) = ½(DX(x)+DX(y))(x-y)+O(|x-y|³), main part ½U_j int DX_j:τ_jdν_j, error C_XΣ_{t<=1}P_j(t)t² <= C_X(ε²+o(1))U_j. So div(τμ) = -Vμ with a constant V, and V = 0 by |V|²μ(B(0,R)) <= CR^{-1}|V|μ(B(0,2R)).
- *Eigenvalues.* (1.2) with a = fe on a ball, f(x)f(y) = ½(f(x)²+f(y)²)-½(f(x)-f(y))²: errors ΣP_j(t)t² = o(U_j); so e·τe <= (s-1)^{-1}tr τ for all e.
- *Growth.* A tangent measure μ' of μ at a Lebesgue point of τ has div(τ_0μ') = 0, is invariant along W = range τ_0, and dim W >= s-1, so >= m. By (G2) every ball B(0,r), r small, has >= c_2N^m times the mass of B(0,r/N). Hence exponent >= m = s-1+2k1 on S, and P(2^{n_0}r) >= 2^{k1n_0}P(r) in 2.2.
- *2.3.* On the maximal interval [r_0,r_1] with u >= QTt²: u(r_1) <= (r_1/r_0)^{6/Q}u(r_0); P(t) <= C(t/r_1)^{k1}P(r_1), C from Q_0, not from Q; P(r_1) <= Cr_1²T(r_1) <= CA_1^{-1}u(r_1). So r_0²T(r_0/2) <= CA_1^{-1}(r_0/r_1)^{k1-6/Q}u(r_0), but the interval ends at r_0, so r_0²T(r_0/2) >= (2/Q)u(r_0). False for A_1 > CQ. The length of [r_0,r_1] does not matter. This is the point where a long range with small density could have hurt; it does not.

**3.2 Touching points (Prop. 4.2, 0 < κ < 1).** p = 0, v = y·e, w = v+η|y|; on supp λ, |y| <= ηa, w >= (η/2)|y|. ψ = (τ-w)_+ is a decreasing function of w, so every pair has the sign (w(x)-w(y))(ψ(x)-ψ(y)) = -|·||·|: all pairs push the layer {w < τ} in the direction -e. J = int ψ.
- Push from the scales i ∈ A above K_fτ/η: >= c_fJΣD(r_i). External part <= CJD(r_1). Replacing v by w costs (η/2)int int|x-y|^{-s}|ψ(x)-ψ(y)| <= CηJ[q(τ)D(τ)+Σ_{τ<=t<=4r_1}D(t)]. This is (4.6).
- Take r_i = K_fτ/η, i ∈ A. Then D(τ) <= C_ε(K_f/η)^{κ+ε}D(r_i), so the cost is <= C(C'+1)η^{1-κ-ε}D(r_i) (plus ηC(G)D(r_i)), and 1-κ-ε = (1-κ)/2 > 0. D(r_1) <= G2^{-κn_1/2}D(r_i) at good i. So c_f <= small: false.
- q(τ) <= C' = 2^{(s+2)/δ} except for δn indices, because Πq(r_j) <= C(λ,η)2^{(s+1)n}; "good" except for δn indices by the block argument (F_i = κi/2+o(i), increments <= (κ/2+ε)l+C_ε). Both exceptional densities are independent of η. κ < 1 is needed and comes from Proposition 3.

**3.3 Section 6: N does not enter the constants.** For fixed N, y ∈ G_t is used only through Lemma 6.1, where the error ε_j(N) → 0. If Lemma 6.3 fails for all (K_7,η_0) = (2^l,1/l) with some N_l, take j_l so large that ε_{j_l}(N_l) <= 1/l; the limit is gH^m|_V with equal averages on all cubes of a grid whose cubes contain every ball, so g = const, but fl > γ_0. So K_7, η_0 are the same for all N.
- *Mass balance.* p(t) <= θ_1 for t >= 2t_0. Alive cubes of side t carry >= half of μ_j(Q_1), each <= Cθ_j(t)|Q|: θ_j(t) >= cθ_j(1). Maximal cubes that are not alive have alive parents, so each has mass >= cθ_j(1)|Q|; their total mass is <= θ_1μ_j(Q_1); so their volume is <= Cθ_1|Q_1| <= |Q_1|/2, and the alive ones have volume >= |Q_1|/2 and mass >= cθ_j(t)|Q_1|: θ_j(t) <= Cθ_j(1). θ_1 = θ_1(s,d,C_0).
- *Counting.* Every y ∈ Z has >= N/2 scales with a jump >= η_0θ_j(1) in a cube Q of Tr^w; one Q serves a set of y of mass <= C(K_7)θ_j(1)|Q| and <= 2log_2K_7+1 scales; Σ|Q| over cubes with a jump <= C/η_0² by orthogonality. So (N/2)θ_1ν_j(Y_1) <= C(K_7,η_0)ν_j(Y_1), and N > 2C(K_7,η_0)/θ_1 is impossible. The logarithmic number of scales between t_0 and 1 does not appear.

**3.4 Compactness in Theorems 2 and 4.** Put ν = μ(x+r·)/μ(B(x,r)). Then R_δμ(x+ry) = θ(x,r)R_{δ/r}ν(y), so int R_δμ φ_{x,r}dμ = θ(x,r)b_φ(x,r): the density is a *factor*, and b_φ depends only on the normalized measure. Almost orthogonality gives int int θ²|b_φ|²dμdr/r <= C_φ int|R_δμ|²dμ. If the energy is <= (1/n) int int_Z θ²dμdr/r, then the mean of |b_φ|² for the probability measure ~ θ²dμdr/r on Z is <= C_φ/n; hence there is one (x,r) with Σ_Φ|b_φ|² <= C_Φ/n.
- *Λ and δ.* The limit is normalized by ν(B(0,1)), never by θ(x,r); so θ(x,r) may tend to 0 along the sequence. Λ disappears by homogeneity. δ/r → 0 by the choice of the scales.
- *No loss at small or large scales.* For k ∈ Kc (Theorem 2) or by (Z2) (Theorem 4): ν(B(y,2^i)) <= C2^{is+σ|i|}. So pairs |y-z| < ρ give <= C_φρ^{1-σ}, and, because int φ̃dν = 0, |z| > R gives <= C_φR^{-1+σ}; both uniform in n. Between ρ and R the kernel is continuous. ν(B(0,1)) >= c passes to closed balls. So b_φ → <Rλ,φ̃> = 0 and λ ≠ 0.
- *Schur test on Z (special point).* H = |int φ_{x,r}φ_{x',r'}dμ| for (x,r),(x',r') ∈ Z.
 r' <= r: H <= Lip(φ_{x,r})·Cr'·||φ_{x',r'}||_1 <= C(r'/r)/μ(B(x,r)), where ||φ_{x',r'}||_1 <= Cμ(B(x',ρr'))/μ(B(x',r')) <= C by (Z2) at (x',r'); x' ∈ B(x,2ρr), whose mass is <= C_ρμ(B(x,r)) by (Z2) at (x,r). So int int H <= C.
 r' > r: H <= C(r/r')/μ(B(x',r')); for a ball B_i of radius r'/2 and x' ∈ B_i, μ(B(x',r')) >= μ(B_i), so int_{B_i}dμ(x')/μ(B(x',r')) <= 1 without doubling; C_ρ balls cover B(x,2ρr'). So int int H <= C. H is symmetric; this is all that Schur's test needs. (Z1) is not used here.
- *Limit in Theorem 4 (special point).* ν_l(B(0,1)) = 1 ⇒ λ(B(0,1)) >= 1. Let x, y ∈ supp λ and r > 0 be fixed; x_l → x, y_l → y in supp ν_l exist. For l > |x|+|y|+3r+1/r+1 all balls in the chain of 1.4 (radii r/2 to 3r) are admissible in (Z1) with N = l, also the ones in the doubling argument. So (G2) holds for λ for *all* points and radii, C_0' = C_0C_1³. (Z2) is a condition at all y ∈ B(x,Nr), so λ(B(y,t)) <= 2t^s for all y and t < 1; for t >= 1 it is known at y = 0 only, and (G2) carries it to all y ∈ supp λ, then to all y with a factor 2^s. So (G1) and (G2) hold for all points and radii.
- (7.3) with lower limit b: if b > 0, take δ with int|R_δμ|² <= 2b and I > lb; if b = 0, take δ with I >= c_0 > 0 and int|R_δμ|² <= 2c_0/l. I < ∞ because θ <= |μ|r^{-s} and r > lδ.

## 4. Answers to the points of the task

1. *Weak limits, class S.* Closed; τ is a function (3.1, table). The condition 0 ∈ supp and the normalization are kept; C_0' does not deteriorate.
2. *Section 2.* There is no ergodic theorem in Section 2 (Fekete's lemma and tangent measures are enough); it is used in Section 4 only (Birkhoff for the zoom S). Non-integer s is used in: rank >= s-1 ⇒ >= m (2.1); m+1 < s+1 (3.2); (s-1,s] contains exactly one integer and it is < s (4.3); α > 1 (5.1); (m+s)/2 < s (6.5). For s = m each of these fails, as it must (planes).
3. *Long ranges.* (a) Flat density, h ~ r^s: P = rD increases, E decreases, so u ~ P, T ~ E with constants that do not depend on the length; an infinite such range would have κ = 0 and is excluded by 4.2 with 4.3. (b) Density almost zero: only quotients of h are used; no lower bound of D appears anywhere, also not in Theorems 2 and 4 (3.4). (c) m-dimensional ranges are what 4.3 produces; the core of the proof (5.1, Section 6) is that such a range cannot end towards *smaller* scales. (d) (m+1)-dimensional ranges at larger scales are allowed by (3.3) and are not excluded separately (periodic parallel m-planes are reflectionless); this is not needed, because only the minimal exponent β is used.
4. *Theorem 2.* The constant does not depend on Λ (homogeneity). Λ²μ(R^d) is used once: the L smallest scales of Kc are dropped, each has a_k² <= Λ². It can be avoided (5.2). Tightness: 3.4.
5. *Corollary.* Correct. It needs only that liminf int|R_εμ|²dμ is finite.

## 5. Issues with complete texts

No fatal issue. C7 is one missing word in a remark; all others are cosmetic.

### 5.1 List
- **C1 (Theorem 4, measurability; cosmetic).** Add after the definition of Z: "Z is measurable for the completion of mu x dr: for closed balls (y,t)->mu(B(y,t)) is upper semicontinuous, so the complement of Z is a projection of a Borel set of points (x,r,y,y',t), hence an analytic set."
- **C2 (Section 7, *Limit*; cosmetic).** Replace "nu_n(B(0,2^i))<=C2^{is+sigma|i|} for i>=-L_n" by "nu_n(B(0,2^i))<=C2^{is+sigma|i|} for all i with 2^i>=eps_n, eps_n=delta_n2^{-k} (definition of Kc)". The pairs with eps_n<|y-z|<2^{-L_n} need it.
- **C3 (Section 5, definition of F; cosmetic).** Add: "F is contained in K: C(nu) contains cH^m|_V by Corollary 4.3, and K is invariant under rotations."
- **C4 (5.1(b); cosmetic).** Add: "C is chosen such that lambda(B(0,2^{i_0}))<=C2^{mi_0}lambda(B(0,1/2)) for every lambda in H whose support in the interior of B(0,2^{i_0}) lies in an m-plane (covering and doubling); so the passage from closed to open balls in the limit does no harm."
- **C5 (5.1(e); cosmetic, shorter).** Instead of the test with (-Delta)^{alpha/2}phi_1: "Let phi be a Schwartz function whose Fourier transform has compact support in R^m minus {0}. Then int phi=0, so int V(-Delta)^{alpha/2}phi=0. As |xi|^alpha is smooth and positive on R^m minus {0}, the functions |xi|^alpha phi^ run through C_c^oo(R^m minus {0}); so the Fourier transform of V is supported at 0."
- **C6 (Theorem 2; cosmetic).** "With compact support" is automatic: "A finite measure with (G2) has compact support: otherwise there are infinitely many disjoint balls B(x_i,1), x_i in supp mu, and each has mass >=C_0^{-1}mu(B(x_0,1))>0."
- **C7 (8.1; to be fixed, one word).** "If R_mu is bounded with norm A, then (G1) holds with Lambda<=CA" needs "mu non-atomic" (G. David). A finite set of equal point masses has (G2) and bounded R_mu, but not (G1). N041(b) contains the word.
- **C8 (Theorem 4; optional).** (G1) for mu is not used in 7a; and the number 2 in (Z2) may be any B>=1 (then sigma, N, C depend also on B). So: "for every finite measure mu".
- **C9 ((6.2), lower bound; cosmetic).** Add: "B(x,t/8) lies in B(0,1/2), because 5Q_1 is in B(0,1/4), t<=l(Q_1)<=1/10, and dist(x,V)=o(1) by (6.1)." Otherwise it is not clear that mu_j sees the whole ball.
- **C10 (credit).** (a) Class S and the step "Lebesgue point, constant tau_0, so invariance along its range" in Lemma 2.1: add L. Ambrosio, H. M. Soner, Ann. Scuola Norm. Sup. Pisa (4) 25 (1997), 27-49, Theorem 3.8 and Lemma 3.9 (generalized varifolds: symmetric matrices with bounded eigenvalues, blow-up at a Lebesgue point of the barycentre, div(A(x_0)nu)=0 implies that nu is a product); opened. (b) Lemma 5.1 (sup over far scales, blow-up, Liouville theorem for a fractional Laplacian): the same scheme is used for nonlocal minimal surfaces, L. Caffarelli, J.-M. Roquejoffre, O. Savin, Comm. Pure Appl. Math. 63 (2010), 1111-1144; from memory, not opened. (c) (G2) with C_0=1 is the class of uniformly distributed measures (B. Kirchheim, D. Preiss, Math. Scand. 90 (2002), 152-160); a remark would help the reader.

- **C11 (credit, one correction in "Literature").** "J. Mateu, X. Tolsa, Proc. LMS 89 (2004) (s=d-1)" is not right. Replace by: "J. Mateu, X. Tolsa, Proc. LMS 89 (2004), 676-696, Theorem 1.1: all 0<s<d, Cantor sets with 2^{-d/s}<=lambda_n<=lambda_0<1/2, that is, the density does not increase when the scale decreases (constant depending on lambda_0, s, d)". I opened the paper: the condition is used in its Section 3; the general sequence is left open there and is in X. Tolsa (2011).

### 5.2 Optional strengthening of Theorem 2 (complete text)
"**Theorem 2'.** Let 1<s<d, s not an integer, C_0>=1. There is C=C(s,d,C_0) such that for every locally finite measure mu with (G2) and sup_{x,r}mu(B(x,r))r^{-s}<oo:
(a) if mu is finite, int int_0^oo(mu(B(x,r))/r^s)^2(dr/r)dmu(x)<=C liminf_{eps->0}int|R_eps mu|^2dmu;
(b) if the operators f->R_eps(f mu), eps>0, have norms <=A on L^2(mu), then W^mu(x)<=CA^2 for every x in supp mu.
*Proof.* Let a_k=h(2^k)2^{-ks} for all k in Z; (a_k) is bounded. For 0<sigma<=1/2 let Kc be the set of all k in Z with a_{k'}<=2^{sigma|k-k'|}a_k for all k' in Z. For every k' the maximum over k of a_k2^{-sigma|k-k'|} is attained, at some k in Kc; so sum_{Kc}a_k^2>=c_sigma sum_Z a_k^2 (possibly oo). (7.2) holds for all locally finite mu with (G2).
(a) If (a) fails for every C, then for every n there is mu=mu_n with |mu|sum_{Kc}a_k^2>c_sigma nE, E=liminf int|R_eps mu|^2dmu. Choose first a finite set Kf in Kc with S:=|mu|sum_{Kf}a_k^2>0 and S>=c_sigma nE, and then delta with delta<=2^{k-n} for all k in Kf and int|R_delta mu|^2dmu<=2E+S/n<=C_sigma S/n. By (7.2) there are k in Kf and x in supp mu with sum_{Phi_n}|b_phi(x,k)|^2<=C_{Phi_n,sigma}/n, and nu_n(B(0,2^i))<=C2^{is+sigma|i|} for all i in Z. The limits n->oo and sigma->0 are as in Section 7.
(b) If (b) fails for every C, choose mu=mu_n, A=A_n, and a finite Kf in Kc with S:=sum_{Kf}a_k^2>0, S>=c_sigma nA^2; then delta<=2^{k-n} and K>=k+n for all k in Kf. Let B=B(x_0,2^K), g=R_delta(1_Bmu), so int|g|^2dmu<=A^2h(2^K). For x in supp mu cap B(x_0,2^{K-1}), k in Kf: int g phi_{x,k}dmu=a_kb'_phi(x,k), where b'_phi is b_phi with nu restricted to {y: x+2^ky in B}, which contains B(0,2^{n-1}). As mu(B(x_0,2^{K-1}))>=ch(2^K), (7.2) gives such k, x with sum_{Phi_n}|b'_phi(x,k)|^2<=C_{Phi_n,sigma}A^2/S<=C_{Phi_n,sigma}/n. The estimates for |y-z|<rho and |z|>R hold for the restricted measure too. The rest is as before. []"

The point: δ is chosen *after* the scales, so no scale has to be dropped. (b) gives N041(b) for every locally finite non-atomic μ with (G2), since 𝒲(μ,Q) <= int_Q W^μdμ <= CA²μ(Q). I checked this text step by step myself; it is my text, so someone else should read it before it is used.

## 6. Tests and attempts to refute

*Numerics* (n041_D_audit_code/, own programs with outputs). Homogeneous hierarchical measures have (G2) with a uniform constant.
- check_hierarchical.py, R², s = 1.5: words in S (all 4 subcells, dimension 2), L (2 side by side), D (diagonal), P (one cell); flat ranges of length 1 to 5, dips, products of a segment with a Cantor-type measure, 41 words and 150 random ones: Σa_k²/(energy+Λ²) <= 1.92.
- check_long_ranges.py, products (line) × ν_1, s = 1.1, 1.3, …, 1.9; m- and (m+1)-dimensional ranges of up to 11 steps, density quotient down to 2·10^{-4}; 200 random words for each s: quotient <= 5.5, 4.2, 2.9, 2.2, 2.3. It does not grow with the length of the ranges. (For one very long m- or (m+1)-dimensional range Σa_k² ~ Λ²/(s-m) or Λ²/(m+1-s), while the energy stays <= CΛ². So C(s,d,C_0) must tend to ∞ if s tends to an integer; the text claims nothing else.)
- check_no_additive_term.py: *all* 2^5, 2^8, 2^11 words, followed by a range where D → 0: the smallest value of energy/Σa_k² is 0.173, 0.164, 0.162 (s = 1.3), 0.290, 0.285, 0.284 (s = 1.5), 0.398, 0.389, 0.383 (s = 1.7). This supports Theorem 2 and its form without Λ²μ(R^d) (5.2).

*Lemmas on examples* (all consistent):
- H^k on k-planes, s-1 < k < s+1, and equally spaced parallel m-planes are reflectionless with (G2). They agree with (3.3); Theorem 1 excludes them only by (G1): a plane fails for r → 0 (k < s) or r → ∞ (k > s), parallel m-planes at both ends. So a proof that does not use (G1) at both ends would be wrong; the text uses it in β <= s (large r) and in 6.5 (small r).
- Lemma 2.1 is sharp: τ = P_V tr τ/k on a k-plane is allowed exactly for k >= s-1.
- Lemma 3.2: L^d is reflectionless by symmetry, but T = ∞ for d >= s+1, so it is not in M(k0); for m+1 = d the exponent d < s+1 is allowed.
- Lemma 5.1 for s = m: α = 1 and γ = 0, so neither the tails (5.4) nor the decay would close. α > 1, that is s > m, is really used.
- Prop. 4.2 without κ < 1: the last inequality would not close. κ < 1 is Proposition 3, not (G1).
- Lemma 6.3 with g jumping at many scales: only the number of jumps at *most* points is bounded; g need not be constant, and the text does not claim it.
- Theorem 4 with θ → 0 along the sequence, with b_φ small only on average, with an infinite lower limit: no problem (3.4).

## 7. What the theorem gives for the sheets, what stays open

**N041.** For all s ∈ (1,d)∖Z and all d, also in the open range d >= 59, s > 14, d-s > 14: statement (b), W^μ <= C||R^s_μ||² on supp μ, for all measures whose balls of equal radius have comparable masses (finite measures by Theorem 2; locally finite ones by 5.2), and (a) for these measures, with C = C(s,d,C_0). No regularity, no lower density bound, dips of any depth and length, any geometry. Theorem 4 is a true local form for all finite measures. It does **not** answer N041: without (G2) nothing is said about the places where light and heavy parts exist at the same scale; the capacity form (c) for general compact sets does not follow, because extremal measures need not satisfy (G2). C is not explicit and may depend badly on C_0.
**N045.** Yes for all μ with (G2), all non-integer s, all d, in both forms (operator norm; ||R^sμ||_∞, since only liminf int|R_εμ|²dμ < ∞ is used). This is more than Vihtilä's theorem: with H^s(supp μ) < ∞ only the *upper* density is positive, the lower one may be 0. General measures stay open for d >= 59, s > 14, d-s > 14.
**N050.** Nothing. For integer s the strict inequalities in 2.1 and 3.2 are lost, and planes exist. The natural next question is: is a reflectionless measure with (G1), (G2) and s = n either 0 or cH^n on an n-plane?
**N052(a)** ([JN19, Question 1.2(a)]). Theorem 1: yes for reflectionless measures with (G2), all non-integer s ∈ (1,d); I would add this to the sheet too. A counterexample to (a) must have unbounded mass quotients of balls of equal radius.

## 8. Novelty and credit

Search of 30 December 2026 (web, arXiv, the sheets): no earlier result for the class (G2), no paper that proves N041 or N045 for a class of this kind when 1 < s < d-1. What is known and how it compares:
- **Vihtilä** (Proc. AMS 124 (1996), 3797–3804): AD-regular measures (c^{-1}r^s <= μ(B) <= cr^s), and lower density > 0 a.e.; qualitative. D2 contains the first case (D = const) and adds dips and a quantitative bound. The touching-point argument for κ = 0 is close to his; the case κ > 0 (the function w = v+η|x|, (4.6)) is new as far as I can tell.
- **Mateu–Tolsa** (Proc. LMS 89 (2004), Theorem 1.1, all 0 < s < d, non-increasing density), **Tolsa** (J. Geom. Anal. 21 (2011)), **Eiderman–Volberg** (Indiana 60 (2011)): two-sided bounds for the natural measures of symmetric Cantor sets. These measures have (G2); D2 gives the lower bound for the energy for much more general geometry, but with a constant from compactness. For Cantor sets their results stay stronger (explicit, also for integer s in part).
- **Jaye–Nazarov–Volberg** (2013, exponential potential), **Jaye–Nazarov** II (2019, some large p), **Jaye–Nazarov–Reguera–Tolsa** (2020): all measures, but only d-1 < s < d (maximum principle). D2 does not use a maximum principle. The scheme "reflectionless measures plus compactness gives the square function bound" is theirs and should be credited in Section 7; the text does this under "Methods".
- **Reguera–Tolsa** (2016): uniformly disconnected supports, d-1 < s < d. **Chousionis–Prat–Tolsa** (2016): density differences; not used.
- Inside the project: for d <= 58 or min(s,d-s) <= 14 the conjecture is proved for all measures, so there D2 is only a second proof for a smaller class. Its own range is d >= 59, s > 14, d-s > 14, and N052(a).
Verdict: Theorems 1, 2, 4 and Proposition 3 are new as far as I can tell. The words of the text ("NEW AS FAR AS WE CAN TELL") are correct.

## 9. Not checked

- Constructor C's text (Lemma 7) was not opened; (1.2) is proved in the table above. Constructor B's Theorem V and the other project results named in "Literature" were not checked.
- Of the literature I opened Ambrosio–Soner (Section 3), Mateu–Tolsa (Introduction, Section 3) and the introductions of Jaye–Nazarov(–Reguera, –Tolsa); of Vihtilä only the abstract and the statements of Theorems 5 and 6; the other papers are quoted from the sheets. The preprint cited for the "excess decay" was not opened.
- Standard facts that the text uses and that I did not prove: Fekete, Birkhoff and ergodic decomposition, Lebesgue points for doubling measures, one-third trick, David's theorem (boundedness ⇒ growth).
- My text 5.2 has not been read by anybody else. No explicit constants were computed; none are claimed.

## 9. Log
- 03:24 PT. **Section 1: OK.** Doubling, (1.1), weak limits, closure of H (the constant C_0' does not deteriorate, because limits of limits are limits of the original measures). (1.2): the kernel is ∇²|z|^{3−s}/((3−s)(s−1)), its Fourier transform is C ξξ^T|ξ|^{s−3−d} with C > 0 for 1 < s < d+1 (log for s = 3): positive definite, OK.
- **Class S, Lemmas 2.1, 2.2, 2.3: VALID (first pass).** *Closure:* tr T <= A_0 μ and T >= 0 give |T_ij| <= A_0 μ, so the limit matrix measure has a density τ; trace bounds, τ <= (s−1)^{-1}(tr τ)I and div-free are tested with functions and pass to the limit. *2.1:* Fekete, choice of k_n, Lebesgue point of τ for the doubling measure μ; constant τ_0 gives invariance along range τ_0; rank τ_0 >= s−1. *Here non-integer s enters:* rank >= m = floor(s) > s−1; for integer s one would only get the exponent s−1 and no growth of P. c_2 is independent of N. *2.2:* all terms o(U_j); V = 0. *2.3:* extremal interval I, k1 > 6/Q.
- 03:26 PT. **Section 3 (3.1, 3.2, 3.3 = Prop. 3, 3.4): VALID (first pass).** 3.1: pairs with |y−w| <= 2^{−M} cost C2^M u(2^{−M}) <= C2^{−M}T by 2.3; rank count (s+1)/(1−g) < m+2. 3.2: b* <= m+1 < s+1 (second use of non-integer s: m+1 < s+1); bad scales are few because T drops by a factor at each. k0-independence: M(k0) ⊂ M(1/2). Check with H^k on k-planes, s−1 < k < s+1: reflectionless, (G2), consistent with (3.3).
- **Section 4 (4.1–4.4): VALID (first pass).** Invariant measures on the compact space C(ν), S continuous; l continuous. 4.2: case κ = 0: (4.4) and both alternatives (sum unbounded / bounded) checked; case 0 < κ < 1: monotone rearrangement identity for w = v+η|x|, (4.5), (4.6), order of the constants δ → C' , G → η → n_1 (C' and G do not depend on η): correct; κ < 1 is needed for η^{1−κ−ε} → 0. 4.3: {dim V >= j} is open, minimal dimension, nearest point p, e ∈ V. β = dim V is the integer in (s−1,s]. 4.4 OK.
- 03:27 PT. **Section 5 (4.5, (5.2), Lemma 5.1): VALID (first pass).** Exponents: m−s+3γ/2 = −γ/2 in (5.4), γ+m+γ/2−s−1 = 3γ/2−α < 0 in (c); energy bound closes because |a_j| <= C(1+e_j(4)^{1/2}); strong L^2 convergence from e_j and h_j(δ) >= cδ^{s+1−k}; Liouville for (−Δ)^{α/2}V = const, α = s+1−m in (1,2), growth 1+γ < α: V affine. Third use of non-integer s: α > 1.
- 03:30 PT. **Section 6: VALID (first pass).** 6.1 (a) induction with the two-sided scale condition (at most (2K_0+1)N+K_0 scales without decay), (b) angles summable, (c) holes excluded by 4.4; (6.2) with C independent of N and K_7; 6.2: conservation of mass (alive cubes) gives both inequalities, θ_1 = θ_1(s,d,C_0); 6.3: K_7, η_0 do not depend on N, because the contradiction sequence may have any N_l and j_l is chosen after N_l; 6.4: stopped martingale bounded, counting gives N <= C(K_7,η_0)/θ_1; 6.5: (m+s)/2 < s against (G1). **Section 7: VALID (first pass).** Homogeneity of degree 3 removes Λ; the bound a_{k'} <= 2^{σ|k−k'|}a_k holds down to the truncation scale δ; Bessel by Schur's test; the average over Kc × supp μ gives one pair (x,k) with small b_φ for finitely many φ; diagonal; σ → 0 by Lemma 3.4. Corollary: OK.
  No error found in the first pass. Next: numerical tests (hierarchical measures with long 1- and 2-dimensional ranges, deep dips), second pass over 2.2, 4.2, 5.1, 6.3, sheets N041, N045, N050.
- 03:33 PT. **D2 version:** my diff shows only the status line, Theorem 4 with its "Meaning", Section 7a and the ledger. **Theorem 4: VALID (first pass).** (7.3): both cases (lower limit > 0, = 0) fine; I < ∞. *Schur:* for r' <= r the bound C(r'/r)/μ(B(x,r)) uses the L^1 bound of φ_{x',r'}, that is (Z2) at (x',r'); mass of B(x,2ρr) by (Z2) at (x,r). For r' > r the covering by balls of radius r'/2 gives ∫dμ(x')/μ(B(x',r')) <= C_ρ without doubling. So TT* is bounded on L²(Z). *Limit:* ν_l(B(0,1)) = 1 gives λ(B(0,1)) >= 1 (closed ball). (Z1) with N = l gives (G2) for fixed points and radii when l is large; the chain in 1.4 uses only finitely many radii, so (G2) holds for λ at all points of supp λ and all r > 0. (Z2) is required for ALL y in B(x,Nr), so the small-scale bound passes to all y; the large-scale bound at 0 is carried to all points by (G2) and doubling. So λ satisfies (G1) and (G2). Truncation δ/r_l < 1/l. Cosmetic: Z is the complement of a projection of a Borel set, so it is measurable for the completed measure; this should be said.
- 03:36 PT. check_hierarchical.py (R², s = 1.5): 41 words with long 1- and 2-dimensional ranges and dips, 150 random words: sum a_k²/(energy+Λ²) <= 1.92; the energy per scale does not decay if the flat ranges become longer (energy/sum = 1.0 to 1.95 for ranges of length 1 to 5). No contradiction to Theorem 2.
- 03:37 PT. check_long_ranges.py ((line) x nu_1, s = 1+b, b = 0.1 to 0.9; ranges up to 11 steps, density ratio down to 2.4e-4; 200 random words for each b): sum a_k²/(energy+Λ²) <= 5.5, bounded by a constant that grows only if s approaches an integer. Second pass over the text started.
- 03:43 PT. Second pass over the whole text D2 (Sections 1 to 7a) finished: every step derived again, no error. New remarks: Theorem 4 does not use (G1) of mu; Theorem 2 has a version for infinite measures (text in Section 5 of this report).
- 03:55 PT. Report closed.

**Final verdict: VALID (Theorems 1, 2, 4, the corollary, Proposition 3 and all lemmas).** Finished Wed Dec 30, 03:55 PT 2026.
