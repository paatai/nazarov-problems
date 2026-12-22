Curated by Paata Ivanisvili

# SKETCH: N093 (a), (b) for planar fields whose spectral measure is comparable to that of a nonnegative covariance

Target `nodal-domain-bounded`. Started 00:15 PT, 22 December 2026; rewritten 00:50 PT (the first version needed a spectral measure close to that of a nonnegative covariance; this restriction is gone).

**Aim.** Bounded nodal domains, and polynomial tails, for smooth planar fields whose covariance changes sign.

1. **Splitting.** If $c_1\rho_0\le\rho\le c_2\rho_0$ and $\hat\rho_0\ge0$, write $F=F_1+F_2$ with independent parts, spectral measures $c_1\rho_0$ and $\rho-c_1\rho_0\le(1-c_1/c_2)\rho$. Given $F_2$, the field is a positively correlated field plus a fixed function. So the FKG inequality holds conditionally on $F_2$ (Pitt).
2. **What is lost by conditioning.** For an increasing event $A$, $\mathbb P(A|F_2)$ could be concentrated on a small set. It is not: linear functionals of $F$ and of $F_2$ have correlation at most $r=(1-c_1/c_2)^{1/2}<1$, and Borell's reverse hypercontractivity gives $\mathbb P(A\cap\Phi)\ge(\mathbb P(A)\mathbb P(\Phi))^{1/(1-r)}$ for all $A\in\sigma(F)$, $\Phi\in\sigma(F_2)$.
3. **Substitute for FKG.** So $k$ increasing events of probability $\ge q$ occur together with probability $\ge\eta(k,q,c_1/c_2)>0$, at every scale. Percolation arguments that glue boundedly many events per scale survive; arguments that need $\mathbb P(A\cap B)\ge\mathbb P(A)\mathbb P(B)$ exactly do not.
4. **Part (a).** Zhang's four-arm argument. The four arcs are chosen by continuity of $b\mapsto\mathbb P(A^+(I_{a,b}))$, so no symmetry is needed. Uniqueness of unbounded components: Severo (no positivity needed, but spectral mass near $0$ is).
5. **Part (b).** Tassion's box-crossing argument uses boundedly many gluings per scale. Independence of distant annuli: mixing of topological events (Beliaev–Muirhead–Rivera), no positivity needed.
6. **Examples.** Everything comparable to a Matérn density; $(b-|x|^2)e^{-|x|^2/2}$, $b>2$; any field with bounded compactly supported spectral density plus a small independent Matérn field.

**What fails for the random plane wave.** A nonnegative covariance has spectral mass near $0$, so (C) fails; Severo's theorem also needs mass near $0$. (For half-planes and slit planes see `nodal-half-plane` and `nodal-slit-plane`.)

**Rejected.** (i) Second moments only: $\operatorname{Var}\mathbb P(A|F_2)\le(1-c_1/c_2)\mathbb P(A)\mathbb P(A^c)$ gives the theorem only for $c_1/c_2$ near $1$ (first version, $c_1/c_2>\frac89$). (ii) Splitting off a positively correlated part with finite range: it does not help, the problem is the conditioning, not the range.
