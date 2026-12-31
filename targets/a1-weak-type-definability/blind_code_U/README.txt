Curated by Paata Ivanisvili
Check of the second number of N027 (level 2). See section 5L2 of ../n027_def_U_blind_reconstruction.md.
Build:  g++ -O3 -march=native -ffast-math -fno-finite-math-only -o ver ver.cpp ; g++ -O2 -march=native -o lpub2 lpub2.cpp
Check:  for r in "C 21 23" "A 17 21" "A 12 17" "A 6 12" "A 0 6"; do ./ver Z14.bin V14.txt 64 $r 0.008544921875; done     (about 7 minutes, one core)
Value:  python3 mkdat4.py Z14.bin V14.txt d.txt 2.763 0.008544921875 ; ./lpub2 d.txt 1.75 0.0001 128 100                    (about 30 seconds)
Files:  Z14.bin (int n, int 64, n nodes, n*n doubles H(x_i,x_j)), V14.txt (x_i, V_i; only the nodes >= 0.008544921875 are used), ver_log.txt (output),
        solve3.cpp (search for H, not part of the proof), h3.cpp and lpub.cpp (level 1, exploratory).
