# Target flotation-continuum — a continuum of non-elliptic planar bodies homothetic to their bodies of flotation (P144-Q2)

Status: literature verdict STILL OPEN (catalog/openness/D_convex.md). Attack launched 2026-12-05 22:05 PT.
Locked note maintained by the coordinator. Claim tags: [proved], [conditional on X], [numerical], [failed].

## 1. Source (verbatim)
M. A. Alfonseca, F. Nazarov, D. Ryabogin, A. Stancu, V. Yaskin, *Two results on the homothety conjecture for convex bodies of flotation
on the plane*, Rev. Un. Mat. Argentina 69 (2026), no. 1, 93–108, DOI 10.33044/revuma.5089 (open access). Local copies:
`data/pdf/P144.pdf`, `data/pdf/P144.txt` (journal), `data/pdf/P144_preprint.pdf/.txt` (Apr 2025 preprint). §4, p. 108:

> Then $\rho_s = 1+s\cos(l\theta)+\varphi_s$ is a continuous radial function of a star-shaped body $K_s$ that is homothetic (with the
> coefficient $\frac{1}{\cos\alpha}$) to its convex body of flotation and, therefore, convex as well.
> At this point, it is already clear that it cannot happen that the $K_s$ corresponding to very different values of $s$ (differing 10
> times or more) are affine equivalent. [...] both rotations and dilations preserve the ratio of the total size of the component of
> $\rho$ at the $l$-th frequency to the size of the component at the 0-th frequency, and this ratio for $K_s$ lies between $\frac s2$ and $2s$.
> It is reasonable to expect that we have actually obtained a continuous in $s$, continuum-sized family of pairwise affinely
> non-equivalent bodies here, but showing this rigorously goes well beyond the scope of this short paper, so we leave it to the
> interested reader.

## 2. Precise statement to prove
For a fixed admissible frequency $l$ (as in the paper, e.g. $l=4k+1\ge5$) there is $s_0>0$ such that the solutions can be chosen as a
family $\{K_s\}_{s\in(0,s_0)}$ (or at least a connected set of solutions) depending continuously on $s$ (Hausdorff metric / radial
functions in $C(\mathbb S^1)$), each $K_s$ convex, non-elliptic, homothetic to its convex body of flotation $K^{[\delta]}$ for an
appropriate $\delta$, and the affine classes of the $K_s$ form a set of cardinality continuum (ideally: pairwise affinely
non-equivalent for distinct $s$ in some interval).

## 3. Known in the paper (to be re-read precisely by the constructors)
Existence for each small $s$: $\alpha$ is chosen near $\alpha_l$ by an intermediate-value argument, since $\mu_l(\alpha)$ crosses $0$
transversally at $\alpha_l$; $\varphi_s=\varphi_{s,\alpha}$ is produced by a fixed-point / contraction argument; bodies whose $s$ differ by a
factor $\ge10$ are non-equivalent via the frequency-ratio invariant.

## 4. Routes
- R1: implicit function theorem in $\alpha$ (needs $E(s,\alpha)$ to be $C^1$ in $\alpha$ with $\partial_\alpha E\ne0$ uniformly), giving a
  continuous $\alpha(s)$, then continuity of $s\mapsto\varphi_{s,\alpha(s)}$ from the contraction depending continuously on parameters.
- R2: topological: zero set of the continuous $E$ on $[s_1,s_2]\times[\alpha_l-\eta,\alpha_l+\eta]$ with opposite signs on the horizontal
  sides contains a connected set meeting $s=s_1$ and $s=s_2$; the frequency-ratio invariant is continuous on it, so its image contains an
  interval; distinct values give non-equivalent bodies (affine maps between such bodies must be rotation+dilation — prove this claim).

## 5. Claims ledger
- F1 [to prove] continuity of $(s,\alpha)\mapsto\varphi_{s,\alpha}$ and of $E(s,\alpha)$.
- F2 [to prove] affine equivalence between two $l$-fold symmetric isotropic bodies centred at 0 is a similarity (rotation·dilation,
  possibly a reflection) — check the paper's claim and the role of isotropic position.
- F3 [to prove] the invariant (ratio of $l$-th to $0$-th Fourier mass of $\rho$) is continuous and similarity-invariant.
- F4 [to prove] conclusion: continuum many pairwise non-equivalent solutions (R2) / continuous family (R1).

## 6. Ledger updates
- 2026-12-05 22:50 PT — constructor B (route R2) [claimed]: continuum many affine classes (Poincaré–Miranda + Whyburn), branch from the
  disk with r taking all values in (0, s_*/2]; fixes paper gaps (α-dependence of contraction ball, reflections, unproved s/2–2s bound).
  Hostile audit + blind reconstruction of B's claim running.
- 2026-12-05 23:25 PT — constructor A (route R1, Lipschitz form) [claimed]: uniqueness + local Lipschitz continuity of α(s), Lipschitz
  family K_s (Hausdorff), pairwise affine non-equivalence via strictly increasing invariant N_l(K_s)=s/(1+m_s) (Lemma 9); closes paper
  gaps G1 (uniqueness/continuity of α(s) never shown in §4) and G2 (reflections, isotropy). Not shown: C¹ regularity of E.
  Hostile audit + blind reconstruction of A's (stronger) claim launched.
- 2026-12-06 00:05 PT — F-B **[proved — verified]** (continuum many affine classes; hostile audit VALID WITH FIXES (applied) + blind
  reconstruction VALID). F-A (continuous family, pairwise non-equivalence for distinct s) still under audit.
- 2026-12-06 00:32 PT — F-A **[proved — verified]** (full P144-Q2: continuous family, pairwise non-equivalent). Next: paper.
