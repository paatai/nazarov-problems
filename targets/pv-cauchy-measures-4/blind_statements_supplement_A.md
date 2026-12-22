Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Problem N054, target pv-cauchy-measures-4, supplement

**Notation.** All measures are finite Borel measures on C. For a measure nu and r>0 let C_r nu(x) = int_{|x-y|>r} dnu(y)/(x-y) and C(nu)(x) = lim_{r->0} C_r nu(x) (principal value). A *positive solution* is a measure nu >= 0, nu not 0, without atoms, such that C(nu)(x) exists and equals 0 for nu-almost every x. A Borel set E *carries* a positive solution if there is a positive solution nu with nu(C\E)=0. H^1 is length.

May be used without proof: (1) a positive solution is absolutely continuous with respect to H^1 on a countably 1-rectifiable set; (2) every Borel set E_0 in R of positive length carries a positive solution; (3) a positive solution that is carried by the boundary of a convex set is carried by a line.

A *real-algebraic curve* is a set A={z in C: Q(Re z, Im z)=0} with a real polynomial Q that is not identically 0. For a polynomial p of degree q>=1 and a measure nu_0 on R let p^*nu_0 = int ( sum_{p(w)=t} delta_w ) dnu_0(t), roots counted with multiplicity.

**Theorem 4.** Let nu be a positive solution with compact support that is carried by a real-algebraic curve. Then there are a polynomial p of degree q>=1 and a positive solution nu_0 with compact support in R such that nu=p^*nu_0. Conversely, p^*nu_0 is a positive solution for every polynomial p of degree q>=1 and every positive solution nu_0 with compact support in R.

**Corollary 5.** (a) A bounded Borel subset E of a real-algebraic curve carries a positive solution if and only if there are a polynomial p, not constant, and a Borel set E_0 in R of positive length such that H^1(p^{-1}(E_0)\E)=0.
(b) A real-algebraic curve A contains a bounded set that carries a positive solution if and only if there are a polynomial p, not constant, and an interval I in R of positive length with p^{-1}(I) in A.
(c) An irreducible conic (ellipse, parabola, hyperbola) contains a bounded set that carries a positive solution if and only if it is a rectangular hyperbola.

(All preimages in the complex plane are meant. In (a), (b) every subset E_0 of positive length does carry a positive solution, by pv-cauchy-measures-2, Theorem 5(i).)
