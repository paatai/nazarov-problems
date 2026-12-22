# Persistence and (extended) permanence conjectures for mass-action systems (Craciun–Nazarov–Pantea)

**Status (22 December 2026): SOLVED, all these conjectures are true (preprints).** The Extended Permanence Conjecture, and with it the Extended Persistence Conjecture: M. Mislan (17 October 2026, doi:10.5281/zenodo.23442568), Theorem 2.2, and, with a second proof, T. Correia (13 December 2026, doi:10.5281/zenodo.25154257), Theorem 1 and Proposition 6.1. Weakly reversible networks with constant rates: two manuscripts without named human authors of 25 September 2026 (doi:10.83295/uqxj-jw3d) and 5 October 2026 (doi:10.83295/22ah-eh9h). None of them is refereed; automated assistance is disclosed by the authors. The complete proofs were checked twice, independently, by this project. See the sheets N199–N202. The rest of this entry describes the state before these checks.

**Status before:**
- **Extended Permanence Conjecture** (endotactic networks, time-varying rates): **open**. Partial cases are known: two species, strongly endotactic networks, and first-order networks.
- **Persistence/permanence for weakly reversible networks:** proofs proposed in 2026 (a machine-generated preprint, and Craciun's revised Global Attractor Conjecture paper). These "still await validation by the mathematical community" (Feliu, October 2026).

## Origin
G. Craciun, F. Nazarov, C. Pantea, *Persistence and permanence of mass-action and power-law dynamical systems*, SIAM J. Appl. Math. 73 (2013). arXiv:1010.3050.
- Introduction:
  > "In the context of biochemical networks we formulate the following conjecture: **Persistence Conjecture.** Any weakly reversible mass-action system is persistent."
  >
  > "A version of this conjecture was first mentioned in [Feinberg] ... we conjecture that even more is true: no positive trajectory has an \(\omega\)-limit point on the boundary."
- §4:
  > "We conjecture that the same results are true for any number of species: **Extended Persistence Conjecture.** Any endotactic \(\kappa\)-variable mass-action system is persistent. **Extended Permanence Conjecture.** Any endotactic \(\kappa\)-variable mass-action system is permanent."

## Citing works (attribution, verbatim)
- M. Gopalkrishnan, E. Miller, A. Shiu, *A geometric approach to the Global Attractor Conjecture*, SIAM J. Appl. Dyn. Syst. 13 (2014). arXiv:1305.5303, Introduction:
  > "This connection was anticipated to a certain extent by the ``extended permanence conjecture'' (Conjecture [conj:ext_permanence]) of Craciun, Nazarov, and Pantea, which implies the Global Attractor Conjecture [CNP]. Their conjecture captures the intuitively appealing idea that if a reaction network ``points inwards'', in the sense of being endotactic, then the corresponding dynamics in concentration space must also roughly ``point inwards'', in the sense of being permanent."

  Their Conjecture reads: "[Extended permanence conjecture] Every endotactic reaction network is permanent."
- C. Xu, *First order endotactic reaction networks*, arXiv:2409.01598 (2024/2026):
  > "Craciun, Nazarov, and Pantea introduced a concept for reaction graphs, called ``endotacticity'' [CNP13] ...; they proposed a *permanence conjecture* (The permanence conjecture states that every endotactic mass-action system is permanent)".
  >
  > "To close the permanence conjecture, it suffices to study nonlinear endotactic but not strongly endotactic mass-action systems of more than two-species."
- E. Feliu, *Persistence of bounded trajectories in positively transverse reaction networks*, arXiv:2610.11679 (October 2026):
  > "...the *persistence conjecture* [CNP],[Feinberg 1987, Rem. 6.1.E], the *boundedness conjecture* [Anderson 2011] and the (extended) *permanence conjecture* [CNP]."
  >
  > "...the recently proposed proof of the GAC by Craciun [arXiv:1501.02860v3] or the AI-generated proofs of the persistence and permanence conjectures [two October 2026 preprints: "Boundedness and persistence of weakly reversible mass-action systems"; "Uniform permanence in weakly reversible mass-action systems"], all of which still await validation by the mathematical community. Nor would [our theorem] follow from the extended permanence conjecture [CNP], which concerns endotactic networks."
- B. Boros, J. Hofbauer, *Permanence of weakly reversible mass-action systems with a single linkage class*, SIAM J. Appl. Dyn. Syst. 19 (2020). arXiv:1903.03071:
  > "The Permanence Conjecture states that all weakly reversible mass-action systems with bounded kinetics are permanent in each positive stoichiometric class. In [GMS 2013] and [GMS 2014], the conjecture is proven in the single linkage class case ... In this paper, we give a more concise proof of the single linkage class case of the conjecture."

## Restatement
A reaction network is a finite directed graph on complexes \(y\in\mathbb Z_{\ge0}^n\). The \(\kappa\)-variable mass-action dynamics is
\[
\dot x=\sum_{y\to y'}\kappa_{y\to y'}(t)\,x^{y}\,(y'-y),
\qquad \kappa_{y\to y'}(t)\in[\varepsilon,1/\varepsilon].
\]
- *Endotactic* means: for every direction \(w\) not orthogonal to the stoichiometric subspace, the reactions whose source is \(w\)-maximal among sources point "inward" (\(w\cdot(y'-y)<0\)). Weakly reversible networks are endotactic.
- *Persistent* means \(\liminf_t x_i(t)>0\) for every positive trajectory.
- *Permanent* means there is a compact set in the interior of each positive stoichiometric class that absorbs all positive trajectories.

The conjectures:
- **Persistence (CNP / Feinberg):** weakly reversible implies persistent.
- **Extended Permanence (CNP):** endotactic plus \(\kappa\)-variable implies permanent. This implies the Global Attractor Conjecture.

## Known
- **CNP 2013:** two species (endotactic, \(\kappa\)-variable: permanent); Global Attractor Conjecture for three species.
- **Pantea 2012:** Global Attractor Conjecture for stoichiometric dimension 3.
- **Anderson 2011:** single linkage class (boundedness, Global Attractor Conjecture).
- **Gopalkrishnan–Miller–Shiu 2014:** strongly endotactic implies permanent (any dimension), including the weakly reversible single-linkage-class case (Theorem 1.3).
- **Boros–Hofbauer 2020:** a shorter proof of the single-linkage-class case.
- **Xu 2024/26:** first-order endotactic networks.
- **Feliu 2026:** positively transverse networks have no boundary \(\omega\)-limit points of bounded trajectories.
- **Craciun:** *Toric differential inclusions and a proof of the Global Attractor Conjecture*, arXiv:1501.02860 (v3, 2026). Unrefereed as of Feliu's paper.
- **Unverified claim on the extended conjecture itself:** S. Shimizu, *Permanence of finite endotactic mass-action systems with uniformly bounded measurable rates*, Zenodo, doi:10.5281/zenodo.23252813 (11 October 2026). It is an AI-assisted, source-only deposit claiming a common compact absorbing set in each positive stoichiometric class for finite endotactic networks with bounded measurable rates. The claim is "conditional on the credited affine-minimum geometry and classwise absorption inputs", which are taken from the October 2026 machine-generated preprints. The record states that it does not claim "external human expert peer review, formal verification, general-problem resolution". Treat it as unverified.
- **A second unverified deposit:** M. Mislan, *Endotactic permanence and quantitative recovery with vanishing reverse rates*, Zenodo, doi:10.5281/zenodo.23442568 (17 October 2026). Abstract:
  > "For a finite ordinary endotactic reaction network, measurable reaction rates in a fixed positive compact box admit a compact convex invariant absorbing set in every positive stoichiometric class."

  Rates confined to a fixed compact box of positive values are the \(\kappa\)-variable setting, so this claims the Extended Permanence Conjecture. The argument "combines the finite affine construction" of the October 2026 machine-generated preprints "with an endotactic witness estimate". There is no peer review. Treat it as unverified, and as not independent of the same machine-generated construction.

## Assessment
- **Precision:** high; these are standard named conjectures.
- **Difficulty:** hard; the area has been open for about 50 years via the Global Attractor Conjecture.
- **Recommendation:** not a target. Verifying the 2026 proposed proofs is the live activity; the Extended Permanence Conjecture in the \(\kappa\)-variable endotactic generality would remain open even if they are correct.
