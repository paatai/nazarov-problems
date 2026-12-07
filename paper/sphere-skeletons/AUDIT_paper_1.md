# Paper audit 1 — paper/sphere-skeletons

**Status: IN PROGRESS (first save, 2026-12-07 20:40 UTC).** Auditor 1 of 2 (independent; `AUDIT_paper_2.md` not read).
Version audited: `main.tex` md5 5f52cbdcbf8932a19133e6c3e270a29b (checked), `main.pdf` (21 pp.), `STATUS.md`, `code/`.

## Findings so far (to be completed)
- Build: three pdflatex passes in /tmp clean (no warnings, no undefined references, no over/underfull boxes); 21 pages; committed
  PDF differs from the rebuild only in CreationDate/ModDate and /ID (66 bytes); text identical. Author "Curated by Paata
  Ivanisvili", Creator and Producer empty.
- R1 (draft): the sentence after Theorem 1.7 and Remark 5.3 say that "nondegenerate" cannot be dropped from the second sentence of
  (b) / the last statement of Lemma 5.2. As written ("is a local maximum if |R'|<1 and a saddle if |R'|>1") the statement stays true
  without "nondegenerate"; the blind counterexample refutes only the converse. Fix: state (b) and Lemma 5.2 with "if and only if".
- R2 (draft): Corollary 3.2, proof: Σ must be real-analytic (else Δ is only smooth); "B is a flow box for Y_A" to be reworded.
- R3 (draft): "We expect that Conjecture 3.1 can be proved by computing the first variation of Δ" contradicts the target ledger
  (L11 [failed]; NOTE §5 forbidden route).
