# STATE (resume point for a follow-up run)

Last updated: 2026-12-05 20:50 PT.

## Where things are
- `data/master_list.json` — 144 distinct works (zbMATH author `nazarov.fedor-l`, arXiv, OpenAlex); arXiv TeX sources in
  `data/src/` (git-ignored; re-download with `python3 scripts/fetch_arxiv_sources.py`), keyword scans in `data/scan/`.
- `catalog/batches/*.json` — 7 cataloguing batches (A–G by area); `catalog/INSTRUCTIONS_catalog.md` — cataloguing protocol.
- `catalog/papers/<Pid>.md` — per-paper extraction of open problems (being written by subagents).
- `catalog/attributed/*.md`, `catalog/ATTRIBUTED_INDEX.md` — problems attributed to Nazarov in later papers (subagent running).
- `catalog/INSTRUCTIONS_openness.md` — protocol for openness checks; results go to `catalog/openness/*.md`.
- `targets/ROLES.md` — attack protocol and role prompts.
- Build scripts: `scripts/build_catalog.py` (CATALOG.md), `scripts/build_open_status.py` (OPEN_STATUS.md),
  `scripts/build_index.py` + `scripts/build.sh` (README index + problem PDFs from `problems.yaml`).

## Phase
Phase 1 (cataloguing) running: subagents for batches A–G and the attributed-problems search were launched at 20:40 PT.

## Next steps
1. As each batch finishes: rebuild CATALOG.md, launch openness checks for that batch (output `catalog/openness/<batch>.md`).
2. Build `problems.yaml` + problem PDFs + README index right after cataloguing.
3. Select 4–8 targets; create `targets/<slug>/NOTE.md`; launch role subagents.

## Git
Commits must be authored "Paata Ivanishvili <ivanishvili.paata@gmail.com>" with no Co-authored-by trailer. The coordinator uses
`/home/ubuntu/bin/nzcommit "msg"` (custom hooks dir `/home/ubuntu/nz-hooks` keeps the secret scanners but skips the co-author hook).
