Curated by Paata Ivanisvili

# Certificates for n = 14, ..., 40 (compressed with xz; the programs read them directly)

| file | content |
|---|---|
| `n<n>_certs.jsonl.xz` | one line per parameter box ("leaf"): type `sdp` (multipliers that exclude the box), `empty` (no solution by the range conditions) or `ball` (box around the ball) |
| `n<n>_pre.jsonl.xz` | auxiliary certificates: proved upper bounds of <(1/h_K - iota)^2> on larger boxes, used by some leaves (n = 23-36) |
| `n<n>_state.json.xz` | only the entry `root` is used: the rectangle of the parameters (C,s) that has to be covered |

All numbers are decimal strings and are read as exact rational numbers. Meaning of the fields: `../../n014_n064/PROOF_n14_n64.pdf`, Appendix A. How to check: `../../n014_n064/README.md`.
