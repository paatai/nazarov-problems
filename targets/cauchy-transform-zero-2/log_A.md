Curated by Paata Ivanisvili

# N054, constructor A: log

* 09:29 PM PT, 29 December 2026. Started. Read: brief, sheet, scouts/A.md (Section 4).

## What the six earlier votes asked for (panel_N054_1..3, panel_4..6)
* Missing (i): for finite nu >= 0 with atoms, already purely atomic, a condition equivalent to C(nu)=0 nu-a.e. that is not the equation itself. (A)(b) of the sheet keeps the equation at the atoms.
* Missing (ii): off a line, a formula, a parametrization or a geometric criterion. Pure approximation was called "the weakest form"; the geometric criterion (T) on a line was accepted as a full answer there.
* For the SETS no Borel criterion exists (part (E)); so a characterization must speak about the measure.

## 09:56 PM PT. Read constructor_A.md and supplement_A.md of pv-cauchy-measures-3, Remark A of its audit
* Remark A (one check): positive approximation with atoms, but it KEEPS C(nu)(z)=0 at the atoms as a hypothesis. So (i) is really open.
* Why the equation at an atom cannot simply be dropped: a short charged arc is pinned at its end points; if it shrinks to a point, the limit is an atom and the field at this atom is arbitrary. So norm limits of solutions need not be solutions at the atoms.

## Decision on the form (first version)
A "full characterization" that speaks about the measure, contains no equation, has no hypothesis, covers atoms:
* (P1) all finite measures: nu is a solution iff it is a limit of explicit finite systems in a metric that also sees the field at the atoms. Goal: no equation in the statement, positive nu -> positive systems.
* (P2) positive measures on a line, atoms allowed: exact formula and geometric criterion (comb domain), i.e. part (C) of the sheet with atoms. This form was accepted as a full answer without atoms.
* (P3) which masses and which numbers of atoms occur for positive solutions; purely atomic positive solutions.
* (P4) off a line: a geometric criterion (field lines / level domains), if possible.
Order of work: P2, P1, P3, P4.

## 10:04 PM PT. Ideas so far (tags: H = heuristic, not yet proved)
**(G) Geometric criterion by level domains [H, main candidate].** U = potential of nu (subharmonic, Laplacian 2 pi nu), D_t(x) = component of {U<t} containing x (simply connected), t > U(x). Claim: a finite nu >= 0 is a solution iff for nu-a.e. x the domains D_t(x) shrink to x and are asymptotically centrally symmetric about x: at points without mass at the scale h_t = dist(x, boundary D_t) (then they are strips with x on the axis); at atoms D_t(x) is a disc with centre x up to second order.
  No line, no rectifiability in the hypothesis; atoms included. Same type of statement as (T) on a line (sectors in the comb domain), which the panels accepted as "geometric criterion".
  "Only if": blow-up U(x+sy)-U(x) = pi g s |n.y| + o(s); leaks of the level domain through the walls are excluded because {u_s < u - eps} has small H^1-content (Vitali), and a connected set has content >= diameter.
  "If": two centres of symmetry in one level domain give a period; so blow-ups live on a line (easy classification). Then C_eps(nu)(x) = o(nu(B(x,eps))/eps), and items (2), (1) of the sheet finish. TO CHECK: exact hypothesis in (2).
**(L) Line with atoms [H, easy].** xi in {0,1/2,1}; mass of the atom at x is m exp(-int |xi - 1_{t>x}|/|t-x| dt); balance condition int (xi - 1_{t>x})/(t-x)^2 dt = 0.
**(M) Masses [H, easy].** Every infinite summable sequence m_j > 0 is the sequence of masses of a purely atomic positive solution on [-1,1] (maximize sum m_j m_k log|x_j-x_k| in an order in which every element has two neighbours). Finite: only one atom.
**(F) Atoms are free [H].** For every finite positive atomic alpha and eps there is beta >= 0 without atoms, |beta| < eps, alpha+beta a solution.
**(A') Approximation with atoms** by positive finite systems (Remark A of the old audit, to be written out).
* Norm limits do not see the equation at an atom (pinned short arcs), so (A') alone cannot answer (i). Hence (G) first.

## 10:08 PM PT. DECISION: main theorem = geometric criterion (G). Proof plan (each step checked in my head once; to be written out)
Known input (sheet items (1), (2); paper pv-cauchy-structure, Theorem 2 with "tame points"; paper cauchy-pv-zero-density, Theorem 1.1).
(Sym) at a point x without mass: h_t = dist(x, C minus D_t(x)) -> 0 as t decreases to U(x), and area((D_t symm.diff. (2x-D_t)) cap B(x,L h_t)) = o(h_t^2) for every L.
"If" (nu >= 0 arbitrary, (Sym) nu-a.e. off the atoms):
 1. Egorov: (Sym) uniform on a compact F, density points uniform on F' in F.
 2. Blow-up at doubling scales, points x_k in F': normalized potentials converge in L^1_loc to u, Riesz measure mu; S* = limits of points of F contains supp mu and 0. (Sym) passes to the limit: for y in S*, s > u(y), D_s(u;y) is exactly symmetric about y.
 3. Classification: two centres y1, y2 in one D_s give the period 2(y1-y2); three non-collinear centres give D_s = C, impossible. So S* lies on a line; u is harmonic off the line, the reflections in points of S* leave u invariant; so S* = {0}, pZ or R, and mu = a delta_0, a periodic chain, or c*length with u = pi c |y_n|. (Linear u, i.e. field >> density, is excluded: half-planes are not symmetric.)
 4. No isolated clusters at small scales: go down to the largest scale at which nu(B(x',4r)) > (1+eps) nu(B(x',r/4)) for some x' in the cluster; the limit has mass growth R^{C eps}, so it is a delta_0, contradiction. (If there is no such scale, F' cap cluster is one point.)
 5. So every small doubling scale is flat with constant density and field o(density); then r/2 is doubling again; so all smaller scales are: C_r nu(x) = o(Theta(x,r)). Theorem 2 of the paper and the zero-density theorem give C(nu)=0 a.e. off the atoms.
"Only if": blow-up at density points; leaks excluded by H^1-content.
Atoms: z is the barycentre of D_t(z) up to o(r_t^2) as t -> -infinity, outside a set of t of density 0. For isolated atoms: z is the conformal centre of its cell (critical point of the inner radius).
Subtle: sharp truncation at an atom. The criterion sees the mean (2/r^2) int_0^r s C_s nu(z) ds. So: "if C(nu)(z) exists, it is 0 iff ...".
* 10:17 PM PT. constructor_A.md: claims, Lemmas 1-6, proof of Theorem 2(a) <== written [proved, own check once]. Next: Lemma 7 (atoms), Lemma 8 and ==>.
* 10:22 PM PT. Written: Section 6 (==>, strips), 7 (atoms: conformal centre), 8 (Theorem 3: which atoms occur), 9 (Theorem 4: atoms by symmetry of D_t up to o(r^3)). [proved, own check once]
* 10:23 PM PT. [numerical] code_A/check_constants.py: 8|c|/m and -c/m confirmed to 5 digits; arcsine measure balanced, uniform circle not.
* 10:24 PM PT. Version 1 frozen (MAIN_READY.txt). First decision: COMPLETE proof of a characterization that covers atoms and densities off a line. Next: own second check, line formula with atoms, positive approximation with atoms.
* 10:26 PM PT. supplement_A.md: Theorem L (positive solutions on a line with atoms: formula, atom masses m exp(-L(x)), balance condition (iv')) [proved, own check once].
* 10:28 PM PT. supplement_A.md, Section 4: Corollary 6, one law for all points: (1+density at scale h_t) x asymmetry -> 0 [proved].
* 10:30 PM PT. supplement_A2.md: Theorem 8, positive solutions with atoms are limits of positive finite systems (full proof of the old Remark A) [proved, own check once].

## State at 10:31 PM PT, 29 December 2026
Proved (own check, nobody else): Theorems 1-4, Corollary 5 (constructor_A.md, frozen); Theorem L, Corollary 6 (supplement_A.md); Theorem 8 (supplement_A2.md).
Open / not claimed: a parametrization of the solutions off a line; a version of Theorem 4 for atoms whose field converges only conditionally (there Theorem 1 uses the cells of nu_r); a description of the sets that carry solutions.
[fails: why] Norm limits alone cannot characterize solutions with atoms: a pinned short arc shrinks to an atom with an arbitrary field, so every purely atomic measure is a norm limit of solutions.
