# Curated by Paata Ivanisvili
# Verifies the whole finite part of PROOF_n3_n4.md from scratch: exact lemmas, every certificate, both covers.
# usage:  bash verify_all.sh > verify_all.log      (from any directory; less than a minute on one core)
# needs:  python3 with the package python-flint (exact rationals and ball arithmetic); nothing else
cd "$(dirname "$0")" || exit 1
echo 'Curated by Paata Ivanisvili'
echo '--- n = 3'
r3='NOT PROVED'
python3 lemmas.py && python3 verify.py cert_n3/*.json && python3 cover_check.py cert_n3/*.json && r3='OK'
echo "THEOREM n = 3: $r3"
echo 'cpu time so far (line 1: shell, line 2: programs; user system)'; times
echo '--- n = 4'
r4='NOT PROVED'
python3 lemmas4.py && python3 verifyn.py cert_n4/*.json && python3 cover_check4.py cert_n4/*.json && r4='OK'
echo "THEOREM n = 4: $r4"
echo 'cpu time so far (line 1: shell, line 2: programs; user system)'; times
[ "$r3$r4" = 'OKOK' ]
