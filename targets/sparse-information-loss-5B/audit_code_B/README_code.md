Curated by Paata Ivanisvili

How to run: python3 audit_c13.py (writes /tmp/coef_c2.txt); python3 audit_c2_tail.py;
g++ -O2 -march=native -frounding-math -fno-fast-math -ffp-contract=off -pthread -o /tmp/audit_c2 audit_c2.cpp && /tmp/audit_c2; python3 audit_c12_cross.py;
python3 audit_field.py; python3 audit_lemma12.py; python3 audit_char.py; python3 audit_norm_prop2.py. Needed: numpy, mpmath, python-flint.
