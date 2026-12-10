# Blind statements C — busemann-petty-5-8 (N112), third pass (crossing numbers; analytic bodies of revolution in even dimensions)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_C.md`, `code_C/`,
`audit_hostile_C.md` or `code_hostile_C/`. You may read `NOTE.md`, `AUDIT.md` (sections before "Third pass"), `constructor_A.md`, `constructor_B.md`,
the final paper `paper/busemann-petty-5/main.tex` (Paper 95 version 2: §3 notation, Lemma `lem:section`, Lemma `lem:even`, §5), and published
literature (Schneider, *Convex Bodies*; polar bodies; classical facts on convex curves). Cite every outside result exactly and check its hypotheses.

**Notation.** For a real function $\varphi$ on an interval $I$, $S^-_I(\varphi)\in\{0,1,\dots,\infty\}$ is the supremum, over finite increasing
$x_1<\dots<x_m$ in $I$, of the number of sign changes of $(\varphi(x_1),\dots,\varphi(x_m))$ after zeros are discarded; for $\varphi$ on the circle
$S^1$, $S^-_{\rm cyc}$ is the analogous cyclic count. For a planar convex body $M$ with $0\in\mathrm{int}\,M$, $h_M,\rho_M$ are its support and radial
functions on $S^1$. Bodies of revolution in $\mathbb R^n$, $n=2k+2$: notation of Paper 95 §3 ($\rho(\psi)$, $h(\alpha)$ on the quadrant $Q=(0,\pi/2)$,
$g(z)=\rho(\arccos z)^{n-1}$, $H(s)=h(\arcsin s)$, $R=\rho(\pi/2)$, $Z=\rho(0)$, (BP5): $h_K(\theta)\,\mathrm{vol}_{n-1}(K\cap\theta^\perp)\equiv C$).

**R1 (crossing lemma).** Let $M,N\subset\mathbb R^2$ be convex bodies with $0\in\mathrm{int}\,M\cap\mathrm{int}\,N$. Then
$S^-_{\rm cyc}(h_M-h_N)=S^-_{\rm cyc}(\rho_M-\rho_N)$ (as elements of $\{0,2,4,\dots\}\cup\{\infty\}$).

**R2 (quadrant version).** If $M$ is a planar convex body symmetric in both coordinate axes with $0\in\mathrm{int}\,M$ and $Q$ an open quadrant of
directions, then $S^-_Q(h_M-1)=S^-_Q(\rho_M-1)$ in $[0,\infty]$.

**R3 (main theorem).** Let $n=2k+2\ge4$ and let $K\subset\mathbb R^n$ be an origin-symmetric convex body of revolution solving (BP5) with $R=Z=1$. If
$\rho-1$ has finitely many sign changes on $Q$ (equivalently, by R2, $h-1$ does), then $K$ is the unit ball. No smoothness is assumed. (Hint, optional:
compare the number of sign changes of $1/H-1$ and of $g-1$ through the even-dimensional form of (BP5) and Rolle's theorem.)

**R4 (consequences).** (a) Unnormalized: for even $n\ge4$, a (BP5) body of revolution with equatorial radius $R$ and polar radius $Z$ whose radial function
crosses that of the ellipsoid $E_{R,Z}$ (same axes) finitely often on $Q$ is $E_{R,Z}$. (b) For even $n\ge4$, a (BP5) body of revolution whose meridian
support function is real-analytic in the normal angle on $[0,\pi/2]$ (or whose radial function is real-analytic on $[0,\pi/2]$) is an ellipsoid.

**R5 (optional).** For $n=2k+2\ge6$, $R=Z=1$: if the sign changes of $\rho-1$ accumulate, they can accumulate only at interior points of $Q$ (not at the
endpoints), where the meridian is tangent to the unit circle to order $k$. State precisely what you can prove.

For each Ri report: proved, false (counterexample), or not reconstructed; extra hypotheses; constants. Check R1 numerically on random pairs of convex
polygons/smooth bodies and R3's ingredients on examples. Priority: R1, R3, R2, R4, R5. Write `blind_reconstruction_C.md` incrementally; code in
`code_blind_C/`.
