# Target maximal-lower-bound — sharpness of $(p/(p-1))^{1/p}$ in the lower bound for uncentered maximal functions (P089-Q2 / P107-Q2)

Status: literature verdict STILL OPEN (catalog/openness/A2_weights.md); an unpublished $n=1$ argument was found by the openness
checker (to be proved/audited here). Attack launched 2026-12-05 23:05 PT. Claim tags: [proved], [conditional], [numerical], [failed].

## 1. Sources (verbatim)
P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, IMRN 2017, no. 8, 2464–2479,
arXiv:1602.05895 (catalog P107-Q2):
> We wonder if the constant $\bigl(\frac{p}{p-1}\bigr)^{1/p}$ is the best possible in Corollary 1 [...] We think that the argument
> presented in [Lerner] [...] does not extend to high dimensions $n>1$.
(Corollary 1: for the uncentered maximal function over parallelepipeds with sides parallel to $n$ fixed independent vectors,
$\|M f\|_p\ge (p/(p-1))^{1/p}\|f\|_p$.) Also P089-Q2 (Ivanisvili–Jaye–Nazarov, "Lerner's inequality in arbitrary dimension", 2013
poster): the same question first for the real line, then for parallelepipeds. Lerner (J. Anal. Math. 112 (2010)) proved the $n=1$ bound.

## 2. Precise statements
$c_n(p):=\inf_{0\le f\in L^p(\mathbb R^n),\,f\ne0}\|M_Sf\|_p^p/\|f\|_p^p$ ($M_S$ = strong maximal function = uncentered over axis-parallel
rectangles, after a linear change of variables). Known: $p/(p-1)\le c_n(p)\le (p/(p-1))^n$. Questions: (Q-a) $c_1(p)=p/(p-1)$? (Q-b) $c_n(p)$ for $n\ge2$.

## 3. Checker's argument for (Q-a) (catalog/openness/A2_weights.md, unverified)
Hierarchical set $E$ ($N$ subclusters per cluster, gaps of relative size $1/m$, $K$ levels); $M=\max(M_L,M_R)$; rising-sun lemma
$|\{M_R1_E>s\}|\le|E|/s$; inclusion–exclusion gives $|\{M1_E>s\}|\le 2|E|/s-|E|/D_k$ for $s\in[\rho D_k,\rho D_{k+1})$; integrating yields
$\|M1_E\|_p^p/|E|\to p/(p-1)$ as $m\to\infty$, $K/m\to\infty$.

## 4. Claims ledger
- M1 [to prove] $c_1(p)=p/(p-1)$ for all $1<p<\infty$.
- M2 [stretch] $n=2$: determine $c_2(p)$ or improve either bound (non-product near-extremizers; or a genuinely 2D lower bound $>p/(p-1)$).

## 5. Ledger updates
- 2026-12-06 01:25 PT — constructor A [claimed, audit pending]: M1 c_1(p) = p/(p−1) (all steps of the sketch verified; error bound
  (p/(p−1))[1 + 1/(m+1) + e^{−(p−1)K/(2m+1)}]; near p = 1 needs (p−1)K/m → ∞, shown necessary). M2 c_2(p) = p/(p−1): diagonal strips over
  the 1D set, reduction to a 1D trapezoid-kernel operator T, localization lemma, density lemmas T ≤ (1+O(log m/m))M on the hull and
  T ≤ (3/2)M outside. Consequences: c_n ≤ (p/(p−1))^{⌈n/2⌉} [claimed]; c_n = p/(p−1) for n ≥ 3 [conditional on an n-dimensional
  localization lemma]. Hostile audit + blind reconstruction launched.
- 2026-12-06 01:30 PT — alternate constructor B + literature: independent proof of M1 (self-similar Cantor sets E(m,δ,K); exact closed
  form for p=2, m=2; no extremizer; single interval gives (p+1)/(p−1); truncated |x|^{−1/p} gives ≥ c^p). n=2: independently found the
  same diagonal-band reduction to a 1D trapezoid-kernel operator; numerics support c_2(p) = p/(p−1); proof conditional on a conjecture.
  Literature: NEW as far as we can tell (Lerner 2010 §4 no sharpness claim; IJN ask the question; none of 40 citing works resolves it).
- 2026-12-06 03:46 PT — constructor C (round 2) [claimed, audit pending]: c_n(p) = p/(p−1) for ALL n ≥ 1, two proofs: (i) n-dimensional Swiss
  cheese (remove subcubes with index sum ≡ 0 mod m; each axis-parallel line meets one hole per cell; Lemma 4.1 via integration along the
  longest side); (ii) A's localization + n-dimensional hull lemmas proved. Numerics n=3: no violations. Non-attainment conditional on B's
  1D Prop. 4.1. Hostile audit + blind reconstruction launched.
- 2026-12-06 04:50 PT — c_n(p) = p/(p−1) for all n **[proved — verified]**. Next: paper (M1, M2, all n).
