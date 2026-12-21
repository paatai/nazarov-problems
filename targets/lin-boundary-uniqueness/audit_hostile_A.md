# N100 (Lin's boundary uniqueness conjecture): hostile audit of constructor A

Curated by Paata Ivanisvili. Date: 2026-12-20 (Pacific).

Audited version: `targets/lin-boundary-uniqueness/constructor_A.md` at commit 222ef0a2,
md5 f6ae46c63bd4a1102525264971484124, 584 lines. Line numbers below refer to this version.

Scope: (R1) Theorem 2.1 (localization, modulo Tolsa 2023 Thm 1.1) with Lemma 1.3, Lemma 1.4 and §1.4;
(R2) Lemma 2.2; (R3) Corollary 2.3 (a)–(e); (R5) Remark 2.5; Remark 2.6; novelty.
Not audited: §3 (R4: Lemma 3.1, Corollaries 3.2–3.3, §3.4), Remarks 2.4 and 2.7 (R6), the example of §4.3, the
table row "one-sided Hölder Euler defect". Third-party sources were read in /tmp only.

---------------------------------------------------------------------------------------------------------------------

## 0. Verdicts

| Item | Verdict |
|---|---|
| R1: Theorem 2.1, with Lemmas 1.3, 1.4 and §1.4 (modulo Tolsa 2023, Thm 1.1) | VALID |
| R2: Lemma 2.2 (flatness at density points under (OS)) | VALID WITH FIXES (fix F1) |
| R3(a): C^1 off a relatively closed null set | VALID |
| R3(b): quasiconvex (Zhu–Zhuge / Cai) | VALID WITH FIXES (fix F2) |
| R3(c): class of N099 Theorem G | VALID |
| R3(d): difference of convex graphs plus a C^1 graph | VALID |
| R3(e): finite max or min of C^1 graphs | VALID |
| R5: Remark 2.5 (polyhedral, flat faces, elementary) | VALID; the §4.1 table row claims more than Remark 2.5 proves (fix F3) |
| Remark 2.6 (divergence form, modulo Gallegos 2023) | VALID |

Novelty (search log in §7):

| Statement | Finding |
|---|---|
| Localization (Theorem 2.1) for Lin's conjecture | NEW AS FAR AS WE CAN TELL as an explicit statement, but it is a few-line consequence of the local form of Tolsa's Theorem 1.1, and the same density-point / countable-cover mechanism is KNOWN for heat-equation boundary observability: Apraiz–Escauriaza–Wang–Zhang, J. Eur. Math. Soc. 16 (2014) 2433–2475, arXiv:1202.4876, Remark 11 (i),(ii); Chen–Liu–Liu, arXiv:2608.21039v2, corollary labelled `cor:almost-everywhere-C11`. It is an observation, not a theorem of independent weight. |
| Polyhedral domains | Convex polyhedra: KNOWN (Adolfsson–Escauriaza–Kenig, Rev. Mat. Iberoam. 11 (1995) 513–525, Theorem 3, convex domains). Non-convex Lipschitz polyhedra: NEW AS FAR AS WE CAN TELL for Lin's conjecture. The argument is elementary (Remark 2.5), and the parabolic analogue with the same face-density-point reduction is KNOWN (AEWZ 2014, Remark 11(ii)). |
| Piecewise C^1 (null singular set) | NEW AS FAR AS WE CAN TELL, beyond the convex, quasiconvex and C^1 sub-cases. |
| Exteriors of convex bodies | NEW AS FAR AS WE CAN TELL. They are not quasiconvex at corners (so not covered by Cai 2025) and not C^1. |
| DC graphs (difference of convex plus C^1) | NEW AS FAR AS WE CAN TELL as a class. Known sub-cases: convex graphs (AEK 1995); bounded domains with semiconvex boundary graphs (quasiconvex, so Cai 2025). |
| Max of C^1 graphs (Omega above) | KNOWN when the whole bounded domain is of this type. Such a domain is quasiconvex (each active f_i is a supporting C^1 graph; uniformity by compactness), so Cai 2025 Cor. 1.5 applies. The version local to U is new only through the localization of Theorem 2.1, because Cai assumes global quasiconvexity. |
| Min of C^1 graphs (Omega above) | NEW AS FAR AS WE CAN TELL (reflex corners; not quasiconvex, not C^1). |
| Quasiconvex, via Tolsa + Lemma 2.2 (Cor. 2.3(b)) | Result KNOWN: Cai, J. Math. Phys. 66 (2025) 021502, arXiv:2405.05044, Cor. 1.5. Condition (OS) is Zhu–Zhuge (3.16). The proof route (Tolsa's theorem applied at flat points) differs from Cai's. Cai's final remark points to Tolsa's method (Cai's key lemma plus AE97 Lemma 0.2), not to Tolsa's theorem. |
| Lemma 2.2 itself | Main case (A relatively open) KNOWN in nonsmooth-analysis form. On an open set, (OS') is approximate convexity (Ngai–Luc–Théra, J. Nonlinear Convex Anal. 1 (2000) 155–176), which equals lower-C^1 (Daniilidis–Georgiev, J. Math. Anal. Appl. 291 (2004) 292–301). Approximately convex functions are strictly differentiable at every point of differentiability (Zajíček, J. Convex Anal. 15 (2008) 1–15, Prop. 3.4), i.e. the gradient is essentially continuous there, which is Steps 2–3. Density-point version for an arbitrary Borel A (needed in Cor. 2.3(c)): not found. |

Summary. The constructor's claims R1, R2, R3(a)–(e), R5 and Remark 2.6 stand, with two minor, fully specified
repairs (F1, F2) and one wording repair (F3). The partial result is, honestly stated, "Tolsa's theorem is local, and
a.e. flatness suffices". The classes not covered by earlier literature are non-convex polyhedra, piecewise C^1 domains
with reflex edges, exteriors of convex bodies, DC graphs and minima of C^1 graphs. We found none of them stated
anywhere for Lin's conjecture.

---------------------------------------------------------------------------------------------------------------------

## 1. R1: Theorem 2.1 and its ingredients

### 1.1 Tolsa's Theorem 1.1: exact hypotheses (arXiv:2004.10721 source; CPAM 76 (2023))

Statement (source ~line 254): Omega ⊂ R^n a Lipschitz domain, B a ball centered in dOmega, Sigma = B ∩ dOmega a
Lipschitz graph with slope at most tau_0 = tau_0(n); u harmonic in Omega and continuous in closure(Omega), u = 0 in
Sigma, and d_nu u = 0 in a subset of Sigma of positive surface measure. Then u ≡ 0.

(i) Local? Yes. Only Sigma = B ∩ dOmega must be a small-slope graph; the rest of dOmega is only Lipschitz. The proof
uses only Sigma: the Key Lemma is set in M^2 B_0 ⊂ B (source lines 660–671); Lemma "lemliminf" (1027) and Lemma
"lemAE" (1185) work at points of Sigma; the proof of Theorem 1.1 (1206) works at density points of the zero set
inside Sigma.

(ii) Boundary condition. Tolsa requires u continuous on the closure of the whole domain. The constructor applies the
theorem to the bounded cylinder domain D of Lemma 1.4 and to h|_D. By Lemma 1.3, h|_D is in C(closure D) and vanishes
on dD ∩ dOmega. closure(D) ⊂ Omega ∪ (graph of F over |y'| <= rho), and that graph lies in U. The hypothesis is
therefore met for D. It is not needed, and may fail, for Omega.

(iii) Does the cylinder reduction deliver the hypotheses? Yes. D is a bounded Lipschitz domain (Lemma 1.4,
star-shaped with respect to a ball). B = B(Q_1, rho) is centered on dD. B ∩ Omega ⊂ D because a point of B ∩ Omega
has |y'| < rho and F(y') < y_d < rho < M rho; with D ⊂ Omega this gives B ∩ D = B ∩ Omega and B ∩ dD = B ∩ dOmega,
a graph of slope <= tau_0.

(iv) Normal derivative versus the n.t. limit. Tolsa defines d_nu u through Appendix A (Theorem "teoap1", source
line 1251): for u as in the theorem, grad u has n.t. limits sigma-a.e. on Sigma, equal to (d_nu u) nu. The sheet's
hypothesis is n.t. lim grad h = 0 on E, with cones in Omega. For X in D, dist(X, dD) <= dist(X, dOmega), so every
D-cone {|X − z| < (1+a) dist(X, dD)} lies in the corresponding Omega-cone. Hence an Omega-n.t. limit, when it exists,
is also the D-n.t. limit, and d_nu(h|_D) = 0 sigma-a.e. on E ∩ B. The constructor's justification through the inner
normal segment (§1.4) is also correct.

(v) Frame. The small-slope graph is with respect to some orthonormal frame, and Tolsa rotates without loss of
generality (source ~line 360). All hypotheses are rotation invariant. No issue.

### 1.2 Lemma 1.4 (lines 159–170): checked

Both cases of the star-shapedness argument are correct. The second case needs only M > 1 + 5 lambda; the stated
M >= 4 + 6 lambda, and M = 10 with lambda = tau_0 <= 1, are more than enough. "Bounded and star-shaped with respect
to a ball implies Lipschitz" is standard: the radial function about the ball's center is Lipschitz.
D ∩ B(0, rho) = Omega ∩ B(0, rho) holds. dD ∩ dOmega is the graph of F over |y'| <= rho, because the side wall and
the top lie in Omega except for the bottom rim, which lies on the graph.

### 1.3 Lemma 1.3 (lines 172–184): checked

- An n.t. limit 0 in Omega gives an n.t. limit 0 in D_Q, by the cone inclusion of 1.1(iv).
- A bounded harmonic function in a bounded Lipschitz domain is the harmonic-measure integral of its n.t. boundary
  values (Hunt–Wheeden; Dahlberg for omega << sigma << omega). So |h| <= ||h||_inf u_phi with phi = 0 on
  Delta(Q, 3 rho'/2).
- Wiener regularity gives u_phi(X) → 0 as X → Q' in Delta(Q, rho').
- The counterexample in the Remark (h = 1 − |x|^{2−d} on {|x| > 1}) is correct and shows why the reduction must be
  local.

### 1.4 Proof of Theorem 2.1 (lines 217–226): checked line by line

E' = E ∩ G_{tau_0} has positive measure. A sigma-density point Q_1 of E' exists because sigma is doubling. The frame
at Q_1, the choice of rho, then Lemmas 1.4 and 1.3, then Tolsa on (D, B(Q_1, rho), h|_D), then analytic continuation:
each step is correct.

Cosmetic, not a fix: E is not assumed measurable. Either assume it, or replace E by the Borel set
Z = {z in U : n.t. lim grad h(z) exists and equals 0}, or run the density argument with outer measure. Nothing
changes.

Verdict R1: VALID (modulo Tolsa 2023, Thm 1.1).

---------------------------------------------------------------------------------------------------------------------

## 2. R2: Lemma 2.2

**Step 1 (lines 242–253): checked.**
- With nu(y) = (grad f, −1)/sqrt(1 + |grad f|^2), the outer normal for Omega above the graph,
  (y − z)·nu(y) = [(y' − z')·grad f(y') − (f(y') − f(z'))]/sqrt(1 + |grad f(y')|^2). The sign is right.
- (OS) implies (OS') with the factor 1 + L^2, since sqrt(1 + |grad f|^2) <= sqrt(1 + L^2) and
  |y − z| <= sqrt(1 + L^2)|y' − z'|.
- The majorant eta^(s) = s^{-1} ∫_s^{2s} eta#(u) du = ∫_1^2 eta#(sv) dv is continuous, nondecreasing,
  >= eta#(s), and tends to 0.
- Removing the z'-dependent null set works. (OS') holds for a countable dense subset {z'_k} of A' off the null set
  N = union of the N_k. For z' in A' and y' outside N, pass to the limit z'_k → z'; both sides are continuous in z'.

**Step 2 (lines 255–265): checked.**
- sigma-density of A at x implies Lebesgue density of A' at x'. The projection of Delta(x, r) contains
  B'(x', r/sqrt(1 + L^2)) and does not increase measure, so |B'(x', r/sqrt(1 + L^2)) \ A'| <= sigma(Delta(x, r) \ A).
- The covering claim (i), the Taylor bound (ii), and the chain of inequalities (which uses |z' − y'| <= 2r) are
  correct. The supremum over unit vectors e gives |grad f(y') − p| <= delta(eps, r) for a.e. y' in B'(x', r).

**Step 3 (lines 267–272): the Lipschitz bound is correct.** Lip g <= delta on B'(x', r) follows from the a.e.
gradient bound because the ball is convex. Then |(P_1 − P_2)·n| <= delta|P_1 − P_2| and invariance of domain are
fine.

**Step 3, gap: "Omega lies above it (the same argument as in N099, Lemma at main.tex line 413)".** N099's
`lem:flat` (paper/boundary-doubling-cones/main.tex lines 412–418) assumes f in C^1. It uses the pointwise bound
d_zeta F~ >= 3/4 along every line and the implicit function theorem. For Lipschitz f the derivative along a given
line need not exist, so the cited argument does not apply verbatim. The repair is short (fix F1, §6): difference
quotients instead of derivatives, and the intermediate value theorem plus strict monotonicity instead of the implicit
function theorem.

The conclusion (every density point of A at which dOmega is differentiable is tau-flat for every tau) is then
correct. So is sigma(A ∩ K_tau) = 0, by Lebesgue differentiation for the doubling measure sigma and Rademacher.

Verdict R2: VALID WITH FIXES (F1).

---------------------------------------------------------------------------------------------------------------------

## 3. R3: Corollary 2.3

### (a) C^1 off S (lines 281–288): VALID

Every point of U \ S is tau-flat for every tau, so U ∩ K_tau ⊂ S. One step the constructor leaves implicit is true:
near a point of U \ S, the Lipschitz graph function f is itself C^1. A vertical tangent plane would produce points
Q_t = P + t e_d + o(t) on the graph, against |f(q') − f(p')| <= L|q' − p'|. So the tangent planes are non-vertical,
and the implicit function theorem makes the graph C^1 in the Lipschitz frame. Step 3 (as repaired by F1) then
applies with p = grad f(x') and delta → 0.

Examples checked:
- polyhedra: S is the (d−2)-skeleton, which is null;
- cones over C^1 domains of the sphere, and their products with R^k: S is the vertex times R^k, of dimension
  k <= d − 2;
- the N099 examples as listed: a spine of dimension d − 1 would be all of dT, making T a half-space.

Not re-audited: N099 Theorem A's description of the spine.

### (b) Quasiconvex (lines 290–295): VALID WITH FIXES (F2)

The derivation starts from the "alternative equivalent definition" of Zhu–Zhuge (arXiv:2303.02046, source lines
197–200; copied by Cai, source lines 130–134). That definition includes the parenthetical claim "n coinciding with
the outward normal at x_0 if exists", which neither paper proves. The constructor's limit r ↓ |z − y| needs
n = nu(y) for every r < r_0. Zhu–Zhuge's Definition 1.1 gives this directly, and (OS) is exactly their inequality
(3.16) (label `cond.qc-x0-0`, in the proof of their Lemma `lem.quasiconvex`). The replacement text is F2 in §6.

The rest of (b) is correct. Since eta = omega and A = dOmega, Lemma 2.2 puts K_tau inside the non-differentiability
set, so this recovers Cai's Cor. 1.5 for harmonic functions, and AEK 1995 for convex domains (omega = 0).

### (c) Class of N099 Theorem G (lines 296–311): VALID

- E_F(w') = F(w') − w'·grad F(w') = −sqrt(1 + |grad F|^2)(y − q)·nu(y): signs checked.
- Dyadic choice: t_k = 2^{−k} c_2 s <= c_2 s/2 <= c_2 s_j(q), because s_j(q) >= s/2; and |y − q| in [2t_k, 4t_k)
  puts y in Delta(q, 4t_k).
- Monotonicity: t_k eta̅(t_k/s_j(q)) <= (|y − q|/2) eta̅(|y − q|/s), since t_k <= |y − q|/2 and
  t_k/s_j(q) <= |y − q|/s.
- Only countably many k enter, so one null set suffices. A = Sigma_j ∩ B(x, s/2) is allowed to have empty interior;
  this is where the density-point form of Lemma 2.2, rather than the classical open-set form, is genuinely used.
- Taken from N099 as stated, not re-audited: the covering of dOmega ∩ B(x, R/4) by the patches under Theorem G(b).

### (d) DC + C^1 graphs (lines 313–319): VALID

The upper semicontinuity of subdifferentials at interior points is correct. The statement matches Rockafellar,
Convex Analysis, Cor. 24.5.1; we did not re-check the numbering against the book. With it, the estimate
|grad phi(y') − p_0| <= a(x') + 3 eps a.e. near x' and the repaired Step 3 give the claimed inclusion.

The inclusion K_tau ∩ B ⊂ {psi_1 or psi_2 not differentiable} is the right one. It cannot be replaced by
{phi not differentiable}. Example in R^2 (Omega above the graph in R^3): psi_1 = |x_1|,
psi_2 = max(x_1, x_2^2 − x_1), phi = psi_1 − psi_2.
- phi = 0 for x_1 >= x_2^2/2, phi = 2x_1 − x_2^2 for 0 <= x_1 < x_2^2/2, and phi = −x_2^2 for x_1 < 0.
- So |phi| <= x_2^2, and phi is differentiable at 0 with grad phi(0) = 0.
- But grad phi = (2, −2x_2) on the cusp {0 < x_1 < x_2^2/2}, which meets every ball around 0 in positive measure.
- Normals tilted by about 63 degrees and vertical normals therefore coexist in every ball, so 0 is in K_tau for
  tau < 0.6.

The examples are correct: concave phi for exteriors of convex bodies; semiconvex and semiconcave; C^{1,1} = convex
minus convex locally.

### (e) Max or min of C^1 graphs (lines 321–325): VALID

- Inactive indices stay inactive nearby, by continuity.
- At a differentiability point y'' of phi, phi − f_i has a local extremum for every i active at y'', so
  grad phi(y'') = grad f_i(y'').
- If all active gradients at y' equal p, then ess-osc of grad phi near y' tends to 0, and y' is flat by Step 3.
- Each set {f_i = f_j, grad f_i ≠ grad f_j} is locally a C^1 hypersurface, hence null.
- Alternatively, K_tau ⊂ {phi not differentiable}. For the max case this is the classical fact that lower-C^1
  functions are strictly differentiable wherever they are differentiable (Zajíček 2008, Prop. 3.4). For the min
  case, apply the same fact to −phi.

---------------------------------------------------------------------------------------------------------------------

## 4. R5 (Remark 2.5) and Remark 2.6

### Remark 2.5 (lines 333–341): VALID for flat faces

- By Lemma 1.3, h is continuous up to the face F with h = 0 there. Schwarz reflection across the hyperplane gives a
  harmonic h* near F.
- At points of F the n.t. limit of grad h equals grad h*. So d_{x_d} h* = 0 on E ∩ F, and it vanishes on the whole
  component because it is real analytic on F.
- Then every derivative vanishes on F: use d_{x_d}^{k+2} h* = −Δ' d_{x_d}^k h* and induction. Hence h* ≡ 0 near F
  and h ≡ 0.
- The (d−2)-skeleton of a Lipschitz polyhedron is null.

The §4.1 table row (line 463) reads "polyhedral, real-analytic faces | ... elementary (Remark 2.5) [proved]". Remark
2.5 treats only flat faces. Real-analytic faces need analytic regularity up to the boundary and Cauchy–Kovalevskaya
/ Holmgren uniqueness, which are standard but not what is written. Fix F3 in §6.

### Remark 2.6 (lines 343–351): VALID (modulo Gallegos 2023)

Checked against Gallegos, arXiv:2201.12307 (Calc. Var. PDE 62 (2023) 113): Theorem 1.1 (source line 105) and the
corollary "unique continuation" (lines 178–181). The hypotheses are: A symmetric, uniformly elliptic and Lipschitz;
Sigma = B ∩ dOmega a Lipschitz graph with slope below a threshold depending on d and the ellipticity data;
u ≢ 0 continuous on the closure and vanishing on Sigma. The conclusion is that {d_nu u = 0} ∩ Sigma is
H^{d−1}-null.

Lemma 2.2 gives flatness for every tau, so the threshold's dependence does not matter. Because grad u = (d_nu u) nu
a.e. on Sigma, the conormal derivative <A grad u, nu> = (d_nu u)<A nu, nu> vanishes exactly where d_nu u does. Also
correct: with Cor. 2.3(b) this recovers Cai's Cor. 1.5 (a measure statement) but not Cai's Theorem 1.3.

---------------------------------------------------------------------------------------------------------------------

## 5. Novelty details

1. **Localization.** Tolsa's abstract says "Lipschitz domain with small local Lipschitz constant", and his Theorem
   1.1 is local (§1.1(i)). Neither Tolsa nor any of the citing works we read states the corollary "Lin holds when
   sigma(U ∩ K_{tau_0}) = 0".
   - Burq–Zuily (arXiv:2110.14282) describe Tolsa's result as being for "Lipschitz domains with small local
     Lipschitz constant".
   - Chen–Liu–Liu (arXiv:2608.21039v2) prove, for heat observability, a localized theorem plus the corollary
     `cor:almost-everywhere-C11`. If the set R_{1,1} of points with a W^{2,inf} neighbourhood has null complement,
     observability holds from every measurable J of positive measure, by covering R_{1,1} with countably many patches.
     This is the same mechanism as Theorem 2.1.
   - AEWZ 2014 Remark 11: (i) allows boundary patches that are real analytic off a null set; (ii) treats Lipschitz
     polyhedra by passing to a boundary density point inside an open flat face.
   The constructor already cites AEWZ Remark 11 for this (line 37). Verdict: the statement is NEW AS FAR AS WE CAN
   TELL; the mechanism is KNOWN.
2. **Polyhedral.**
   - Convex polyhedra are convex domains (AEK 1995, Theorem 3).
   - Non-convex polyhedra with a reflex edge (for example an L-shaped prism) are neither quasiconvex (near a
     reflex edge Omega is not within o(r) of a half-space) nor C^1.
   - No source states Lin's conjecture for them: AEK, AE97, KN98, Tolsa, Gallegos, Zhu–Zhuge, Cai, Vita, the
     Kenig–Zhao survey (La Matematica 5 (2026), art. 34, doi:10.1007/s44007-026-00218-9), and the 34 citing records
     of Tolsa (19 arXiv sources grepped).
   - A web-search auto-summary asserted "polyhedral domains are convex, so the conjecture holds there". This is
     false and was disregarded.
   - The AEWZ Remark 11(ii) argument is parabolic. The elliptic tools there (Theorem T:3, a propagation-of-smallness
     estimate for real-analytic functions from measurable sets, source line 210) do not yield an elliptic boundary
     statement.
3. **Piecewise C^1, exteriors of convex bodies, DC graphs, minima of C^1 graphs.** No hits, in titles, abstracts
   or full texts, in any search listed in §7. Where the sub-cases are KNOWN:
   - convex graphs: AEK 1995;
   - C^1: Tolsa 2023;
   - semiconvex graphs and maxima of C^1 graphs: quasiconvex, so Cai 2025 when the whole bounded domain is of
     that type.
4. **Lemma 2.2.** See the table in §0. The open-set case is classical (approximately convex, equivalently lower-C^1,
   functions; Zajíček 2008, Prop. 3.4 and Cor. 3.3). The density-point version for arbitrary Borel A was not found.
   The constructor marks R2 as "[proved]" without a novelty claim. The write-up should cite the classical case.

---------------------------------------------------------------------------------------------------------------------

## 6. Fixes (each minor and fully specified; nothing applied to the audited file)

**F1 (Lemma 2.2, Step 3, lines 271–272).** Replace "and Omega lies above it (the same argument as in N099, Lemma at
main.tex line 413)" by:

> Omega lies above it. Let s := sqrt(1 + |p|^2). For w_0 in R^d and t_1 < t_2 with (w_0 + t_i n)' in B'(x', r),
> put phi(t) = (w_0 + t n)_d − f((w_0 + t n)'). Since f = p·(·) + g, (w_0 + t n)_d = w_{0,d} + t/s and
> (w_0 + t n)' = w_0' − t p/s, we get phi(t) = const + t s − g((w_0 + t n)'). Hence
> phi(t_2) − phi(t_1) >= (t_2 − t_1)(s − delta|p|/s) = (t_2 − t_1)(1 + |p|^2 − delta|p|)/s > 0 for delta < 1.
> Thus, in B(x, c(L) r), every line parallel to n meets the graph exactly once (at the point over its projection,
> which exists by the covering property above). On such a line, Omega (= {phi > 0} in the frame at x) is the part
> beyond the crossing point, so Omega ∩ B(x, c(L) r) = {zeta > G(xi)} ∩ B(x, c(L) r) in the frame with e_d = n.

**F2 (Corollary 2.3(b), lines 290–293).** Replace the first three sentences by:

> By Zhu–Zhuge, Definition 1.1, for each y in dOmega there is a rotated frame centered at y in which dOmega is the
> graph of a Lipschitz phi_y with phi_y(0) = 0 and phi_y(x') >= −|x'| omega(|x'|) for |x'| < r_0 (Omega above). If
> nu(y) exists, phi_y is differentiable at 0, and grad phi_y(0) = 0: otherwise
> phi_y(−t grad phi_y(0)) = −t|grad phi_y(0)|^2 + o(t) < −t|grad phi_y(0)| omega(t|grad phi_y(0)|) for small t > 0.
> Hence nu(y) = −e_d in that frame. For z in dOmega near y, z − y = (z', phi_y(z')), so
> (z − y)·nu(y) = −phi_y(z') <= |z'| omega(|z'|) <= |z − y| omega(|z − y|). This is (OS) with A = dOmega and
> eta = omega, and it is Zhu–Zhuge's inequality (3.16).

**F3 (§4.1 table, line 463; §0.2 R5 is already correct).** Replace "polyhedral, real-analytic faces | no | elementary
(Remark 2.5) [proved]" by "polyhedral (flat faces) | no | elementary (Remark 2.5) [proved]; convex polyhedra already
AEK 1995". Either drop "real-analytic faces" or give it its own row: "curvilinear polyhedra with C^1 faces:
Cor. 2.3(a), modulo Tolsa".

Recommended wording changes (novelty; not errors):
- §0.4, §5 and the §4.1 table: the max case of (e) and the semiconvex sub-case of (d) are quasiconvex when the whole
  bounded domain is of that type, hence within Cai 2025. The open-set case of Lemma 2.2 is classical (Zajíček 2008, Prop. 3.4; Ngai–
  Luc–Théra 2000; Daniilidis–Georgiev 2004).
- Theorem 2.1 should be labelled an observation derived from Tolsa 2023, Thm 1.1.
- Theorem 2.1, line 213: add "E measurable" or use the Borel set Z of §1.4 above.

---------------------------------------------------------------------------------------------------------------------

## 7. Searches done (query, tool, hits)

Earlier web searches. Run during this audit on 2026-12-20 PT; the exact query strings were not retained, only the
topics.

| Topic | Tool | Hits (top 5) |
|---|---|---|
| Lin's conjecture with polyhedral / quasiconvex domains | web search | Burq–Zuily arXiv:2110.14282; Cai arXiv:2405.05044; AEK doi:10.4171/rmi/182; Zhu–Zhuge arXiv:2303.02046; Cai J. Math. Phys. 66 (2025) 021502. The auto-summary's claim "polyhedral domains are convex" is false; disregarded. |
| Kenig–Zhao survey "Interior and boundary unique continuation" | web search | La Matematica 5 (2026) art. 34 (doi above); Gallegos arXiv:2201.12307; Gallegos Calc. Var. 2023; two index copies of the survey. Survey lists C^{1,1}, convex, C^{1,Dini}, C^1/small constant, Gallegos' example; nothing on localization, polyhedral or exterior domains. |
| Lin's conjecture, recent progress | web search | Vita arXiv:2405.04388v4 (Mar. 2026; list of known cases incl. quasiconvex; "still open"); a seminar slide deck on Tolsa's theorem; AEK; Kenig–Zhao; Cai. |
| Tolsa's local theorem and piecewise smooth domains | web search | Tolsa arXiv:2004.10721 (three copies); the seminar deck; Burq–Zuily. Nothing on piecewise C^1. |
| approximate convexity / strict differentiability (Lemma 2.2) | web search | Ngai–Luc–Théra 2000; Daniilidis–Georgiev 2004 (three copies); Zajíček 2008 (Prop. 3.4, Cor. 3.3 read). |

Web searches re-run with exact strings (2026-12-20 PT):

| Query | Tool | Hits |
|---|---|---|
| `"Lin's conjecture" boundary unique continuation harmonic polyhedral domain normal derivative positive measure` | web search | an open-problems aggregator page (restates Cai's statement of the conjecture); AEK 1995; Cai (journal and arXiv); Vita v4. None mentions polyhedral domains. |
| `boundary unique continuation harmonic functions "piecewise smooth" OR "piecewise C^1" Lipschitz domain normal derivative vanishing set of positive measure` | web search | Tolsa (arXiv, institutional copy); Vita v4; Burq–Zuily (Proc. AMS 2023); Kenig–Zhao. None on piecewise C^1. |
| `unique continuation at the boundary harmonic "exterior" of a convex domain normal derivative vanishes positive surface measure` | web search | AEK (two copies); Kukavica–Nyström, Proc. AMS 1998, doi:10.1090/s0002-9939-98-04065-9; McCurdy arXiv:1907.02640 and its journal version. None on exteriors. |
| `Tolsa unique continuation at the boundary local theorem small Lipschitz constant localization almost every boundary point Lipschitz domain Lin conjecture 2025 2026` | web search | Tolsa (two copies); summer-school lecture notes on Tolsa's paper (2022); Kenig–Zhao; Gallegos arXiv:2201.12307. No localization statement. |
| `unique continuation boundary harmonic "difference of convex" OR semiconvex OR "maximum of C^1" Lipschitz graph domain normal derivative` | web search | Tolsa (two copies); AEK; Kukavica–Nyström; McCurdy. The auto-summary attributed Tolsa's theorem to another author and invented a "DC barrier" argument; disregarded. None of the hits mentions DC or max-type boundaries. |

arXiv API, abstract field (export API, max 50, newest first):

| Query | Hits |
|---|---|
| `abs:"boundary unique continuation" AND abs:polyhedral` | 0 |
| `abs:"unique continuation" AND abs:"Lin" AND abs:conjecture AND abs:Lipschitz` | 0 |
| `abs:"boundary unique continuation" AND abs:Lipschitz` | 1: 2303.02046 (Zhu–Zhuge) |
| `abs:"unique continuation at the boundary"` | 6: 2607.29547, 2409.15198 (Neumann problem on manifolds), 2103.04665, 2001.04805, 1605.02363, 1603.08778. None relevant. |
| `abs:"normal derivative" AND abs:"positive surface measure" AND abs:harmonic` | 1: 2004.10721 (Tolsa) |
| `abs:"Bers" AND abs:"Lipschitz" AND abs:harmonic AND abs:boundary` | 0 |
| `abs:"unique continuation" AND abs:harmonic AND abs:polyhedral AND abs:boundary` | 0 |
| `abs:"unique continuation" AND abs:harmonic AND abs:"piecewise smooth" AND abs:boundary` | 0 |
| `abs:"unique continuation" AND abs:"exterior" AND abs:convex AND abs:"normal derivative"` | 0 |
| `abs:"Lin's conjecture"` | 8: only 2405.05044 (Cai) concerns boundary unique continuation; the rest are name clashes. |
| `abs:"conjecture of Lin" AND abs:"unique continuation"` | 0 |
| `abs:"normal derivative" AND abs:"positive measure" AND abs:Lipschitz AND abs:harmonic` | 0 |

Citation index (OpenAlex API):

| Query | Hits |
|---|---|
| title search for Tolsa's paper | work W3212578546 (CPAM 2023) |
| `filter=cites:W3212578546` | 34 records returned (the work's cited_by_count field says 36). |

The 19 citing records with arXiv versions were downloaded as source to /tmp and grepped: 2304.11344, 2307.10517,
2305.00612, 2502.05810, 2302.06313, 2404.05698, 2608.21039, 2611.16596, 2608.07177, 2604.06340, 2612.29179,
2212.01541, 2608.01683, 2110.14282, 2609.21988, 2609.17224, 2607.29547, 2301.11677, 2304.04342.

| Pattern | Files with hits |
|---|---|
| "tolsa" (context read in every file) | all 19 |
| "polyhedr" | 0 |
| "piecewise" | 1: 2608.21039, quoting AEWZ's piecewise-analytic remark |
| "exterior of a convex" or "complement of a convex" | 0 |
| "locali[sz]" | 3: 2302.06313 and 2404.05698 (unrelated); 2608.21039 (localized observability theorem and `cor:almost-everywhere-C11`) |
| "difference of convex", "d.c.", "semiconcave" | 0 |
| "Lin's conjecture" or "conjecture of Lin" | 0 |

Primary sources read (arXiv sources, in /tmp only):
- Tolsa 2004.10721: Thm 1.1, the rotation, Key Lemma setting, lemliminf, lemAE, proof of Thm 1.1, App. A.
- Zhu–Zhuge 2303.02046: Def. 1.1, the alternative form, (3.16), App. A.1.
- Cai 2405.05044: definition, Thm 1.3, Cor. 1.5, final remark.
- AEWZ 1202.4876: Thm T:3, Remark 11.
- Gallegos 2201.12307: Thm 1.1, the unique-continuation corollary, further questions.
- Vita 2405.04388: list of known cases.
- Chen–Liu–Liu 2608.21039: intro, localized theorem, corollary.
- Also: the Kenig–Zhao survey (web text), and Zajíček 2008, Daniilidis–Georgiev 2004 and Ngai–Luc–Théra 2000
  (web text, the cited statements only).
