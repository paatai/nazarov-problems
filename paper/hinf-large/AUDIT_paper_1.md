# AUDIT_paper_1 — paper/hinf-large (problem N140)

STATUS: IN PROGRESS (paper auditor 1, started 2026-12-08 02:05 UTC). Verdict pending.

Audited: `paper/hinf-large/main.tex` (680 lines) / `main.pdf` and `STATUS.md`, against the verified scope in
`targets/hinf-large/AUDIT.md` (coordinator's verdict) and the underlying `NOTE.md`, `constructor_A.md`, `audit_hostile.md`,
`blind_reconstruction.md`. `AUDIT_paper_2.md` not read.

## Working notes (to be consolidated)

- Hygiene (done): md5 main.tex 27a3b64e…c326 (680 lines), main.pdf 4edc9258…f9f — both match STATUS.md. Three pdflatex
  passes in /tmp/audit1_hinf: no warnings, no undefined refs, no over/underfull boxes; 15 pp.; PDF Author = "Curated by Paata
  Ivanisvili", Creator/Producer empty; title-page author line correct, no address/email; acknowledgment verbatim; no company
  names elsewhere (tex, pdf text, STATUS.md, code/). `code/constants.py` reruns identically (diff = 0).
- Proofs §2–§5 checked line by line: Lemmas 2.1–2.2, 3.1–3.2, 4.2–4.9, Theorem 4.1, Theorem 5.1 all correct with constants.
  Real-part form proved (Thm 4.1, Lemma 4.9, Thm 5.1, proof of Thms 1.2/1.4).
- SLIP 1: Prop 1.7(b) proof "(for n=1 it is obvious)": for n=1, α_1 = π, ψ_1 = −√2, ‖ψ_1‖_2 = √2 > 1, so (B_R) FAILS. Need n ≥ 2.
- SLIP 2: after (4.2) "and this is trivial if a_j b_j = 0": false when a_j = 0 < b_j (ε̄_j is then arbitrary, sign of
  ε̄_j Re⟨F_λ,ψ_j⟩ uncontrolled). Harmless for the theorem (its conclusion is trivial for such j).
- SLIP 3: Remark 6.2 "ψ̂(n) = ⟨z^n,ψ⟩": should be conj(ψ̂(n)).
- Cor 1.5: needs J countable (for uncountable J "large" is vacuous and ψ_j = 0 for all but countably many j).

