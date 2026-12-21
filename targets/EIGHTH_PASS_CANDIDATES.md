Curated by Paata Ivanisvili

# Eighth-pass candidates (planning note, 2026-12-21 05:04–05:21 PST)

## Scope

Up to five new attack candidates for the rest of the run. The run ends this evening, at the time set in the coordinator's brief, and the final rebuild starts 35 minutes before the end.
A constructor launched within the next hour or two has about four hours, followed by a hostile audit and a blind reconstruction (about two hours).
So the target is grade A (about three hours: a transplant, or a short new argument on top of verified or published results), or a well-scoped B with an A fallback.
Each candidate below is a precise sub-question whose proof would be a genuine new partial result.

Nothing in this note is a proof. Every route is a plan with named risks, and each section says which step, if any, needs a new idea.

## Pool

STATE (02:58 PT) and a recount of `problems.yaml` at 05:19 PT give 73 half and 75 red entries.

Excluded:
- In flight (not proposed; their target folders were not read beyond `AUDIT.md`, with one slip disclosed under "Sources read"):
  - N095(a) lower tail in R^m, m ≥ 3, and at levels ℓ ≠ 0 (`targets/rm-lower-tail/`);
  - N095(a) upper tail in R^m, m ≥ 3, for Bargmann–Fock and analytic kernels (`targets/rm-upper-tail/`);
  - N225 positivity of the variance for q*W (`targets/whitenoise-variance-lower/`);
  - N225 random plane wave at levels ℓ ≠ 0 (`targets/plane-wave-level/`);
  - N196 constructors D and E (`targets/fiid-matchings/`).
- The famous list of `targets/FOURTH_PASS_CANDIDATES.md`.
- AI-claim-only problems and items (`catalog/recheck/LOG.md` and the list in `targets/SIXTH_PASS_CANDIDATES.md`).
- Constant-only or constant-like questions (owner directive: no constant chasing).
- The rejections of the fifth, sixth and seventh passes, unless a concrete new angle is named.
- Everything already recorded as verified.

Since the seventh pass (02:33 PT), the following were recorded:
- the Kostlan variance lower bound (N094, `targets/kostlan-variance-lower/`);
- the trigonometric variance upper bounds (N094 item (3), `targets/trig-variance/`);
- N095 items (8) (Kostlan lower tail, all m), (9) (analytic kernels, upper tail at speed R^{1/𝔰}) and (10) (Kostlan upper tail, all m, speed √n);
- N196 constructors D and E, both past hostile audit, with blinds running.

The five candidates are transplants of these results to the next ensembles named on the sheets: the trigonometric ensembles on the torus, and general real algebraic ensembles. There is also one B-grade next step for Kostlan itself.

## Sources read

- `targets/ROLES.md`; `targets/SEVENTH_PASS_CANDIDATES.md` (in full); `STATE.md` (top section); `PROGRESS.md` (entries from 02:33 PT on).
- `problems/N094-.../problem.tex`:
  - precise restatement;
  - item (3) (trigonometric ensembles, cube and ball) and the proof in brief;
  - "What remains" (lines 209–216);
  - the numerics: on T², Var N/L² ≈ 0.13–0.16 for the cube and 0.09–0.10 for the ball.
- `problems/N095-.../problem.tex`: restatement (b), "What remains" (line 113), items (1)–(10), and "Still open" (line 302 on).
- `problems/N225-.../problem.tex` ("What remains"), `problems/N196-.../problem.tex` ("Still open"), `problems/N047-.../problem.tex` ("Still open"), and the red sheets N091 and N194.
- Audit files: `targets/kostlan-variance-lower/AUDIT.md`, `targets/trig-variance/AUDIT.md`, `targets/whitenoise-variance-lower/AUDIT.md` and `targets/riesz-sphere/AUDIT.md` (Remark 13).
- `targets/kostlan-lower-tail/constructor_A.md` §13.2: the trigonometric ensemble is not addressed, because the construction uses the Fock-space structure of the Kostlan covariance.
- Section headings of `targets/kostlan-upper-tail/constructor_A.md` and `targets/nodal-concentration-bf/constructor_A.md` (Lemma 2, flow box).
- **Disclosure.** Before applying the "AUDIT.md only" restriction to the in-flight N196 folder, I read §6.5 and §8 of `targets/fiid-matchings/constructor_D.md` (lines 690–730 and 838–877). Nothing in ranks 1–5 depends on them. The only consequence is the deferral of O2 in the rejected list.

Literature checks (web and arXiv, 05:08–05:19 PT; third-party texts kept in /tmp only):
1. "variance number of nodal components random trigonometric polynomials torus lower bound";
   "Nazarov Sodin fluctuations number of nodal domains variance lower bound".
   - Found: Nazarov–Sodin 2020 (fluctuations for isotropic ensembles on S²; a lower bound L^σ, not L^m); Granville–Wigman 2011 (m = 1, zeros); Rozenshein/ARW (eigenfunction ensembles); the trig-variance novelty check.
   - Not found: any variance bound for the component count of the trigonometric ensembles in m ≥ 2.
2. "exponential concentration number of nodal domains random trigonometric polynomials"; "Nazarov Sodin 2016 concentration trigonometric ensemble small components".
   - A machine-generated search summary claimed that NS16 proved exponential concentration for the trigonometric ensemble. The NS16 text says the opposite (§1.6.3: "We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is caused by the small components"; read 05:16 PT).
   - Not found: any later result covering the trigonometric ensembles.
3. "central limit theorem number of nodal components Kostlan"; "asymptotic variance number of connected components random real algebraic hypersurfaces".
   - Found:
     - Dalmao 2015 (m = 1, zeros of Kostlan polynomials: variance asymptotics and a CLT);
     - Ancona–Letendre (m = 1, moments);
     - Gass and coauthors 2025 (CLTs for local functionals such as zeros and critical points);
     - Muirhead–Wigman (volume of the giant component of Kostlan excursion sets);
     - McAuley 2026, arXiv:2601.04002 (Euclidean variance formula; the remark that a manifold version "may offer a route" is quoted on the N094 sheet);
     - BMM24 v2 (Aug 2026; Euclidean only);
     - arXiv:2604.18350 (nests and large components of Kostlan curves; expectations only).
   - Not found: variance asymptotics or a CLT for the Kostlan component count in m ≥ 2.
4. "variance Betti numbers random real algebraic hypersurfaces Bergman kernel"; "Gayet Welschinger variance number of components".
   - Found:
     - Gayet–Welschinger (expected Betti numbers);
     - Lerario–Lundberg (expectation);
     - Letendre (variance of the volume);
     - Ancona's habilitation (moments of the volume and of the number of critical points; grep for "variance" gives no component-count statement; its open-questions list asks for the variance of a linear statistic).
   - Not found: any variance bound, upper or lower, for the component count of a general real algebraic ensemble.

## Honest summary

The new verified Kostlan results come in two pairs: the variance (upper and lower bounds, n^{m/2}) and the tails (lower tail at speed n^{m/2}, upper tail at speed √n).
Each pair has a clean next step on the trigonometric ensembles of T^m. The N094 sheet lists "lower bounds" for them; the N095 sheet lists "both tails for the trigonometric ensemble on the torus"; and NS16 names the trigonometric case explicitly as one they could not do.

The obstacle in both cases is the same. The Dirichlet kernel decays only like 1/(L|x|) along the axes, so kernel sections are not almost orthogonal. The seventh pass rejected the trigonometric lower bound for exactly this reason (Gram rows of size (log L)^m).

The new angle is to use **smooth spectral cutoffs** instead of kernel sections. The function φ_c = Σ_k χ(k/L)e^{ik·(x−c)}/Σ_k χ(k/L), with χ ∈ C_c^∞ supported inside the unit cube or ball, lies in the reproducing-kernel space of the ensemble, and its Gram matrix decays like a Schwartz function of L(c − c') (by Poisson summation).
In scaled coordinates, the smooth part D^{−1/2}Σ_k χ(k/L)ξ_k e^{ik·x} is exactly a field q*W on the big flat torus R^m/2πLZ^m, with a fixed Schwartz and entire kernel q = F^{−1}χ. The verified q*W machinery then applies to it, and the remainder is controlled by Plancherel–Pólya and chi-square concentration.

This gives three A or A/B transplants (ranks 1–3). Rank 4 transplants both Kostlan variance bounds to every real algebraic (Kodaira) ensemble, using Bergman-kernel asymptotics. Rank 5 is the main open question of N094 for Kostlan (asymptotics and CLT). It is a genuine B with no A fallback, listed for its upside.

No candidate needs a new idea in its main line, except rank 5, at the uniform stabilization step.

## Difficulty

- A: about three hours. A transplant, or a short argument on top of verified or published results; every lemma has a named source.
- B: about six hours. One step needs a genuinely new estimate, but there is a fallback with a named obstacle.
- C: research-level; no plan in this window.

## Ranked list

| Rank | Problem | Sub-question (one line) | Grade | Disk move |
|---|---|---|---|---|
| 1 | N094 | Trigonometric ensembles (cube and ball) on T^m, m ≥ 2: Var N(f_L) ≥ c_m L^m | A | half → half, stronger (cube: L^m ≲ Var ≲ L^m(log L)^m; ball: L^m ≲ Var ≲ L^{(3m−1)/2}) |
| 2 | N095(b) | Trigonometric ensembles on T^m: lower tail P{N < (ν_Λ − ε)V_L} ≤ e^{−cL^m}, at the optimal speed | A (m = 2), A/B (all m ≥ 2) | half → half, stronger (first lower tail for the second named example of (b)) |
| 3 | N095(b) | Trigonometric ensembles on T^m: upper tail at speed L, and large components at speed L^m (m = 2) or L^{m/(m−1)} (m ≥ 3) | A/B | half → half, stronger (with rank 2: two-sided concentration at speed L) |
| 4 | N094 | Real algebraic (Kodaira) ensembles on any real projective manifold of dimension m ≥ 2: Var N_d ≍ d^{m/2} | A/B | half → half, stronger (sharp order for every real algebraic ensemble, not only Kostlan) |
| 5 | N094 | Kostlan on S^m, m ≥ 2: the limit of n^{−m/2} Var N(f_n) exists, and a CLT holds | B (fallback: the variance limit alone, still B) | half → half, much stronger (asymptotic formula and CLT for the main short-range example) |

## 1. N094: lower bound Var N(f_L) ≥ c L^m for the trigonometric ensembles

**Sub-question.** Let f_L = D^{−1/2}(ξ_0 + Σ_{k∈Λ_L^+} √2(ξ_k cos k·x + η_k sin k·x)) on T^m = R^m/2πZ^m, m ≥ 2, as in item (3) of the sheet.
Here Λ_L is either the cube {|k|_∞ ≤ L} (the NS16 ensemble) or the ball {|k| ≤ L}, D = #Λ_L, and N(f_L) is the number of nodal components.
Prove that there are c_m > 0 and L_0 such that Var N(f_L) ≥ c_m L^m for L ≥ L_0, for both cutoffs. As a corollary, the same holds for nodal domains, since on T^m the two counts differ by at most m − 1 for almost every f.

**Why it is open and not covered.**
- The sheet lists "lower bounds" for the trigonometric ensembles under "What remains" (line 215).
- The verified lower bound (`targets/kostlan-variance-lower/`) is for Kostlan only; its first step (many almost orthogonal bumps) used the Gaussian off-diagonal decay of the Kostlan kernel.
- The seventh pass rejected this question because kernel sections of the Dirichlet kernel have Gram rows of size (log L)^m. The new angle below removes that obstruction.

**Route.**
1. *Smooth band-limited bumps (the new step, elementary).*
   - Fix an even χ ∈ C_c^∞(R^m) with 0 ≤ χ ≤ 1, supported in the open unit cube or ball, and with χ ≠ 0 near 0. Put φ_c(x) = Σ_k χ(k/L)e^{ik·(x−c)} / Σ_k χ(k/L).
   - φ_c lies in the reproducing-kernel space H_L of K_L(x) = D^{−1}Σ_{k∈Λ_L}e^{ik·x}, with norm ‖h‖²_{H_L} = DΣ_k|ĥ_k|². So φ_c(c) = 1 and ‖φ_c‖_{H_L} ≍ 1.
   - By Poisson summation, ⟨φ_c, φ_{c'}⟩_{H_L} equals a fixed Schwartz function of L(c − c'), periodized, up to O(L^{−N}).
   - Take centres c_j on a grid of mesh ρ/L. Then each Gram row satisfies Σ_{j'≠j}|G_{jj'}| ≤ C_N ρ^{−N}G_{jj}. So for ρ large and a small, f_L has the same law as g + aΣ_j ξ_j φ_{c_j}, with ξ_j i.i.d. N(0,1) and g an independent centred Gaussian field with covariance at least ½K_L (as in the verified Gershgorin step).
   - The number of bumps is J ≍ (L/ρ)^m.
2. *First-order projection.* Var N ≥ Σ_j Var E[N | ξ_j]. This is exact and uses no decay (Hoeffding, as in the verified proof).
3. *One-bump lemma, uniform in j and L.* By translation invariance, the law of E[N | ξ_j] does not depend on j. Two verified routes can be transplanted.
   - (a) *Recommended: the blind's route* (`targets/kostlan-variance-lower/blind_reconstruction_A.md`, steps L1–L2).
     - Condition on the background g.
     - With probability ≍ δ, g has a non-degenerate local minimum within distance O(1/L) of c_j, at a value in a window of width δ. Moving ξ_j then creates or removes exactly one small oval. On T^m there is no antipodal copy, so the involution bookkeeping is not needed.
     - Every other event costs O(δ²) by a two-point Kac–Rice bound. The input of that bound is the two-point non-degeneracy of (f_L, ∇f_L) uniformly in L, which is verified for both cutoffs in item (3) (`targets/trig-variance/`, the T-claims of its audit).
     - The background g has covariance at least ½K_L, so it inherits this non-degeneracy.
   - (b) *The constructor's route* (Theorem 2, Theorem 3 and Proposition 4 of `targets/kostlan-variance-lower/constructor_A.md`).
     - A big bump. Theorem 3 (the accounting inequality) is stated for closed manifolds with or without a free involution, and Proposition 4 is a stand-alone first-moment criterion.
     - Use the band-limited plateau bump φ = 1_{B(c,s/L)} * κ_L, with κ_L = L^m κ(L·) and κ = |ψ̌|² ≥ 0, where ψ ∈ C_c^∞ is supported in the half cube or half ball. It is non-negative, close to 1 on B(c, (s−r)/L), and Schwartz-small outside B(c, (s+r)/L). Its norm is ≍ s^{m/2}, which only changes a fixed positive probability.
     - The cell means come from the NS16 local limit for the trigonometric ensemble, in place of the Bargmann–Fock coupling.
4. *Sanity checks.*
   - m = 1 gives Var ≍ L (Granville–Wigman).
   - The route must fail for arithmetic random waves (frequencies on a sphere). It does: their reproducing-kernel space has no localized elements, which is the obstruction recorded on the sheet (line 214).

**Risks.**
- Route (a) may use the Gaussian off-diagonal decay of Kostlan somewhere to make far-away crossings second order. If so, use instead:
  - the Schwartz decay of φ_{c_j};
  - the vanishing of the one-point signed jump intensity at the nodal level (symmetry f ↦ −f), which makes the far-field first-order term an integral of |φ_{c_j}|·O(|φ_{c_j}|) over the far field, hence o(1) relative to the local gain once ρ is large.
  If this bookkeeping does not close, switch to route (b): the plateau bump makes the local gain of order s^m and the boundary effect of order s^{m−1}.
- The local-minimum density of g near c_j must be bounded below uniformly in L. This follows from the NS16 local limit and the covariance bound g ≥ ½K_L, and is routine.
- For the cube, χ must be supported strictly inside the unit cube; the Poisson-summation errors are O(L^{−N}).
- Needs a new idea: no. Step 1 is the only non-verbatim step, and it is elementary.

**Grade.** A.

**Disk move.** N094 stays half, stronger. For the cube, L^m ≲ Var ≲ L^m(log L)^m; for the ball, L^m ≲ Var ≲ L^{(3m−1)/2}. "Lower bounds" leaves "What remains" for the trigonometric ensembles.

**Stretch goal** (only if time is left): the same lower bound for band-limited ensembles on S^m (Σ_{l≤L} of random spherical harmonics), with bumps from a smooth cutoff in l. The two-point non-degeneracy is not verified there, so it should not be promised.

## 2. N095(b): lower tail at the optimal speed L^m for the trigonometric ensembles

**Sub-question.** Fix m ≥ 2, either cutoff (cube or ball), and ε > 0. Let V_L = (2πL)^m and let ν_Λ > 0 be the NS16 constant of the limit field, so that E N(f_L) = (ν_Λ + o(1))V_L. Prove that P{N(f_L) < (ν_Λ − ε)V_L} ≤ C e^{−cL^m} with c = c(m, Λ, ε) > 0.

The speed is optimal. Shifting by the constant function t·1 (Cameron–Martin, ‖t·1‖²_{H_L} = t²D) for a fixed large t gives P{N(f_L) < (ν_Λ − ε)V_L} ≥ e^{−C(ε)L^m}, exactly as in the planar optimality statement of item (2).

**Why it is open and not covered.**
- N095 sheet, "What remains" (line 113) lists (b) for Kostlan and trigonometric ensembles; "Still open" (line 302 on) ends with "both tails for the trigonometric ensemble on the torus".
- NS16 §1.6.3 names exactly this case as one they could not do, because of the small components (read in the source at 05:16 PT).
- The verified Kostlan lower tail (item (8)) uses the Fock-space structure, and its §13.2 says the trigonometric ensemble is not addressed.

**Route.**
1. *Smooth spectral split.* Take χ as in rank 1, but with χ = 1 on the (1−η)-dilate of the unit cube or ball. Then f_L = f_χ + r in law, with f_χ and r independent; f_χ has spectral weights χ(k/L)², and r has weights 1 − χ(k/L)². The pointwise variance of r is at most η' := D^{−1}#{k : χ(k/L) < 1} ≲ η.
2. *Periodization identity.* In scaled coordinates y = Lx on T_L = R^m/2πLZ^m, f_χ(y/L) = c_Λ·(q*W)(y). Here W is white noise on T_L, q = F^{−1}χ is fixed, Schwartz and entire (Poisson summation; q is periodized), and c_Λ is a normalizing constant. So f_χ is exactly a q*W field on a large flat torus.
3. *Lower tail for q*W on T_L at speed L^m.*
   - m = 2: transplant the planar lower tail (item (1), `targets/nodal-concentration-bf/constructor_A.md`: white-noise truncation, Morrey, Borell–TIS, Lemma 2 flow box).
   - m ≥ 3: transplant the all-m cell machinery of `targets/kostlan-lower-tail/constructor_A.md` §§6–11 (cells, finite-range truncation, uniform remainder bounds, Hoeffding over independent cells, Borell–TIS).
   - The torus is flat, so the cube-sphere cells and the Fock structure are not needed. After truncating q at range R_0, cells at torus distance more than 2R_0 are independent once L ≫ R_0.
   - Output: the number of θ-stable components of f_χ inside good cells is at least (ν_Λ − ε/2)V_L, except on an event of probability e^{−cL^m}.
4. *Remainder by Plancherel–Pólya.*
   - For trigonometric polynomials of degree at most L in each variable, summing over cells Q of side π/L gives Σ_Q sup_Q(|r|² + L^{−2}|∇r|²) ≤ C L^m ‖r‖²_{L²(T^m)}/(2π)^m.
   - The normalized ‖r‖²_{L²} is a weighted chi-square with about ηD degrees of freedom, so it exceeds 2η' with probability at most e^{−cηL^m}.
   - Hence, off that event, the number of cells where r is not θ/2-small is at most Cη'θ^{−2} times the number of cells.
5. *Stability.* Lemma 2 (flow box) of `targets/nodal-concentration-bf/constructor_A.md`: a θ-stable component of f_χ in a good cell survives in f_L = f_χ + r. Choose η ≪ εθ².
6. *The mean.* The mean of the θ-stable cell count of f_L is at least (ν_Λ − ε/4)V_L for θ small, uniformly in L. This follows from the NS16 local convergence and uniform C³ bounds, as in kostlan-lower-tail §11, with the trigonometric local limit in place of the Bargmann–Fock coupling.
   Applying the mean step to f_L itself, not to f_χ, avoids any continuity of the NS constant in the spectral measure.

**Risks.**
- For m ≥ 3 the route depends on the all-m cell machinery. Reuse the verified Kostlan version (the flat torus is simpler), not the in-flight `targets/rm-lower-tail/`. If the constructor wants to cite the R^m version, launch the m ≥ 3 part only after it is recorded.
- The cube's limit spectral measure (uniform on [−1, 1]^m) is not rotation-invariant. Nothing in the lower-tail proof uses isotropy, but the constructor must check that the local-limit inputs of NS16 Theorem 3 hold for the cube (they do in NS16: the cube is their own example).
- Step 6 requires the stable fraction of the mean to be uniform in L: one ε/θ bookkeeping, as in the Kostlan proof.
- Needs a new idea: no. The new ingredients (split, periodization and Plancherel–Pólya) are elementary.

**Grade.** A for m = 2 (a verified planar proof plus an elementary split). A/B for all m ≥ 2.

**Disk move.** N095 stays half, stronger: the lower tail at the optimal speed for the second named example of (b), the trigonometric ensembles, which NS16 could not do.

## 3. N095(b): upper tail at speed L, and large components, for the trigonometric ensembles

**Sub-question.** For m ≥ 2, either cutoff, and ε > 0, prove that P{N(f_L) > (ν_Λ + ε)V_L} ≤ C e^{−cL}.

For the number N^{≥δ} of components of diameter at least δ/L, prove the faster bound P{N^{≥δ} > (ν_Λ^{≥δ} + ε)V_L} ≤ C e^{−cL^2} for m = 2 and ≤ C e^{−cL^{m/(m−1)}} for m ≥ 3. This mirrors the Kostlan Theorems B′_K and B″ of item (10).

Together with rank 2, this gives two-sided exponential concentration at speed L for the trigonometric ensembles.

**Why it is open and not covered.** As for rank 2 (the same sheet lines and the same NS16 remark). The verified Kostlan upper tail (item (10)) uses complexified charts of the sphere and Kostlan's restriction to great subspheres.

**Route.**
1. *Split and periodization as in rank 2.* The kernel q = F^{−1}χ is entire, with |q(x+iy)| ≤ C_N e^{|y|}(1+|x|)^{−N}, so f_χ belongs to the class 𝒜 of item (9) (any tube, any β).
   - m = 2: the verified analytic upper tail (`targets/analytic-upper-tail/`, Theorem AU) applies to f_χ on T_L, with the box decoupling on the torus.
   - m ≥ 3: use the Kostlan Theorem C machinery (`targets/kostlan-upper-tail/`: complexified charts, refined Bézout, the recursion over faces). On the flat torus the charts are global, and the complexification of a trigonometric polynomial is explicit: f_L(x+iy) = D^{−1/2}Σ_k a_k e^{ik·(x+iy)} with |e^{ik·(x+iy)}| ≤ e^{L|y|_1}. The per-cell suprema are controlled in step 3.
2. *Bad cells.* Components of f_L not accounted for by stable components of f_χ lie in bad cells (where r is not small) or near-critical cells of f_χ. Bound their number by per-cell Jensen or refined-Bézout counts, (1 + log(M_Q/|f_L(x_Q)|))^m, with M_Q a supremum over a complex polydisc of radius O(1/L), as in Lemma T.
3. *Tail control of the per-cell counts.*
   - The sub-mean-value property on polydiscs of radius O(1/L) gives Σ_Q M_Q² ≤ C L^{2m}∫_{tube}|f_L|² over a complex tube of width O(1/L). In the coefficients this is Σ_k w_k a_k² with weights w_k = O(1) and about L^m terms, so it is of order L^m and concentrates exponentially at speed L^m.
   - Cube: at the DFT grid (2π/(2L+1))Z^m, the D values of f_L are exactly i.i.d. N(0,1), because K_L vanishes at the non-zero grid points (the DFT matrix is unitary). So the small-ball sums Σ_{Q∈S} log^m(1/|f_L(x_Q)|) are sums of i.i.d. variables with Weibull tails of shape 1/m. Their large deviations at scale εV_L have speed (εV_L)^{1/m} ≍ L, which is where the speed L comes from, as for Kostlan.
   - Ball: take a grid of M^m points with M ≈ 2L/√m, so that the cube inscribed in the ball contains a full residue system mod M. The Gram matrix of the grid values has eigenvalues M^m D^{−1}·#{k ∈ Λ_L : k ≡ κ mod M}, κ ∈ (Z/M)^m. These are bounded below and above, so the grid values have covariance comparable to the identity, and the same argument applies with constants.
4. *Large components.* Use the grid argument of items (6) and (10) at mesh δ/(2L), with the speeds L^m (m = 2) and L^{m/(m−1)} (m ≥ 3) inherited from the Kostlan proofs.

**Risks.**
- The decoupling over separated boxes used for the planar upper tail (item (5)) should be applied to f_χ only (finite range after truncation), with r treated as a global perturbation that is small on all but a few cells. The bad-cell set chosen by r is independent of f_χ, because r and f_χ are independent. The constructor must check that summing the heavy-tailed per-cell bound over this random set keeps speed L.
- m ≥ 3, ball cutoff: the face recursion of Theorem C restricts to lower-dimensional faces. For the cube, restrictions to coordinate sub-tori are trigonometric ensembles of the same type. For the ball, the restricted ensemble has a projected-ball spectrum with non-uniform weights, which must be checked (it is still band-limited and non-degenerate).
- Speed L is the natural limit of this route, as for Kostlan. Speed L^m would need an analogue of Lemma U, which is excluded (research-level).
- Needs a new idea: no. The uniform complexification bound, which was the hardest Kostlan input, is explicit for trigonometric polynomials.

**Grade.** A/B.

**Disk move.** N095 stays half, stronger. With rank 2: two-sided concentration at speed L for the trigonometric ensembles, and faster bounds for large components.

## 4. N094: Var N_d ≍ d^{m/2} for every real algebraic (Kodaira) ensemble

**Sub-question.** Setting:
- X is a smooth real projective manifold of complex dimension m ≥ 2 whose real locus RX is non-empty;
- (L, h) is a real Hermitian holomorphic line bundle with positive curvature;
- s_d is the standard Gaussian vector in RH^0(X, L^d), with the L² product from h^d and the curvature volume form;
- N_d is the number of connected components of Z(s_d) ∩ RX.

Prove that c d^{m/2} ≤ Var N_d ≤ C d^{m/2} for d ≥ d_0. Kostlan is the case (CP^m, O(1), Fubini–Study).

**Why it is open and not covered.** N094 asks for tame parametric ensembles on manifolds. The verified bounds (items (1) and (2) of the sheet) are for Kostlan only, and their proofs use the explicit Kostlan kernel. The literature checks (searches 3–4) found expected Betti numbers, volume variances and critical-point moments for these ensembles, but no variance bound for the component count.

**Route.** Transplant both verified Kostlan proofs.
1. *Upper bound* (`targets/kostlan-variance/`).
   - The finite-dimensional BV identity and the jump lemma hold for any finite-dimensional Gaussian ensemble of sections on a closed manifold. Without an involution, jumps are at most 1.
   - The only ensemble-specific input is the two-point non-degeneracy of (s_d, ∇s_d), uniformly in d. It comes from:
     - near the diagonal: the uniform near-diagonal Bergman asymptotics (the scaling limit is Bargmann–Fock, with C^k remainders uniform in the base point; Ma–Marinescu, Dai–Liu–Ma), plus the fourth-order computation already done for Kostlan and for the trigonometric ensembles;
     - mid range: Bargmann–Fock non-degeneracy plus the off-diagonal decay |B_d(x,y)| ≲ d^m e^{−c√d·dist(x,y)};
     - far range: the same decay gives ∬|K_d(x,y)| dx dy ≲ d^{−m/2} for the normalized kernel K_d; with pivotal intensities of order d^{m/2} at each of the two points, this gives Var ≲ d^{m/2}, as for Kostlan.
2. *Lower bound* (`targets/kostlan-variance-lower/`).
   - Gershgorin with peak sections: normalized Bergman sections at a ρd^{−1/2}-separated set of points of RX, whose Gram rows are summable by the exponential off-diagonal decay.
   - Then Hoeffding, and the one-bump lemma by the blind's route (local minima plus the two-point bound above).
   - Alternatively, use the big-bump route with a Gaussian comparison coupling to Bargmann–Fock on caps of scaled radius R: uniform C³ convergence of covariances gives a coupling with small C² error with high probability. This is as in kostlan-lower-tail §11, but without the Fock structure.
   - Theorem 3 (the accounting inequality) already allows closed manifolds without an involution.

**Risks.**
- Citation load: the Bergman-kernel inputs need exact hypotheses (real structure, positivity of the curvature, uniformity in the base point on RX, derivatives up to order 3–4, real local frames). The constructor must quote precise theorem numbers.
- The Kostlan two-point non-degeneracy used explicit formulas in the mid range. Replacing them by compactness, the Bargmann–Fock non-degeneracy and the off-diagonal decay must be made uniform in d. This is standard but must be written.
- Needs a new idea: no.

**Grade.** A/B (pure transplant, heavy on citations).

**Disk move.** N094 stays half, stronger: the sharp order d^{m/2} for every real algebraic ensemble.

## 5. N094: asymptotic variance and CLT for Kostlan

**Sub-question.** For Kostlan on S^m, m ≥ 2:
- (a) lim_{n→∞} n^{−m/2} Var N(f_n) exists. The expected value is 2vol(S^m)σ²_BF, where σ²_BF > 0 is the Bargmann–Fock variance constant of BMM24 (the factor 2 comes from the antipodal doubling; the constructor must check it).
- (b) (N(f_n) − E N(f_n))/n^{m/4} converges in law to a centred Gaussian with that variance.

**Why it is open and not covered.**
- It is the first item of "What remains" on the N094 sheet (line 211).
- Known: m = 1 (Dalmao 2015); the Euclidean Bargmann–Fock field (BMM24, a CLT; McAuley 2026, quasi-association and a variance formula). McAuley states that a manifold version "may offer a route" (quoted on the sheet), so it was open as of January 2026, and the searches found nothing later.

**Route.**
1. *Penrose's martingale method*, as in BMM24 §3, run on RP^m with the exact white-noise representation of the Kostlan ensemble (kostlan-lower-tail §6). Resample the white noise cell by cell. Inputs:
   - (i) BMM24's stability lemma (deterministic);
   - (ii) third moments of the number of critical points, uniformly in n, from uniform C⁴ convergence to Bargmann–Fock and uniform non-degeneracy;
   - (iii) stabilization of the add-one cost, uniformly in n, by coupling to Bargmann–Fock on caps of scaled radius R (kostlan-lower-tail §11) and using the Bargmann–Fock stabilization of BMM24;
   - (iv) the martingale-array CLT.
   The variance limit comes from the convergence of the cell-wise martingale-difference variances to the Bargmann–Fock value.
   Since N(S^m) = 2N(RP^m) − N_self with N_self ∈ {0, 1}, the result passes from RP^m to S^m.
2. *Fallback for (a) only.* McAuley's formula σ² = ∫K∫_0^1(pivotal two-point intensity), transplanted through the finite-dimensional BV identity already used in `targets/kostlan-variance/`. This needs pointwise convergence of the scaled pivotal intensities to the Bargmann–Fock ones (the same stabilization input (iii)) and dominated convergence (the verified uniform two-point bound).

**Risks.**
- The whole difficulty is step (iii): stabilization uniformly in n. For m ≥ 3, the Bargmann–Fock nodal set percolates (there is a giant component), so stabilization must handle the giant component as BMM24 do in R^d, and their argument must be shown to survive the coupling.
- The cut-off white-noise representation has Gaussian tails, not finite range. BMM24 allow polynomial decay (β > 9d), so this should be fine.
- Needs a new idea: possibly, at step (iii) for m ≥ 3. For m = 2, RSW-type estimates for Kostlan (Beliaev–Muirhead–Wigman) should help.

**Grade.** B. The fallback (a) alone is still B. There is no A fallback, so launch it only if a slot is free.

**Disk move.** N094 stays half, much stronger: the asymptotic formula and the CLT for the main short-range example.

## Rejected

- **N094: removing (log L)^m for the cube and closing L^m versus L^{(3m−1)/2} for the ball.**
  - Mechanism: at the nodal level, the one-point signed pivotal intensity vanishes (symmetry f ↦ −f), so the far-field part of the time-integral formula would be quadratic in K_L if the two-point jump intensity decorrelated at rate |K_L|.
  - Missing lemma: |ρ_t(x,y) − ρ_t(x)ρ_t(y)| ≲ |K_L| + |∇K_L| + |∇²K_L| at scaled distance ≥ ρ_0, uniformly in L. The jump signs at saddles are non-local (arm events), so this is quasi-independence at a polynomial rate.
  - Grade B/C; not for this window.
- **N094 and N225: lower bounds for spherical harmonics and the random plane wave.** The reproducing-kernel space has no localized elements, and for the plane wave the Gram symbol is a singular measure on the circle. Unchanged; research-level.
- **N094: band-limited ensembles on S^m.** A filler after rank 1 (listed there as a stretch goal); the two-point non-degeneracy is not verified there.
- **N095(b): Kostlan upper tail at speed n^{m/2}; N095(a): Lemma U.** Unchanged; research-level.
- **N095(a): upper tails for non-Gevrey or finite-smoothness kernels; optimality of the speeds R and R^{1/𝔰}.** The Jensen route needs analyticity or Gevrey regularity, and there is no mechanism for a matching lower bound. Research-level.
- **N225: the long-range extension (d/2 < β ≤ d) of the q*W positivity; the order of Var for the plane wave; Q5.** The first depends on the in-flight whitenoise-variance-lower; revisit after it is recorded. The others are unchanged.
- **N196, missing lemma O2 (the remaining tricosm and hexacosm generating sets).** This is a follow-up of the in-flight constructor D; deferred until blind D is recorded. Constructor D's own §6.5 suggests a sub-case (hexacosm elements (w, 2) with w ∉ (I+ρ)Z², where c³ = t⁶ is central) that may be A/B. See the disclosure under "Sources read".
- **N196: BS(1,2).** Unchanged (stalled). The two-ended case is constructor E (in flight).
- **N047 (F): round m-spheres for 1 < s < m−1.** Remark 13 of riesz-sphere reduces it to C*(m, s) < ∞, which is the open problem in R^m itself. No new angle.
- **N091 (red): large nodal components of spherical harmonics.** The new upper-tail results bound large components from above only; the question needs lower bounds. Unchanged.
- **N096, N088, N089, N087.** Spherical harmonics: research-level, famous or constant-like. Unchanged.
- **Sixth- and seventh-pass rejections** (N062, N066, N067, N068, N069, N080, N082, N083, N099, N100, N187, N210, N213, N215, N218). The new results give no new angle for any of them.
- **Other red entries.** No new angle (as in the seventh pass); N194 is AI-claim-only.

## Notes for the coordinator

1. **Launch order.**
   - Now: rank 1 (N094 trigonometric lower bound) and rank 2 (N095(b) trigonometric lower tail). They are independent and both A. Ask rank 2 for m = 2 first, then all m.
   - Next: rank 3 (trigonometric upper tail). It shares the split and the periodization with rank 2; tell its constructor to write its own version of the split lemma rather than read rank 2's file during construction.
   - When a slot frees: rank 4 (real algebraic ensembles).
   - Rank 5 (Kostlan asymptotics and CLT) only if a slot is free within about an hour and a half of this note. It is B with the highest upside and no A fallback; ask for the variance limit (a) first, and for an explicit obstruction report if step (iii) does not close.
2. **Shared lemmas.**
   - Ranks 2 and 3: state as stand-alone lemmas the smooth spectral split f_L = f_χ + r, the periodization f_χ = q*W on T_L, the Plancherel–Pólya bad-cell bound, the DFT-grid independence (cube) and the inscribed-cube grid (ball).
   - Ranks 1 and 4: ask rank 1 to state the one-bump lemma for a general finite-dimensional Gaussian ensemble on a closed manifold with explicit hypotheses (two-point non-degeneracy uniform in the parameter, local-minimum density, a decaying bump), so that rank 4 can cite it.
3. **Dependencies.**
   - Ranks 1–4 use only recorded files: kostlan-variance, kostlan-variance-lower, trig-variance, kostlan-lower-tail, kostlan-upper-tail, analytic-upper-tail and nodal-concentration-bf.
   - None depends on rm-lower-tail or rm-upper-tail (in flight). If a constructor of rank 2 or 3 wants to cite them for m ≥ 3, launch that part after they are recorded.
4. **Disk moves.** All five are half → half, stronger. None turns a disk green: N094 and N095 keep open items (spherical harmonics, Lemma U, the order for the ball cutoff).
5. **Timing.** A constructor launched within the hour needs about four hours, and the audit and blind about two more. So a first wave ends well before the final rebuild and leaves room for a second wave (ranks 4–5, or the stretch goal of rank 1).
6. **Novelty.** The constructors of ranks 1–3 should recheck NS20 §13 and BMR20 (lower concentration on manifolds) to make sure neither covers the trigonometric ensembles. The constructor of rank 4 should recheck Gayet–Welschinger and Letendre.
