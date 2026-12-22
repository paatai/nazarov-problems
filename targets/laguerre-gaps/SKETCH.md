Curated by Paata Ivanisvili

# SKETCH: Lemma P (Laguerre polynomials with gaps on a half-line), problem N134

Working notes, 22 December 2026 (Pacific time). Notation: \(\langle f,g\rangle=\int_0^\infty f(a+u)g(a+u)e^{-u}du\); \(L_j(s-a)\leftrightarrow z^j\) (then the value at \(s=a\) is the value at \(z=1\)); \(E_m(a)=L_m^{(-1)}(-a)\), \(\Lambda_m(a)=L_m(-a)=\sum_{q\le m}E_q\).

1. **n = 1.** Differentiate \(te^{-t}L_m'^2+me^{-t}L_m^2\). Survives: gives \(L_m(x)^2\le\int e^{-s}L_m(x+s)^2ds\) with an explicit remainder.
2. **Initial runs.** Modulo polynomials of degree \(\le p\) the problem for \(L_k\) becomes the problem for \(L_{k-p-1}\) (multiplication by \(z^{p+1}\)). Survives.
3. **Duality.** The distance of \(L_k\) from the span of the given \(L_j\) is the inverse of the distance of 1 from the span of the \(L_{k-i}\), \(i\) missing, on \([-a,\infty)\). There all polynomials are positive at the end point. Survives; it turns Lemma P into: the Gram matrix \(G(a)\) of the normalized \(L_m/E_m(a)\), restricted to index sets, has the right monotonicity.
4. **One missing index; sign criterion.** The entries of \(G\) decrease in \(a\). Survives, but the coefficients \(G^{-1}\mathbf 1\) change sign in about half of all cases, so entrywise monotonicity is not enough.
5. **Loewner monotonicity** \(-G'(a)\succeq0\). Would give everything. Equivalent (exact identity) to: the index shift \(L_m/L_m(-a)\mapsto L_{m+1}/L_{m+1}(-a)\) is a contraction of \(L^2([-a,\infty),e^{-s}ds)\).
6. Tried for 5: the shift is not subnormal (second differences fail for \(a\ge1\)); the Lyapunov equation in \(a\) has a right side that is not always positive; the scaled matrix is not increasing in \(a\); minors are not coefficientwise totally positive, but the leading principal minors are polynomials in \(a\) with positive coefficients (exact computation).
