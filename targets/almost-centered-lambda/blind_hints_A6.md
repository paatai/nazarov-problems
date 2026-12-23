Curated by Paata Ivanisvili

# Hints A6 (level 2) for `blind_statements_A6.md` (the endpoint for balls in dimension three)

Written by the constructor. Main idea and order of the lemmas only, no proofs. Read the hints one after the other, and only as far as you need them. Please note in your report which numbers you read, and at what time.

Notation: $q=2$, $F=M_\lambda f$, $g=F-f$, "flux" $a(y,s)=sA_sf(y)$, $\Lambda$ a large constant, $\max=\max(|x-y|,s)$, $H_{y,s}(t)=\int_{|x-y|<t}g(x)\max^{-2}dx$.

1. *What to prove.* For $f\in C_c$ and small $\lambda$: $\int f^3\le\frac C\beta\int gF^2$, unless $\|M_0f\|_3\ge(1+c)\|f\|_3$. In the second case nothing is left to do. In the first case tool 2 of the statements bounds $\int f^3$ by the Besov integral.

2. *Lemma 1 (own pairs).* Call $(y,s)$ an own pair if $A_sf(y)$ exceeds $A_sA_{\Lambda s}A_{\Lambda s}f(y)$ by a fixed fraction of itself, and $g$ is small in the mean on $B(y,Cs)$. Then $\int f^3\le C\int\!\!\int_{\rm own}(A_sf(y))^3dy\frac{ds}s+C\int gF^2$. The part of the Besov integral with a small relative gradient can be absorbed; this uses $p=3>2$. The scales at which $g$ is large are counted with Vitali's lemma and a local square function estimate (a convex function of $e^{\tau\Delta/2}f$ and a Gaussian weight).

3. *Lemma 2 (growth).* Average tool 1 over the centres in $B(y,s)$. As long as $H_{y,s}(2R)$ is a small multiple of $a(y,s)$, the flux at the scale $R$ is at least $c(R/s)^\beta a(y,s)$; so $F(x)\ge c(\frac Rs)^\beta\frac{a(y,s)}R$ for $|x-y|\le R$.

4. *Lemma 3 (additivity) is the core.* It is the intermediate statement of the statements file. Do not estimate the poles one by one: $g(x)$ may be charged only to the pole that is nearest to $x$.

5. *How to prove Lemma 3, one scale $d$.* Use a random walk. It starts from a probability measure with density $\le Cd^{-3}$ near $z$, jumps from $x$ to a uniformly distributed point of $B(x,\frac1{10}\max(\operatorname{dist}(x,Y),s))$, and stops outside $B(z,20d)$. Every jump from $x$ costs $g(x)$. Near each $y\in Y$ a small amount of the uniform measure on $B(y,s)$ is exchanged for its image under two jumps of radius $\Lambda s$; this collects the own part of $f$.

6. *The density $W$ of the visits.* One needs $0\le W\le\frac C{d}\max(\operatorname{dist}(x,Y),s)^{-2}$ also after the exchange. Compare the Newtonian potentials of the initial and of the exit measure: their difference is an average of $W$. The exchanged amount is multiplied by a parameter $t\in[0,1]$; go from $t=0$ to $t=1$ by continuity.

7. *Several scales.* Stop the walk at the scale $d_l$ and jump at once to the scale $d_{l+1}$. The cost is the mean of $g$ over a ball of radius $Cd_l$, once for each scale that contains poles. Nothing is paid for the scales in between.

8. *Payment radius.* For an own pair let $t$ be the first radius with $H_{y,s}(Ct)=\kappa_0a(y,s)$, $C$ large. Two cases: at least half of this is already reached at $t$ (early payers), or not (late payers).

9. *Early payers.* $a^3\le Ca^2H_{y,s}(t)$. Fix $g(x)$ and sum over the pairs. Fix the ratio $2^j\approx|x-y|/s$ first: Lemma 3 bounds the sum of $a/\max$ by $CF(x)$, Lemma 2 gives a factor $2^{-j\beta}$ for the remaining power. Then sum over $j$.

10. *Late payers.* Here the mean of $g$ over $B(y,Ct)$ is at least $c\,a/t$, but $x$ need not be a point at which Lemma 3 applies. Use dyadic cubes $Q$ of side $\approx t$. Lemma 3 holds at every point of $Q$, and it gives a packing condition for the cubes on which the fluxes and the averages of $f$ have given sizes. Then use the maximal cubes and Vitali's lemma. Sum over the sizes; this uses $q>1$ again.
