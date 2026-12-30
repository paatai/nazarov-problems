Curated by Paata Ivanisvili

# Hostile audit of n050 D3: integer n, all codimensions, comparable ball masses without the growth condition (L) (N050)

**Verdict: VALID.** Theorem 7, Theorem 6*, Theorem 5*, Proposition 7.2 and all lemmas are proved, given [D1] = n041_D2_audit_version.md and [D2] = n050_D2_audit_version.md (my audits: VALID) and the two theorems quoted in [D2] (Edelen–Naber–Valtorta, Azzam–Tolsa). I derived every estimate twice and looked for hidden uses of (L): there is none. No gap had to be closed. Eight small points with complete texts (Section 6): one line is missing in the proof of Lemma 5.1, the rest is cosmetic, optional or credit.

Text audited: n050_D3_audit_version.md, md5 f540c1c5dab9e4a0c4333381aa7f780e (frozen). n050_D3_blind_reconstruction.md was not opened. Automated reader. Started Wed Dec 30, 04:25 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| 1.1 (force constant F(x,r), (1.1)), 1.2, 1.3 | VALID |
| Lemma 2.1 (monotonicity formula with errors) | VALID |
| Lemma 3.1 (P stays bounded on a range of length cA), Lemma 3.2 (choice of the scale) | VALID |
| Lemma 4.1 (place with almost constant Θ), Lemma 4.2 (one flat (n-1)-dimensional sheet) | VALID |
| Lemma 5.1, Corollary 5.2 (mean value property at every point of the support) | VALID (C1: one line to be added) |
| Lemma 6.1, 6.2 (normal stress: heights >= cA^{-1/2}) | VALID |
| Lemma 7.1, Proposition 7.2 (heights <= A^{-3/4}; so u <= A_1 r²T) | VALID |
| Lemma 8.1, 8.2 (upper exponent < n+1 without (L)) | VALID |
| **Theorem 7** (both exponents, constants depending on n, d, C_0 only) | **VALID** |
| **Theorem 6\*** (reflectionless + growth + (G2) ⇒ AD-regular) | **VALID** (with [D2]) |
| **Theorem 5\*** (N050 for all E with comparable ball masses; general μ) | **VALID** (with [D2]) |
| 10.1, 10.2, ledger (nothing claimed without (G2)) | correct |

## 1. Order of the constants: no circle

- *Lemma 3.1:* Q_1 (absolute) → bound of P on [Q_1t_*,1/Q_1], valid for every B_a with c_aB_a <= 1/4 and A_min >= CB_a → C_a (does not contain B_a) → B_a = 2^nC_a → c_a = 1/(4B_a) → A_min.
- *Sections 3–7:* K = C_1^4 → contradiction sequence ν_j, A_j → ∞ → η = A_j^{-1/4}, L_j = [A_j^{1/2}] → constants C of (4.2), (4.3), (5.1), c_N, c_N' (n, d, C_0 only) → I_0, j_0 (compactness, Lemma 7.1) → N ~ 2log_2A_j steps → j → ∞. Needed lengths: A^{3/4} <= cA (steps of 4.1), L log A <= A^{3/4} (5.1), I_0+log A << L/4 (7.2). All hold for large A.
- *Lemma 8.2:* δ = 1/4 → ε', l, G → ε_M → 0 → N_M (after C'_{ε_M}, C_{ε_M}) → N_* >= N_M → M → ∞ → λ.
- *Theorem 5\*:* as in [D2]; the constants of (ii), (iii) depend on Λ/ε_0, which is fixed before A_*, e_0, I.

## 2. The nine places named in the text

1. **(1.1), (1.2): size of F. Correct.** L_{x,R}(X)-L_{x,r}(X) = (int X dν)·int_{4r<|z-x|<=4R}K(x-z)dν(z) by antisymmetry, so F(x,r) = F(x,R)+O(ΣP(t)/t), and F(x,R) is read off with a bump of scale R: |F(x,R)| <= C(u(R)/R+RT(R)). With R = A_jt: u(R)/R <= 1/t; RT(R) <= C_a/R+RA_j and RA_j = A_j²t <= 1/t exactly when t <= 1/A_j. So F = O(1/t) = O(P/t) on t <= 1/A_j, not O(A/t); all later scales are chosen below 1/A_j. The point is that F is *one* vector for all test fields of a ball; at a scale R >> t the large energy A is divided by R.
2. **Lemma 3.1: bootstrap. Correct.** e(x,t) <= C[B_a+((t_*/t)²+t)A] and Θ >= cAP give PE-errors CΓ(t)Θ, ΣΓ <= 5 independently of B_a (c_aB_a <= 1/4, A_min >= CB_a). So Θ(t) <= CΘ(1/Q_1) <= CA·P(1/Q_1) and P(t) <= Θ(t)/(cA) <= C. Outside [Q_1t_*,1/Q_1] P changes by <= Q_1^{n-1}. The resulting C_a does not contain B_a. In words: with dominating energy the density of energy cannot increase towards small scales.
3. **Lemma 3.2: it stops. Correct.** R(r') >= (K/2)R(r), K/2 > 1; q(r') <= 2C_a/R(r)+2(r'/r)²q(r) <= 2C_a/j+q/2, so q <= (4C_a+1)/j for ever and 3.1 applies again. P(r_i) < C_1^{-4}P(r_{i-1}) needs more than 4 halvings, so u(r_i) >= 2^{-i}u(r_0) >= (r_i/r_0)^{1/4}u(r_0), against u(t) <= C_νt^{1/2}. This is the only use of (G1') at small scales.
4. **Lemma 4.1: length. Correct.** Θ ∈ [cA,CA] and a factor 1-η per step: <= C/η = CA^{1/4} steps of <= 3L_j scales, together CA^{3/4} (and log_2A at the start) << c_aA. Lower bound for Θ_y(t): the procedure has stopped. Upper bound: ψ(|z-y|/(lr)) <= ψ(|z-x|/r) for |y-x| <= ηr, l = 1-4η (checked in both cases), then (4.1). Result: |Θ_y(t)-Θ_{y'}(t')| <= CA^{3/4} for *all* y ∈ supp ν ∩ B(0,1); here (G2) is used (all points have Θ ~ A).
5. **Lemma 5.1(c). Correct.** b is needed on supp ν only, where |w| <= M'. b = ω_0^{1/2}g^{1/2}, g = C_2M'±wω/ω_0 ∈ [C_2M'/2, 3C_2M'/2], ω/ω_0 smooth because ω_0 >= cρ^{1-n} on supp ω; so |b-b'|² <= Cρ^{1-n}(M'|y-z|²ρ^{-2}+|w-w'|²/M'). Pairs |y-z| >= M': |w-w'|² <= 4M'², number of dyadic scales <= log_2(16ρ/M') <= C log A because M' >= ρ/A. Pairs |y-z| < M': |w-w'| <= |y-z|. If b(z) = 0 the bound holds too. One line on the scales below 2^{-2L_j} is missing: C1.
6. **Lemma 7.1(b). Correct.** (5.5) in units t_l, divided by S_l: |V_l-AV_l| <= CA^{-1/4}sup|V_l|+Cρ_1/(AS_l), and AS_l >= A^{1/4}. A priori |V_l| <= C(1+ρ)/S_l <= C(1+ρ)A^{3/4}; three applications gain A^{-3/4}. The margin is large: any S_l >> 1/A would do.
7. **Lemma 6.1. Correct.** If the normal energy δ is small and P(t_5) < c_1 at a largest t_5, then most points of B(x,1/2) are, at mutual distances >= 2t_5, a Lipschitz graph over W, so they are covered by Ct_5^{1-n} balls and carry mass <= CP(t_5) <= Cc_1: contradiction. So P >= c_1 at all scales and u = ∞. For products H^{n-1}×σ the constant is explicit: Section 5.
8. **Lemma 8.2, Steps 1–3. Correct.** Window: 2^{N_*} maximizes E(t)t^ε on t >= 2^N (finite by (G1')), so T(2^{N_*}) <= C_εE(2^{N_*}). max_{i<=N_*}E <= 2^{2εN_*+C}E(2^i) for all i (two cases), so (8.3). Good scales: F* grows by <= (½+δ/8)l per block, altogether by >= (½-ε)N_*-1. For good i >= 2εN_*: u(2^{i-K}) <= (C'_εN_*2^{-2εN_*}+CG2^{-3K/2})P(2^i). So on the good part of the window the small scales have small energy, which replaces u <= CP. The limits of good scales form a compact set of P-measure >= 3/4, so one λ has all properties.
9. **Section 9(iii). Correct.** At scales with D >= ε_0: P_j(t) <= C(Λ/ε_0)t from (G1), so near-diagonal parts are small uniformly; tails <= C(Λ/ε_0)/R; limits are in M(0). In [D2, 3.1(e)] h_j(δ) → c h_*(δ) for fixed δ.

## 3. The other steps

| Step | What I checked | Result |
|---|---|---|
| 1.2 | K·(X-X') = k(y-z)ᵀ½(DX+DX')(y-z)+O(a_0r^{-2}\|y-z\|^{3-n}); three remainders P#h, r²Th, r\|F\|h. | OK |
| 1.3 | (a·ζ)(a'·ζ) >= ½[(a·ζ)²+(a'·ζ)²]-½\|a-a'\|²\|ζ\|²; [D1, (1.2)] for s = n >= 2; b only on supp ν. | OK |
| 2.1 | X = ψ(y-x), DX = ψI-β²ŷŷᵀ; tJ' = t^{1-n}int[β²p-(n-1)ψp]; δ_t-δ_ρ = O(P); p_{ρ'} >= p_ρ gives the direction of the inequality. Numerically checked (Section 7). | OK |
| 3.1, end | t_* <= 2^{1-c_aA}: if not, P(t_*/2) <= 2^{n-1}C_a < B_a. | OK |
| (4.1), (4.2) | e <= C on [2^{-c_aA/2},1/A] for *every* x ∈ supp ν_j; real scales between dyadic ones. | OK |
| 4.2 | [D1, 2.2(i),(ii)] needs only P'_j, T'_j = O(1) and u'_j(1) → ∞. (4.3)/A → 0 ⇒ the density function of (μ,τ) is constant in x ∈ supp μ and ρ ⇒ equality ŷ·τ(y)ŷ = tr τ(y)/(n-1) for all x ∈ supp μ ⇒ supp μ-y in an eigenspace of dimension <= n-1. P ~ 1 ⇒ dimension n-1, supp μ = W, (tr τ)μ = cH^{n-1}. | OK |
| Consequences of 4.2 | compactness in (y,t); both inclusions of the Hausdorff distance. | OK |
| 5.1(a), (b) | Ψ''+(n-2)Ψ'/q = κ_{2ρ}-κ_ρ, Ψ = 0 for q >= 2ρ; the identity for K·(X-X'-X_2+X_2'); D²Φ:τ = (n-1)^{-1}p(κ_{2ρ}-κ_ρ)-ωδ; F-terms. Numerically checked. | OK |
| 5.1(d) | averaging over θ turns Σdef into int def dt/t <= CA^{3/4}+CL, because def+C >= 0; \|a(2^{-N_1}θρ_1)\| <= C2^{-L/4}Aρ_1. | OK |
| 5.2 | v affine, \|Dv\| <= 1: apply (5.1) to e = direction of each component. | OK |
| 6.2 | X = vζ², K·(X-X') = k[\|vζ-v'ζ'\|²-v·v'(ζ-ζ')²] >= …; cut-off error Ct^{-2}u(t)int\|v\|² = CA H²h; all other terms CHh. | OK |
| 7.1(a), (c) | non-degeneracy from 4.2; V_l asymptotically equicontinuous, so one function V on W_* (no several sheets); mean values for all ρ_1 ⇒ V harmonic; growth 3/2 ⇒ V affine; W' is an (n-1)-plane. | OK |
| 7.2 | H^(t/2) <= max(2^{-1/2}H^(t), A^{-3/4}); 2log_2A+1 steps stay above 2^{-L/4}. P <= 2^{n+1}r²T is trivial. | OK |
| 8.1, 8.2 Step 4 | [D2, 1.1(c),(d)] uses (L) only for u_j(1) <= C and u_j(δ) → 0; both follow from (8.4). E_j(t) <= Ct^{1/8} gives Q_j ∈ C³. | OK |
| Theorem 7, 6* | T <= CE, u <= A_1r²T <= CP, geometric decay; then (L) holds with constants (n,d,C_0) and [D2, Theorem 6] applies. | OK |
| Theorem 5*, (i), (ii), (iv) | list of all uses of (L) in [D2]: no atoms (now assumed), u <= CP for limits (now Theorem 7), near-diagonal terms for μ (now (G1)), Lemma 1.1 (now 8.2), Theorem 6 (now 6*). Complete. | OK |

## 4. The decisive chain, own derivation

Let ν be reflectionless, P ~ 1 and u ~ A >> 1 on many scales below r = 1, tidal field O(A).
**(a) What the equation says.** For fields X of scale ρ, |int DX:τ_ρdν| <= C sup|DX| h(ρ) (1.2), while |τ_ρ| ~ A. So τ_ρ/A is almost divergence-free: ν behaves like a varifold of dimension <= n-1 with tension A (largest eigenvalue <= tr/(n-1), (1.3)).
**(b) One sheet.** Θ/A is almost non-decreasing in ρ with error 1/A per scale. At a place where Θ is almost minimal over A^{1/2} scales, Θ is constant up to A^{3/4}, so int def dt/t <= CA^{3/4} at *every* point, and the measure is one flat sheet at all these scales.
**(c) Coordinates are almost harmonic.** For w = e·(y-x), X = w∇Φ-Φe: DX = wD²Φ+(e⊗∇Φ-∇Φ⊗e), and the last bracket is antisymmetric, so DX:τ = wD²Φ:τ exactly. With Φ radial, Δ_{n-1}Φ = κ_{2ρ}-κ_ρ: int w p(κ_{2ρ}-κ_ρ)dν = O(M+ρ)+O(int|w||ω|δ_ρ), and the last term is <= CM(def+log A) by positivity (1.3). Summation over L/4 scales: |mean of w| <= C(M A^{-1/4}+ρ_1/A).
**(d) Decay.** So heights V = v/S with S >= A^{-3/4} converge to a harmonic function, H(t/2) <= ½max(…): after 2log_2A scales H <= A^{-3/4}.
**(e) Normal stress.** The normal components give ½int int_{B(y,t/4)²}|v-v'|²k <= C(A H²+H)h, and the left side is >= c_NPh, because a measure with u < ∞ is not (n-1)-dimensional at its smallest scales. So H >= cA^{-1/2}.
(d) and (e) contradict each other. All errors in (a)–(d) are of relative size A^{-1/4} or smaller, the contradiction has the room A^{-3/4} against A^{-1/2}. So no constant is critical. *Where the integer n matters:* the self-energy of an (n-1)-sheet is logarithmic, |y-z|²k = |y-z|^{1-n}; this makes A large and the coordinates harmonic.

## 5. Examples (attempts to refute)

- **E1. (n-1)-flat over a long range, product case.** ν = H^{n-1}×σ, σ a probability measure without atoms in a ball of radius δ << 1 of R^{d-n+1}. (G2) holds if it holds for σ; P ~ 1, u ~ log(1/δ) at scale 1. The normal field is c_n'int(ξ-η)|ξ-η|^{-2}dσ(η), c_n' = π^{(n-1)/2}/Γ((n+1)/2), so int ξ·F dσ = c_n'/2 for *every* σ: never constant, never reflectionless. The normal stress of Lemma 6.1 is exactly c_n' per unit area, independent of δ and σ (n = 2: 2). So 6.1 is sharp, and a flat thick sheet contradicts 6.2, as it must.
- **E2. Planes with small clusters, in equilibrium with others.** ν = H^{n-1}×Σ_{k∈Z}σ_0(·-ke_1), supp σ_0 ⊂ B(0,δ): (G1), (G2), h ~ r^n for r > 1, (n-1)-flat on [δ,1]. The other clusters give the linear field (π²/3)(ξ_⊥-ξ_1e_1)+…, so (in this linear approximation, good for small δ) equilibrium needs int ξ_1²dσ_0 >= 3/(2π²), δ >= 0.39: no long flat range. For long ranges the tidal field is too weak, whatever σ_0 is. Agrees with Theorem 7.
- **E3. Sheets that split** (heuristic computation)**.** Two sheets of equal density at distance r(x) repel each other with force ~ 1/r; tension A gives A r'' ~ 1/r, so r ~ A^{-1/2}|x|(log)^{1/2}: a V-shaped pair with heights A^{-1/2} at *every* scale. So (6.2) is sharp in the power of A, and the decay 7.1 is false for such a pair. It is excluded only by Lemma 4.1: Θ is twice as large at the junction as on one sheet, so (4.3) fails. The selection of the place is therefore necessary, and it is done before 5.1. Inside the range [2^{-c_aA},1] only C splittings are possible, because Θ >= cA there.
- **E4. A light sheet that splits off** (mass fraction < A^{-1/4}) would not be seen by (4.3). (G2) forbids it: all balls of radius t have mass >= h(t)/C_0. This is a real use of (G2), and the reason why the method does not extend to general sets.
- **E5. Known reflectionless measures.** n-planes: all statements hold, u ~ P ~ r²T, exponent n. Equally spaced n-planes in an (n+1)-plane: T = ∞, not in M(k0), k0 <= ½. (n±1)-planes are excluded by (G1').
- **E6. Kernel test.** For z̄/z² (n = 1) one disc is reflectionless (its field is 0 inside), and h is constant on [1,∞), a 0-flat range of infinite length. For n = 2 take the product with a line and the odd kernel z̄³(y²+|z|²)^{-5/2} on R×C. So Theorem 7 and Proposition 7.2 are false for this kernel. The proof fails in 6.2: k(v-v')·(v-v') >= 0 is lost. So positivity of the normal stress is used where it must be.
- **E7. Sets for Theorem 5\*.** [0,1]^{n-1}×C with C a Cantor set with long 0-dimensional and 2-dimensional ranges: (G2), (L) fails. For n = 2 this is the case C ⊂ R², n = 1, where the result is known (Léger); my energies (D2 audit): 1.1 to 1.5 (max D)² for each dip, for every depth. No contradiction.

## 6. Issues with complete texts (none fatal)

- **C1 (Lemma 5.1, one line to be added after "All scales below are in [2^{-L},1], where P<=C, e(x,.)<=C").** "In sums over all small scales the terms with t<2^{-2L} are negligible: sum_{t<2^{-2L}}P(t)<=u(2^{-2L})<=CA, so sum_{t<2^{-2L}}tP(t)<=C2^{-2L}A<=rho and (M')^{-1}sum_{t<2^{-2L}}t^2P(t)<=C2^{-4L}A/M'<=M', because rho>=2^{-L}, M'>=rho/A and CA^3<=2^{2L} for large j." (There P need not be bounded; the estimates in (b) and (c) are written with "<=C rho" and "<=CM'" for sums that go down to 0.)
- **C2 (1.3; cosmetic).** Add "it is enough that b is defined on supp nu". It is applied in 5.1(c) to such a b.
- **C3 (Lemma 4.2; cosmetic).** After "By (4.3)" add "(the functions rho^{1-n}int psi(|y-x|/rho)p'_{j,rho}dnu'_j/u'_j(1) differ by at most CA_j^{-1/4} for different x and rho)".
- **C4 (Proposition 7.2; wording).** Replace the bracket by "(Since M(k0) is contained in M(1/2), it is enough to treat k0=1/2.)"
- **C5 (notation).** c_1 is the constant of (L) and a small number in Lemma 6.1; K is the kernel, the number C_1^4 (Section 3) and an index (Section 8). Use other letters.
- **C6 (10.2; optional).** n=1 follows from n=2: "If sigma is reflectionless for z/|z|^2 in R^d with (G2), then H^1 x sigma is reflectionless for n=2 in R^{d+1}, because int_R z(y^2+|z|^2)^{-3/2}dy=2z/|z|^2, and (G2), (G1') pass to the product (h(r)~r h_sigma(r)). So Theorem 7 holds for n=1 too."
- **C7 (Theorem 5\*; optional).** As in [D2] it is enough that (G1) holds and liminf int|R_eps mu|^2dmu<oo.
- **C8 (credit).** Besides Allard: matrix-valued stationary measures, L. Ambrosio, H. M. Soner, Ann. Scuola Norm. Sup. Pisa 25 (1997), 27-49 (Section 3). For the choice of a place with almost constant density: A. Naber, D. Valtorta, Ann. of Math. 185 (2017) (cited in Edelen-Naber-Valtorta as [NV17]; not opened).

## 7. Numerics (n050_D3_audit_code/; only where a sign or an order of magnitude decides)

- check_identity_5.py (n = 2, d = 3; curve thickened to radius δ = 1/8 … 1/128, not reflectionless, so the term int X·Rν dν is added exactly). Formula behind Lemma 2.1: error 0.27, 0.07, 0.03, 0.023, 0.022; (5.2): error/(M+ρ) = 0.006 to 0.014 for a normal e and 0.001 for a tangential e; the algebraic identity for D²Φ:τ holds up to 10^{-7}. Meanwhile A grows from 3.6 to 9.1 and the main term from 0.7 to 1.55. So the errors are O(1), not O(A): this is the decisive claim.
- check_flat_ranges_3d.py (n = 2, d = 3, hierarchical measures on grids up to 128³). Normal stress of 6.1, minimum over lines, divided by Ph: 1.25, 1.54, 1.73, 1.85, 1.91 for a string of growing length with 3-dimensional small scales (exact limit 2 by E1), >= 1.25 for all 12 words, while the total energy of the small scales grows from 1.9 to 6.6. Energy int|Rμ|²dμ/(max D)²: 3.7, 8.4, 13.0 for 1, 2, 3 dips with 1-flat ranges in different directions; 3.9 to 4.1 for one dip of depth 4 to 8. Each dip costs a fixed energy, as Theorem 5* predicts for the case that [D2] left open.

## 8. N050: what is answered, what is open; novelty

**Sheet.** Theorem 5* answers N050 for *all* sets E, 0 < H^n(E) < ∞, for which the balls of the same small radius with centres in supp H^n|_E have comparable measure, in every codimension, without any condition on the density. It replaces Theorem 5 of [D2]; "Not covered: k_1 = 0" and 7.1 there must be deleted or changed. It is not a full answer: sets with light and heavy parts at the same scale remain open (d >= 60, n >= 15, d-n >= 15, vanishing lower density); E4 shows that the method really needs (G2). For n = d-1 the full answer is known (Nazarov–Tolsa–Volberg 2014), for AD-regular E see N046. Suggested sentence: "If the balls of equal small radius with centres in E have comparable H^n-measure, the answer is yes for all 1 <= n < d." For N051/N052(b): Theorem 6* reduces reflectionless measures with (G1), (G2), s = n, to AD-regular ones.
**Novelty.** Theorems 7, 6*, 5* are new as far as I can tell (search of 30 December 2026, see the D2 report: no result for sets with vanishing lower density in codimension > 1). The tools are classical for stationary varifolds (monotonicity, harmonic coordinates, pinching); new is their use for the measure itself, with the logarithmic self-energy as a large tension, and the comparison with the normal stress. Credit is fair after C8.

**Not checked.** The proofs of the two quoted theorems (Edelen–Naber–Valtorta, Azzam–Tolsa); David's theorem (growth); no explicit constants (none are claimed). [D1] and [D2] are used in the frozen versions; the points of my two reports on them should be included in the final text. C6 has not been read by anybody else.

## 9. Log
- 04:30 PT. Whole text read and derived once.
  Places 1–4: **OK (first pass).** (1.1)–(1.3): F(x,R)-F(x,r) = int_{4r<|z-x|<=4R}K(x-z)dnu; with R = A_j t the force constant is O(1/t) exactly for t <= 1/A_j. Lemma 2.1: signs and DX = psi I - beta² y^y^T correct. 3.1: the final constant C_a comes from Theta(t) <= C Theta(1/Q_1), independent of B_a; then B_a = 2^n C_a, c_a = 1/(4B_a). 3.2: R grows by K/2, q stays <= (4C_a+1)/j; no infinite descent because u(r_i) >= (r_i/r_0)^{1/4}u(r_0) against u <= C t^{1/2}. 4.1: <= C A^{1/4} steps of <= 3A^{1/2} scales. 4.2: equality in the monotonicity formula at every point of the support.
  Places 5–9: **OK (first pass).** 5.1: identity (b), D²Phi:tau, square root b on supp nu, log A from M' <= |y-z| <= 16 rho, sum over L/4 scales. 6.1, 6.2, 7.1 (three iterations for m(rho)), 7.2: A^{-1/2} <= H against H <= A^{-3/4}. 8.2: windows, good scales, (8.4). 9(iii).
  No error found in the first pass. Next: second pass, place by place, with own derivations and examples.
- 04:36 PT. Second pass over all nine places and all lemmas: every estimate derived again, no error. Numerics: check_identity_5.py (n = 2, d = 3, thickened curve, field g = R nu included): the formula behind Lemma 2.1 and (5.2), (5.3) hold with an error that stays bounded (0.02; 0.014 (M+rho)) while A grows from 3.6 to 9.1. check_flat_ranges_3d.py: Lemma 6.1 constant >= 1.25 for all words, 1.25 to 1.91 for a string of growing length (exact limit 2 for a product), energy of the small scales grows; each dip with a 1-flat range costs energy 3.7 to 4.7 (max D)^2.
- 04:41 PT. Report closed.

**Final verdict: VALID (Theorems 7, 6*, 5*, Proposition 7.2 and all lemmas; one line to be added in the proof of Lemma 5.1).** Finished Wed Dec 30, 04:41 PT 2026.
