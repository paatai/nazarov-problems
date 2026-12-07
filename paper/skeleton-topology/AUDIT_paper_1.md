# Paper audit 1 — paper/skeleton-topology

Auditor: PAPER AUDITOR 1 (independent; `AUDIT_paper_2.md` not read).
Audited version: `main.tex` md5 11120c1960adbe76502c982479e2b253 (971 lines), `main.pdf` md5 f76aa724740349c7c589cdb956309b3a (25 pp.).

**Status: IN PROGRESS** (started 2026-12-07 06:06 UTC).

## Summary
(to be written)

## FINAL VERDICT
(pending)

## Detailed checks
(in progress — running notes, to be consolidated)

- §2–§3 (Theorem 1.4(a)–(d), Lemmas 2.3, 3.1, 3.2): read line by line; correct.
- Proposition 3.3 (paper's proof, l. 350–354): correct; see comparison below. Small imprecision l. 353 ("every edge
  of K at m lies in Ω̄" is false for the edge e_s if the leaf is m_in; the conclusion deg(m) = deg_H(m) holds because
  every ascending separatrix starting at m ∈ Ω lies in Ω).
- §4: Lemmas 4.1, 4.2 correct. Remark 4.3: gap for Γ₀ with isolated vertices (no union of closed edges is equivalent to
  such a Γ₀, so the hypothesis holds vacuously while the conclusion is not established).
- §5: correct in substance. Precision points: (i) X_g denotes both the set ⋃ closures of basins (l. 124, 128, 382, 385,
  391, 408, 415, 456, 465, 471, 473) and the field −∇U_g (l. 385, 408–410, 423, 426, 433, 439, 445, 447);
  (ii) l. 442 mentions a constant ν₂ that is never used; (iii) Lemma 5.2(c) (l. 461) applies (5.1) along the arc of
  δ_j(s) up to y_{s,j}, which leaves N' (dist(y_{s,j}, X_g) > 3η > 2η) — (5.1) was stated on N'; (iv) l. 498/500:
  "|p_∞| > R" does not guarantee that p_∞ lies on the face containing ∞ if some λ_l (l ≥ 1) leaves D(0,R).
- §6.1–6.4: Lemmas 6.1, 6.2, Propositions 6.3, 6.4 recomputed; correct.
- §6.3: Propositions 6.5, 6.6 recomputed (bracket 0.07941 − 0.01597 resp. 0.18646 − 0.00589; w(e) ≤ 1 − π resp.
  w(e) ≈ −1.6259); correct. φ in Proposition 6.6 is defined by a series converging only for β < π√3/2, so "strictly
  concave on [0, ∞)" (l. 631) should read "on [0, b₀]". Lemma 6.7 needs "p_j pairwise incongruent mod Λ" for simple
  zeros (holds for ±p).

## Derivations for STATUS items 1, 3, 4 (done before reading the paper's proofs)

Order of work: I read the definitions (§1.2, Definition 7.1), the preliminaries of §2 and the proof of Theorem 1.4(a)
(lines 1–310), and only the *statements* of Proposition 3.3 (l. 346–348), Lemma 7.2 (l. 696–704), Proposition 7.4
(l. 745–752), Corollary 7.5 (l. 760–766) and Proposition 7.6 (l. 776–778). The derivations below were written before
reading lines 311–355 and 706–797.

Standing notation: f ∈ 𝒫₁, s a loop saddle at a₀, J = δ₁ ∪ δ₂ ∪ {s, a₀}, Ω the bounded component of ℂ∖J.

### D1 (item 1, Proposition 3.3 = Theorem 1.8(a))

*Step 0 (invariance).* J is a union of two gradient curves, a saddle and a zero, so a gradient curve that meets Ω stays
in Ω on its whole interval of existence; its α- and ω-limits lie in Ω̄.

*Step 1 (J ∩ K = {s}).* The δⱼ are descending separatrices; they contain no critical point and are disjoint from every
ascending separatrix (equality would be a saddle–saddle connection, excluded in 𝒫₀). a₀ is a zero, not in K.

*Step 2 (the half edge).* Near s, J is the unstable manifold δ₁ ∪ {s} ∪ δ₂ (a smooth arc), and the stable manifold
σ₁ ∪ {s} ∪ σ₂ crosses it transversally, so by (P2) exactly one ascending separatrix, σ say, enters Ω. By Step 0 it stays
in Ω backwards in time, and it starts at a local maximum m ∈ Ω̄∖J = Ω (F1). The other one lies in ℂ∖Ω̄.

*Step 3 (the graph G = K ∩ Ω̄).* An edge e_{s'} meets Ω iff s' ∈ Ω (then the whole closed edge lies in Ω by Step 0) or
s' = s (then only σ ∪ {s, m}). Since Ω is bounded, Lemma 3.1 gives finitely many such edges and vertices. So G, with
vertex set (𝓜_f ∩ Ω) ∪ {s}, is a finite plane multigraph in which s has degree 1. For a vertex v ∈ Ω every ascending
separatrix starting at v stays in Ω and ends at a saddle of Ω or at s, so deg_G(v) = deg_K(v).

*Step 4 (faces of G).* (i) For a zero b ∈ Ω, B(b) is connected and disjoint from J (J∖{s} ⊂ B(a₀), s lies in no
basin), so B(b) ⊂ Ω; ∂B(b) ⊂ K ∩ Ω̄ = G; hence B(b) is a bounded face of G. (ii) W := B(a₀) ∩ Ω is connected: by
[Iva1, Lemma 2.2] the tails of δ₁, δ₂ in a small disk D(a₀,δ) are two cross-cut halves meeting only at a₀, so
D(a₀,δ) ∩ Ω is connected and contained in W, and every point of W flows inside Ω into it. (iii) E := (ℂ∖Ω̄) ∪ (J∖{s}) ∪ W
is open (each y ∈ J∖{s} has a disk neighbourhood in B(a₀) whose part in Ω lies in W), connected, disjoint from G, and
∂E ⊂ G (ℂ∖E = G ∪ ⋃_{b∈Ω} B(b), and the B(b) are open). So E is the unbounded face. Since ℂ∖G = E ⊔ ⨆_{b∈Ω} B(b), the
faces of G are exactly E and the basins of the zeros in Ω.

*Step 5 (conclusion).* By (P4) a finite plane multigraph has a cycle iff it has at least two faces (⇐: (P4); ⇒: the
interior of a cycle is not contained in the nowhere dense set G, and the points of it off G lie in a bounded face).
Hence Ω contains a zero ⇔ G has a cycle. Cycles of G avoid s (degree 1), so they are the cycles of K contained in Ω̄.
If Ω contains no zero, G is a finite forest; the tree containing s has a leaf v ≠ s; v ∈ Ω and deg_K(v) = deg_G(v) = 1.
The last sentence of Proposition 3.3 follows with Theorem 1.4(c).

*Verdict (my derivation):* the statement holds; the only inputs are Lemma 3.1, (F1), (P2), (P4), [Iva1, Lemma 2.2]
and Theorem 1.4(a). → see the comparison below for the verdict on the paper's proof.

### D2 (item 3, Proposition 7.4 and Corollary 7.5)

*Identity.* For real C² V and holomorphic q, ⟨q, ∇V⟩ = Re(q · conj(∇V)) = Re(q · 2∂_zV) = Re(qG). If ΔV = −2 then
∂_{z̄}G = ½ΔV = −1 and ΔΠ_q = 4 Re ∂_z(q ∂_{z̄}G) = −4 Re q′. For V = U, G = L − z̄ = 1/(z−a₀) + h, h smooth near a₀.

*Boundary values.* On δⱼ, ∇U is tangent to δⱼ and points away from a₀, so ∇U(y) = −|∇U(y)| v(y) and
Π_q(y) = −|∇U(y)|⟨q(y), v(y)⟩ ≥ 0 by (2); Π_q(s) = 0. Π_q is continuous on Ω̄∖{a₀} and superharmonic in Ω by (1).

*Case q(a₀) ≠ 0.* Π_q = ⟨q(a₀), e⟩/|z−a₀| + O(1) with e = (z−a₀)/|z−a₀|. The directions e of points of Ω near a₀ tend
to Ā (Lemma 7.2(a)), and ⟨q(a₀), ·⟩ ≥ c > 0 near the compact set Ā by (3); so Π_q → +∞ at a₀. Then
{Π_q ≤ −ε} ∩ Ω̄ is a compact subset of Ω, so a negative infimum would be an interior minimum; the strong minimum
principle gives Π_q > 0 in Ω (Π_q is not constant).

*Case q(a₀) = 0.* qG = q/(z−a₀) + qh extends continuously to a₀ with value q′(a₀), and Re q′(a₀) ≥ 0 by (1) and
continuity. So min_{Ω̄} Π_q ≥ 0 unless attained inside; in all cases Π_q ≥ 0 in Ω, and either Π_q > 0 in Ω or Π_q ≡ 0.

*Contradiction.* Ω contains a critical point p of U (Proposition 3.3 / Lemma 7.2(d)), and Π_q(p) = 0. So Π_q ≡ 0, which
is impossible in the first case; in the second case Re q′ ≡ 0, so q(z) = iβ(z − a₀) with β ≠ 0 (q ≢ 0). Then ∇U is radial
about a₀ on Ω̄∖{a₀}, so δ₁ and δ₂ are radial segments from a₀, both ending at s, hence both equal to [a₀, s]: impossible.

*Corollary 7.5.* (a) q = z − c: Re q′ = 1, q(a₀) = a₀ − c satisfies (3), and (d/dt)|γ − c|² = 2⟨γ − c, γ′⟩ with γ′ a positive
multiple of v, so "|z−c| nonincreasing along δⱼ towards a₀" ⇔ (2) on δⱼ. (b) q ≡ d likewise.

*Verdict (my derivation):* the statement holds; inputs: Lemma 7.2(a),(b) (sector of directions, smoothness up to J∖{a₀}),
Proposition 3.3 (critical point in Ω), the strong minimum principle.

### D3 (item 4, Proposition 7.6 and Theorem 1.8(c))

*Set-up.* W := V − V(p) + ½|z − p|² is harmonic in D, W(p) = 0, ∇W(p) = 0, W → −∞ at a₀ (so W ≢ 0), W ∈ C¹(D̄∖{a₀}),
and on ∂D∖{a₀}: ∂_nW = ∂_nV + ⟨y − p, n(y)⟩ = ⟨y − p, n(y)⟩. Assume, for contradiction, ⟨y − p, n(y)⟩ ≥ 0 on ∂D∖{a₀}.

*Step 1 (local picture at p).* W = Re h, h(z) = c(z−p)^k(1 + O(z−p)), c ≠ 0, k ≥ 2; so near p, {W > 0} and {W < 0}
consist of k ≥ 2 sectors each, alternating.

*Step 2 (negative nodal domains reach a₀; Hopf).* Let N be a component of {W < 0} with a₀ ∉ N̄. min_{N̄} W < 0 is
attained at some y. Not in N (W nonconstant), not on ∂N ∩ D (W = 0 there), so y ∈ ∂D∖{a₀}; for small r, D ∩ B(y, r) is
connected, has W < 0 and meets N, so it lies in N and W > W(y) there. Hopf's lemma [GT, Lemma 3.4] (interior ball:
∂D∖{a₀} is C^∞) gives ∂_nW(y) < 0, contradicting ∂_nW ≥ 0.

*Step 3 (only one negative nodal domain).* For small ε, D ∩ D(a₀, ε) is connected (class 𝒟) and W < 0 on it, so it
lies in one component N₀ of {W < 0}; by Step 2 every component of {W < 0} meets it, so {W < 0} = N₀ is connected.

*Step 4 (contradiction).* Two distinct negative sectors at p lie in N₀; joining short rays from p in them by an arc in N₀
(cut at the last/first hitting points) gives a Jordan curve C ⊂ N₀ ∪ {p} ⊂ D. Both local sides of C at p contain a
positive sector (alternation), so one positive sector lies in int C. Its positive nodal domain P is disjoint from C,
hence P ⊂ int C ⊂ D (ℂ∖D is connected, unbounded and disjoint from C). So P̄ ⊂ D, W = 0 on ∂P and W > 0 in P,
contradicting the maximum principle.

*Consequences.* If D were star-shaped w.r.t. p and ⟨y − p, n(y)⟩ < 0, then y + t(y − p) ∈ D for small t > 0 and y lies on
the segment from p to that point, so y ∈ D: impossible. A convex D is star-shaped w.r.t. every point. For Theorem 1.8(c):
Lemma 7.2 puts (Ω, a₀) in 𝒟 with V = U (∂Ω∖{a₀} = δ₁ ∪ {s} ∪ δ₂ is the C^∞ unstable manifold; ∂_nU = 0 since ∇U is
tangent to δⱼ and vanishes at s); Ω contains a critical point (Proposition 3.3), so Ω is not star-shaped w.r.t. any
critical point and not convex. The distance statement is Corollary 7.5(a) with c = a₀.

Sanity check of the hypotheses: for the disk D of radius 1/√2 with a₀ = 1/√2 one has V = log|z − a₀| − |z|²/2 exactly
(on |z| = |a₀| = R, ∂_r log|z − a₀| = 1/(2R) = R), and its only critical point in D̄ is −a₀ ∈ ∂D: consistent with
Proposition 7.6 (no interior critical point for a convex pair); the area identity |D| = θ/2 = π/2 is forced.

*Verdict (my derivation):* the statement holds. → comparison below.

## Required changes
(pending)

## Optional suggestions
(pending)
