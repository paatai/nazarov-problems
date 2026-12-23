Curated by Paata Ivanisvili

# State note, constructor A, 00:12 PT, 22 December 2026

**Done.** Lead L8 (question of G. Halász, 1983: two-sided Turán inequality with exponent $na$ instead of $n\sqrt a$) is proved for
arbitrary complex exponents, hence for real frequencies: `constructor_A.md` (final, md5 in `MAIN_READY.txt`), statements for a blind
reconstruction in `blind_statements_A.md`, ideas in `SKETCH.md`, numerical checks in `code_A/`. Also proved: a version with holes in a
sampling lattice (Theorem 2) and a version for measurable exceptional sets away from the ends (Corollary 3). For real exponents the
result was known (Borwein–Erdélyi, Math. Ann. 316 (2000)); this should also be recorded on the sheets N234 and N129.

**Addendum (00:50 PT).** `constructor_A2.md`: an $L^1$ form of Theorem 1 ($|f(0)|\le Cn^{3/2}e^{Cna}\int_{E_a}|f|$), the bound
$|f(0)|\le Cn\sup_{[-1,1]\setminus E}|f|$ for every measurable $E$ with $|E|\le1/(256n)$, an example showing that Theorem 2 needs a
condition on the holes, and two related results (Nazarov's interpolation Turán lemma, Proposition 4.4 of the 1993 paper; a two-sided
power-sum theorem of Halász quoted in the Encyclopedia of Mathematics) that do not affect novelty.

**N125 (01:20 PT).** The stable non-vanishing hypothesis (H) for HCIZ integrals was examined in `targets/hciz-stable-nonvanishing/NOTE.md`:
the methods of this target do not give it (they control sizes on real sets; the exact zero count $n-1$ needs an argument of another
nature), no counterexample was found (numerics for $n\le5$ give minimal radii $\approx(n!)^{1/n}$), and the smallest missing lemma is a
uniform cumulant bound for $\operatorname{Tr}(XU\Lambda U^*)$ beyond the stable range, i.e. Novak's unproved range $N<d\le tN^2$.

**Next step for other workers.** Hostile audit and blind reconstruction of this target.

**Where it stops (relevant for N234).** The multiplier $|\Phi|^2$ that carries the $n$ prescribed zeros has spectral width about $8n$, and the
sampling lattice must have about $16n$ points per window radius. So the last $8n$ lattice points of the window must avoid the exceptional
set $E$. For a set $E$ of measure much larger than $1/n$ spread over the whole window this is impossible. Hence:
* the pointwise bound at an interior maximum for arbitrary measurable $E$ (the complex-exponent analogue of Borwein–Erdélyi's theorem) is
  open; by duality it is equivalent to a discrete concentration problem for $2n$-term exponential sums on $\{-K,\dots,K\}$, $K\asymp n$,
  with exceptional set $\{0\}\cup\pm J$;
* the general case of N234 needs, in addition, the one-sided situation (maximum near an end of the interval) with measurable $E$.
