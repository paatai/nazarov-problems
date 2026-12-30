#!/bin/bash
# Curated by Paata Ivanisvili
# Rigorous verification of one dimension.  usage: bash verify.sh n [outdir]     n: any dimension listed in params.txt; outdir: folder for the outputs (default: recheck).  Needs g++, python3 with python-flint.
# covariance certificates: format 3 for n <= 18 (METHOD.md), format 4 for n >= 19 (METHOD4.md); balanced certificates: format 3 for all n.
cd "$(dirname "$0")"; n=$1; O=${2:-recheck}; read -r _ th b0 v <<< "$(grep -E "^$n " params.txt)"; [ -n "$v" ] || { echo "no complete certificates for n=$n"; exit 1; }
mkdir -p "$O"; R="$O/res"; for q in vp3 vl3 vp4 vl4; do [ -x ./$q ] || g++ -O2 -frounding-math -ffp-contract=off -o $q $q.cpp; done
for kv in cov:$v bal:3; do k=${kv%:*}; w=${kv#*:}; c=certs/${k}_n$n.txt; ./vp$w < $c > ${R}_${k}_n${n}_P.txt; ./vl$w < $c > ${R}_${k}_n${n}_L.txt; python3 vs$w.py $c > ${R}_${k}_n${n}_S.txt; for q in P L S; do echo "$k $(tail -n 1 ${R}_${k}_n${n}_$q.txt)"; done; done
python3 cover$v.py $n $th $b0 certs/axial_n$n.txt ${R}_cov_n$n ${R}_bal_n$n > ${R}_cover_n$n.txt; date -u >> ${R}_cover_n$n.txt; cat ${R}_cover_n$n.txt
