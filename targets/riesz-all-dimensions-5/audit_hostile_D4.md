Curated by Paata Ivanisvili

# Hostile audit of n050 D4: light points, half-spaces, density peaks (N041, N045, N050)

**Verdict.** All proofs are correct: Lemma 1.1, Theorem 9 and Corollary 10 (under (H_{n-1})), Theorems 11, 12, 13, 14 are proved as they are printed. **But the words around Theorems 13 and 14 claim more than the theorems give**, and this must be repaired: for a finite measure a "density peak" in the printed sense needs only *one* smaller radius with a much smaller density; the condition at larger radii is void. So dips, long ranges of decreasing density and inhomogeneous places in a valley are *not* harmless for the printed theorems (Section 2). The repair is easy: peaks in a finite window. The proof is the same and gives a stronger, quantitative Theorem 14* (Section 5, complete text), for which the words are true.

Text audited: n050_D4_audit_version.md, md5 641e873559c6c8fd0a58def0786ed642. Used: [D1]–[D3] (my audits: VALID), constructor C, Theorem 4 with 4.7 (branch, commit 0bb7173c5; read, with fix F2 of its audit). The report of the blind reader was not opened. Automated reader. Started Wed Dec 30, 06:06 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| Lemma 1.1 (outer force at a light point) | VALID |
| Theorem 9 (half-spaces) | VALID under (H_{n-1}); unconditional for n <= ceil(s)+1, s not an integer (R1) |
| Corollary 10 (holes) | VALID under (H_{n-1}); the same remark |
| Lemmas 3.1, 3.2, Theorem 11 (masses comparable up to a small power) | VALID |
| Theorem 12 (absolutely continuous measures) | VALID |
| Theorem 13 (no peaks) | VALID as printed; explanation wrong for finite measures (**F1**) |
| Lemma 5.1, **Theorem 14** (homogeneous peaks) | **VALID** as printed; "Meaning" partly and 6.1 wrong (**F1**); repaired and strengthened: Theorem 14* |
| 2.3, 6.2, 6.3, ledger | correct (Theorem X in `constructor_Z3.md` is not on the branch, not checked) |

*Is the hypothesis equal to the conclusion?* No. *Is the class larger than the known one?* Yes, but for N045 the printed class is much smaller than the text suggests (Section 2). *Measures outside:* Example A (Section 6), for every C_0, and also every restriction of it to a set of positive measure.

## 1. Order of the constants: no circle

- *Lemma 1.1:* C_0 (a) → c_1 (|E| <= g/8) → c_3 (shells) → c_2 (κ <= t_j/8, masses between the scales, first step of the recursion). All depend on s, d only.
- *Theorem 11:* N, σ from Lemma 3.1 for (2C_0, A), A = 2^{2s+5}C_0 → ε_0 = min(σ/2, 1/log_2(4N²)).
- *Theorem 13:* s, d, C_0 → contradiction with ε_1 = 1/j, C = j → law P → first ε fixed and j → ∞, then ε → 0.
- *Theorem 14:* C_0 → C_0' → C_1' (Lemma 5.1) → C_1, C_1'' = 2^{s+2}C_1 → contradiction with N = j, ε_2 = 1/j, C = j. C_1 is fixed before the sequence; correct. (One can take C_0' = C_0: R3.)

## 2. What a "density peak" is for a finite measure (F1)

**2.1.** Let μ be finite, 0 <= ε < s. Then (4.1) for all r_1 < r < r_2 is *equivalent* to
(2.1) μ(B(x,r)) <= C_0(r/r_1)^{s+ε}μ(B(x,r_1)) for all 0 < r_1 < r.
Proof: (r_2/r)^εθ(x,r_2) <= μ(R^d)r^{-ε}r_2^{ε-s} → 0 as r_2 → ∞. So the class of Theorem 13 consists of the measures whose mass at typical points falls at most like r^{s+ε_1} when one zooms in. Then θ(x,r) >= c(x)r^{ε_1} for small r. A dip of depth δ is possible only over a range r/r_1 >= (C_0δ)^{-1/ε_1}. A density that is *increasing* in r is excluded: an (s+a)-regular finite measure with a > ε_1 violates (4.1) at (x,1), although the text says that (4.1) holds for monotone densities.
**2.2.** In the same way (x,r) is a (C_1,ε)-peak iff θ(x,r) > C_1(r/r_1)^εθ(x,r_1) for *one* r_1 < r. So one dip makes all larger radii with a larger density peaks. In particular:
(P) if liminf_{ρ→0}ρ^{-s-ε_2}μ(B(x,ρ)) = 0, then *every* (x,r), r > 0, is a peak, and the hypothesis of Theorem 14 says that (Z1) holds at x at *all* scales, also in the valleys.
**2.3. N045.** Let R_μ be bounded, H^s(E) < ∞, μ(E) > 0. Points with positive lower density are excluded by Vihtilä. The other points are either slow (θ(x,ρ) >= c(x)ρ^{ε_2}) or have (Z1) at all scales by (P). The second case has a direct proof: a blow-up ν at a density point of the set of these points, along scales with θ >= c > 0, is nice, reflectionless and has (Z1) with (C_0,N) at all (y,r), y ∈ supp ν; if this were possible for N = j → ∞, take (y_j,r_j) with θ_{ν_j}(y_j,r_j) >= ½sup θ_{ν_j}, rescale, and get a nice reflectionless limit ≠ 0 with (G2), against Theorem 1 of [D1]. So for N045 the law P is needed only for the slow points.
**2.4. Where the text must be changed.** Section 4, "In words: … It may have a dip of any depth, it may increase or decrease … if r → θ(x,r) is monotone"; Section 5, "Meaning" (the word peak); Section 6.1, "at some smaller and at some larger scale" and "Dips of the density, long monotone ranges, and inhomogeneous places without a peak are harmless". For the printed theorems these sentences are false or empty; for Theorem 14* below they are true.

## 3. Step table

| Step | What I checked | Result |
|---|---|---|
| 1.1(a) | first i with θ(y,4ρ) <= 8θ(y,ρ/2) exists; growth by 8 per 3 octaves below, so the sum is <= CΛ. | OK |
| 1.1(b), claim | κ <= t_j/8 from (1.2); masses between the scales: \|x-z\| >= t_{i+1}/2, sum <= C m_0t_0^{-s} <= g/32; inside pairs 0, crossing pairs have distance >= κ, shell ν(Sh)(CΛ+g/16) with ν(Sh) <= εM(t); M(t_0/2) <= m_0. | OK |
| 1.1, end | a_{j+1} <= 4^sa_jexp(-c(g/Λ)a_j^{-1/s}), (g/Λ)a_0^{-1/s} >= c_2^{-1/s}; super-polynomial decay against ν(B(y',t)) >= ct^{d+1} a.e. Negation of (1.2) gives the exponent 1/(2s+1). | OK (C1) |
| Theorem 9 | J < ∞ from (a); limits 0, flat with 0 ∉ V, flat with 0 ∈ V; F is scale invariant; 0 ∈ supp ν is used only for ν itself. | OK |
| Corollary 10 | 0 need not lie in supp ν_*; the text uses Lemma 1.1 for ν_j and passes to the limit in the inequality. Correct. | OK |
| 3.1 | (a) limits with exponents s∓1/l near 0, ∞; (b) [D1, 7a] with A for 2. | OK |
| 3.2 | choice of r_1; min(t'/t,t/t') >= min(t'/r_1,r_1/t')min(r_1/t,t/r_1); 1+2N² <= 4N²; (2N)^ε <= 2; constant 2^{2s+5}C_0 suffices. | OK |
| 11 | geometric sum over k; pointwise in x, no measurability of r_1 needed. No additive term. | OK |
| 12 | A with 1/M <= dμ/dσ_i <= M and no singular part; ν = σ\|_A has bounded R; both descriptions of λ; ε <= ε_0(s,d,C_i'). | OK |
| 13, θ → θ^η | both cases 2r < r_2, 2r >= r_2. | OK |
| 13, P | x ~ law << μ_j; (4.1) with fixed ε is a closed condition on {θ_ν(0,1) = 1}. | OK |
| 13, Steps 1–4 | 4.1 below. | OK |
| 5.1 | sup on [r_1,r_2]; r_{1,j} → 0, r_{2,j} → ∞ by doubling; [D1, 3.4] needs (G1'), k0 <= ½. | OK |
| 14, peaks of θ^η | r_2 > 2r because (r_2/r)^s > C_1''. | OK |
| 14(a) | 4.2 below. | OK (R3) |
| 14(b) | Y is a property of all points and all radii, so it is invariant under S_ρ and τ_y; Steps 1–4 with 1_{Y^c}, also (I2). | OK (C2) |
| 14(c) | Σ_iP(f(2^i) > 2^{\|i\|/2}) <= Σ2^{-\|i\|}; with (G2) this is (G1'); no peak by 5.1; Steps 1–3 give (G1). | OK |

## 4. The deciding points, own derivation

**4.1 Theorem 13, Steps 1–4.** (I1) says: the image of P under S_ρ has null sets as P, and P(A) = E[1_A f(ρ)²] for every event A that is invariant under S_ρ. Let (4.2) hold on an invariant event Y' (C for C_0). (i) l = liminf_{ρ→0}f; S = sup_{ρ<=1}f <= C max(l,1), and E[1_{Y'}l²] <= liminf E[1_{Y'}f(ρ)²] = P(Y'), so S ∈ L²(Y'): this is the domination used below; no lower bound of the density is needed. (ii) limsup f <= Cl. On {l = 0} f → 0, so P({l = 0} ∩ Y') = E[1f(ρ)²] → 0. (iii) f(ρ')/f(ρ) ∈ [1/(2C),2C] for all ρ' <= ρ if ρ < ρ_0(ν); the exceptional event B_ρ = S_ρ^{-1}(B_1) shrinks to ∅, so P(B_1 ∩ Y') = E[1_{B_ρ∩Y'}f(ρ)²] → 0. (iv) R > 1: 0 = P(B_1 ∩ Y') = E[1_{B_1}(S_Rν)1_{Y'}f(R)²], so f(R) ∈ [1/(2C),2C]. (v) (I2) with 1{0 not good}: ν-almost every y is good; the density at y is comparable to that at 0 through B(0,n) ⊂ B(y,2n) ⊂ B(0,3n). So ν is AD-regular. All steps are correct, also for Y' = Y^c, which must be invariant under τ_y for (v); it is.

**4.2 Theorem 14(a): limits of homogeneous places.** (G2) passes to weak limits with the *same* constant: if ν_i → ν, y_i → y, y'_i → y' in the supports and ν_i(B(y_i,t')) <= C_0ν_i(B(y'_i,t')) for t' = (1+2ε)t, then
ν(B(y,t)) <= liminf ν_i(B(y_i,(1+2ε)t)) <= C_0limsup ν_i(B(y',(1+3ε)t)) <= C_0ν(B(y',(1+3ε)t)); let ε → 0 (closed balls).
So C_0' = C_0, and it is clear that C_1 is chosen before N, ε_2. For O: P(O∖Q_M) <= liminf P_j(O∖Q_M) = 0, O∖Q_M open in {θ_ν(0,1) = 1}. The null set is carried from scale 1 to all rational ρ by (I1).

**4.3 Lemma 1.1.** Let g = |F(y,σ)| and let m_0 = ν(B(y,2σ)) be too small. On balls B(y',t), t ~ t_j, around a typical y' the total force on φ1_{B(y',t)} in the direction F is g·M(t); the outer masses change it by <= g/4, masses at distance > κ by <= g/16. So the inner boundary layer of thickness κ must carry the force: ν(shell)·Λ >= cgM(t). Hence M grows by the factor 1+cg/Λ on each step κ = (32m/g)^{1/s}; with t_j/κ steps M(t_j/4) <= m exp(-c(g/Λ)t_j/κ), and the argument repeats with better and better constants: M(t) decays faster than every power at almost every y', which is impossible. The point is that force can be transmitted only by neighbours at distance < κ, and the growth bound Λ limits it. This is where light places next to heavy ones are controlled, without any lower bound.

## 5. Repair and strengthening: Theorem 14* (complete text)

"**Definition.** Let C_0,C_1,N,L>=1, mu finite, x in supp mu, r>0. (x,r) is a *local (C_1,L)-peak* if theta(x,r)>C_1max(theta(x,r_1),theta(x,r_2)) for some r_1 in [r/L,r) and r_2 in (r,Lr]. A point y in B(x,Nr) is *light* for (x,r) if mu(B(y',t))>C_0mu(B(y,t)) for some y' in supp mu cap B(x,Nr), t in [r/N,Nr]. (x,r) is *almost homogeneous* if its light points have total measure <=mu(B(x,r))/N; this holds if (Z1) holds. I(mu)=I(mu;C_0,C_1,N,L) is the set of the local (C_1,L)-peaks that are not almost homogeneous. (All these sets are universally measurable.)

**Theorem 14*.** Let 1<s<d, s not an integer, C_0>=1. There is C_1'(s,d,C_0), and for every C_1>=C_1' there are N,L,C>=1 depending only on s,d,C_0,C_1, such that for every finite measure mu with (G1)
int int_0^oo theta^2(dr/r)dmu<=C(liminf_{eps->0}int|R_eps mu|^2dmu+Lambda^2mu(R^d)+int int_{I(mu)}theta^2(dr/r)dmu).
If R_mu is bounded and the last integral is finite, then mu(E)=0 whenever H^s(E)<oo.
*Proof.* Let Lambda=1, C_1' the number of Lemma 5.1 for C_0, C_1''=2^{s+2}C_1. If the theorem fails for C_1, then for j=1,2,... there is mu_j violating the inequality with N=L=C=j; I_j=I(mu_j). As in constructor C, 4.7, there is delta_j>0 with
W_j=int int_{delta_j}^oo theta^eta(x,r)^2(dr/r)dmu_j>=(j/2)(int|R_{delta_j}mu_j|^2dmu_j+mu_j(R^d)+int int_{I_j}theta^2(dr/r)dmu_j),
and the proof of Theorem 4 of C gives a law P, a limit of the laws P_j of nu_{x,r}, (x,r) with the density W_j^{-1}theta^eta(x,r)^2 1_{r>delta_j}. As theta^eta(x,r)<=2^s theta(x,2r),
(5.2) P_j{(x,2r) in I_j}<=4^sW_j^{-1}int int_{I_j}theta^2(dr/r)dmu_j<=2^{2s+1}/j.
*(a)* Let r_1<1<r_2 be rational, f(rho)=theta^eta_nu(0,rho), O={nu: 1>C_1''max(f(r_1),f(r_2))}, open in {f(1)=1}. If nu_{x,r} is in O, then r_2>2 and theta(x,2r)>4C_1max(theta(x,r_1r),theta(x,r_2r)); so (x,2r) is a local (C_1,j)-peak of mu_j if j>=2/r_1, r_2. By (5.2) (0,2) is almost homogeneous for nu_{x,r} (constants C_0, j) outside an event of P_j-measure <=C/j. This property for j implies the one for every M<=j. Let Q_M be the closure of the set of all nu for which (0,2) is almost homogeneous with C_0, M. Then P(O minus Q_M)<=liminf P_j(O minus Q_M)=0. So P-almost every nu in O is in all Q_M.
Such a nu satisfies (G2) with C_0: let y,y' in supp nu, t>0, 0<eps<1, b=nu(B°(y',eps t)), M>=|y|,|y'|,3t,2/t and M>2(nu(B(0,3))+1)/b, and nu_i->nu almost homogeneous at (0,2) with C_0, M. For large i the light points of nu_i have measure <b/2<nu_i(B(y',eps t)), so there is y'_i in supp nu_i cap B(y',eps t) that is not light, and y_i in supp nu_i cap B(y,eps t). Hence nu_i(B(y_i,(1+2eps)t))<=C_0nu_i(B(y'_i,(1+2eps)t)), so nu(B(y,t))<=C_0nu(B(y',(1+3eps)t)); eps->0.
*(b), (c)* as in the proof of Theorem 14, with C_0'=C_0. []"

*Comments.* 1. Only radii in [r/L,Lr] enter. So dips of any depth, monotone ranges, inhomogeneous places without a local peak, and light dust of small total mass near a peak are now really harmless, and 6.1 becomes true. 2. The peaks with r >= diam(supp μ)/L, which every finite measure may have, contribute at most CΛ²μ(R^d); so I(μ) may be restricted to smaller r. 3. No local (C_0,L)-peaks at all: I(μ) = ∅; this is Theorem 13 with a finite window, for every C_0 (take C_1 >= C_0). 4. The inequality is quantitative: the Wolff energy is controlled by the transform and by the energy of the inhomogeneous peaks. 5. The text is mine; someone else should read it before it is used.

## 6. Examples

**A. A measure outside the class, for every C_0.** a = 10√d; r_0 = 1, r_{k+1} = 2^{-M_k}r_k, M_k → ∞ fast. A cube Q of generation k (side r_k) with mass w(Q)r_k^s, 2^{-k} <= w <= 1, contains n(Q) ~ w(Q)(r_k/r_{k+1})^s clusters, placed like a regular lattice, each of mass m_c ∈ [r_{k+1}^s,2r_{k+1}^s]. A cluster is a row of cubes Q_1,…,Q_{k+1} of side r_{k+1} at the points a i r_{k+1}e_1, with masses 2^{-i}m_c (the last one 2^{-k}m_c). μ = the limit measure.
- (G1): below the distance of the clusters a ball meets <= C of them; above it μ(B(x,r)) <= Cr^s(r/r_k)^{d-s}.
- For μ-almost every x, x ∈ Q_1 for infinitely many k (probability ½ each, independent). There θ(x,√d r_{k+1}) >= c, while θ(x,·) <= CL^{s-d}, CL^{-s} at distance log L on both sides (k large): a local peak for every C_1, if L >= L(C_1). So limsup θ > 0 almost everywhere, and μ lives on a set of finite positive H^s-measure: the situation of N045.
- (Z1) fails there for every C_0: balls of radius √d r_{k+1} at Q_1 and Q_i have the mass ratio 2^{i-1}, at distance a i r_{k+1}. The light points have mass >= μ(Q_1)/(8C_0), so (x,r) is not even almost homogeneous, if N >= 80C_0. The energy of I(μ) is infinite.
- *Hereditary:* at a density point of a set H, μ(H) > 0, all Q_i with 2^{-i} > 2η keep most of their mass; so μ|_H is outside, too. Blow-ups at typical points contain λ = Σ2^{-i}L^d|_{Q̂_i}, ratio 2^i at distance ~ i; (3.1) fails for every constant, so by the proof of Theorem 12 μ is not absolutely continuous with respect to such σ_i.
- It is no counterexample to N045: λ is a nonzero finite measure with exponentially small tails, and such a measure is not reflectionless (test X(y) = y: ½int int|y-z|^{1-s} > 0). So R_μ is unbounded. The class of Theorem 14 (and 14*) is not everything that can be treated by blow-up.

**B. In the printed class of Theorem 14, but in no earlier one.** μ = μ_1+μ_2, two (G2)-measures of equal mass and with the same constant, diameters <= 1/(10N), distance 1, with scale functions h_1 = h_2 for t >= N^{-3}, but h_1 ~ t^s, h_2 ~ t^{s+1/2} for small t (Cantor sets with different ratios; N >= 2, C_0 >= 2). A window B(x,Nr) with Nr < ½ sees one piece; for r >= 1/(2N) only t >= 1/(2N²) occurs. So every (x,r) is homogeneous, but (G2) fails, and (3.1) fails for ε < ½. So the class is really larger: (Z1) with a finite N compares only neighbours. For N045 this example is trivial (restrict to the pieces), for the inequality it is not.
**C. In the class of Theorem 14*, but not in the printed one.** Start with a sparse homogeneous Cantor measure: cubes of generation k with mass ~ r_k^s, r_{k+1} << r_k so that the density in the valley between r_{k+1} and r_k is smaller than every fixed small power of the scale. Divide each cube of generation k into cells of side ρ_k = r_k/k² (much larger than the distances of the children), coloured like a chessboard, and give the white cells k times fewer children than the black ones (all children have the same mass). The local peaks lie at r ~ r_k only, and there, for k >= N, balls of radius t >= r_k/N see many cells of both colours: (Z1) holds with C_0(d). In the valley, at scale ρ_k, neighbouring balls have the ratio k. By (P) all (x,r) are peaks in the printed sense, so the printed Theorem 14 does not apply for any C_0; Theorem 14* does (I(μ) contains only finitely many scales). The white cells have the mass fraction ~ 1/k, Σ1/k = ∞, so they cannot be removed by passing to a subset. This shows that F1 is not a question of words only.

## 7. Remarks and small points

- **F1 (to be fixed).** Replace Theorem 14 by Theorem 14* (Section 5), or change the sentences listed in 2.4 and add after (4.1): "For a finite measure (let r_2->oo) this says mu(B(x,r))<=C_0(r/r_1)^{s+eps}mu(B(x,r_1)) for all r_1<r."
- **R1 (Theorem 9, Corollary 10).** (H_{n-1}) is known for more cases than the text says: for s not an integer and n-2 < s < n-1 it is Jaye–Nazarov II, Proposition 3.3 (no nice reflectionless measure in R^{n-1} if n-2 < s < n-1). So Theorem 9 and Corollary 10 are *unconditional* for n <= ceil(s)+1, in particular for d = 3, 1 < s < 2. Further cases of N052(a) on the sheet give more pairs (s,n-1). This should be stated; it is the part of the text that is new without a hypothesis.
- **R2.** The reference to `riesz-random-zoom/constructor_Z3.md`, Theorem X, cannot be followed on the branch (only Z, Z2 are there). Not checked.
- **R3 (simplification).** (G2) is closed under weak limits with the same constant (4.2). So C_0' = C_0 here and in [D1], 1.4.
- **C1 (Lemma 1.1).** "nu(B(y',t))>=t^{d+1} for all small t" holds for t = 2^{-i}; for all t with the factor 2^{-d-1}. Harmless.
- **C2 (Theorem 14(b)).** Add "Y is measurable for the completion of P (its complement is a projection of a Borel set)".
- **C3 (Theorem 12).** Add "A is chosen so that the part of mu that is singular to sigma_i does not charge A".
- **C4 (Theorem 13).** Quote Theorem 4 of C with the fix F2 (no atoms).

## 8. What it gives for the sheets; novelty

**N041, N045 (s not an integer).** With Theorem 14* (after a second reading) one may add: "The Wolff energy is at most C times the energy of the Riesz transform plus Λ²μ(R^d) plus the part of the Wolff energy that comes from local density peaks at which light and heavy balls of the same radius lie next to each other." With the printed Theorem 14 only: "The inequality holds if at almost every point, at every radius that has a much smaller density at some smaller radius, neighbouring balls have comparable masses." Theorem 12: N045 holds for all measures that are absolutely continuous with respect to measures with comparable balls (for instance H^s on any subset of such a set); this is a clean new statement. Compared with the sheet (N041, inequality (iv)) the condition (Z2) at all points of the window is no longer needed. Not settled: measures like Example A with a finite energy of the transform (it is not known that they do not exist); no new pair (s,d). The capacity form is not touched.
**N050 (s integer).** Nothing: Theorems 11–14 need s not an integer (planes); Lemma 1.1 and Theorem 9 hold for integers, but give no rectifiability.
**N052(a).** Theorem 9 and Corollary 10 restrict nice reflectionless measures: contact points of holes have density 0, no support in a half-space with a contact point; unconditional for n <= ceil(s)+1 (R1).
**Novelty.** As far as I can tell from the sheets (no new search in the literature by me): Lemma 1.1, Theorem 9 without a lower density bound, Theorems 12, 14, 14* are new. Theorem 13 for finite measures is a statement on measures with μ(B(x,R)) <= C(R/r)^{s+ε}μ(B(x,r)) at typical points; close to constructor B (slow densities) and, for ε = 0, qualitatively to Vihtilä. The method (law P) is that of constructor C; the touching argument is Vihtilä's.

**Not checked.** Constructor C beyond 4.7 (its audit: VALID with F2); Theorem X (Z3); constructor B; of Jaye–Nazarov II only the statement of Proposition 3.3 was read in the source. No numerics: there was no doubt that a number could decide.

## 9. Log
- 06:15 PT. Text read; Theorem 4 of constructor C with its proof (4.7) read on the branch (commit 0bb7173c5). First derivation of every step.
  Proofs: **no error found** in Lemma 1.1, Theorem 9, Corollary 10, Lemmas 3.1, 3.2, Theorems 11, 12, 13, Lemma 5.1, Theorem 14.
  **Main point against the text:** the measures are finite, so theta(x,r_2) -> 0 as r_2 -> oo and the second term in (4.1) and in the definition of a peak is void. So (4.1) is a one-sided condition (the density may fall only slowly when one zooms in), and (x,r) is a "peak" as soon as the density is much smaller at ONE smaller scale. The explanations "it may have a dip of any depth", "dips, long monotone ranges and inhomogeneous places without a peak are harmless" (Sections 4, 5, 6.1) are not true for the printed statements. A repair is possible (peaks in a finite window); to be written out.
- 06:21 PT. Second pass over Lemma 1.1, Theorem 13 (Steps 1–4), Theorem 14 and my Theorem 14*: no error. Statement of Proposition 3.3 of Jaye–Nazarov II read in the source. Report closed.

**Final verdict: all theorems VALID as printed (Theorem 9 and Corollary 10 under (H_{n-1}), unconditional for n <= ceil(s)+1); the explanation of Theorems 13, 14 must be repaired (F1; repair: Theorem 14*).** Finished Wed Dec 30, 06:21 PT 2026.
