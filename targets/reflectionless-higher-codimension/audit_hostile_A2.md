Curated by Paata Ivanisvili

# Hostile audit A2: `reflectionless-higher-codimension`, part 2 (N051, N052(b), 2 <= n <= d-1)

Audited file: `constructor_A2.md`, md5 b8f1f851d4c02a179701dba4ddfb341c (restored version, 04:30 PT). Work: 22 December 2026, 04:25–04:45 PT. Two complete readings.
Of the `blind_*` files for part 2 I opened none. Notation as in the audited file: Σ = supp μ, S = singular set, u = potential, 𝓡 = 𝓡(d,n,c_0,C_0); [A] = `constructor_A.md` (part 1, verified and recorded, see `AUDIT.md`).

## 0. Verdicts

| Claim | Range | Verdict |
|---|---|---|
| Theorem 8 (dimension gap for S): (a) content bound, dim_H >= n-1+α, Minkowski dimension <= n-α'; (b) many separated points; (c) criterion at infinity | good pairs | **VALID** |
| Theorem 9 (regularity scale comparable to dist(x,S)) | good pairs | **VALID** |
| Theorem 10 (extremal line) | good pairs | **VALID**; wording of the "equivalence" (G4) |
| Theorem 11 (weighted minimality) and Remark 6.6 | all 2 <= n <= d-1 | **VALID**; three standard facts need references (G5) |
| Statements (M1)-(M3) in 7.1 | good pairs | **VALID**, but they are formal consequences of the theorems (G4) |
| Status paragraph, "S close to a set of dimension at most n-1" | good pairs | true, but proved in the file only for (n-1)-planes; proof in G2 |

No gap. The case 2 <= n <= d-2 of N051 and N052(b) stays **open**; status of both problems: partial. Sections 7.2 and 7.3 are remarks; the file says so, and I do not count them as claims.

## 1. What is used

- [A]: 3.3-3.5, 4.3, Proposition 9.1, Lemmas 7.6 and 9.9, Theorems 5, 6(a),(b), 7(b). All of this is verified (audit, blind reconstruction, third reading). Theorems 8-10 use the restriction to good pairs only through these statements.
- The key input is the continuity of μ -> S(μ): limits of singular points are singular ([A, 3.5(a)]), and every singular point of a limit measure is a limit of singular points ([A, Lemma 9.9]). I went through both again. Second proof of the latter: if S(μ_j) does not meet B(y,δ), then ∂[Σ_j] = 0 there, so ∂[Σ] = 0 there, and y is not in S(μ) by [A, 9.4].
- No circular use: part 1 does not use part 2.

## 2. Theorem 8

- *3.1.* n(ε) is a minimum of positive integers, and N is invariant under translation and scaling. The balls B̄(x_i,ε) have mutual distances >= 2ε >= εε'. Correct.
- *3.2, choice of ε_j.* G is positive, because g(δ) >= δ^{n-1}, and it decreases to its limit as ε -> 0. Case G -> 0: there is δ in [ε,1] with g(δ) < min(2G(ε),G(ε_0)), because G(ε) is a positive infimum below G(ε_0); δ >= ε_0 is impossible, and G(δ) >= G(ε). So both cases give scales with g(ε_j) <= C_*G(ε_j), and these tend to 0. Correct.
- *(3.1).* n(ε_j) >= N_j(ε)n(ε_j/ε), and ε_j/ε lies in [ε_j,1], so g(ε_j/ε) >= G(ε_j). The power of ε is right: ε_j^{1-n}/(ε_j/ε)^{1-n} = ε^{1-n}. Correct.
- *Limit.* A finite 5ε-separated set in the open ball B(0,1/2) is approximated by 4ε-separated sets of S(μ_j) in the closed ball. So S(μ)∩B(0,1/2) has at most C_*ε^{1-n} separated points **for every** ε <= 1/8. Its H^{n-1} measure is finite and 0 is in S(μ), against [A, Theorem 6(a)]. Correct. (It even has finite upper Minkowski content of order n-1.)
- *3.3.* n(8ε_1) >= 2ε_1^{1-n} is possible, because g(8ε_1) -> infty. Two balls of step k have distance >= 2ε_1^kr also if they come from different balls of an earlier step. The measure estimate holds for all centres z and ρ < r. All constants depend on the class only. Correct.
- *Upper bound.* Porosity ([A, 7.6]) with cubes of Σ; the subcube that misses S lies in Q, because the cubes are nested. Correct.
- *3.4.* The proof is by contraposition; the choice ε'_K = ε_{2^{n-1}K}/2 gives exactly Kε^{1-n} points with distances >= 2ε in the blow-down, and distances >= ε before the limit. "S bounded": K = 1 and ε < 1. Planes: the projections of the points stay (ε/2)R'_j-separated, because the points are within o(R_j) of V. Correct up to a trivial point (G6).

## 3. Theorem 9

Compactness with S(ν_j)∩B(0,j) = empty; the limit has S = empty by [A, 9.9], so it is flat by [A, Theorem 6(b)]; upper semicontinuity of E. The case S(μ) = empty (dist = infty) is included. Correct.

## 4. Theorem 10

- *5.1.* D_μ(x) is invariant under translation and scaling, and c <= D_μ(x) <= L. The infimum is attained at 0 for a limit measure, and (5.1) holds. Correct.
- *5.2.* This was a point to attack: λ_0 is an infimum over all of 𝓡, and the blow-down ν_∞ belongs to 𝓡 with the same constants, has 0 in S(ν_∞) because ν is not flat, and satisfies the inequality at **all** y in S(ν_∞), because the points R_jy_j leave B(0,1). So it competes. Correct.
- *5.3.* All vertices belong to S(μ), so (5.1) applies to them. ℓ_i >= ir forces |x_i| -> infty. A path from 0 to x_i of length <= (1+o(1))|x_i| with steps <= 1/k converges to the segment, and each point of the segment is a limit of vertices. S is closed. The values of u on the segment follow from the two inequalities. Correct.
- *5.4.* |ke+z|-k -> z.e. Correct. *5.5.* [A, 9.1] with M = L; u(te) = -λ_0t, so the inequality reads u(y)+λ_0y.e <= -cr; the closure of P adds only points of S. Correct.

## 5. Theorem 11

- *6.1.* The first variation bound with X = ∇u_ε is the one of [A, 5.2]; ∇u_ε -> 0 on A, ∇u_ε -> ∇u at H^n-a.e. point of Y. The measures λ_ε are supported in the compact set spt M, so no mass is lost. Correct.
- *6.2.* The hypothesis H^n(spt Y∩Σ) = 0 is used here: almost every x in A has a neighbourhood without points of Y. In this neighbourhood [A] is a cycle on the connected sheet P, so it is [P]. The boundary term ∫_Pζη.∇u_ε tends to 0. ||M||(Σ) = 0, because Σ has dimension n. Correct.
- *6.3.* P is C^{1,1/2}: the angle between T_yP and T_{y'}P is at most C|y-y'|^{1/2} by the decay of E. Any Hölder exponent β > 0 would do. The cone inequality gives (ρ^{-n-1}m)' >= -Cρ^{-1/2}, and m is monotone, so the limit Θ exists and is finite. The blow-up is a minimizing cone with boundary [T]; the facts behind this are in G5. The passage to the limit in (6.2) is right: ∇u is bounded, converges locally uniformly off T, and ||M_0||(T) = 0.
- *6.4.* The slice W_0 lies in the unit sphere, so its tangent planes are orthogonal to z; det(pp^*) = 1-|z_T|^2 = |z_N|^2 on z^⊥, and by the Cauchy-Binet formula the Jacobian of p on an n-dimensional subspace of z^⊥ is at most |z_N|. With p_#W_0 = [T∩B(0,1)] this gives the inequality. Correct; equality for half-planes, so the constant b in the theorem is sharp. Numerical check: `code_audit_A2/check_calibration.py`, A and B.
- *6.5.* Radial weights and the differentiation theorem. Correct. For n = d-1 the statement agrees with the divergence theorem (b is half the area of the unit sphere S^n).
- *Remark 6.6.* Correct; H^n(Z∩S) = 0 is automatic, because H^n(S) = 0 for all pairs (`blind_reconstruction_A.md` of part 1, 7.4).

## 6. Literature and novelty

Searched 04:29-04:34 PT: arXiv list "reflectionless" and "measure" (up to November 2026); web searches on the size of the singular set of reflectionless measures, on microsets and lower dimension, on dimension gaps for non-flat sets, on weighted minimality of level sets.
- *Theorem 8.* No earlier statement on S for reflectionless measures was found. **The mechanism is known, and more precisely than the file says.** Fraser, Howroyd, Käenmäki and Yu (Proc. Amer. Math. Soc. 147 (2019), 4921-4936) prove that the lower dimension is the smallest dimension of a microset, and ask (Question 7.3) for a microset with finite H^s measure, s the lower dimension. Balka, Orgoványi and Rutar (arXiv:2412.20594, Theorem B, Theorem 3.8) answer this: every compact set of lower dimension β has a weak tangent with P^β < infty. Proposition 3.2 is this statement for a compact class of sets instead of one set. Results of the type "a class of sets closed under limits, none of them of finite H^k measure, has dimension >= k+α" are also known: Bishop-Jones for k = 1, and G. David, Publ. Mat. 48 (2004), 187-225, Theorem 1.8.
- *Theorem 11.* The reference to Nachman-Tamasan-Timonov (SIAM J. Appl. Math. 70 (2010), Theorem 2.6) is correct. That a minimizing cone with an n-dimensional plane as boundary has density at least 1/2 is classical (Allard 1975); 6.4 is a different inequality with a similar proof. No version of Theorem 11 in higher codimension was found.
- *Theorems 9, 10.* Compactness arguments; not found in the literature for these measures.

Verdict: Theorems 8-11 are new as statements on reflectionless measures, as far as I can tell; the method of Theorem 8 is known.

## 7. Required fixes (all minor, fully specified)

- **G1 (credit, Section 8, Theorem 8).** Add: R. Balka, V. Orgoványi, A. Rutar, *On the uniformity and size of microsets*, arXiv:2412.20594, Theorem B; J. M. Fraser, D. C. Howroyd, A. Käenmäki, H. Yu, Proc. Amer. Math. Soc. 147 (2019), no. 11, 4921-4936, Question 7.3; G. David, Publ. Mat. 48 (2004), 187-225. Replace "with one more step (...)" by "Proposition 3.2 is the analogue of Theorem B of Balka-Orgoványi-Rutar for a compact class of sets".
- **G2 (Status, first paragraph).** "S is close to a set of dimension at most n-1" is proved in 3.4 only for (n-1)-planes. The general statement is true and follows from (a): *let V be closed, dim_H V < n-1+α, x_0 in Σ, R_j -> infty, and sup{dist(y,x_0+R_jV): y in S∩B(x_0,R_j)} = o(R_j). Then μ is flat.* Proof: otherwise a blow-down μ_∞ at x_0 has 0 in S(μ_∞), and S(μ_∞)∩B(0,1) ⊂ V by [A, 9.9]; this contradicts (a). The same argument allows (n-1)-planes V_j that depend on j: since 0 is a limit of singular points, the planes (V_j-x_0)/R_j converge along a subsequence to a plane through 0. Insert this, or restrict the sentence to planes.
- **G3 (Theorem 11, wording in the Status and in `MAIN_READY_2.txt`).** "Among all chains modulo 2 with the same boundary" needs the hypothesis H^n(spt Y∩Σ) = 0; and on A the weight |∇u| means the one-sided value bκ. By Remark 6.6 a more general form holds: if Y\Σ is carried by a compact set that meets Σ in an H^n-null set, then bμ(A) <= ∫_{Y\Σ}|∇u|dH^n + bμ(Y∩Σ). [Apply 6.6 to Z = [A]+Y, and μ(A) <= μ(Z∩Σ)+μ(Y∩Σ).]
- **G4 (Theorem 10 and 7.1, "equivalence").** λ_0 is defined only if 𝓡 contains a measure that is not flat. State what is proved: *if there is such a measure, then there is one with (1.1), and for no measure with (1.1) does u >= -λ_0y.e hold on Σ.* The three "equivalent forms" are formal consequences of this, of Theorem 8 and of [A, Theorem 5]; they should not be presented as independent results.
- **G5 (6.3, references and details).** (i) Compactness of rectifiable chains modulo 2: Fleming 1966, (7.4), (7.5), (10.1). (ii) The limit is minimizing and the masses converge: write M_ρ-M_0 = ∂R_ρ+S_ρ with M(R_ρ)+M(S_ρ) -> 0 in a ball and compare M_ρ⌞B(0,t) with M_0⌞B(0,t)+S_ρ⌞B(0,t)+⟨R_ρ,t⟩; only the flat convergence of the chains is needed, not the C^1 convergence of the boundaries. (iii) Convergence as varifolds: the first variation of M_ρ is bounded by the mass of its boundary, so Allard's compactness theorem for integral varifolds applies (Ann. of Math. 95 (1972), Theorem 6.4); the limit is an integral varifold with the mass of M_0, hence the varifold of M_0. (iv) M_0 is a cone: use also the fields h(z)ζ(|z|)z with h homogeneous of degree 0; they are tangent to T.
- **G6 (3.4, last case).** B̄(x_0,2R'_j) must lie in the open ball B(0,R_j): take R'_j = (R_j-|x_0|)/2-1. That S is unbounded for a measure that is not flat is also in [A, Theorem 7(b)].
- **G7 (outdated or superseded).** H^{n-1}(S∩B(x,r)) = infty in [A, Theorem 6] is contained in Theorem 8(a). The sentence "Not on the sheets: ..." in Section 8 is outdated since 04:25 PT (part 1 is on the sheets as Theorem 4). The md5 of `constructor_A.md` is now c3345883ad625bead4557faa77e9fb04 (errata added, text unchanged).

## 8. Remarks of the auditor (optional; mine, one check only)

1. The upper bound for the Minkowski dimension of S in Theorem 8(a) holds for all pairs 2 <= n <= d-1, because S is porous for all pairs (`blind_reconstruction_A.md` of part 1, Proposition 7.2).
2. Theorems 8-10 hold for every pair (n,d) for which "u attains its minimum on Σ implies flat" is true, because the theorems of part 1 that they use do.
3. In 7.2 "on average over all scales" can be replaced by "at every scale": by [A, 9.1] each ball B(te,Kr) contains a point y of Σ with v(y) <= -cr, and v is Lipschitz.

## 9. Accepted wording for the sheets N051 and N052

> Let 2 <= n < d, let μ be n-AD-regular (constants c_0, C_0) and reflectionless for the n-Riesz transform, G its support, S its singular set, u its potential.
>
> *Let d <= 11 or min(n,d-n) <= 3, and suppose that μ is not flat.* (i) dim_H(S∩B(x,r)) >= n-1+α for all x in S and r > 0, where α > 0 depends only on d, n, c_0, C_0. In particular H^{n-1}(S∩B(x,r)) = infty. (ii) S is not close to (n-1)-planes at infinity: there are no x_0 in G, R_j -> infty and (n-1)-planes V_j such that dist(y,V_j) <= δ_jR_j for all y in S∩B(x_0,R_j), with δ_j -> 0. (iii) There is a constant c > 0, depending only on d, n, c_0, C_0, such that for every x in G\S the set G∩B(x,c dist(x,S)) is the graph of a C^1 function over a part of an n-plane, and u is constant on it. (iv) There is a reflectionless measure with the same constants, not flat, and λ > 0, for which S contains a line {te: t in R}, |e| = 1, with u(te) = -λt and u(y) >= -λ y.e for all y in S.
>
> *All pairs.* (v) Let A ⊂ G\S be a bounded Borel set and Y a rectifiable n-chain modulo 2 with compact support, ∂Y = ∂[A], and H^n(spt Y∩G) = 0. Then b μ(A) <= ∫_Y|∇u|dH^n, b = ∫_{R^n}(1+|y|^2)^{-(n+1)/2}dy.
>
> *Credit.* The method for (i) is known for single sets (Fraser-Howroyd-Käenmäki-Yu 2019; Balka-Orgoványi-Rutar, arXiv:2412.20594). For n = d-1, (v) is a consequence of the divergence theorem.
>
> *Open:* 2 <= n <= d-2 in general.
