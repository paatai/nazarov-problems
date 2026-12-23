Curated by Paata Ivanisvili

# Hostile audit F: Theorem 5 (`thm:every`) of `paper/boltzmann-shock-profiles` (N183)

Text audited: `paper/boltzmann-shock-profiles/main.tex`, md5 35ac5ed83a4d203fe4a6a0a50ecfb7c5: Theorem 5 and its proof in Appendix `s:every`, together with everything it imports: Lemmas `l:coll`, `l:K`, `l:K0`, `l:carry`, `l:marg`, Propositions `p:energy` (end of the proof), `p:moments` (Step 1), `p:dense`, `p:rest`, Section `ss:pstructure` (lower bound of ν, part (c)), Remark `r:hyp` and Section `s:smooth` (which properties of f it uses). I have not worked on N183 before. No `blind_*` file of the target was opened, and I did not read the other audits of this target. Started 22 December 2026, 16:21 PT.

## 1. Verdict

**VALID.** Every step of the proof was checked, including the seven points named in the task. I found no gap. The points in Section 5 are clarifications of wording, not repairs; none of them changes a statement.

| Item | Verdict |
|---|---|
| Theorem 5(a): moments, Gaussian bound for every x; lower bound of the collision frequency for almost every x | **VALID** |
| Theorem 5(b): ρ ∈ L²_loc implies ρ bounded and all properties of Theorems 1–3, constants of Theorem 2 depending on (j,P,E) only | **VALID** |
| Lemma `l:evflux` (energy flux of fast particles is O(N^{−1/4}) everywhere) | **VALID** |

## 2. The attack points of the task

**(1) Every y versus almost every y; truncation; differentiation with only m_2 bounded.** Correct. ρ ≥ 1 (Cauchy–Schwarz with j = P = 1) makes y a bi-absolutely continuous variable. m_2(y) ≤ C for *every* y follows from Fatou along points y_n → y, because F(·,v) is continuous for almost every v. At the beginning only m_2 is bounded, and every weight used before (ev8) and in Lemma `l:evflux` satisfies |ψ| ≤ C_N|v| (Ψ ≤ N^{1/4}|v|; Θ_N ≤ N^{1/2}|v|; ξχ_{N,M} ≤ CM^{1/2}|v|). So (ev3) with q = 1 gives absolute convergence and the local absolute continuity of ∫ξψF dv; the critical moment of order 3 is never differentiated. The formula (ev4) and the added term for weights that depend on y are correct. Duhamel's formula (ev5) holds for every y and almost every v; the additional terms at y_m → −∞ are summable on {|v_⊥| ≥ η, |v| ≤ 1/η} and therefore tend to 0 almost everywhere.

**(2) Lemma `l:evflux`.** Correct, step by step:
- (ev7) is an identity for the mean over μ and the monotonicity of ∫Ψ(S/2+aμ)dμ in a for concave Ψ. (ev10): the first bracket is exactly S^{−1}∫_0^SΛ_N dt ≥ Λ_N(z)/3; the second one is ≤ z_*φ_N′(S) ≤ 4zz_*/(N+z) (use S ≤ 2z). In the case z_* ≤ min(z,N)/100 one gets 𝖨 ≥ (1/3 − 2/25)Λ_N(z) ≥ Λ_N(z)/6. In the other case Nz^{1/4}/(N+z) ≤ min(z,N)^{1/4} ≤ Cz_*^{1/4} gives the error (C/N)(zz_*)^{5/4}, which is controlled by m_{5/2}² ≤ C. So (ev9) holds with an error C/N.
- *Moving level.* N′/N = 2N(y)^{−1/2}, and ∂_NΘ_N = Λ_N/N; so the change of the level costs at most half of the production, and the remaining error C/N(y) is integrable, with integral 2CN^{−1/2}. The total is independent of y_*. (ev11) is correct.
- *Functional.* (ev12) and (ev13) are correct (I recomputed zh_N′ = h_N(3/2 − z/(N+z)), and ∫_0^∞Nt^{1/2}(N+t)^{−2}dt = πN^{1/2}/2). For v_* = 0 the identity g𝖨[ξχ_{N,M}] = −ξ(φ_N−φ_M)(z) is exact. For |v_*| ≤ |v| all three error terms (g against |v|, displacement of v′ and v_*′, the term ψ(v_*)) are at most C|v_*|z²/(N+z), with C independent of M, because h_M ≤ h_N. Summation gives C∫(z²+z^{3/2})/(N+z)·F dv ≤ CN^{−1/4}(m_{5/2}+1), by N+z ≥ N^{1/4}z^{3/4}. So (ev14) holds uniformly in M, also for M = N(y) → ∞, and (ev15) has the correct sign: D′ = Y_N − Ỹ + O(N^{−1/4}).
- *Conclusion.* The weak convergence is used only for Y_N at the fixed level N. The parts |ξ| ≤ r and |v| ≥ L contribute at most (r + N/L)·m_2, so Y_N(y) → ∫ξΘ_NM_±dv = E + O(1/N) for every y → ±∞. If Ỹ stayed below E − C_*N^{−1/4} near −∞, then D′ ≥ N^{−1/4} there and D → −∞, against D ≥ 0; symmetrically at +∞. Then (ev11) carries both bounds to y_*, where Ỹ = Y_N. Correct.

**(3) From means over unit intervals to all y.** Correct. ζ = ∫|ξ||v|^qF dv is locally absolutely continuous with |ζ′| ≤ C_qm_{q+1}; the part |ξ| ≤ θ|v| is bounded by (ev6) for every y. The last step (L¹ on unit intervals → L² → pointwise) needs no smallness of the kernel, because the L¹ norms are assumed to be bounded.

**(4) Gaussian bound; circularity.** No circular argument. The finiteness of all X_k and A_k comes from the paragraph "All moments", which is complete before the Gaussian step: for fixed N, Y = ∫ξψF dv is bounded by (v) with the exponent q, and the bounds for q′ do not depend on N. In (1) the integration from ±∞ uses that Y_k is bounded, which is known. In (3) X_k is finite, so the absorption is legitimate; the constant of `l:K` does not depend on the exponent, so θ is absolute. Estimate (2) is used only for k−1 ≥ 2. The induction with ω_0 = (2C_3C_4)^{−1} and K_0 ≥ 8C_3 is correct, and B_1, B_2 are absolute.

**(5) Boundedness of ρ.** Correct. In the variable y, ρ ∈ L²_loc(dx) means ρ ∈ L¹_loc(dy), and this is what the iteration needs: on I of length ≤ 4ε the operator has norm ≤ 1/4 on L¹(I) and L^∞(I), and T^nρ → 0 in L¹(I). The end points y_1, y_2 can be chosen outside null sets. (ev20) then holds everywhere on I.

**(6) Constants.** C_s, c_0 and C are absolute after scaling (I checked the scaling of f, x and v). c depends on J through Δ > 0 and the moments. The constants of Theorem 2 depend first on J and H_f; Theorem 3 is used for f only to obtain (ev21), with constants that may depend on f; then H_f ≤ H_∞(J). There is no circularity in this order. In the entropy step the error term δ(1+log 1/δ) is uniform in x, and Fatou's lemma may be used because f > 0 everywhere.

**(7) Imported lemmas.** The proofs that were written for the lattice systems carry over to f:
- `l:carry`: the identity ∫ξ|v−u𝖺|²f dv = Δ + j(u−a)² and the split at |v| = δ need only the fluxes and m_3.
- `p:dense`: the lower bound for the first sum needs only `l:coll`(iv), since for f all collisions are allowed. The second sum is a change of variables (v,v_*,σ) → (v′,v_*′,σ′), and `l:coll`(iv) bounds it by Cλ. Only m_2, m_4 and the fluxes are used.
- (notcold), and hence ν ≥ c(1+|v|): fluxes and moments up to order 5.
- `l:marg` and part (c) of `ss:pstructure`: ν ≥ c, ρ ≤ R, (a) and the measure form of the convergence.
- `r:hyp`(i): I read Section `s:smooth` for this. Propositions `p:smx`, `p:liouville`, `p:expo`, `p:pointwise` and `p:smv` use only (sm0), the continuity of x ↦ f(x,·) in L¹, the convergence to M_± at both ends, the symmetry, the fluxes and the mild equation. For f in Theorem 5, (sm0) holds with b_0 replaced by c_0′/a², where c_0′ is the constant of Theorem 5(a), and with ν ≤ C⟨v⟩ because ρ is bounded.

## 3. Further checks
- Moment of order 5/2: Ψ(ϑz) ≥ ϑ^{3/4}Ψ(z) holds in all three cases z ≤ N, ϑz ≤ N < z and ϑz > N; so the gain is ≥ (8/7)Ψ(z). The loss term is ≤ 2ρ^{−1/4}m_2^{5/4}.
- Moment of order 13/4: ∫_z^{2z}N^{1/8}z²(N+z)^{−2}dN ≥ z^{9/8}/9, and N^{−7/8}·N^{−1/4} is integrable at ∞.
- `l:K0`: the case |m| > 2r and the integrable endpoint singularities of 1/r_t are treated correctly.
- `p:rest` is used only for the numbers u_±, T_±, ρ_± and H_∞ > 0.

## 4. Tests (evidence only)
`code_audit_F/checks.py`, output `code_audit_F/checks.txt`; `code_audit_F/production.py`, output `code_audit_F/production.txt`.
- `checks.py`, random parameters over many orders of magnitude: (ev7) and (ev10) hold (minimal slack 0 up to rounding, equality for v_* = 0); in the first case of Step 1, min 𝖨/Λ_N = 0.320 ≥ 1/6; (ev12) holds to 2·10⁻⁹; the constants in (ev13) are 7.5 and π; the identity in Step 3 is exact for v_* = 0 (8·10⁻¹⁰), and its error is ≤ 3.0·|v_*|z²/(N+z), uniformly in M; for "all moments" with q = 9/4, q′ = 5 the ratio 𝖨/Ψ tends to −0.059 = 4/(q+2) − 1; the constants of `l:K` (s up to 30) and `l:K0` are at most 1.8 and 1.3; the induction bound of step (4) holds for k < 400.
- `production.py`: the production of Θ_N against ∫|v|Λ_NF dv for five states with ρ ≥ 1, among them states with few very fast particles (Monte Carlo over pairs, exact mean over σ), N from 30 to 10⁵. (ev9) with c_* = 1/24 needs only a constant C ≤ 3.9, bounded in N. For Maxwellians the production is 0, and the term −C/N is needed; for the states with heavy tails the quotient is between 0.33 and 1.1. So the production is large exactly where a part of the energy flux could be carried by fast particles.

## 5. Clarifications I recommend (no change of a statement)
- C1 (ss:evdens): say that c_2 and R_1 now denote the constants that the proof of Proposition `p:dense` gives for f; they depend on J only, but they need not be those of the lattice systems.
- C2 (ev, item (v)): after "the claim follows as at the end of the proof of Proposition p:energy" add "(no smallness of k_θ is needed, because the L¹ norms of m_{q+1} on unit intervals are bounded)".
- C3 (hypothesis, optional): the condition on the *energy* flux is redundant. Before Section `ss:evdens` the proof uses for f only the mass and momentum fluxes (in (ev2) and for ρ ≥ 1); E enters Lemma `l:evflux` only as the energy flux of M_±. The lemma gives Y_N(y) → E for every y, and after the bound of m_{13/4} dominated convergence gives ∫ξ|v|²F(y,v) dv = E for every y. If the hypothesis stays as it is, it should be read with ∫|ξ||v|²f dv < ∞.

## 6. Novelty and literature
Two web searches (22 December 2026, 16:30 PT). The closest results: Pogan and Zumbrun (arXiv:1607.03028) prove exponential decay of hard-sphere shock profiles of any amplitude, but only for profiles that are uniformly bounded and whose difference to M_± lies in H¹ of a half-line with values in a Maxwellian-weighted L² space; Nazarov and Zumbrun (arXiv:2203.14862) treat solutions near a Maxwellian in such a space. Both are cited correctly in the introduction. The Gaussian summation of moments is due to Bobylev and to Bobylev, Gamba and Panferov, and is credited. L¹ existence results in a slab (Arkeryd and Nouri) do not contain such bounds. A problem page on hard-sphere profiles at every Mach number appeared among the results; I did not open it. I found no result that gives moments, Gaussian tails or regularity for *every* profile under a bound of the energy alone. Verdict: **NEW AS FAR AS WE CAN TELL**; the methods are partly standard, the control of the critical moment of order 3 by the moving level and the functional ∫ξ²χF dv is, as far as I can tell, new.

## 7. Wording that I accept
"Every rotationally symmetric mild shock profile for hard spheres whose energy density is bounded by C_2P at almost every point, whose density is locally integrable, whose total entropy production is finite and which tends to M_± in the weak sense of Theorem 1(d) has bounded moments of all orders and Gaussian tails. If its density is in L²_loc, it is bounded, smooth and converges exponentially, with the constants of Theorem 2 depending only on the fluxes." The hypotheses must stay in the sentence; without the energy bound nothing is claimed.

First version 22 December 2026, 16:34 PT. Final version: 16:35 PT.
