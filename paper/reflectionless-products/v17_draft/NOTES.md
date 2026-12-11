# Paper version 17 draft (nineteenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

## Files and checksums
- Base: `paper/reflectionless-products/main.tex` (version 16 FINAL), md5 b28c06d7b543bbd1530a3aa6708d6e8d (unchanged; `main.tex`, `main.pdf`, `STATUS.md` not touched).
- `v17_draft/main.tex`: md5 59549777220570dfa8596817a09eb71b
- `v17_draft/main.pdf`: md5 03c5539de176d02e9e79b1ab04f5ac99, 154 pages (version 16: 152 pages).
- Build: fresh `/tmp/v17final.*`, four pdflatex passes, `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`.
  0 errors, 0 warnings, no undefined references, no '??' in the text, no overfull/underfull boxes. Page 1 identical in text to version 16 (abstract unchanged).
- Sources: `targets/reflectionless-products/constructor_S.md`, `audit_hostile_S.md`, `blind_reconstruction_S.md`, `blind_statements_S.md`, `AUDIT.md` (coordinator's verdict, nineteenth pass: VERIFIED).

## Changes
1. Section 23 (`sec:growth`): intro now says "eighteenth and nineteenth passes". New subsection `subsec:halfgrowth`:
   - `lem:logeq` (Steps 1–2 of the proof of thm:powergrowth for β ≤ κ ≤ 1+β/2; hostile fix F-a).
   - `thm:halfgrowth` (the half-line growth conjecture): ν ≠ 0 k-reflectionless on [0,∞); (i) N = o(R^{1+β/2}) ⇒ single atom; (ii) N = O(R^{1+β/2}) and not a single atom ⇒ cR^{1+β/2} ≤ N ≤ CR^{1+β/2} for large R; dichotomy N ≍ R^{1+β/2} or limsup N/R^{1+β/2} = ∞.
   - Proof (constructor S with hostile fixes): reduction (ii) ⇒ (i), translation, Theorem K gives Φ = ∞; signs of 𝒢; nonnegativity of the window energy at κ = 1+β/2 (lem:kernelG, lem:symbol(b),(d), Step 5); new left-cut window inequality `eq:leftcut` (fix F-d: labelled as new); outer term `eq:outer` with measurable Y_T and existence of T_n (fix F-c); choice T_1 = s − 1/2 (fix F-b); conclusion.
   - Scope paragraph after the theorem (consistency with t_+^{β/2}dt, Theorem J translate, Theorem X, Theorem L, Prop. G; failure of Step 2 for κ > 1+β/2).
   - `rem:blindS` (marked †): the blind's translation route (c_1(a) → −∞, window identity without left cut), and the need for ν ≠ 0.
   - rem:logenergy(b): one sentence added (both open cases settled by thm:halfgrowth).
2. Section 24 (`sec:open`): intro sentence updated; Problem prob:growth heading "answered"; Conjecture conj:growth heading "[Proved; Theorem thm:halfgrowth]"; text after it: proved, exponent sharp, stronger question answered when N = O(R^{1+β/2}); open: stronger question when limsup = ∞, index 1+β, which measures have growth ≍ R^{1+β/2} beyond the examples, explicit full description.
3. §1: results paragraph of Section 23 (one sentence replaced); Scope (seventeenth version sentence; parenthetical on growth; "growth conjecture, now proved"); Verification §1.13: "nineteen passes", "tenth to nineteenth passes", new paragraph "Results added in version 17" (hostile S: valid with fixes, presentational; blind S, level 1, packet: paper v16, constructor_R, blind_reconstruction_R, blind_statements_S and role description; both statements proved with the correction ν ≠ 0); Markers "versions 4 to 17"; Organization sentence for Section 23.
4. Abstract, title, author line, pdfauthor, acknowledgment sentence, bibliography: unchanged. No new references, no new URLs.

## New labels
`subsec:halfgrowth`, `lem:logeq`, `thm:halfgrowth`, `eq:leftcut`, `eq:outer`, `rem:blindS`.

## Markers
- `thm:halfgrowth`, `lem:logeq` (for κ = 1+β/2): unmarked (confirmed by both checks of the nineteenth pass).
- `rem:blindS`: † (describes the blind reconstruction's route; checked by that reconstruction only).
- Audit's quadrature of the symbol: mentioned with [numerical] in §1.13.
