Curated by Paata Ivanisvili

# AUDIT — target `polymer-uniqueness-weak-disorder` (N214; 21–22 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 be4d7404cd2a91c26a6c875bdcd89669 at 23:19 PT, the audited version; md5 7e59cc9c5b36aa5a7e02904bb0e840be with the section "Errata after the audit").

Problem N214: almost sure uniqueness of global solutions of the random Hamilton–Jacobi equation, d ≥ 3, small coupling, Gaussian forcing that is white in time and mollified in space by a bounded kernel of compact support (any sign).

| Claim | Hostile audit A | Blind reconstruction A |
|---|---|---|
| Theorem 1 (0)–(v): one event for all velocities, every fixed realisation; existence, Martin kernels, classification of all positive (also ancient) solutions, uniqueness, almost sure pullback attraction | VALID | VALID |
| Theorem 2: almost sure attraction as t → ∞ for \|Ψ\| ≤ A(1+\|x\|)^σ, β ≤ β₀(d,φ,σ) | VALID | VALID |
| Corollary 3: exactly one one-sided polymer for every end point and velocity | VALID | VALID |
| Corollary 4: the conjecture in Hamilton–Jacobi form | VALID | (translation of Theorems 1, 2) |
| Theorem D (deterministic step) | VALID | reproved inside Theorem 1 |

- **Hostile audit A** (`audit_hostile_A.md`, md5 94245911777b852738c6586e89a84076, 21 December 2026, 23:50 PT; tests in `code_audit_A/`): no error in any proof. Fixes F1–F6, all in the text around the theorems.
- **Blind reconstruction A, level 1** (`blind_reconstruction_A.md`, md5 9c49c0733e5f6ddb45c7cc5acfcf3652, 21 December 2026, 23:50 PT; claims in `blind_statements_A.md`): all claims VALID, complete own proofs, no correction of a statement. Differences of method: negative moments by reverse hypercontractivity instead of Gaussian isoperimetry; factors on half-infinite windows with the velocity of the bridge.
- **Fixes:** F1–F6 are listed in the section "Errata after the audit" of `constructor_A.md`; the sheet uses the corrected wording. F1 withdraws a heuristic remark. F2 adds: attraction in probability as t → ∞ for all data of sublinear growth and φ of any sign follows from Theorem 1(v) by stationarity.

## Is the conjecture of the sheet proved in full?
For Gaussian forcing that is white in time and of finite range in space, and small coupling: yes, in every reading that is not disproved (almost sure attraction as t → ∞ for *all* sublinear data is false, item (D) of the sheet, for φ ≥ 0). For "a space-time stationary random potential", as the sheet and the source say: no; forcing that is correlated in time or not Gaussian is open. Recorded as **partial**, as for the companion problem N215, with a headline that says what is proved in full.

## What is known, what is new
Known: existence for each fixed velocity (Kifer 1997 for b = 0; Li 2026); on Z^d for b = 0 and small coupling attraction in probability and uniqueness of time-stationary solutions (Navarro Lameda 2020; Hurth–Khanin–Navarro Lameda 2026); invariant laws with bounded second moments (Chen 2026; Joseph–Khoshnevisan–Kim–Mueller 2026); d = 1 by other methods; the ingredients (factorization, hypercontractivity, concentration, Widder's representation). New as far as we can tell: Theorem 1 (ii)–(v), Theorem 2, Corollary 3.

## Open
Other forcings; larger coupling for a fixed realisation; the lattice with b ≠ 0.

**Not checked yet, not recorded:** `constructor_A2.md` (md5 4af7a80ea285b92c0f114df952868405; claims for φ ≥ 0 the whole L² region, with one β for all σ < 1) and `constructor_A3.md` (md5 1fd373a2508a717f1d87fad0b6ae8c42 at 23:58 PT; claims every β below the end point of the weak disorder phase). The two checks above concern `constructor_A.md` only.

## Verdict
**VERIFIED** (both checks positive). Recorded on the sheet N214 (22 December 2026, 00:01 PT; status partial). The complete proofs of the earlier results on the sheet, (A)–(D), are in `targets/global-solutions-she/`.
