#!/bin/bash
# Curated by Paata Ivanisvili : complete rigorous verification for LEVELS_ONLY_E.md, Theorem 1, and (Q4) of SHORT_HULLS_E.md. Needs python3 (python-flint, numpy), g++.
# their/lev3.h (program of the audited text, double precision) is used only to SEARCH; every inequality that counts is checked by lev_up (ilev.hpp).
set -e; cd "$(dirname "$0")"; [ -d tables ] || exit 1; for z in tables/*.gz; do [ -e "$z" ] && gunzip -kf "$z"; done
python3 mktab.py | tail -n 1; F="-O2 -frounding-math"; g++ $F -shared -fPIC -o libilev.so ilib.cpp; g++ $F -shared -fPIC -o libvc.so vc.cpp; g++ $F -o clos clos.cpp
printf '#include "lev3.h"\ndouble lv(int n,const double*L,const double*G,int i){double w[4];lev(n,L,G,w);return w[i];}\nvoid lva(int n,const double*L,const double*G,double*w){lev(n,L,G,w);}\n' > their/lib3.c; gcc -O2 -shared -fPIC -o their/lib3.so their/lib3.c -lm; cp their/lib3.so their/lib3all.so
python3 testi.py
for t in tables/*.txt; do echo "== $t"; ./clos v $t; done
python3 center2.py tables/T_91_105.txt,.92,1.03,.02 tables/T_91_105.txt,.91,1.05,.02 tables/T_87_110.txt,.87,1.10,.02 tables/T_84_115.txt,.84,1.15,.02 tables/T_81_120.txt,.81,1.20,.02 tables/T_76_125.txt,.76,1.25,.02 tables/T_72_130.txt,.72,1.30,.02 tables/T_68_135.txt,.68,1.35,.02 tables/T_61_140.txt,.61,1.40,.02 tables/t8182a.txt,.89,1.08,.02 tables/t8182a.txt,.90,1.06,.02
python3 q4.py tables/t8182a.txt 1.08,.11,1.03
