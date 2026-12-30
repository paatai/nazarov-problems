Curated by Paata Ivanisvili

# N096/N225, hostile audit of `targets/nodal-variance-power/constructor.md` (version of 11:22 PM, md5 36e687e9b7b96684889c6b1d3a728729)

Start: Tue Dec 29, 11:18 PM Pacific, 2026. End: see the last line. I first read the version with md5 7caa989fd27a456fd2cb10619e814c36, line by line, together with the sheet N096 and the proof of the quoted fact (Q4), and recomputed every estimate. During this work the text was replaced by the version named in the title. I compared the two versions by program and checked every changed line; the verdicts are for the newer version. I did not open any other report. Programs: `n096_variance_power_audit_code/`.

**What the newer version adds.** It closes one incomplete step of the older one: in Lemma 7.2 two zero saddles x, x′ for the same value of y are excluded by counting conditions, and this needs that P_q and the 1-jets at x and x′ are independent for *arbitrarily small* distances; the older version proved this only for q and one point x, not for three points at small distances. (In my first reading I had passed over this point.) The new Lemma 1.3′ is correct: on the cone ξ·ξ = 0 the seven elements are a Q_q^n, Q_x^{n−1}L, Q_{x′}^{n−1}L′ with binary quadratic forms Q without common factors; the Jacobian of two of them is divisible by a form of degree 6n−10 and has the degree 4n−2, so it is 0 for n ≥ 5, and the rest follows by unique factorization. The other changes (finite measure of K, law of u and f with the mixed covariance αΓ+(1−α)diag, list of the simultaneous events in 10.2, lower bound for Π, sharper tail in Lemma 8.2(b)) are correct as well.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (four arms: π₄(R) ≤ CR^{−a}, spherical harmonics and plane wave) | **VALID** |
| Theorem 2 (Var N(f_n) ≥ cn^{1+κ}, Var N(R;F) ≥ cR^{1+κ}) | **VALID** |
| Theorem 3 (lower bound by max_L Lπ₄(L)) | **VALID** |
| (Q4) (mean number of long nodal arcs), the only non-classical fact that is quoted | **VALID**; its proof was checked here again |

No fatal issue, nothing that must be fixed. Cosmetic remarks with exact text are in Section 5.

## 2. The six points of the task

**(1) Quoted facts on the topology of the nodal set.** No estimate of Russo–Seymour–Welsh type, no positive association and no quasi-independence is used. The only topological input is (Q4): E M_r² ≤ Cr^{2−2c} for the number M_r of non-overlapping nodal arcs of span r with start in a disc of radius r. Its hypotheses are: isotropic, κ(0) = 1, spectral measure in an annulus {a ≤ |ω| ≤ b}, a > 0. The plane wave is the case a = b = 1. No decay or sign of the covariance is assumed. The proof (excerpt in `code/`; identical with Appendix A of `paper/nodal-domains-bounded/main.tex`, I compared the two texts by program) is complete and correct, see 3.3. The passage to the sphere (Lemma 1.6: coupling up to the distance n^{1/400}, then the walk along the arcs) is correct; it costs the factor 400 in the exponent.

**(2) Decoupling.** Distant regions are never treated as independent. Three substitutes are used, and all are correct for the decay r^{−1/2}: (a) in Theorem 1, the field f = αu+δv is changed along V_p ∈ ℋ, which is almost orthogonal to P_y for all nearly critical y ≠ p; this works because Σ_yP(y,p)² over the ≈ c²R critical points with |f| ≤ cδ in D_R is ≈ c², although the correlations themselves are not summable; (b) in (Q4), averages over a disc of radius ℓ of a functional of n angular modes have variance ≤ C(n/ℓ)Var; (c) in Theorem 2, the angular modes of order > CL about x are independent of the type of x, and a point at distance D carries only the part ≤ CL/D of its variance in the lower modes.

**(3) Palm law.** 𝔼_x is the conditional law with the weight |det∇²f(x)|. The density estimates h^{−5} and h^{−8} for two close points are right (I recomputed both determinants). The exceptional events (U2), (U3) under 𝔼_y are treated correctly, in particular critical points of u near y through the unconditioned bound for pairs. All constants hold for n ≥ n₀ and R ≤ κ₀n = n/32; all points of Sections 2–6 lie in a disc of radius < πn/8, so −x plays no role there. In Sections 7–9 the pair ±x is treated correctly: both changes of N have the same sign for even and for odd n, w_{−q} = (−1)^nw_q, and H_{m−1} is even, so q and −q add up.

**(4) From four arms to the variance.** There is no second-order term and no chaos expansion of N. The argument is E[N(f)Z]² ≤ Var N(f)·E Z² for an explicit Z = Σ_qw_qH_5(v(q)) over the critical points q of u with |u(q)| < δ, E Z = 0. E Z² ≤ Cδn² (needs Σ|P|^5 < ∞ per point, true for the decay r^{−1/2}). By one integration by parts in the single variable v(q), E[N(f)Z] = δp₀∫𝔼_x[ε_x𝒴(x)]dx with 𝒴(x) = Σ_qw_qP(x,q)H_4(v(q)). The point q next to x gives a constant of fixed sign (2c₁, the two factors ±1 for the type of x cancel). For the other points: if the type of x is decided in B(x,Y), the conditional mean of H_4(v(q)) is O((Y/D)²), so they give o(1); if not, they give at most (𝔼_x[1_{A_Y(x)}]·𝔼_x[𝒴²])^{1/2} ≤ C(π₄(Y)·δn)^{1/2}. So **smallness of π₄ is exactly what is needed, and the direction of the inequality is right**: a small four-arm probability means that a change at x is a local event, which cannot be cancelled by distant points. *Comparison with the bound cn of the sheet:* with only π₄ ≤ 1 one has to take δ = c/n, and the result is cδn² = cn, the bound of the sheet. With π₄(Y) ≤ CY^{−a} one may take δ = n^{−1+κ}, κ < a/5. With the percolation exponent 5/4 Theorem 3 gives n^{2−o(1)}, the predicted order. All three agree with what is known, and there is no conflict with the upper bound Cn^{5/2}.

**(5) Constants.** The order of the choices in 0.5 is consistent: c_Q → c₀ → κ₀, n₀ → ζ, ζ₀ → (c, δ, M, λ, λ₁ as functions of R) → a; then m, h → Y₀ → a₀ → a₁ → κ → (Y, δ as functions of n). Every constant C, c comes from Lemmas 1.1–1.6, 8.2, which are uniform in n ≥ n₀. The convergence o(1) in Lemma 8.1 is made uniform in n by a compactness argument that is complete. The sums over the scales τ are geometric, so no logarithm of n enters. In Theorem 3 there are O(log n) scales, each with an error n^{−3ε/8}.

**(6) Independence of companion texts.** The text of B. Chen (public since 26 December 2026) is only credited; every step is proved here. The one project text that is used is the paper with (Q4); its proof is complete in `code/` and was checked here again, so the verdicts do not rest on its audit. The sheets N096, N225 and the earlier paper on the bound cn are not used.

## 3. The three points that decide the validity, with my own derivation

**3.1. The signs of N ≍ c²R switches are almost fair (Theorem 1).** Let p ∈ S*, |s_p| ≤ c. One moves f along V with ⟨P_p,V⟩ ≈ 1 such that the other heights s_y, |s_y| ≲ τ, hardly change. For V = h_p = (I+Σ_{y≠p}m_yP_y⊗P_y)^{−1}P_p the loss of speed is ≤ G_p = Σ_{y≠p}m_yP(y,p)². The points y ∈ S have the density CMδ per area and E_vm_y ≤ Cτ, so the mean of G_p is ≤ Cτ·Mδ∫_0^R r^{−1}r dr = CcMτ: small, although Σ|P(y,p)| is not (E1). At a zero of s_y the weight is R², hence |⟨P_y,V⟩| ≤ 1/R, and the ≈ cMR such points cost c²M (E2). The Fisher information of the selection probabilities along V is ≤ Cc^{−2}Σ_{p′}1{|s_{p′}|<c}⟨P_{p′},V⟩², in the mean over p ≤ CM²; its root enters with the factor c (E3). The divergence of V has at the scale τ the mean square ≤ C(1+cM²/τ), which costs Σ_ττ^{1/2}(τ+cM²)^{1/2} ≤ CcM (E4). So every sum Σσ_pF_p with |F_p| ≤ 1 and F_p independent of the own sign has a mean ≤ CcM²·N, although F_p may depend on the whole picture. The delicate term is the derivative of the weights, S_c: for m = |s/τ|^{−γ} it is finite if ∫(m′)²m^{−4}ds < ∞, that is γ > ½, and ∫m < ∞ needs γ < 1; the text has γ = ⅔. Correct. A switch with four arms gives +2 to Σσ_pb_p if it is closed and −1 if it is open; for the other switches b_p does not depend on the own sign. With k ≤ 1+𝒦_R terminals the entropy lemma gives |E Σσ_pb_p| ≤ C(N(R^{1−c₀}+cM²N))^{1/2}. Division by N ≍ R^{1−c₀/2} gives π₄(2R) ≤ C(R^{−c₀/4}+MR^{−c₀/8}+R^{−κ₃}).

**3.2. The identity (7.1) and its main term.** For fixed u and v^⊥ the function y ↦ N(αu+δyP_q+δv^⊥) is a step function; (H_4φ)′ = −H_5φ gives E[N H_5(v(q))] = E Σ_jJ_jH_4(y_j), and Kac–Rice in (y,x) has the Jacobian δ|P(x,q)||det∇²f(x)|. The jump at the pair ±x is 2ε_x sign P(x,q), so the integral over all of X counts it once. For q → x: w_q → ε_x^{≤Y₀}h(g(x)), v(q) → g(x), P → 1, so the contribution is E[(hH_4)(g₁)]·𝔼_x[(ε_x^{≤Y₀})²1_{regular}] > 0. The dependence of N on all other near-zero saddles is contained in ε_x; it is not neglected. Orders: |E[N Z]| ≥ cδn², E Z² ≤ Cδn², so Var N ≥ cδn²; the condition for δ is δn·π₄(n^{1/5}) → 0.

**3.3. (Q4).** Let Λ_r be r times the density of r-arcs and V_r = ‖M_r‖₂/r. (i) Λ_{Kr} ≤ Λ_r, since a Kr-arc contains K r-arcs. (ii) M_{Kr} is at most CK times an average of M_{2r} over a disc of radius ≍ Kr; M_{2r} depends, up to e^{−r}, on ≍ r angular modes, so the average has the variance ≤ (C/K)‖M_{2r}‖², which gives V_{Kr} ≤ C(Λ_r+K^{−1/2}V_r+r^{−4}). (iii) If Λ_{Kr} > (1−δ)Λ_r, most Kr-arcs consist of ≤ (1+√δ)K pieces, so they are nearly straight, also at a smaller scale t; as they do not cross, their pieces of length t near one point have directions that differ by at most π/(4p). By isotropy the mean number of arcs with directions in a fixed interval of this order is ≤ C/p times the total, and averages over discs of radius Lt are concentrated; hence Λ_r ≤ ηV_r+Cr^{−4}. (i)–(iii) make Λ+ε_*V contract by a fixed factor from r to Kr. I checked all parameters (order: p, L, L′, m₀, ε, ε₀, δ, K) and the topological lemmas (crossing in a parallelogram; intersection of two arcs of one nodal line). Correct, for a = b = 1 as well.

## 4. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| Lemmas 1.1, 1.2 | Bernstein, Mehler–Heine; relation Σq_ie^{i⟨p_i,ω⟩} = 0 on the circle continued to z = s+it; the dominant exponential beats e^{±2t}; classes of points, antipodes | correct |
| Lemma 1.3 | trapezoid remainder, ∫e = 0, ∫te = 1/24; determinants h^{−5} and h^{−8}; independence of the limit variables (frequencies 0,1,1,2,2,3 and 0,1,1,2,2,3,3,4) | correct |
| Lemma 1.3′ (new version) | forms Q_v on the cone, coprimality, degrees 6n−10 > 4n−2, proportional case; also numerically: independent for n = 4,…,8, dependent for n = 3 on a great circle | correct for n ≥ 5 |
| Lemma 1.4 | ∫(1+ε²/h²)ε min(ε,h³)dh ≤ Cε² | correct |
| Lemma 1.5 | density CA³ of A; Bulinskaya near x and on the circle; continuity of A_r; convergence of the Palm laws | correct |
| Lemma 1.6 | Crofton, Jensen; coupling: kernel difference Cρ²/n, trace norm through W^{6,2} → W^{4,2}, Powers–Størmer; flow with η = n^{−1/20}; errors r⁵n^{−3/10}, r⁵n^{−1/40}, r^{7/2}n^{−1/80} for r ≤ n^{1/400}; walk along the arcs | correct |
| Lemma 2.1 | exponents 2.02−2.1 (U2), M²R^{−c₀/2} (U3) | correct |
| Lemma 2.2 | y_p, Ds_p = P_p, U_p symmetric, ≤ Cδ/A_p; bounded density of ≤ 4 heights on the convex set {‖v‖_* ≤ 2M} | correct |
| Lemmas 2.3, 2.4 | m″ ≥ A_p/2 for m(w₁) = max f; terminals against annulus crossings; N ≍ c²R | correct |
| Lemmas 3.1, 3.2, (3.1), (3.2) | exploration, maximum over 2^k sets, colouring 4E D(T_red)−D = Σσ_ib_i (also by program), entropy ≤ Σ\|conditional means\| log 2; F⁰_p is admissible in (3.3) | correct |
| (F1)–(F4) | rank-one formulas; also by program, nearly parallel vectors included | correct |
| Lemma 4.1, (4.3) | discontinuities only at s_y = 0, y ∈ S, and at tangencies with ∂D_R; compact support; sign of the jump terms; own jump −1 exactly for A*_R; V_p = P_p for \|s_p\| ≤ τ₀ | correct |
| (E1)–(E3) | all sums over τ geometric; Fisher information of the selection | correct |
| Section 5 | E δ(V)² = E[‖V‖²+tr(DV)²]; conjugation by B^{1/2}; T_a–T_e (also against finite differences, 1e-8); two cases in (c); four-point sums in (d) | correct |
| Section 6 | A_{2R}(y) ⊂ A*_R(y); Kac–Rice (6.1); bad events under 𝔼_y; final exponents (κ₃ = c₀/3 ≥ c₀/8) | correct |
| Lemma 7.1 | both resolutions at −x, n even and odd; ε_x = ±1 if decided in B(x,Y) | correct |
| Lemma 7.2 | non-degeneracy at x ≠ ±q and for three pairs of points (Lemma 1.3′), no zero near ±q; count of parameters; jump; disintegration | correct |
| Lemma 7.3 | diagonal Cδn², pairs Cδ²n² (Σ D^{−5/2}) | correct |
| Lemmas 8.1, 8.2 | regular points; limit of the local term, uniform in n; W ≥ ¾, \|E′\| ≤ …, ∫g² ≤ n; shift of the contour, 3.3r/n | correct |
| Lemma 8.3 | conditioning on (u,j); shifted Hermite polynomials; Cδρ+Cδ²ρ log ρ | correct |
| Lemma 8.4 | event ℰ (exponents 3−2−½ > 0); v_{>K} independent of type, condition and weight; θ² ≤ CL/D; exponent (4−m)/2 | correct |
| 8.5, Section 9 | exponents −1/10+κ, (κ−a/5)/2; 3/2−η(m−4)/2 ≤ 0; last scale | correct |
| Section 10 | jumps of N(R;·) in the disc and at the boundary; boundary term δ·R·(δR)^{1/2}; annulus of width Y | correct |
| (Q4) | all lemmas of the excerpt, see 3.3 | correct |
| `errata.md` (md5 ad3cc0e1f37ad17c8b47b4b5a644c549), read after my own list was closed | extension of the marks 1_{A_r}, A*_R, ε_x to all fields by projection onto {g(t) = 0, ∇g(t) = 0} | correct; should be entered |

## 5. List of issues (newer version)

Fatal: none. To be fixed: none. Cosmetic, with the exact text:

**C1 (Section 3, after (3.2)).** Add: "For fixed u the pair (Γ,(σ_{p′})_{p′≠p}) takes finitely many values; F⁰_p is defined for the values of positive probability and is put 0 for the others. So it is one of the functions admitted in Proposition 3.3."

**C2 (4.3, last sentence, "the compact set supp Θ_{p,J}").** Add: "(It is compact, because ‖·‖_* is a norm on ℋ: a spherical harmonic that vanishes on a disc is 0.)"

**C3 (Lemma 8.2(a), small n).** The proof uses max{|k|,1} ≤ n/8. Add at its end: "(This is for n ≥ 8. For n < 8 only k = 0 occurs, and c₀(r) ≤ 1 ≤ 8/s(r).)"

**C4 (credit paragraph).** Add: "The splitting f = αu+δv and the role of the saddles with small critical values are due to F. Nazarov and M. Sodin (arXiv:2006.07730). Four-arm saddles were introduced for component counts by D. Beliaev, M. McAuley and S. Muirhead (Electron. J. Probab. 25 (2020), no. 93), who derive the regularity of the component density from their absence at infinity; in Probab. Math. Phys. 3 (2022), 105–144, a bound for the mean number of four-arm saddles is an assumption (2.6) for a lower bound of the variance. There the fields have fast decay; the plane wave is treated only at levels ≠ 0."

**C5 (after Theorem 2, for the reader).** Add: "The proof gives a ≤ 1/4000 and κ < 1/20000."

## 6. Closing paragraphs

**(1) Does this answer the question of the sheet?** The conjecture of Bogomolny and Schmit, Var N(f_n) = n^{2+o(1)}, stays open. The weaker goal that the sheet N096 calls open ("already a lower bound n^σ with some σ > 1") is reached by Theorem 2, with an exponent 1+κ that is not explicit and very close to 1. The same holds for the plane wave (N225): cR^{1+κ} in place of cR. Because the number of nodal domains of f_n is N(f_n)+1, the bound holds for the domains, too. Theorem 3 reduces the lower half of the conjecture to one statement, π₄(L) ≤ L^{−1+o(1)}, uniformly for L ≤ κ₀n; this is open. Not claimed and not covered: general regular ensembles, higher dimension, explicit exponents, upper bounds.

**(2) Novelty and credit.** Short search (three queries, and a look at the public text named in the credit paragraph). For the variance I found only the bound n^σ of Nazarov and Sodin (arXiv:2006.07730) and the bound cn of this collection; so the exponent > 1 seems to be new. For four-arm saddles: Beliaev, McAuley and Muirhead (arXiv:1905.09759) derive smoothness of the component density from the absence of infinite four-arm saddles and prove it under assumptions (fast decay, one-arm decay) that exclude the plane wave; Muirhead, Rivera and Vanneuville (arXiv:2010.11770) treat the plane wave without positive association, but at the level 0 they have no estimate for arms. That π₄(R) → 0 for the plane wave is in the text of B. Chen (26 December 2026, not refereed), from which the method of Sections 3–5 is taken, as the text says. New here, as far as I can see: the rate R^{−a} (it comes from feeding (Q4) into the count of terminals), the version for f_n that is uniform in n, the identity (7.1) with H_5, and Theorems 2 and 3.

**Simulation (no proof).** `four_arm_simulation.py`: the plane wave conditioned to have a zero saddle at 0 (series in J_k(r), k ≥ 2, with the Palm weight), 4500 samples up to R = 40 and 1500 up to R = 80. The probability of four arms is 0.540, 0.296, 0.139, 0.052 at R = 10, 20, 39.5, 79.5 (standard errors ≤ 0.007). The local exponents 0.9, 1.1, 1.4 (±0.2) agree with a power law and are compatible with the percolation value 5/4, for which Theorem 3 gives n^{2−o(1)}.

**Not checked:** the classical theorems (Kac–Rice with marks, Bulinskaya, Powers–Størmer, functions of bounded variation, chaos expansion), used as quoted; the numerical file `code/checks.py` of the text, which is not used in the proofs.

End: Tue Dec 29, 11:48 PM Pacific, 2026. Curated by Paata Ivanisvili
