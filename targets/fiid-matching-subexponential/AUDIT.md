Curated by Paata Ivanisvili

# AUDIT — target `fiid-matching-subexponential` (N196, graphs of subexponential growth)

**Files** (md5 at the time of the record, 21 December 2026, 23:58 PT)
- `constructor_A.md` 5983cd97c227564010e4fbc846838a8e (with the section "Errata after the audit"; the checked version was d2108486189dd923310617230281a21e, 21:33 PT)
- `audit_hostile_A.md` d34cd2764a10601843925848227d0181, code in `code_audit_A/`
- `blind_statements_A.md` 85d613e322a3794d8e817bad7ebd4238
- `blind_reconstruction_A.md` 20109ac6530837164daa5d9a2894caff, code in `code_blind_A/`

## Claims
Theorem 1: every p.m.p. graphing whose components are isomorphic to one one-ended, non-bipartite, vertex-transitive graph of subexponential growth has a measurable perfect matching. Corollary 2: every Cayley graph of every one-ended finitely generated group of subexponential growth has an FIID perfect matching.

## Verdict (21 December 2026, 23:58 PT): VERIFIED
- **Hostile audit A** (21 December 2026, final version 23:11 PT): Lemmas 1–5, Theorem 1 and Corollary 2 VALID; required fixes F1–F7 concern references, remarks and the sheet text. F1–F4 are in the errata; F5–F7 are obsolete, because the sheet records the stronger theorem.
- **Blind reconstruction A** (level 1, final version 22:31 PT): Theorem 1 and Corollary 2 VALID with own complete proofs (for bipartite graphs from Bowen–Kun–Sabok, Theorem 1.4).

## Relation to the stronger result
The statement is contained in `targets/fiid-matching-exponential` (no growth condition), because a p.m.p. graphing with components isomorphic to an amenable vertex-transitive graph is hyperfinite. The proof is different and local: by the Gallai–Edmonds theorem two unmatched points can be removed by a change inside a tube of constant width around a path between them. It is mentioned on the sheet N196 as a second proof for subexponential growth.
