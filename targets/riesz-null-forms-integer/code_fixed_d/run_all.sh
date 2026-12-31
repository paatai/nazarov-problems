# Curated by Paata Ivanisvili
# Verification of the 17 forms of constructor_P1_fixed_d.md (needs python3 with python-flint; 8 processes; about 25 minutes in total)
while read f R J; do echo "== $f"; python3 verify_fd.py f$f.json $R 8 $J || exit 1; done <<LIST
16_300 1100 38
17_180 700 38
18_124 480 38
19_104 420 38
20_90 400 38
21_82 400 38
22_77 400 38
23_73 400 38
24_70 400 38
25_68 400 38
26_66 400 38
27_65 400 38
28_65 400 44
29_64 400 38
30_64 400 44
31_64 400 44
32_64 400 50
LIST
