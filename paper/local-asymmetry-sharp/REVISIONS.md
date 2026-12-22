Curated by Paata Ivanisvili

# Revisions — paper/local-asymmetry-sharp

The history of version 1 (draft, two audits, merge, third reader) is in `STATUS.md`. This file starts with version 1.1.

## Version 1.1 (22:32 PT, 21 December 2026): status of [KX]

Reason: the proof of Kukavica and Xu, arXiv:2611.33801v1, Theorem 4, was checked independently twice in this project; no gap was found (sheet N097; `catalog/recheck/second_check_N097.md`).
One sentence of `main.tex` differs from version 1. No theorem or proof changed.

1. §1.6 ("Related work and credits"), first paragraph.
   - Old: "An unrefereed preprint of Kukavica and Xu \cite{KX} claims that the factor $\sqrt{\log|x|}$ is necessary there."
   - New: "Kukavica and Xu \cite{KX} (preprint) show that the factor $\sqrt{\log|x|}$ cannot be removed there."

The next sentence ("This does not conflict with our results …") and the bibliography entry [KX] ("preprint, 2026") stay correct.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no over- or underfull boxes, no undefined references. 21 pages, metadata unchanged.
md5: `main.tex` c82d6375421ffbdd0b65290ab0ac7e92, `main.pdf` 9fae0f1f5c3d1b495a899ddb20aae9cd.
