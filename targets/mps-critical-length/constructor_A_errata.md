Curated by Paata Ivanisvili

# Errata to constructor_A.md (md5 5a90e1890826f518d6e17c2c7e096356)

The file itself is frozen for the audit. Corrections:

1. **Times in the header are wrong.** "Main theorem complete 02:05 PT, this report 02:40 PT" was typed by hand and is too late. By the terminal
   log: idea (window of positive type) about 01:25 PT, numerical check of the dual function 01:33–01:34 PT, report written 01:37–01:41 PT, on
   22 December 2026.
2. **A longer version existed for 27 seconds.** From 01:45:04 to 01:45:31 PT the file contained an additional Theorem 2 (md5 ffdd733c…). That
   material is now in constructor_A2.md and is not part of the audited text.

3. The recorder's errata after the audit (F1-F7 and the remarks on constructor_A2.md) stand at the end of constructor_A.md; I agree with them.
   For constructor_A2.md in particular: "at most d pairs" in the proof of (2.7); the constant called C_R in (2.7) is not the C_R of
   Proposition 6; and in Proposition 6 the factor 1/2 can be 2/pi (apply the argument to e^{-iθ}a_j and average over θ:
   (2π)^{-1}∫|Re(e^{-iθ}a_j)|dθ = (2/π)|a_j|).
   For F7 (no separation, absolute constant times L) I checked this route: symmetrization reduces to v_j = Re(e^{-iθ}a_j) >= 0; group the
   frequencies (scaled to length 1) into cells of length 1/20, use one representative per cell in the dual of constructor_A.md with a
   window whose transform is >= 0 everywhere and >= c on [-1/20, 1/20], and note that the index of a cell is at most the rank of each of its
   points. The L² bounds hold for 1/20-separated representatives with an absolute constant.

No correction of a statement or proof in constructor_A.md itself by me so far.
