# STATE (resume point for a follow-up run)

Last updated: 2026-12-05 20:05 PT.

## Where things are
- `data/` — raw paper lists: `data/zbmath_fedor.json` (148 zbMATH docs, author code `nazarov.fedor-l`), `data/arxiv_fedor.json` (104 arXiv entries), archived MSU publication page text (`data/msu_pubpap_*.txt`).
- `CATALOG.md` — paper-by-paper catalogue of explicitly stated open problems (in progress).
- `OPEN_STATUS.md` — openness verification per candidate (not started).
- `targets/<slug>/` — attack notes (not started).
- `problems/`, `problems.yaml`, `scripts/build.sh` — browsable problem collection (not started).

## Phase
Phase 1 (cataloguing) in progress.

## Next steps
1. Merge zbMATH + arXiv + OpenAlex into `data/master_list.json`.
2. Download arXiv sources, keyword-scan, dispatch cataloguing subagents per batch.
