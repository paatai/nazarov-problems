# Target mini-observations — small claims found during the openness checks (batched audit)

Each item is a short claim made by an openness checker (not found in the literature). Nothing here counts as progress until it passes
a hostile audit and a blind reconstruction (recorded in AUDIT.md). Claim tags: [claimed], [verified], [failed].

## O1 (P077-Q2, Nazarov–Reznikov–Treil–Volberg 2012, §5.1 "One sided bumps") — one-sided bump does not suffice [claimed]
Question (verbatim in catalog/papers/P077.md): can one find a reasonable Young function Φ such that
$\sup_I \langle w\rangle_I\,\|v\|_{L^\Phi(I)}<\infty$ implies boundedness in $L^2$ of $M_{v^{1/2}}TM_{w^{1/2}}$ for all bounded CZOs $T$?
Claim: No, for every Φ: $w=1_{[0,1]}$, $v=1+|x|$ on $\mathbb R$ satisfy $\langle w\rangle_I\|v\|_{L^\infty(I)}\le3$ for all intervals $I$, while
$\int v\,|H(w^{1/2}1_{[0,1]})|^2=\infty$ (Hilbert transform). Localized version: $w=1_{[0,\delta]}$, $v=(|x|+\delta)/\delta$ on $[-1,1]$ gives
norm$^2\gtrsim\log(1/\delta)$ with the condition $\le3$; gluing copies gives a single pair of locally integrable weights.
Source: catalog/openness/A1_bellman.md (P077-Q2 block).

## O2 (P026-Q1, Borichev–Nazarov–Sodin 2003) — the literal "ideal" bound $|E|^c$ fails by a constant factor [claimed]
Claim: $u(x)=\tfrac12\log(4x(1-x))$ (a logarithmic potential of mass 1, $\max_{[0,1]}u=0$) gives
$|\{u\le-c\delta\}|/|\{u\le-\delta\}|^c\to2^{c-1}<1$ as $\delta\to\infty$; unequal masses give a constant $\approx0.49$ for $c=1/2$.
So only a bound $\kappa(c)|E|^c$ can hold. Source: catalog/openness/E1_uncertainty.md (P026-Q1 block). (Minor: constants only.)

## O3 (P089-Q2 / P107-Q2, Ivanisvili–Jaye–Nazarov) — sharpness of $(p/(p-1))^{1/p}$ for the uncentered maximal function on $\mathbb R$ [claimed]
Claim: on $\mathbb R$ ($n=1$) the constant $(p/(p-1))^{1/p}$ in $\|Mf\|_p\ge (p/(p-1))^{1/p}\|f\|_p$ (uncentered maximal function) is sharp.
The checker's half-page argument is in catalog/openness/A2_weights.md (block "P089-Q2 / P107-Q2"). $n\ge2$ (parallelepipeds) open.

## O4 (P089-Q1) — the centered Lerner inequality fails at the endpoint $p=n/(n-2)$ for balls, $n\ge3$ [claimed]
Claim and argument: catalog/openness/A2_weights.md (block "P089-Q1"); the failure for $p>n/(n-2)$ is the known part.

## O5 (W001-Q3, Nazarov's unsolved-problems page, problem 3) — the literal question has a negative answer [claimed]
Claim: with two-sided index and no uniform bound, f_k = φ_{ν_2(k)+1} (outer functions φ_m with |φ_m| = e^{-m} off disjoint arcs J_m,
φ_m(0) = 1), f_0 = 0, gives (f_k(z))_k limit-periodic (hence almost periodic) for every z ∈ T while f_k(0) = 1 − δ_{k0} is not almost
periodic; the one-sided index case is trivially false (f_k = z^k). Natural bounded version open (partial reduction in the checker's
block). Source: catalog/openness/W001_unsolved_page.md (block W001-Q3).
