Curated by Paata Ivanisvili

# Paper audit 2: `paper/bonnesen-counterexample` (N109)

**Object:** `main.tex`, draft 1, 19 pages, md5 0b28e9a02698fd707e4c5ccc960ee24e. First version of this report: 04:30 PT, 22 December 2026.
`AUDIT_paper_1.md` and its folder were not opened.

## Verdict

**ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 11 MINOR.**

Every numbered statement is correct as printed (one harmless domain slip, finding 8), and every proof is complete. All fixes concern wording, credit or one missing sentence. `code_audit2/fixes.diff` contains the exact replacement texts for findings 1 to 10; it applies with `patch -p1`, and the result compiles without warnings (19 pages).

(The remaining sections are being completed.)
