Curated by Paata Ivanisvili

# N060: what "describe all" can mean, and what is settled (30 December 2026)

The constructor wrote this page; the integrator corrected it after the audits (rows 1 to 4 and the paragraph "Reading").

A diffuse measure with restricted growth, s in (d-1,d), is reflectionless if and only if it is a critical point of the renormalized Riesz energy under displacements x -> x+eps X(x), X Lipschitz with compact support, with int X dmu = 0.

| Class | Result | Where | State |
|---|---|---|---|
| Local minimizers of the energy (against all changes on a bounded set that keep mass and centre of mass) | exactly c m_d and c((x-x_0).e)_+^{(s-d+1)/2}m_d, c > 0 | constructor_R5.md, Theorem M | audited: VALID; blind: proved |
| Invariant under all translations parallel to a hyperplane | exactly one measure for every ordered mass datum of infinite mass, up to y -> p+by in the normal variable; with finite mass only one hyperplane with a constant weight | constructor_R2.md, Theorem B | audited: VALID; blind: proved |
| Rotation invariant, and products of such measures with R^{d-m} (cylinders) | exactly one measure for every ordered mass datum of infinite mass, up to dilations; none of finite mass | constructor_R4.md, Theorems E, E' | audited: VALID; blind: proved |
| No one-parameter symmetry | exists for every d >= 2 and s; modulo rigid motions the set contains a Hilbert cube, so it is not a countable union of finite-dimensional sets; ordered masses do not determine the measure | constructor_R6.md, Theorem F | audited: VALID; blind: proved |
| Near the lattice of equal hyperplanes | non-products: one-parameter branch, and (L+1)-parameter families for every even L (for d >= 3 with a (d-2)-dimensional translation symmetry) | constructor_R.md, constructor_R3.md, Theorems A, D | audited: VALID; blind: proved |

Reading: in the classes in which the problem is one-dimensional (a connected Lie group of isometries with an orbit of dimension d-1) the answer to "describe all" is: the ordered masses, with infinite total mass, or one single hyperplane. Outside these classes there are many more reflectionless measures, also without any continuous symmetry, and the ordered masses do not determine them; the known examples have at least one further parameter. The energy minimizers, and the measures with a continuous field (bounded or with a growth condition; sheet item (33)), are only the multiples of m_d and the half-space measures.

Open: a description of the reflectionless measures without a (d-1)-dimensional symmetry; whether those with given ordered masses can form an infinite-dimensional set; whether full support implies c m_d without symmetry; reflectionless measures supported in a slab (is the support in one hyperplane?).
