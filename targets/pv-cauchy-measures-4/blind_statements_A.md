Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Problem N054, target pv-cauchy-measures-4

**Notation.** All measures are finite Borel measures on C. For a measure nu and r>0 let C_r nu(x) = int_{|x-y|>r} dnu(y)/(x-y) and C(nu)(x) = lim_{r->0} C_r nu(x) (principal value). A *positive solution* is a measure nu >= 0, nu not 0, without atoms, such that C(nu)(x) exists and equals 0 for nu-almost every x. A Borel set E *carries* a positive solution if there is a positive solution nu with nu(C\E)=0. H^1 is length. A *c-arc* is a set {r e^{i theta}: alpha<=theta<=beta} with r>0 and 0<beta-alpha<2 pi; so all c-arcs lie on circles with the centre 0.

May be used without proof: a positive solution has the form g H^1|_E with a countably 1-rectifiable Borel set E and g in L^1(H^1|_E); so it does not charge sets of length zero.

**Theorem 1 (completion).** Let 0<eps<1. There is alpha_0>0 such that for every c-arc K_0={e^{i theta}: |theta|<=alpha}, 0<alpha<=alpha_0, there are countably many pairwise disjoint c-arcs l_1,l_2,..., disjoint from K_0, of total length <eps, contained in the eps-neighbourhood of K_0, and a positive solution nu that is carried by K_0 u l_1 u l_2 u ..., with nu(K_0)>=(1-eps)nu(C) and nu>=c H^1 on K_0 for some c>0.
On the other hand no finite union of c-arcs carries a positive solution.

**Trees.** N^{<N} is the set of finite sequences of natural numbers, including the empty sequence. A *tree* is a set T of finite sequences that contains the empty sequence and with each sequence all its initial segments. T is *ill-founded* if there is an infinite sequence all of whose finite initial segments are in T. The set Tr of all trees is a compact subset of the space of all subsets of N^{<N} (product topology).
K(C) is the space of the non-empty compact subsets of C with the Hausdorff metric.

**Theorem 2 (coding).** There are finite unions K_s of c-arcs, s in N^{<N}, contained in {1/2<|z|<2}, pairwise disjoint and of finite total length, such that for every tree T the closure K_T of the union of the sets K_s, s in T, has the following properties:
(a) H^1(K_T \ U_{s in T}K_s)=0; so K_T is a compact set of finite length, and H^1-almost all of it lies on countably many circles with the centre 0;
(b) K_T carries a positive solution if and only if T is ill-founded;
(c) the map T -> K_T from Tr to K(C) is Borel.

**Corollary 3 (no Borel criterion).** Let P be the set of all K in K(C) that carry a positive solution. P is analytic (a continuous image of a Borel set) and not Borel; it is complete for analytic sets with respect to Borel reductions. Moreover there is no Borel set Q in K(C) such that for all compact sets K of finite length that lie on countably many circles, up to a set of length zero: K carries a positive solution if and only if K is in Q.
(For comparison: such a set K carries a non-zero complex solution without atoms if and only if H^1(K)>0. This is known.)
