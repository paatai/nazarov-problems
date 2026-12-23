Curated by Paata Ivanisvili

# AUDIT — target `fiid-matching-exponential` (N196: which Cayley graphs have a factor-of-IID perfect matching?)

**Problem.** N196 (catalog ids P061-Q4 and ATT-lyons-nazarov-factor-iid-perfect-matchings): the question of Lyons and Nazarov, and Question 1.5 of Bowen, Kun and Sabok.

**Files** (md5 at the time of the record, 21 December 2026, 23:58 PT)
- `constructor_A.md` 0b7fbf38cfd460911a24cdaed6b90942 (with the section "Errata after the audit"; the checked version was 00080c23993a04b9d6b344d9c56c806e, 22:43 PT)
- `audit_hostile_A.md` 2f6e972b13d37f8dc4f210d6e35d69aa, code in `code_audit_A/`
- `blind_statements_A.md` cb0206a3f43661c5aad968442f82e084
- `blind_reconstruction_A.md` 40a2111a20c763a747ec900a51a9aac2, code in `code_blind_A/`

## Claims
Theorem 1: every hyperfinite p.m.p. graphing whose components are isomorphic to one one-ended, non-bipartite, vertex-transitive graph has a measurable perfect matching (no growth condition). Theorem 2: the same for one-ended graphings with a fractional perfect matching w ≥ c > 0, w(∂S) ≥ 1+c for finite odd sets S, |S| ≥ 3, and odd closed walks of bounded length. Corollaries 3–6: free p.m.p. actions of one-ended amenable groups; every Cayley graph of every one-ended group has an FIID perfect matching; Cay(Γ,S) has one if and only if Γ is not ℤ⋉Δ with |Δ| odd; Aut(G)-equivariant version.

## Verdict (21 December 2026, 23:58 PT): VERIFIED, N196 SOLVED
- **Hostile audit A** (22:45–23:12 PT, 21 December 2026): all claims VALID, Appendix A included. No gap, no change of a proof. Required fixes F1–F3 (numbers of the journal version of Csóka–Lippner; credit for abelian groups; wording of the sheet text): applied in the errata and on the sheet. The audit contains an independent short proof for all groups with two ends and all generating sets (its Section 4), so Corollary 5 does not depend on item (6)(e) of the earlier sheet.
- **Blind reconstruction A** (level 1, statements only; version of 23:53 PT): P1–P6 VALID with own complete proofs, P7 (novelty) supported by a search. The proof has the same architecture (a fractional matching inside the matching polytope that is close to the given matching, then rounding on finite pieces, then iteration), but a different construction: a sparse U-join and exponentially decaying weights instead of the distance to the unmatched set. It also contains its own proof for non-bipartite Cayley graphs of two-ended groups. No correction of a statement was needed.
- **Third reading** by the recorder: both proofs read in full; no error found.

## Known and new
- Known: non-amenable groups (Csóka–Lippner, Theorem 1.1; bipartite: Lyons–Nazarov), bipartite graphs (Bowen–Kun–Sabok, arXiv:2106.01988, Corollary 1.2, Theorem 1.4; preprint, the case used here is re-proved in Appendix A from the published theorem on one-ended spanning trees), abelian groups (Weilacher, Theorem 2), the exceptions ℤ⋉Δ with |Δ| odd, generating sets with an element of even order, the dichotomy for edge cuts.
- New as far as we can tell: Theorems 1 and 2 and everything on non-bipartite Cayley graphs of non-abelian amenable groups.
- Black boxes: Csóka–Lippner, Theorem 1.1; Edmonds' matching polytope theorem; Ornstein–Weiss (only for general free actions); for bipartite graphs Bowen–Kun–Sabok or the spanning tree theorem of Timár and of Conley–Gaboriau–Marks–Tucker-Drob.

## What stays open
Nothing in the question as asked. Related: Borel perfect matchings at every point for one-ended amenable groups in general; graphings without the uniform conditions of Theorem 2; tail bounds; the non-amenable case of Question 5.1 of Kun. Not recorded, because each has passed only one reading: remark O3 of the hostile audit (components that are vertex-transitive but not all isomorphic), and k-factors (remark in Section 10 of the report; a proof is in the draft paper `paper/fiid-perfect-matchings`).

Recorded on the sheet N196 (solved). The earlier partial results stay on the sheet in shortened form (`targets/fiid-matchings`, `targets/fiid-mapping-tori`, `targets/fiid-o2`).
