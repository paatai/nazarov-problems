# AUDIT — lin-boundary-uniqueness (N100, P132-Q2: Lin's boundary uniqueness conjecture in Lipschitz domains)

## Continuation run, 2026-12-20 — constructor A (`constructor_A.md`, commit 222ef0a2, md5 f6ae46c63bd4a1102525264971484124)

Notation:
- τ₀ = τ₀(d) is the constant of Tolsa's local theorem (CPAM 76 (2023), arXiv:2004.10721, Theorem 1.1).
- K_τ is the relatively closed set of boundary points near which ∂Ω is not a Lipschitz graph of slope ≤ τ in any
  orthonormal frame.

Claims:
- R1, Theorem 2.1 (localization): if σ(E ∖ K_{τ₀}) > 0, then h ≡ 0. Hence Lin's conjecture holds on U whenever
  σ(U ∩ K_{τ₀}) = 0.
- R2, Lemma 2.2 (flatness at density points): a uniform one-sided normal condition
  (y − z)·ν(y) ≥ −|y − z| η(|y − z|) on a Borel set A, with η(0+) = 0, gives σ(A ∩ K_τ) = 0 for every τ > 0.
- R3, Corollary 2.3: σ(U ∩ K_τ) = 0, hence the conjecture holds on U, when near U the boundary is
  - (a) C¹ off a relatively closed null set;
  - (b) quasiconvex in the sense of Zhu–Zhuge;
  - (c) in the class of N099 Theorem G;
  - (d) a difference of convex graphs plus a C¹ graph;
  - (e) a finite max or min of C¹ graphs.
- R5, Remark 2.5: a flat piece of ∂Ω ∩ U meeting E in positive measure forces h ≡ 0, without Tolsa's theorem.
- Remark 2.6: divergence-form operators, modulo Gallegos 2023.
- The candidate route through N099 (R4) is correct but not needed.

### Hostile audit A (`audit_hostile_A.md`, md5 b4d315417a55c2a8d4e0748619d4ef5b)

Verdicts:
- R1 VALID.
- R2 VALID WITH FIXES. F1: write out the tilt argument of Step 3.
- R3(a), (c), (d), (e) VALID.
- R3(b) VALID WITH FIXES. F2: derive the one-sided condition from Zhu–Zhuge, Definition 1.1 (their inequality (3.16)).
- R5 VALID for flat faces. F3: the §4.1 table must read "polyhedral (flat faces)", not "real-analytic faces".
- Remark 2.6 VALID, modulo Gallegos.

Novelty:
- The localization is new as an explicit statement for Lin's conjecture. It is a few-line consequence of the local form
  of Tolsa's theorem. The same density-point mechanism is known for heat-equation observability:
  - Apraiz–Escauriaza–Wang–Zhang, JEMS 16 (2014), Remark 11;
  - Chen–Liu–Liu, arXiv:2608.21039, corollary `cor:almost-everywhere-C11`.
- The open-set case of Lemma 2.2 is classical: approximate convexity (Ngai–Luc–Théra 2000; Daniilidis–Georgiev 2004)
  and strict differentiability (Zajíček 2008, Prop. 3.4).
- Known sub-cases:
  - convex polyhedra (Adolfsson–Escauriaza–Kenig 1995);
  - quasiconvex domains (Cai 2025, Cor. 1.5, by another route);
  - bounded domains that are semiconvex, or maxima of C¹ graphs: these are quasiconvex, so Cai covers them.
- Not found anywhere for Lin's conjecture:
  - non-convex Lipschitz polyhedra;
  - piecewise C¹ domains with reflex edges;
  - exteriors of convex bodies;
  - DC graphs;
  - minima of C¹ graphs.

### Blind reconstruction A (`blind_reconstruction_A.md`, md5 9081834680404b700b425c526d19b13f)

Level 1: hypotheses and conclusions only. Written without opening the constructor's file or the audit.
- S1 (= R1) VALID.
- S2 (= R2) VALID.
- S3 (= R3(a), (b), (d), (e)) VALID in all four cases.
- S4 (= R5) VALID.

The proofs are independent. Tolsa's theorem is applied to a bounded cylinder domain around a flat density point. The
reading "non-tangential limit 0 σ-a.e. on U" is reduced to continuous vanishing for bounded h (Dahlberg; Hunt–Wheeden).
The blind also notes that the quasiconvex case is Cai's published theorem (abstract of arXiv:2405.05044).

## Coordinator's verdict (2026-12-20, 21:02 PT)

**Both checks passed** for R1, R2, R3(a), (b), (d), (e) and R5, with the fixes F1–F3. Each fix is minor and fully
specified.
- R3(c) (the class of N099 Theorem G) and Remark 2.6 passed the hostile audit only. They are not recorded on the sheet.
- **N100: red → half (partial progress, modest).** The honest description: an observation derived from Tolsa's local
  theorem ("Tolsa's theorem is local, and a.e. flatness suffices").
- Credit, on the sheet:
  - Apraiz–Escauriaza–Wang–Zhang and Chen–Liu–Liu for the mechanism;
  - Ngai–Luc–Théra, Daniilidis–Georgiev and Zajíček for the open-set case of Lemma 2.2;
  - Adolfsson–Escauriaza–Kenig, Tolsa and Cai for the known sub-cases.
- New classes, as far as we can tell:
  - non-convex Lipschitz polyhedra;
  - piecewise C¹ domains with reflex edges;
  - exteriors of convex bodies;
  - differences of convex graphs;
  - minima of C¹ graphs.
- What remains: by R1, a counterexample needs E ⊂ K_{τ₀} up to a null set, so σ(U ∩ K_{τ₀}) > 0. The literature
  status stays PARTIALLY SOLVED: general Lipschitz domains with d ≥ 3 remain open.

Recorded in:
- the N100 sheet (Our progress, with the Grok Build sentence and this audit record);
- `problems.yaml` (our_status, progress: partial, target);
- `README.md` and `OPEN_STATUS.md`.
