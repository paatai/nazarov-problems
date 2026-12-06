# NAZAROV72: 72-hour hunt for still-open problems in Fedor Nazarov's papers

Owner: Paata Ivanisvili (analysis). Start: Sat Dec 5, 2026, 8:00 PM PT. Hard deadline: Tue Dec 8, 2026, 8:00 PM PT.

## Goal
1. Find ALL of Fedor Nazarov's papers (arXiv author search incl. variants "F. Nazarov", "Fedor Nazarov", "F. L. Nazarov"; zbMATH author profile; MathSciNet-style lists; Google Scholar; his Kent State page; journal archives; surveys and problem collections). Build CATALOG.md: paper, coauthors, year, and every explicitly stated open problem, question, or conjecture in it (quote the exact statement + location: section/remark/page). Also collect problems attributed to Nazarov in later papers ("a question of Nazarov").
2. VERIFY STILL OPEN (mandatory before any attack). For each candidate, search the later literature up to Dec 2026: arXiv full-text search, Google Scholar "cited by", surveys, MathOverflow, Tao's blog, Kalai's blog, ICM articles. Record in OPEN_STATUS.md each problem's status: SOLVED (with citation), PARTIALLY SOLVED (what remains), STILL OPEN (list the searches done and the most recent paper confirming openness), or UNCLEAR. Do NOT attack anything solved.
3. Pick the most promising STILL OPEN problems (precise, checkable statements where a real attack is plausible in 72h; aim for 4-8 targets, ranked; add second-wave targets as time allows) and attack them with the hard-math-attack method below. Partial results count only if genuinely new, and each must be checked as not already known.

## Method (hard-math-attack)
- One locked note per target (targets/<slug>/NOTE.md): precise statement with citation, known results with exact exponents, case split, forbidden/false routes, every claim tagged proved / conditional / numerical / failed.
- Genuinely independent mechanisms first, no cross-talk on the first pass. Use subagents for roles: constructor, alternate constructor, killer (counterexamples to crucial lemmas), computation (numerics to test lemmas; not proof), literature (novelty and openness checks), auditor.
- Replace "can't prove it" with the smallest concrete missing lemma, and attack that.

## Standards
- Nothing is "proved" until (a) a hostile auditor tries to break it and (b) an independent fresh agent does a blind reconstruction from the original hypotheses only, and both rate it VALID. Record both in the target's AUDIT.md.
- Check every cited theorem's exact hypotheses. Never overclaim.

## Deliverables (in this repo, kept current; commit and push at least every 2 hours)
- CATALOG.md, OPEN_STATUS.md, PROGRESS.md (timestamped log, PT), targets/<slug>/{NOTE.md,AUDIT.md}.
- A browsable problem collection exactly like a Bourgain one: README.md at the repo root with an index table of every OPEN / PARTIALLY SOLVED / UNCLEAR problem (grouped by area; columns: short title, source paper and year, literature status, our-progress status, link to its PDF), plus a separate SOLVED section (citation of the solution, no PDF). problems/<id>-<slug>/problem.tex + committed problem.pdf for each non-solved problem, containing (a) the verbatim statement from Nazarov with exact citation plus a precise restatement, (b) previous results with citations and exact exponents, (c) our progress with labels 'verified (passed hostile audit and blind reconstruction)', 'claimed, audit pending', 'conditional on X', 'gap found', or 'No progress yet.' Keep labels in sync with AUDIT.md. Provide problems.yaml, problems/template.tex and scripts/build.sh that rebuild all PDFs and the index. Build the index early (after cataloguing) and refresh it as results come in.
- For every verified result: a LaTeX paper under paper/<slug>/ (author Paata Ivanisvili) that passes two independent paper audits. At the end: REPORT.md (problems checked, confirmed open, what was proved, what failed) and a combined paper.pdf of the final papers.

## Rules
- The repo is private. Do not contact anyone, post, or submit anywhere.
- No company names in math writing. Author on any paper: Paata Ivanisvili. A final disclosure line may say the work was done with Grok Bot and Cursor agents; never mention Anthropic.
- Git: commit author must be "Paata Ivanishvili <ivanishvili.paata@gmail.com>"; no Co-authored-by trailers. Never write any company email anywhere.
- Work continuously until the deadline; when a run ends early, write STATE.md so a follow-up can resume from the files.
