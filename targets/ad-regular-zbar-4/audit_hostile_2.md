Curated by Paata Ivanisvili

# N053 – second hostile audit of `targets/ad-regular-zbar-4/constructor_Y.md`

Start: Tuesday 29 December 2026, 9:51 PM PT. Status: FINAL, 10:16 PM PT (same day). The report of the first auditor was not opened.

## 0. Verdict

| Claim | Verdict |
|---|---|
| **Theorem Y** (γ is not entire) | **VALID**, both endings. No required fix |
| **Corollary (answer to N053: no)** | **VALID**, given (F) and (G), which I derived again. One recommended sentence (I1) connects it with the printed hypothesis |
| **Corollary (classification)** | **VALID** |
| Quoted (F), (G), (I), (J), (U), (L) | quoted correctly, proved in the generality that is used (Section 2) |

No fatal issue, no required fix; I1 recommended, I2–I4 cosmetic (Section 7). Consistency tests: in seven models the proof stops exactly at the step that uses the missing property (Section 3). No counterexample in discrete or formal models, with a reason (Section 5).

Object: `constructor_Y.md`, md5 8c2708ec56c2238512e74e7e1c41529c (431 lines when folded at 220 characters). [A] = `targets/ad-regular-zbar-kernel-3/constructor_A.md` (with errata), [A2] = `constructor_A2.md` of the same folder, [K2] = `targets/ad-regular-zbar-kernel-2/constructor_A.md`.

## 1. Complete reading, and three numerical tests

| Step | What I checked | Result |
|---|---|---|
| 0.1, uniqueness of λ, γ | formal series, lowest coefficient πν | correct |
| I.0(a), (a1), (a2) | components, boundary bumping, hexagons | correct |
| Lemma 0 | scaling of C, u, (0.1); L^p convergence; λ_k−d_k converges because of the coefficient of t² | correct; the constant C_0 does not even change in the limit |
| I.0(c), (1), (2) | d(u dz−C dz̄) = 0, tue^{tC}dz−e^{tC}dz̄ = −te^{tC}dg−d(z̄e^{tC}), (g∘f)′ = −u(f)f′−f̄ | recomputed, correct |
| Step 1(a), 2(a1), 2(a2) | compactness, flat length, lifts through critical points | correct |
| II.0(i)–(v), 1, 2 | ends, limits of lines, Radó, two ends above a high level | correct |
| II.3, 4 | choice of P̃, H; 𝒵 finite, not empty; Lemma 4.2 | correct |
| II.5 | Y compact, ω̃ locally constant, cycle b′, orientation in (5.1), formula (A) | correct (derived again) |
| II.6 | half turn y ↦ e^{πi/m}y, sign of every term in (6.2) | correct |
| II.7 | Watson, five directions, Phragmén–Lindelöf | correct |
| II.8 | line by line in Section 4 | correct |
| ★ Steps 1(b), 2(b)–(d), 3, second ending | Section 7 | correct |

**Numerical test 1 (discrete model with an exact law, `n053_Y_audit2_code/lattice.py`).** Unit atoms on a lattice Λ: C = ζ(z)−az, C(z+ω) = C(z)+bω̄, b = π/covolume, g′ = −CC′/b−C″/(2b), u = −z̄C′−g′ is Λ-periodic with u = K(z)+o(1) at 0. Then (1) holds for *all* loops with γ(t) = −(t/2b)∮e^{tC}C′²dz/∮e^{tC}dz (loop around one atom). In this model Steps 1(a), 2 and Sections 0, 1 of Part II are true (periodicity replaces compactness), so the mechanism predicts that γ cannot be entire. Result for the square, the hexagonal and a generic lattice: D has zeros T, and N(T) ≠ 0 at all of them (|N(T)| = 31 to 2·10⁴, far above the quadrature error): γ has poles. *Consistent.*

**Numerical test 2 (Sections 4–6, `rational.py`, `rational_hp.py`).** C = Σm_k/(z−a_k) with 4–8 random atoms, P̃ a large square, H a random half-plane, φ random. I traced the ascending lines from all critical points, took the highest pass in 𝒵, n from (5.1), and compared D_b(re^{iφ}) with the leading term of (A), e^{tw_0}·n·2i·z′(0)·Γ(3/2)r^{−1/2}. In 11 random cases with 𝒵 ≠ ∅ (3 of 14 seeds had 𝒵 = ∅) the quotient tends to 1 with an error O(1/r) (for example 1.047+0.057i, 1.024+0.026i when r doubles), so the critical point, the integer n *and its sign* are right. ⟨n, lim R_+^z⟩ was negative in all cases, as (6.2) says. (Four values of the first run were destroyed by cancellation; three of them are confirmed with 160 digits, for the largest r in one case the digits still do not suffice.)

**Numerical test 3 (`even.py`): two critical points ±ζ with the same critical value** (C a function of z², six atoms, signed masses; positivity is not used in Sections 4–6). For φ = 3.3 both passes are highest, n = −1 for both, and D_b/(leading term of (A)) = 1.217, 1.039, 1.020 for r = 20, 40, 80. For φ = 4.4 three further passes lie only 0.002 below the top; with all five passes and the same rule for the integers the quotient is 0.988 at r = 80. For three other φ the highest separating pass lies below the height 0 of the point ∞ (finite E), so M_0 > M̃ fails and the text claims nothing there; indeed the formula fails. *The half-plane is needed:* for a curve b that is symmetric under z → −z one has D_b ≡ 0 here, because C is even; the ends e, −e then get the same ω and all terms cancel. With b = ∂(P̃∩H) they add up, as (6.2) says.

## 2. Interfaces to the older theorems

I compared every quotation with [A], [A2] and derived the proofs of [A], Sections 3 and 4, and of the parts of [K2, Section 5] used there again.

| Quoted | Source | Same generality? | Result |
|---|---|---|---|
| (F) | [A, Theorem 1] | same definition of AD-regular (bounded or unbounded support), of "T_K bounded" (truncations), of blow-up limits (s_i/diam E → 0), of C_ν, u_ν, λ, γ | correct |
| (G) | [A, Theorem 2] | ν AD-regular with unbounded support, T_K need not be bounded; formal power series; the germ of γ at 0 is the formal series | correct |
| (I) | [A, Corollary 5] | "one flat blow-up limit" with arbitrary x_i ∈ supp ν, r_i > 0; curve of positive length | correct. No circle: Corollary 5 uses Theorem 2 only |
| (U) | [A, (3.1)] | A depends on C_0 only | correct; the short proof in the text is complete |
| (J) | [A2, 3.3] | the text gives the complete proof | correct; T(2r) and log M(r) ≤ 3T(2r) |
| (L) | [A, 3.5] | recomputed from the jumps: −2is cos s+2i sin s = −2i sin s·tγ | correct |

*Normalization.* λ enters only through u = u_ν−λ. In the limit λ_k−d_k converges because of the coefficient of t², γ does not change (C and u have degree 0 under dilation, both derivatives scale by the same factor, no rescaling of t). A constant added to C multiplies (0.1) by e^{ta}. *Constant of AD-regularity:* for ν_k → ν′ take x_k ∈ supp ν_k, x_k → x; then ν′(B(x,r)) ≤ lim C_0(r+ε) and ν′(B(x,r)) ≥ ν′(B̄(x,r−ε)) ≥ C_0^{−1}(r−2ε), so C_0 itself survives. *Unbounded support* of ν′: from ν′(B(0,R)) ≥ R/C_0 for all R. *Supports:* as stated.

**Own derivation of (F) at the two places that had "small fixes" ([A, Lemma 4.5, Claim 2], errata F1, F2).** Notation of [A]: k(w) = 1/w+jw̄/w² = 1/(w−jw̄), j² = 0, atoms m_P at z_P (scaled, max m_P → 0 as i → ∞), e_P(t) = Π_{P′≠P}(1+tm_{P′}k(z_P−z_{P′})) modulo t^{M+1}.
*Splitting.* Let |z_P| < r_0 and ρ > 4r_0+8A. Put h_i(z) = Σ_{|z_{P′}|≥ρ}m_{P′}k(z−z_{P′})−V_i−jU_i and ε_i(z) = Σ_{r=2}^M(−1)^{r−1}(t^r/r)Σ_{|z_{P′}|≥ρ}(m_{P′}k(z−z_{P′}))^r for |z| < ρ/2. Then exactly
 e_Pe^{−tV_i−jtU_i} = Π_{|z_{P′}|<ρ, P′≠P}(1+tm_{P′}k(z_P−z_{P′}))·e^{th_i(z_P)}·e^{ε_i(z_P)} (mod t^{M+1}).
*F2.* On B(0,ρ/2) every coefficient of ε_i and of ∇ε_i is at most C(max m)^{r−1}Σm_{P′}(|z−z_{P′}|^{−r}+|z−z_{P′}|^{−r−1}) ≤ C(ρ)·max m → 0. So with ψ_i = φe^{th_i}
 S_i(φ) = Σ_mt^mΣ_{|S|=m+1}(Πm_P)ψ_i[S] + Σ_mt^mΣ_S(Πm_P)(ψ_i(e^{ε_i}−1))[S],
and the second sum tends to 0 by [A, (4.5)], which is linear in the C¹ norm of the function. *F1.* The mean over P ⊂ Q_i^* of the coefficient of t in e_Pe^{−tV_i−jtU_i} is j(U_{Q_i^*}−U_i) = O(i^{−2}). The near atoms contribute to it at most C(ρ) (those in Q_i^* cancel, k is odd; the others give the mean of a function ≤ C(ρ)+Cl(P)). So the mean of h_i over Q_i^* is bounded. As Q_i^* ⊂ B(0,2A) ⊂ B(0,ρ/4) and |∇h_i| ≤ C(ρ) on B(0,ρ/2), h_i is bounded there. This is where ρ > 8A is needed. The rest (off the diagonals continuity, near the diagonals (4.5) with p = 1+1/(2M)) is as in the text. **(F) holds with these two corrections;** I also derived again (4.1)–(4.5), Lemmas 4.1–4.4, Claim 1, the bound V ≤ C(1+max V^θ) and the step M → ∞ (|γ_m| ≤ C(C_0,m) from B = tγA with [A]_1 ≥ c; ε_0 does not depend on M). No further correction.

*Remark for the final answer.* The printed question assumes ‖T_μ1‖_{L^∞(ℂ∖supp μ)} < ∞, not boundedness on L²(μ). For AD-regular μ this is enough: for x ∈ E and 0 < ε ≤ diam E compare T_ε1(x) with the mean of T_μ1 over B(x,ε/4) (E has area 0); the difference is at most Cμ(B(x,ε))/ε+C∫_{|x−w|>ε}ε|x−w|^{−2}dμ ≤ C. So all truncations T_ε1 are uniformly bounded, and since K is odd the T(1) theorem gives boundedness on L²(μ).

**(G), own derivation.** Lemma 3.2 (Azuma with fixed κ_1 > 0, threshold K_1+κ_1m, sum ε(K_1) → 0; bad cubes have total length ≤ Cε(K_1)σ), Lemma 3.3 (P′(0) = 2πiν(B(x,r)) ≠ 0), (3.9) (loss σ^{1/4} on ∂U), Proposition 3.4 (periods of w_s on a cell ≤ Cσ^{3/2}e^{Re((s+N)V_i)}, C_U/σ cells, |s+N|C_U ≤ ¼; then s → 0) and 3.5 (q integer valued and real, so ν is locally a sum of parallel lines; [K2, Theorem D] or: at a point of Z at most two half-lines meet, both must be there because of the logarithm in u, and two different lines give different principal values of u). No gap. A second, different proof of (F) (without divided differences, by linearization at lines) is in `blind_reconstruction_A_second.md`, Section 5; I read it for its structure only.

## 3. Consistency tests: which step fails for which measure

| Model | Law, γ | Where the proof must stop, and does |
|---|---|---|
| M1. length on a line | (0.1), γ has poles | γ is not entire, so I.0(a) is not available: E is not purely unrectifiable, X has two components, C′ ≡ 0; Step 1(a) is false, p is bounded |
| M2. N ≥ 2 parallel lines | (0.1) fails at t² (the principal values of u differ on different lines). The loop law (1) is empty (no loop separates E) | I.0; the loop law alone does not see lines, so total disconnectedness is really used |
| M3. area on a disc \|z\| < R | (0.1) with λ = 0, γ = 0; outside C = πR²/z, u = πR²z̄/z²−πR⁴/z³, g′ = πR⁴/z³, N_b = 0 | the lower density bound: blow-ups at small scales tend to 0, so Lemma 0 and Step 1(a) fail (flat length to the circle of radius δ/4 is ~δ → 0); lifts reach E after finite flat length; p is bounded (II.1 fails) |
| M4. one atom in an external field, C = 1/z, u = K(z)+Σ_kγ_k(k+1)!z^k | (1) for all loops, with *any* polynomial γ = Σγ_kt^k (checked: error 10⁻³¹) | Steps 1(a), 2, II.0, II.1 are true; II.2 fails: only one finite end. So polynomial γ does occur in a wider class, and "two different ends" is a necessary input |
| M5. atoms on a lattice, or a row ℤ with C = π cot πz+ηz, η ≠ 0 | (1) for all loops, exact | everything up to II.7 has an analogue; prediction: γ has poles. True (test 1; for the row D(T) = 0, N(T) = −1.24+7.56i at T = 1.106+0.081i, and at two more zeros) |
| M6. *any* ν with its own C = C_ν (for example length on the 4-corner Cantor set) and the formal pair g = F∘C, F entire, u := −g′−z̄C′ = −(F′(C)+z̄)C′ | (1) with γ = 0 for all loops, since N_b = ∮e^{tC}F′(C)dC = 0 | all of Part I, II.0–II.7 and 8(b) are true, (8.5) reads Σn·F(w) = 0. Only 8(a) fails: u ∉ L²_loc, because \|u\| ~ \|e+F′(C)\|\|C′\| near e ∈ E. In 8(c) the first sum is then exactly R̄ and does not tend to 0 |
| M7. δ_1−δ_{−1} (signed), g = (λ−C)z | (1) for all loops, γ = Ψ′/Ψ−λ, Ψ = e^{−t}(I_0(t)+I_1(t)), infinitely many poles | bounded E: ∞ lies at finite height, Step 1(a) fails near ∞; no contradiction with the statement |

*Conclusion.* In every model the proof stops at a step that uses exactly the property the model lacks. M4 and M6 are the sharpest tests: they show that II.2 (two finite ends) and 8(a) (u ∈ L²_loc near *all* ends at once) cannot be omitted, and the text uses both at the right place.

## 4. Section 8, line by line (own derivation)

**8(a).** Fix a critical point ζ, m = order of C−C(ζ). For generic φ exactly m lines start at ζ, and no critical point lies on them for x > 0 (0(v)). Number them by the sector at ζ in which they start; for φ ∈ [0,2π) this gives a measurable labelling i = 1,…,m. For (x_0,φ_0) with φ_0 generic the i-th lift exists without critical points on (0,x_0], so the branch f_i continues along this segment and, by openness, along all segments with (x,φ) near (x_0,φ_0). Hence (x,φ) ↦ ℓ_{i,φ}(x) = f_i(C(ζ)+e^{−iφ}x) is defined and real-analytic on an open set that contains all (x,φ), φ generic. *Injective in (x,φ,i):* C(ℓ) = C(ζ)+e^{−iφ}x gives x and φ; if two lines with the same φ have the same point at x, go back along the segment: on (0,x] the lifts are unique, so they agree near ζ and i is the same. *Jacobian:* dA(w) = x dx dφ, dA(z) = |f_i′(w)|²dA(w), |ℓ′(x)| = |f_i′(w)|. So Σ_i∬|u(ℓ_{i,φ}(x))|²|ℓ′_{i,φ}(x)|²x dx dφ over the lines that stay in B̄(0,N) equals ∫_{image}|u|²dA ≤ ∫_{B̄(0,N)}|u|²dA < ∞ by (0.3). The set of these (φ,i) is measurable (countably many closed conditions, x rational). Fubini: for almost every φ the integral over x is finite for all these i. The exceptional null set is the union over the countably many ζ and over N ∈ ℕ; it does not depend on b, H, P̃. A line with a finite end is bounded, because ℓ is continuous on [0,∞) with a finite limit. **Correct.** (Near x = 0 there is no problem: |ℓ′|²x ~ x^{2/m−1}.) Only u ∈ L²_loc is used, not (U).

**8(b).** N_b+γD_b = 0 and (A) for F = g, z with the same b, w_0, s, ε give (8.2); the factor |γ(re^{iφ})| = O(r^d) multiplies the error of D_b. Watson's lemma: ∫_0^εe^{−rx}dR ~ ΣA_lΓ(1+l/m)r^{−l/m} for R = ΣA_lx^{l/m} near 0. The left side of (8.2) has the expansion Σ_βr^{−β}[B_{βm}Γ(1+β)+Σ_kγ_ke^{ikφ}A_{βm+km}Γ(1+β+k)], β ∈ (1/m)ℤ, β ≥ −d+1/m; the right side is O(e^{−cr}). Elimination from the largest power down: all brackets are 0. This is (8.3). (8.4): (d/dx)^kx^{β+k} = (β+k)…(β+1)x^β. I checked the four cases; for β = 0 the terms B_0 and γ_0A_0 do not occur in (8.2) and vanish because Σ_in_j^i = 0; for β = −1,−2,… one of the factors β+1,…,β+k is 0. *Half turn:* on the valley side w = w_0−e^{−iφ}x, so (−d/dw)^k = e^{ikφ}(d/dx)^k; both R^g and R^z are values of ℛ^g, ℛ^z at the same y = e^{iπ/m}x^{1/m}, for all j at the same time (the turn w−w_0 ↦ −(w−w_0) is the same for all ζ_j). ℛ^g+γ(−d/dw)ℛ^z is meromorphic at y = 0 and vanishes on a segment, so it vanishes. At y = x^{1/m} it is (8.5), and by real-analyticity (no critical points on the rays, 0(v)) it holds for all x > 0. Differentiation and (2) give (B); the conjugation needs that all n_j^i are real. **Correct.**

**8(c).** With χ ≥ 0, ∫χ = 1: R̄ tends to the conjugate of Σn_j^ie_j^i, so do its means. |u(f)f′| = |uℓ′|, and by Cauchy–Schwarz X^{−1}∫_X^{2X}|uℓ′|dx ≤ X^{−1}(log 2)^{1/2}(∫_X^{2X}|uℓ′|²x dx)^{1/2} → 0 by (8.1); the ends are finite by 4(b). For the operator terms d/dw = e^{iφ}d/dx, k+1 integrations by parts, R bounded on [1,∞): O(X^{−k−1}), also for k = 0 (γ_0 = 0 anyway). Hence Σn_j^ie_j^i = 0. **Correct**, and it contradicts (6.2), where ⟨n,Σn_j^ie_j^i⟩ < 0.

## 5. Attempts to construct a counterexample (discrete and formal models)

*Class.* E closed, C and g holomorphic on X = ℂ∖E, u := −g′−z̄C′, and the loop law (1) with an entire γ. M4 and M6 show that (1) alone allows entire γ. I tried to keep in addition u ∈ L²_loc, or u = m(z̄−ē)/(z−e)²+O(1) at atoms e, and two points in E.
1. *Atoms, γ polynomial (or of exponential type 0): impossible, by an argument independent of the text.* Let e be an atom, f_e the local inverse of C near w = ∞, f_e(∞) = e. For the loop around e (1) says ∮e^{tw}Φ_e(w)dw = 0 for all t, Φ_e = (g∘f_e)′+γ(−d/dw)f_e′. So Φ_e has no negative powers of w; from u = m(z̄−ē)/(z−e)²+O(1) one gets g′ = mē/(z−e)²+O(1), so Φ_e(∞) = −ē and Φ_e ≡ −ē near ∞. X is connected: continue f_e along C(path) from one atom e to another atom e′. The relation is local in w, so it persists, and −ē = −ē′. Contradiction. (No critical points, no directions φ, no compactness are used. For E without atoms this argument is not available; Sections 3–8 of the text replace it.)
2. *Rows of atoms.* C = π cot πz has the finite asymptotic values ∓iπ, so Step 1(a) fails, and one may hope for an entire γ of type > 0. All admissible g′ are −zC′−π cot πz+e_1(z), e_1 entire and 1-periodic. D(t) = 2i sin πt; γ is entire iff N(k) = 0 for all integers k ≠ 0. This leads to S(k) = 2πi for all integers k ≠ 0 and S(0) = 0 for a function S that is of exponential type 0, because e_1 is entire in e^{±2πiz}. Such a function does not exist (S−2πi would vanish at all integers k ≠ 0, so S ≡ 2πi). No counterexample.
3. *Lattices, rows in a linear field, rational C, signed pairs:* γ has poles (tests 1–3, M5, M7).
4. *Cancellation of the highest passes.* A counterexample would need ΣΣn_j^if_j^i ≡ 0 for the curve b in (almost) every direction. This does happen for curves b adapted to a symmetry (test 3), so the danger is real. It is excluded by the choice of b: with ω = 1_H on the ends, every term of ⟨n,Σn_j^ie_j^i⟩ = ΣΣ(ω(e_j^{i+1})−ω(e_j^i))(⟨n,e_j^i⟩−a_0) that is not 0 is negative.
I found no counterexample, and item 4 explains why none can be found with cancellations.

## 6. The points that decide the validity (own derivation)

1. *A pass of 𝒵 above M̃ exists.* p is unbounded above near every e ∈ E: otherwise all ascending lines from points z_k → e leave D within the flat length max_{∂D}p−p(z_k), so p(z_k) → −∞ (Step 2(a1)), exp(e^{iφ}C) extends by 0 continuously to E∩D, and Radó's theorem makes E∩D discrete. By compactness of 𝒦 (II.2) two finite ends e_1 ≠ e_2 are joined at height ≥ p(z)−a. If H separates e_1, e_2 and no pass of 𝒵 lies above min_{c_0}p > M̃, then ω̃ is locally constant along c_0, but ω̃(z_1) ≠ ω̃(z_2). The order of choices (P̃, then z, then D_i, then e_i, then H) is consistent.
2. *ω̃ jumps only at lines through 𝒵.* If z_k → z and ℓ_k → ℓ, then e(ℓ_k) lies in the same clopen part of E as e(ℓ) (0(iii)); if z has several lines, they branch at one critical point z_* ∉ 𝒵, where all ends have the same ω. Critical points outside 𝒵 may be infinitely many and at all heights ≥ s; they are harmless.
3. *(5.1), (A), (6.1) are used with the same numbering for all ζ_j:* the valley i lies between the hills i and i+1 in counterclockwise order, the integer of the valley i is ω(e^{i+1})−ω(e^i), and the half turn w−w_0 ↦ e^{iπ}(w−w_0) carries the hill i to the valley i for every j at once. So R_+^z = ΣΣn_j^if_j^i with (6.2). (Confirmed numerically, tests 2 and 3.)
4. *Section 8(a),* see Section 4: the only place where u ∈ L²_loc enters.

## 7. Issues (none fatal, none required for the validity)

- **I1 (recommended; 0.2, first corollary).** The printed question assumes that T_μ1 is bounded off the support, not that T_K is bounded on L²(μ). Add: "*If μ is AD-regular and |∫K(z−w)dμ(w)| ≤ M for all z ∉ E = supp μ, then T_K is bounded on L²(μ).* For x ∈ E, 0 < ε ≤ diam E, the truncated integral T_ε1(x) differs from the mean of T_μ1 over B(x,ε/4) (E has area 0) by at most Cμ(B(x,ε))/ε+C∫_{|x−w|>ε}ε|x−w|^{−2}dμ(w) ≤ C. So |T_ε1| ≤ M+C on E for all ε, and since K is odd the T(1) theorem applies. Hence the corollary answers the question in its printed form, for supports that are not rectifiable as well as for purely unrectifiable ones."
- **I2 (cosmetic; Lemma 0).** "The constant may change by a factor": it does not change (Section 2 above). The sentence "so the factor occurs only once" can go.
- **I3 (cosmetic; 8(a)).** For given φ there are m lines from ζ. Write "the map (x,φ,i) ↦ ℓ_{i,φ}(x), i = 1,…,m the number of the sector at ζ in which the line starts, is injective", and "each f_i is holomorphic on an open set that contains the segments (C(ζ), C(ζ)+e^{−iφ}x] for all generic φ and all x".
- **I4 (cosmetic; II.2).** Say "z_i in the interior of D_i" in the statement (it follows from p(z_i) > max_{∂D_i}p).
- **I5 (remark).** Positivity of ν is used only for (F), (G), the compactness of 𝒦 and ν(E∩D) > 0; Sections 3–8 of Part II use only (1), u ∈ L²_loc, total disconnectedness, the projection theorem and Steps 1(a), 2.

**★ parts (second ending).** Read as well: 1(b), 2(b) (clock → ∞ by the conditional Borel–Cantelli lemma), 2(c) (E[T_{j+1}−T_j|𝓕_j] = δ_j²/32, density of the bad times ≤ ε²/(c_1c_2) < 1/q), 2(d), Step 3 (|u| ≤ A from (U); W(τ) ≠ 0 for all τ > 0). Correct. So there are two endings that do not depend on each other.

**Not checked:** `notes_O.md` (not needed), the theorems of Hytönen–Kairema, David–Semmes, Besicovitch, Radó (quoted correctly, hypotheses satisfied). The first audit and the blind reports on this text were not opened. Before this audit I had read `constructor_S.md` and `scouts/E.md` (another route, unfinished); nothing of them was used.

## 8. The question of the sheet; novelty

(1) *Answer.* Jaye and Nazarov (IMRN 2018, p. 2) ask for an AD-regular measure on an unrectifiable set for which the conclusion of their Theorem 1.1 holds. By (F), (G), Theorem Y and I1 there is none: for AD-regular μ in the plane boundedness of T_K, K(z) = z̄/z², on L²(μ) implies uniform rectifiability (and is equivalent to it, by David and Semmes). So N053 is answered completely, with "no". The chain needs (F) and (G) of `ad-regular-zbar-kernel-3`; both have a hostile audit, a blind reconstruction and now my own derivation. Open and not claimed: quantitative constants, measures without the lower density bound (there the answer is different, by Jaye–Nazarov), other kernels of the family k_t.
(2) *Novelty.* Two searches (29 December 2026: arXiv and web, "Huovinen transform", "z̄/z²", "AD-regular", "uniformly rectifiable", works after Jaye–Merchán 2022, Tolsa's survey 2026) found no such theorem and no example. New as far as I can tell: Theorem Y and the corollaries. Credit: reflectionless measures and compactness (Jaye–Nazarov), steepest descent, Radó and Besicovitch as quoted; the use of the ends of the lifts of rays and of a half-plane that separates them is new to me.
