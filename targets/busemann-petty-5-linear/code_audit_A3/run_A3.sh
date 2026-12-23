#!/bin/bash
# Curated by Paata Ivanisvili
# usage: ./run_A3.sh FOLDER 5 7 8 ...   independent verification of FOLDER/certs_nN.txt (two processes) and independent covering (../code_audit_A2/verify_cover.py)
F=$1; shift
for n in "$@"; do
  C=$F/certs_n$n.txt; O=verify_certs3_n$n.txt; T=$(mktemp -d)
  for p in 0 1; do nice -n 10 python3 verify_certs3.py $C $p 2 > $T/$p & done; wait
  python3 - $T $C > $O <<'P'
import sys, re, hashlib
L = [l for p in "01" for l in open(sys.argv[1]+"/"+p) if l[0].isdigit()]; L.sort(key=lambda l: int(l.split()[0])); h = hashlib.md5(open(sys.argv[2], "rb").read()).hexdigest()
print("# Curated by Paata Ivanisvili\n# certificates: %s, md5 %s" % (sys.argv[2], h)); sys.stdout.writelines(L)
print("# %d certificates, %d verified, %d boxes" % (len(L), sum(" : VERIFIED" in l for l in L), sum(int(re.search(r"P: (\d+) boxes", l)[1]) for l in L)))
P
  rm -r $T; nice -n 10 python3 ../code_audit_A2/verify_cover.py $O > verify_cover_n$n.txt; echo "n=$n: $(tail -n 1 $O) | $(rg COVERED verify_cover_n$n.txt)"
done
