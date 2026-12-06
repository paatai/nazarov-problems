# Paper audit 2: `paper/gradient-curve-tail/`

**Paper.** *Tails of the length of the gradient curve to the sink for the Gaussian entire function potential* (`main.tex`, 601 lines; `main.pdf`, 12 pages).

**Auditor.** Paper auditor 2, working independently. I did not open any other paper audit.

**Date.** 2026-12-06.

**Material used.**
- From the paper: `main.tex`, `main.pdf`, `code/` and `STATUS.md`.
- From the project: `targets/ROLES.md`, the verification record `targets/gradient-curve-tail/AUDIT.md` with `NOTE.md`, `data/pdf/P037.txt` and `data/src/P037/`.
- The companion papers `paper/gef-basins/main.tex` and `paper/basin-tails/main.tex` (their `main.tex` only).
- The arXiv sources of CPPR10a, CPPR10b and HPZ21, downloaded to `/tmp` only.

**Scratch.** All scratch work is in `/tmp/gct_paper_audit2/`:
- my simulation `mysim.py` with the drivers `mysim_rep.py` and `mysim_rep2.py`;
- the analysis scripts `analyze.py`, `cv_check.py`, `pooled2.py`, `chi_resid.py` and `prod_perm.py`;
- the cross-checks against the paper's code, `cross.py`, `cross2.py`, `cross3.py` and `fresh.py`, and the basin check `basin_area.py`;
- all outputs and the rebuilt PDF.

At most two cores were used. I ran no git write command, and this file is the only file I wrote in the repository. Importing `code/sim_flow.py` for the cross-checks created a git-ignored `code/__pycache__/` directory, which I deleted afterwards.

## Summary

The paper studies Question 12.2 of Nazarov, Sodin and Volberg [NSV07]. Let U = log|f| − |z|²/2, and let ℓ_z be the length of the gradient curve of U from z to its sink a_z. The question asks for the decay of P{ℓ_z > R}. The paper proves three results.

- **Theorem 1.** P{ℓ_z > R} ≤ 1.5·10⁶ R⁴ e^{−4R} for R ≥ 1. With [NSV07, Theorem 1.5] this gives the window 4R − 4 log R − log(1.5·10⁶) ≤ Λ(R) ≤ C_0 R^{8/5} (Corollary 1.1). The paper says clearly that the question itself remains open.
- **Theorem 2.**
  - (a) P{τ_z > t} = e^{−2t}. NSV state this without proof.
  - (b) τ_0 is independent of every Borel phase-invariant function of T_{a_0}f, that is, of the landscape seen from the sink.
- **Proposition 3.** Eℓ_z = π/4 and Eτ_z = 1/2.

**Proofs.** I re-derived every proof and found no mathematical error (§§1–3 below).
- The event and conditioning steps are correct. Theorem 2(b) is applied to D = Dep(a_0) = D̂(T_{a_0}f), a Borel phase-invariant real function of T_{a_0}f.
- The Palm tail of Lemma 4.6 applies to the sink of the origin because every basin has area π. Through Proposition 2.3 and Corollary 4.5, this makes the sink of 0 a typical zero.
- The definition of Dep in §4.2 is the one used by both Lemma 4.2(iv) and Lemma 4.6.

**Numerics.** I wrote my own simulation of the flow (§4). It differs from the paper's code in the integrator, the step parameter, the truncation rule, the cone test and the seeds. It used three independent runs of 2·10⁶ curves each and 2·10⁶ Palm samples. It confirms all four claims I was asked to test:
- P{τ_0 > t} = e^{−2t};
- Eℓ_0 = π/4;
- τ_0 is independent of Dep(a_0);
- Dep(a_0) has the Palm law and an e^{−2K} tail, with e^{2K}P{Dep > K} ≈ 5.

My own runs showed two weak signals against independence: a fine-binned χ² test with pooled p = 0.010, and a joint tail with z = −2.1. I fixed both tests in advance and reran them on 6·10⁶ fresh curves, using the paper's code with new seeds; neither signal reappeared (p = 0.18 and z = +0.07).

On 2·10⁵ common samples, the paper's code and mine find the same sink for every curve, and τ_0 and ℓ_0 agree to 2·10⁻⁶. The paper's coarse 8×48 cone grid overestimates ρ(a_0) in 0.17% of samples. This does not affect any conclusion (optional suggestion O7).

**Basin areas.** A pathwise grid check on five samples of f covered 62 complete basins. Each basin has area π to within 0.5%. In each basin the fraction of points with τ > t is within 0.005 of e^{−2t} for t = 0.25, 0.5, 1, 1.5, and the average over the basins is within 0.0003. This confirms Lemma 3.1.

**Shipped scripts.** `code/check_constants.py` reproduces the shipped output byte for byte. A reduced run of `code/sim_flow.py` covers the first 4·10⁵ samples of the shipped run and agrees with the shipped output within sampling error.

**Citations, novelty, build.** The citations, the quotation of NSV §12.2, the PDF metadata and the writing rule are all correct, and the paper compiles cleanly. I found no earlier bound on the tail of ℓ_z.

The single required change is to the abstract. It says the depth has "a tail of order e^{−2K}", but only an upper bound is proved.

## FINAL VERDICT: PASS WITH MINOR REVISIONS

## Required changes

**R1 (abstract, `main.tex` line 54).** Replace

> The depth of the sink, measured on a small disc on which the gradient deviates from the radial direction by an angle of at most $\pi/3$, has a tail of order $e^{-2K}$ under the Palm law of the zeros.

with

> The depth of the sink, measured on a small disc on which the gradient deviates from the radial direction by an angle of at most $\pi/3$, has a tail at most $14620\,e^{-2K}$ under the Palm law of the zeros.

Reason: Lemma 4.6 proves only P{Dep(a_0) > K} ≤ 14620 e^{−2K}. Remark 5.2 says explicitly, "We have not proved such a lower bound for $\P\{D>K\}$", and "of order" reads as a two-sided statement. "has a tail $O(e^{-2K})$" is also acceptable. Elsewhere the paper already uses one-sided wording: "costs at most $C_1e^{-2K}$" in Remark 5.2, and "$\lesssim e^{-2K}$" in §1.3.

No other change is required.

## Optional suggestions

**O1 (Remark 3.3, line 292).** The remark says "whereas Theorem 2(b) uses the areas, through Lemma 3.1 and Proposition 2.3". This is true of the proof given, but the statement of (b) does not need equal areas. The same mass transport without (P2) gives E[φ(T_{a_0}f) 1{τ_0>t}] = e^{−2t} E Σ_{a∈Q} φ(T_af) m_2(B(a)) for every t ≥ 0, and the case t = 0 identifies the right-hand side with e^{−2t} Eφ(T_{a_0}f). Equal areas are essential only in Proposition 2.3 and Corollary 4.5, which identify the law of T_{a_0}f with the Palm law used in Lemma 4.6. Suggested wording:

> Lemma~3.2 with $g\equiv1$ is another proof of Theorem~2(a). It uses only that almost every point lies in a basin, not that the basins have equal areas. The proof of Theorem~2(b) given above uses the areas through Lemma~3.1 and Proposition~2.3, but comparing the identity $\E\mu_f(Q\times\C)=\E\mu_f(\C\times Q)$ with its case $t=0$ shows that (b) holds without them. The equal areas are used essentially in Corollary~4.5, which identifies the law of $T_{a_0}f$ with the Palm law, and hence in Lemma~4.6.

**O2 (proof of Theorem 1, line 475).** Theorem 2(b) is stated for φ ≥ 0, while D̂ takes real values. The "Equivalently" sentence covers real D̂, so the argument is correct, but it would read better as:

> By Lemma~4.3, $D=\hat D(T_{a_0}f)$ with $\hat D$ Borel, phase invariant and real valued. Hence $D$ is $\cG$-measurable, and by Theorem~2 (the second sentence of (b)) the variable $\tau_0$ is exponential with mean $\frac12$ and independent of $D$.

**O3 (proof of Lemma 4.3, line 365).** In D̂(g) = −Σ_j 1{ρ̂(g) = 2^{−j}} min_{|z|=2^{−j}} U_g(z), the minimum is −∞ when g vanishes on the circle. In that case the indicator is 0, because the cone condition excludes zeros on the closed disc. Add "(with $0\cdot(-\infty)=0$)". Also write $\max\{2^{-j}:j\ge1,\ \Cone(0,2^{-j})\}$ so that the formula matches (4.2).

**O4 (§1.3, display before "A long travel time").** "$\P\{\tau_0\Dep(a_0)>R^2\}\approx\sup_{K>0}e^{-2R^2/K}e^{-2K}$" uses "≈", which presumes the unproved lower bound for the depth tail. "≲" would match what is proved, and it is consistent with R1.

**O5 (numbering of related work).** I checked [HPZ21, Lemma 12, (1.8), Proposition 6], [CPPR10b, Lemmas 4.1, 4.2] and [CPPR10a, §4] against the arXiv versions (1704.08238v2, 0903.4647v1, math/0611886v2). I could not check the journal versions because the publisher page was blocked. If the authors have not checked them either, they could state that the numbering is that of the arXiv versions.

**O6 (§6, truncation sentence).** The paper says "$|\xi_k|\le6$ for $k<400$", while `check_constants.py` prints "for all k ≤ 400 … 401 e^(−36)". On |z| ≤ 7.5 the terms with k ≥ 400 are below e^{−190}, so this is cosmetic.

**O7 (§6, cone radius in the simulations).** The 8×48 polar grid in `code/sim_flow.py` accepts Cone(a_0, ρ) in about 0.17% of samples in which the condition fails by a small margin (§4.3). There the code reports a cone radius twice too large and a depth that is on average 0.33 too small. Hence "$\rho(a_0)=\frac12$ for $68.9\%$ of the curves" describes the grid test; the cone condition (4.1) itself gives $68.8\%$. No conclusion changes, because the computed radius is still a Borel phase-invariant function of $T_{a_0}f$ and the flow and Palm samples go through the same routine. The authors could either refine the grid (a 16×128 grid leaves 9 such cases in 2·10⁵) or write "$68.8\%$" and call the computed quantity a grid approximation of $\rho(a_0)$.

## 1. Theorem 2 and Proposition 3, re-derived

**Setting (§2).** I checked the following:
- T_{w'}T_w = e^{−i Im(w' w̄)} T_{w+w'}, by direct computation;
- U_{T_wf} = U_f(·+w);
- the covariance (2.2) of basins, sinks, τ, ℓ and Φ under T_w.

Lemma 2.1 is correct:
- W is open and Φ is continuous on W, by continuous dependence on a parameter in a metric space, since X_f and its z-derivatives are jointly continuous on O;
- τ_+ is lower semicontinuous;
- ℓ_z is a Tonelli integral of a Borel integrand.

**Lemma 3.1.** E_t(a) = B*(a) ∩ {z : (t,z,f) ∈ W} is open.

To see that Φ^t maps E_t(a) onto B*(a), take w ∈ B*(a). By (P1) the backward curve from w is bounded, and it stays in the closed set {U ≥ U(w)}, which contains no zero. So it is defined for all negative times [Iva, Lemma 2.1(b)], and Φ^{−t}(w) ∈ E_t(a).

Off the zeros, div X = −ΔU = 2, so Liouville's formula gives det DΦ^t = e^{2t}. Hence m_2(E_t(a)) = e^{−2t} m_2(B*(a)) = πe^{−2t}. ✓

**Theorem 2(b).** I redid the mass transport with μ_f(E) = ∫_{B_f} 1{τ_z>t} 1_E(a_z, z) φ(T_{a_z}f) dz.

- *Covariance.* μ_{T_kf}(B_1×B_2) = μ_f((B_1+k)×(B_2+k)). This follows from a_z(T_kf) = a_{z+k}(f) − k and τ_z(T_kf) = τ_{z+k}(f), from T_{a−k}T_k = cT_a with |c| = 1, and from the phase invariance of φ. ✓
- *Measurability.* f ↦ μ_f(B_1×B_2) is measurable, by Lemma 2.1(b), the continuity of (w,f) ↦ T_wf, and Tonelli. ✓
- *Sending side.* μ_f(Q×C) = Σ_{a∈Q} φ(T_af) m_2(E_t(a)) = πe^{−2t} Σ_{a∈Q} φ(T_af). By Proposition 2.3 its expectation is e^{−2t} Eφ(T_{a_0}f). ✓
- *Receiving side.* At fixed z the integrand equals F(T_zf), where F(g) = 1{0∈B_g, τ_0(g)>t} φ(T_{a_0(g)}g), because T_{a_0(T_zf)}T_zf = cT_{a_z}f. Since T_z preserves γ, Eμ_f(C×Q) = E[φ(T_{a_0}f) 1{τ_0>t}]. ✓
- *Conclusion.* Lemma 2.2 gives (b), and φ ≡ 1 gives (a). The π–λ argument gives independence of τ_0 from 𝒢, and the converse holds. ✓

**The sink of 0 versus a typical zero; the role of area π.** All quantities in Theorems 1 and 2 are attached to a_0, the sink of the origin.
- Proposition 2.3 (= [Iva, Prop. 6.3]) identifies the law of T_{a_0}f, modulo phase, with π times the Palm intensity. This is where area π enters: a_0 is the zero whose basin covers 0, so it is chosen with probability proportional to the area of its basin. Because all areas are equal, the sink of 0 is a typical zero.
- Corollary 4.5 then gives the explicit Palm law.

The paper uses each fact where it is needed:
- independence (Theorem 2(b)) for the joint law of (τ_0, D);
- the Palm law (Corollary 4.5) for the marginal law of D.

There is no confusion between a_0 and a typical zero. As noted in O1, the identity in (b) itself does not need equal areas.

**Lemma 3.2 and Proposition 3.**
- Lemma 3.2 uses only m_2(C ∖ B_f) = 0. ✓
- In Proposition 3, g(h) = |h'(0)/h(0)| is Borel and phase invariant, and g(T_wf) = |∇U_f(w)|. Hence Eℓ_0 = ∫_0^∞ e^{−2t} E|ξ_1/ξ_0| dt = ½ Γ(3/2) Γ(1/2) = π/4. ✓
- At unit intensity, with lengths scaled by π^{−1/2}, this becomes √π/4, the value obtained in [HPZ21, Prop. 6] from [HPZ21, (1.8)] and E|F| = π√π/2. ✓

## 2. The depth: §4.2 and Lemmas 4.2–4.6

**Definition (4.2).** ρ(a) = max{2^{−j} : j ≥ 1, Cone(a, 2^{−j})} and Dep(a) = −min_{|z−a|=ρ(a)} U(z).
- The cone condition is monotone in the radius.
- ∇U(z) conj(z−a) = 1 + e(z) holds.
- |e| ≤ 1/4 implies Re(1+e) ≥ 3/4 > 5/8 ≥ |1+e|/2. ✓

**Lemma 4.2.**
- (i) holds, via the local bound K on |h'/h − z̄|.
- (ii) holds:
  - if the curve left D̄(a,ρ) at a time τ* < τ_+, the strict decrease (4.5) of |Z−a| would contradict the definition of τ*;
  - the length after τ_1 is ∫|Ż| ≤ 2∫(−d|Z−a|/dτ) ≤ 2|Z(τ_1) − a|;
  - termination at a follows from the annulus argument and [Iva, Lemma 2.1(b)].
- (iii) and (iv) hold.

**§4.2 defines Dep in the form that Lemma 4.2(iv) and Lemma 4.6 need.**

Lemma 4.2(iv) uses two properties of (4.2):
- after the first entry into D̄(a, ρ(a)), the curve has length at most 2ρ(a) ≤ 1, because ρ(a) ≤ ½ and the cone condition holds on the whole closed disc;
- the entry point q lies on the circle |q−a| = ρ(a), and Dep is defined as −min U over exactly that circle, so U(q) ≥ −Dep(a).

Lemma 4.6 uses two further facts:
- dyadic maximality: Cone(0, ρ) holds for all ρ ≤ ρ_*, and some 2^{−j} with j ≥ 1 lies in [ρ_*/2, ρ_*], so ρ(0) ≥ ρ_1 = ρ_*/2;
- Lemma 4.2(iii) on (0, ρ(0)], which passes from the circle of radius ρ(0) to the circle of radius ρ_1.

All four steps use (4.2) exactly as stated.

**Lemma 4.3.** The proof is correct:
- H_0 is closed and g ↦ g/z is continuous on it;
- the first two cone conditions define an open set, on which e is jointly continuous, and the third defines a relatively closed subset;
- the minimum over a circle is continuous where g has no zero on that circle;
- everything depends only on U_g, so it is phase invariant.

The 0·(−∞) convention is cosmetic (O3).

**Lemma 4.4 (Kac–Rice).** I re-derived the formula independently. For w ∈ Q, g = T_wf has g(0) = f(w)e^{−|w|²/2}, which is standard complex Gaussian with density π^{−1} at 0. The Jacobian factor is |g'(0)|². Conditioning on g(0) = 0 gives g − g(0) = f^{(0)} in law, so the formula is π^{−1}E[|ξ_1|² φ(f^{(0)})], whose total mass is the intensity 1/π.

The paper's four steps are correct:
- the ε-regularisation;
- dominated convergence, with the bound 2|ξ_1|² + 2|w|²|ξ_0|²;
- the restriction to bounded continuous φ;
- uniqueness of finite Borel measures on a metrisable space.

**Corollary 4.5.** |ξ_1|² is size-biased Exp(1), that is Gamma(2,1), with an independent uniform phase. ✓

**Lemma 4.6.** Every line checks:
- B ≥ sup_{|z|≤1/2} |ψ'|;
- |ψ| ≥ s − |z|B ≥ s/2;
- |e| ≤ 2ρ_*B/s + ρ_*² ≤ ¼;
- min U ≥ log(ρ_1 s/2) − ρ_1²/2 ≥ log(ρ_* s/4) − 1/16 (the true slack is ρ_1²/2 ≤ 1/64);
- 4/(ρ_* s) = max(8√2/s, 64B/s²);
- (8√2 e^{1/16})² = 128 e^{1/8};
- E[|ξ_1|² 1{|ξ_1|² < x}] ≤ x²/2 for fixed x, applied conditionally with x = X, which is a function of B, and B is independent of ξ_1;
- (E B²)^{1/2} ≤ S = 1.329049599, by Minkowski, and S² = 1.766373 ≤ 1.7664;
- ½(21037.47 + 8198.53) = 14618.00 ≤ 14620.

## 3. Theorem 1 and Proposition 5.1, re-derived

- **(5.1) and (5.2).** (5.1) is Lemma 4.2(iv) with z = 0. (5.2) is P{|ξ_0|² > e^{2M}} = exp(−e^{2M}). ✓
- **Proposition 5.1.**
  - 2x = √(K_1² + 4S²) − K_1 ≥ 2S − K_1.
  - If τ_0 ≤ x, U(0) ≤ K_1 and D ≤ x, then τ_0(U(0)+D) ≤ x(x+K_1) = S². So one of the three alternatives must hold.
  - The three probabilities are bounded as stated, using e^{−S²} ≤ Se^{−2S} for S ≥ 2.
  - C' = e²(C_1+2) = 108042.8 and 3C'e^{−6} = 803 > 1. ✓
- **Inclusion (5.3).** It holds pathwise on {f ∈ 𝒫, 0 ∈ B_f}.
- **Conditioning.** D is 𝒢-measurable, and τ_0 is Exp(2) and independent of 𝒢. By Fubini for the product law, P{M+D > 0, τ_0(M+D) > r²} = E[1{M+D>0} e^{−2r²/(M+D)}] = E h(D). ✓
- **Layer cake.** h is continuous, nondecreasing and C¹ on (−M, ∞), with h(−M+) = 0. Then:
  - E h(D) = ∫_{−M}^∞ h'(K) P{D>K} dK;
  - split with P{D>K} ≤ 1 on (−M, 0) and P{D>K} ≤ C_1e^{−2K} on (0, ∞);
  - substitute u = M+K;
  - use 2r²/u + 2u ≥ 4r and ∫_M^∞ 2r²/u² du = 2r²/M.

  This gives (5.4) with M = log R and r = R−1. ✓
- **Constants.**
  - 2e⁴C_1/log 3 = 1,453,151.3.
  - F(R) = (e^{−R²} + e^{−2(R−1)²/log R}) e^{4R} R^{−4} equals 1.6301 at R = 3.
  - F is decreasing on [3, ∞). I expanded the stated derivative identity and matched it term by term. The inequality 2R − (R−1)/log R ≥ R+1 needs log R ≥ 1, which holds.
  - 1.4532·10⁶ + 1.64 ≤ 1.5·10⁶, and 1.5·10⁶·81e^{−12} = 746.5 > 1.
  - The abstract's "−15" is weaker than −log(1.5·10⁶) = −14.22, so it is correct.
- **Remarks 5.2 and 5.3.** They are correct and are labelled as heuristics where they are heuristic.
  - The exponent 4 is the limit of (5.3) if P{D>K} ≥ ce^{−2K}.
  - "trivial for R ≤ 5" is right: the bound first drops below 1 at R ≈ 5.2.

## 4. Independent numerics

### 4.1 Set-up

I wrote `mysim.py` from scratch; it shares no code with `code/sim_flow.py`. Both sample the GEF from its Taylor series and integrate the gradient curve from 0 to its sink, but they differ in every numerical choice:

| | `code/sim_flow.py` | `mysim.py` (mine) |
|---|---|---|
| Coefficients | 201 | 181 |
| Truncation degree at z | min(200, 30 + ⌊\|z\|² + 12\|z\|⌋) | tabulated so that the tail is below 10⁻¹⁷e^{\|z\|²/2} when all \|ξ_k\| ≤ 7 |
| Integrator | Dormand–Prince 5(4), rtol 10⁻⁹ | Cash–Karp 5(4), atol 10⁻¹¹, rtol 10⁻¹⁰ |
| Curve parameter | dσ = (1+\|∇U\|) dτ | dz/dσ = X/(1+\|X\|²)^{1/2} |
| Stopping | \|f/f′\| < 10⁻⁶, then Newton and the remainders | \|f/f′\| < 2·10⁻⁶, then Newton and the remainders |
| Cone test | 8×48 polar grid; winding number from 192 points | 16×128 staggered grid; adaptive winding number from 256 to 4096 points |
| Depth | 128 points, then 50 golden-section steps | 512 points, then 60 golden-section steps |
| Samples | 8·10⁶ curves and 8·10⁶ Palm samples | three runs of 2·10⁶ curves with disjoint seeds (main, replicate 1, replicate 2) and 2·10⁶ Palm samples |

The self-test on f(z) = z, where the flow is radial and explicit, has error 4·10⁻¹². All 6·10⁶ curves reached a sink, and no curve left the disc |z| ≤ 3.05, where the truncation error is negligible.

"CV" below means control variates. I regress on four functions of the input coefficients whose means are known: |ξ_0|², log|ξ_0|, |ξ_1|² and |ξ_1|. This removes fluctuations of the input sample. It matters for the main run, whose sample mean of |ξ_0|² is 2.41 standard errors too low. That deficit explains its low raw means of τ_0 and ℓ_0: with control variates their z-scores are −0.48 and −0.37.

### 4.2 Results

Standard errors are in brackets, in units of the last digit. The three runs share one Palm sample.

| Quantity | Theory | Main | Replicate 1 | Replicate 2 | Pooled, 6·10⁶ | Paper, 8·10⁶ |
|---|---|---|---|---|---|---|
| Eτ_0 | 0.5 | 0.49938(35) | 0.49974(35) | 0.50023(35) | 0.49978(20); CV 0.49998(12) | 0.50011(18) |
| KS p, τ_0 against Exp(2) | | 0.079 | 0.873 | 0.282 | 0.850 | 0.527 |
| Eℓ_0 | π/4 = 0.78540 | 0.78489(26) | 0.78529(26) | 0.78586(26) | 0.78535(15); CV 0.78548(8) | 0.78546(13) |
| P{ρ(a_0) = ½} | | 68.82% | 68.77% | 68.75% | 68.78% | 68.93% |
| KS p, Dep(a_0) against Palm Dep(0) | | 0.505 | 0.796 | 0.631 | 0.542 | 0.561 |
| KS p, \|(T_{a_0}f)′(0)\|² against Gamma(2,1) | | 0.262 | 0.945 | 0.219 | 0.759 | 0.850 |
| Pearson corr(τ_0, Dep(a_0)) | 0 | +0.0005 | +0.0005 | −0.0009 | +0.0000 | +0.0001 |
| χ² p, (τ_0, Dep), 5×5 bins | | 0.169 | 0.096 | 0.576 | 0.218 | 0.645 |
| χ² p, (τ_0, Dep), 10×10 bins | | 0.023 | 0.292 | 0.170 | 0.010 | not run |
| χ² p, (τ_0, \|T′\|²), 10×10 bins | | 0.78 | 0.81 | 0.50 | 0.875 | not run |
| Violations of (5.1) | none | 0 | 0 | 0 | 0 | 0 |

**Travel time (Theorem 2(a)).** With control variates, the pooled z-scores of P{τ_0 > t} against e^{−2t} at t = 0.25, 0.5, 1, 1.5, 2, 2.5, 3, 3.5 are −0.38, +1.33, −0.79, −0.78, +0.26, −0.61, −1.95, −0.39.

**Length (Proposition 3).** The pooled control-variate mean is 0.78548 ± 0.00008 against π/4 = 0.78540. The pooled P{ℓ_0 > R} at R = 1, 1.5, 2, 2.5 agree with the paper's values; the z-scores of the differences are +1.66, −1.35, −0.91, −0.83.

**The identity behind Theorem 2 (Lemma 3.2).** I also tested the push-forward identity directly. At t = 0.25, 0.5 and 1, on the event {τ_0 > t}, the values of U and |∇U| at Z_0(t) should have the laws of log|ξ_0| and |ξ_1/ξ_0|, with total mass e^{−2t}. All one-sample and two-sample KS tests pass. In the main run the p-values are 0.094, 0.361 and 0.824 for U, and 0.913, 0.620 and 0.238 for |∇U|. In replicate 2 they are 0.543, 0.438, 0.162 and 0.260, 0.804, 0.322.

**Law and tail of the depth (Corollary 4.5, Lemma 4.6).** Dep(a_0) at the sink of 0 has the law of Dep(0) in the Palm model (KS row of the table). The cone radii agree too: 68.78% of the curves and 68.79% of the Palm samples have ρ = ½, and the smallest value in both is 2^{−7}. The normalised tails e^{2K}P{Dep > K} are:

| K | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Sink of 0, pooled 6·10⁶ | 3.23 | 5.18 | 5.63 | 5.09 | 5.29 | 6.13 | 7.02 |
| Palm, 2·10⁶ | 3.23 | 5.17 | 5.61 | 4.95 | 4.71 | 5.29 | 6.01 |
| Palm, paper, 8·10⁶ | 3.23 | 5.16 | 5.57 | 5.04 | 5.07 | 5.41 | 4.36 |

At K = 7 the counts are only 35, 10 and 29. The tail is consistent with exact order e^{−2K} with a constant near 5, far below C_1 = 14620. This supports the heuristic of Remark 5.2, but it is numerical evidence and not a proof, which is why R1 asks for one-sided wording in the abstract.

**Independence of τ_0 and Dep(a_0) (Theorem 2(b)).** The pooled conditional laws of τ_0 given Dep > K, for K = 1, …, 5, have means 0.4999(3), 0.4997(7), 0.4997(17), 0.4953(49), 0.4949(129). Their KS p-values against Exp(2) are 0.633, 0.986, 0.860, 0.178, 0.949. The controls (τ_0 against U(0) and against |a_0|) give χ² values of order 10⁶ to 10⁷, so the test has power.

The 10×10 χ² test for (τ_0, Dep) is borderline: p = 0.023 in the main run, 0.29 and 0.17 in the replicates, and 0.010 for the pooled table. I examined it as follows.
- The two replicates alone give p = 0.073. The excess comes mostly from the main run.
- The standardised residuals of the pooled table are diffuse: the largest of the 100 cells is 2.37 in absolute value. The residual patterns of the three runs are almost uncorrelated with each other (correlations +0.07, +0.09, +0.10), so no cell pattern reproduces.
- The conditional means E[τ_0 | Dep in decile k] are all within 1.5 standard errors of ½ (sum of z² = 10.1 on 10 degrees of freedom, p = 0.43). One-sample KS tests of τ_0 against Exp(2) within each decile, combined by Fisher's method, give p = 0.018; that combination also reacts to fluctuations of the marginal law of τ_0.
- A second weak signal is in the product formula of §5. At R = 4, the pooled joint probability P{τ_0(M+D) > 9, M+D > 0} is 1.727·10⁻³, against 1.763·10⁻³ predicted by independence with the empirical marginals (z = −2.07). At R = 2, 3, 5 the z-scores are +0.42, +0.31, −0.57. The paper's 8·10⁶ run gives 1.7774·10⁻³ against 1.7723·10⁻³ at R = 4.
- About 150 tests were run in total. The handful of p-values between 0.004 and 0.05 is about what chance predicts.
- A curve-by-curve comparison with the paper's code (§4.3) shows that both codes compute the same τ_0 and essentially the same Dep. A numerical artefact would therefore have to be common to two independently written programs.

**Confirmatory run.** To settle these weak signals, I fixed three tests in advance and ran them on 6·10⁶ fresh curves with new seeds. This run used the paper's code, imported unchanged. Its τ_0 agrees with mine curve by curve, and so does its Dep, except in the 0.17% of cases discussed in §4.3. Theorem 2(b) applies equally to its grid version of Dep.
- (A) The 10×10 χ² test for (τ_0, Dep): χ² = 92.4 on 81 degrees of freedom, p = 0.18.
- (B) The joint tail at R = 4: the direct value is 1.7722·10⁻³, against 1.7709·10⁻³ under independence with the empirical marginals (z = +0.07).
- (C) Two-sample KS tests of τ_0 within each decile of Dep against all τ_0, combined by Fisher's method: p = 0.70.

In the same run Eτ_0 = 0.50006 ± 0.00020, and the KS test of τ_0 against Exp(2) gives p = 0.41. Neither earlier signal reappears, so I attribute them to chance.

I conclude that the numerics agree with Theorem 2(b). The theorem is proved in any case, and I re-derived the proof (§1).

### 4.3 Curve-by-curve comparison with the paper's code

I ran `code/sim_flow.py` (imported unchanged) and `mysim.py` on the same 2·10⁵ GEF samples.
- All 2·10⁵ curves reach the same sink in both codes.
- τ_0 agrees to within 2.2·10⁻⁶ (99.99% quantile 8.8·10⁻⁸), and ℓ_0 to within 6.5·10⁻⁸.
- ρ(a_0) agrees in 199,646 cases (99.82%). Where ρ agrees, Dep agrees to 10⁻¹⁴ in all but 9 cases, where the difference is below 10⁻⁴.
- In the 354 cases where ρ differs, I recomputed the cone condition on a much finer 64×2048 grid.
  - In the 345 cases where the paper's code reports the larger radius, the fine grid sides with my code. There the paper's 8×48 grid accepts Cone(a_0, ρ) although the condition fails, by a small margin: the median shortfall is 0.006 in the cosine of the angle and the largest is 0.03.
  - In the other 9 cases my 16×128 grid made the same kind of error.
  - As a result the paper's code reports ρ(a_0) = ½ for 68.92% of these samples, while the fine grid gives 68.77%.

This is harmless for the paper's purposes. The computed cone radius is still a Borel phase-invariant function of T_{a_0}f, and the flow and Palm samples are processed by the same routine, so the comparisons in §6 of the paper still test Theorem 2(b) and Corollary 4.5. The "68.9%" in §6 of the paper is, however, a property of the 8×48 grid; the cone condition (4.1) itself gives about 68.8% (see O7).

### 4.4 Basin areas (Lemma 3.1), pathwise

For five samples of f (seeds 11–15) I integrated the flow from every point of a 300×300 grid on [−4.5, 4.5]², with mesh 0.03, and grouped the points by sink. A basin counts as interior if none of its cells lies in the two outer rows or columns. There are 62 interior basins.
- Their areas have mean 3.1420, standard deviation 0.0041 and range 3.1284 to 3.1500, against π = 3.1416.
- Within each basin, the fraction of points with τ > t has the following mean and standard deviation over the 62 basins:

| t | 0.25 | 0.5 | 1 | 1.5 |
|---|---|---|---|---|
| Fraction with τ > t | 0.6065 ± 0.0010 | 0.3681 ± 0.0012 | 0.1355 ± 0.0015 | 0.0497 ± 0.0015 |
| e^{−2t} | 0.6065 | 0.3679 | 0.1353 | 0.0498 |

The largest deviation of a single basin from e^{−2t} is 0.0042, which is the size expected from a mesh of 0.03. One grid point out of 4.5·10⁵ failed to converge. One isolated cell, a thin tentacle of a basin meeting the edge of the window, was discarded.

### 4.5 Reruns of the shipped scripts

- `code/check_constants.py`: the rerun output is byte-for-byte identical to the shipped `code/check_constants.txt`.
- `code/sim_flow.py 400000 400000` on two threads (56 s for the flow and 30 s for the Palm samples). Each batch of 2·10⁴ samples has its own seed, so this run consists of the first 4·10⁵ samples of the shipped run. It agrees with the shipped output within sampling error:
  - τ_0 has mean 0.50011 ± 0.00079 and variance 0.24981, with KS p = 0.729;
  - ℓ_0 has mean 0.78541 ± 0.00059;
  - ρ = ½ for 68.98% of the curves and 68.92% of the Palm samples;
  - the Dep two-sample KS test gives p = 0.797 and the |T′|² KS test gives p = 0.552;
  - corr(τ_0, Dep) = −0.0019, and the 5×5 χ² tests give p = 0.831 for Dep and 0.534 for |T′|²;
  - (5.1) has no violations (largest ratio 0.798);
  - the product formula of §5, direct against E h(D): 0.29765 against 0.29779 at R = 2, 0.030523 against 0.030677 at R = 3, and 1.8075·10⁻³ against 1.7707·10⁻³ at R = 4.

  The only marginal number is the conditional KS test of τ_0 given Dep > 2 (p = 0.022 on 37,618 samples), which is p = 0.57 in the full shipped run.

## 5. Citations

**NSV07.** Checked against `data/pdf/P037.txt` (arXiv v3) and `data/src/P037/`:

| Item cited | Content | Status |
|---|---|---|
| Theorem 1.2 | basins bounded by finitely many smooth curves, area π, cover the plane up to measure zero | ✓ |
| Theorems 1.2, 1.4 and Lemma 7.2 | as used in §2.3 | ✓ |
| Theorem 1.5 | two-sided R^{8/5} bound for P{\|z − a_z\| > R}, R ≥ 1 | ✓ |
| Theorem 4.3 | curves of large diameter in {U < −M}; a statement about diameters, as the paper says | ✓ |
| Proposition 8.2 | length and area estimate | ✓ |
| §8.1 | dA/dt = −2A | ✓ |
| §8.2 | cut at U = −R^δ with δ = 2/5; the two cases are described correctly in §7 | ✓ |
| §9 | lower bound | ✓ |
| Lemmas 2.4–2.6 | translations | ✓ |
| §12.2 and Question 12.2 | pp. 49–50 of v3; quotation verbatim (only `\Pr{…}` rendered as P{…}) | ✓ |
| Bibliographic data | GAFA 17 (2007), no. 3, 887–935 | ✓ |

**HPZ.** "HPZ21" is N. Holden, Y. Peres and A. Zhai (not Holroyd–Peres–Zhao), *Gravitational allocation for uniform points on the sphere*, Ann. Probab. 49 (2021), no. 1, 287–321, arXiv:1704.08238. Authors, title and venue are correct. Checked in arXiv v2:
- Lemma 12 is the twelfth item of the shared theorem counter. It is the Liouville identity V_t = e^{−2πt} V_0 for the gravitational flow.
- (1.8) is the L¹ identity: mean flow length = (1/2π) × mean |F|.
- Proposition 6 is the √π/4 bound for zeros of the spherical Gaussian polynomial, derived in §8 from (1.8) and E|F| = π√π/2.

The paper describes all three accurately.

**CPPR.**
- CPPR10a is *Gravitational allocation to Poisson points*, Ann. of Math. 172 (2010), no. 1, 617–671. Its §4 is the travel-time law via Liouville's theorem.
- CPPR10b is *Phase transitions in gravitational allocation*, GAFA 20 (2010), no. 4, 870–917. Its Lemma 4.1 is the Cauchy–Schwarz inequality for length, time and potential drop, and its Lemma 4.2 is the Liouville identity.
- The authors (Chatterjee, Peled, Peres, Romik) and the venues are correct.

**AW09.** Theorem 6.4 is cited only as "compare the weighted Rice formula". Other authors cite this theorem as the weighted Kac–Rice formula. I could not check it in the book itself. The publisher name is omitted, which is consistent with the writing rule.

**Companion preprints.**
- [Iva] is `paper/gef-basins` and [Iva2] is `paper/basin-tails`; the titles match.
- Every cited item exists with the stated content:
  - [Iva]: §2.1, Lemma 2.1(b), Lemma 2.2, §2.3, (N2), Proposition 4.1, §§6.1–6.2, Lemma 6.1(b),(c), Lemma 6.2 and Proposition 6.3;
  - [Iva2]: §7, on lengths versus diameters for the neighbour-count tails.
- The statement that they "treat Questions 12.3 and 12.4" is accurate.

**ST04, HKPV09 and NS10** are correct.

## 6. Novelty

- **NSV07 and NS10** contain no bound on the tail of ℓ_z.
- **Works citing NSV07.** A public citation index lists 61 citing works. I screened them by title and abstract, and the allocation papers by full text. None bounds the tail of ℓ_z.
- **arXiv API searches** ("gradient flow" with "Gaussian entire"; "gradient curve" with "Gaussian entire"; "random zeros" with "gradient flow"; "gravitational allocation") return only NSV07, CPPR10a/b, HPZ21 and one unrelated allocation paper.
- **Web searches** on the length of gradient curves for the GEF potential found nothing relevant.
- **Theorem 2(b)** appears in neither CPPR10a/b nor HPZ21; I grepped their full sources for "independen". Those papers state only the marginal exponential law of the travel time.
- **Proposition 3** is the planar analogue of HPZ's (1.8) and Proposition 6, as the paper says.

The paper's novelty claims ("new as far as we can tell") are therefore appropriate.

## 7. Compilation, metadata and writing rule

- **Build.** Rebuilt with pdflatex in `/tmp/gct_paper_audit2/build/`: 12 pages, no warnings and no undefined references. The `pdftotext` output is identical to that of the shipped `main.pdf`.
- **Metadata.** In the PDF Info dictionary of the shipped file:
  - Author is "Curated by Paata Ivanisvili";
  - Title is correct;
  - Creator, Producer, Subject and Keywords are empty;
  - there are no PTEX keys.
- **Author line.** Page 1 and the running heads show exactly "Curated by Paata Ivanisvili", with no affiliation or e-mail. The source uses `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`.
- **Writing rule.** I grepped `main.tex`, `STATUS.md`, `code/` and the PDF text for company and AI-lab names. The only hits are in the acknowledgment line, which has exactly the wording prescribed in `targets/ROLES.md` and is the final line before the bibliography. One byte match inside a compressed PDF stream is not text.
- **Bibliography.** It names no publisher company: AW09 and NS10 give only the place, and HKPV09 names the AMS, a society.

## 8. Comparison with the verification record

The record (`targets/gradient-curve-tail/AUDIT.md`) lists as verified exactly what the paper proves:
- P{ℓ_z > R} ≤ CR⁴e^{−4R} (the record's "Theorem 1′");
- the window 4R − 4 log R − C ≤ Λ(R) ≤ CR^{8/5};
- "Lemma I", which is the paper's Theorem 2(b);
- Eℓ_0 = π/4.

The record's required fix was to define Dep explicitly by the cone radius. This is done in §4.2.

The paper correctly leaves out three claims in the record that are not established:
- the conditional bound Λ(R) ≤ CR^{3/2}(log R)^{1/4}, which depends on "Lemma RS";
- the conjecture Λ(R) = R^{3/2+o(1)};
- the reconstructor's unverified CR^{3/2}e^{−4R}.
