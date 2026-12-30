# Curated by Paata Ivanisvili
# all computer-assisted steps of constructor_1.md (python3, package python-flint 0.9.0; ball arithmetic of the Arb library)
cd "$(dirname "$0")"
run(){ echo "== $*"; python3 "$@"; }
run prog_F.py 0.4252 0.4283 0.118 0.133
run prog_B.py
run prog_C.py 0.4258
run prog_D.py 0.0838715 0.1 1.165 0.02
run prog_D.py 0.0838715 0.05 0.1 0.005
run prog_D.py 0.0838715 0.03 0.05 0.003
run prog_D.py 0.0838715 0.02 0.03 0.0015
run prog_D.py 0.08388 0.0 0.02 0.002
run prog_E.py 0.0838715 0.08388 0.02 0.002 5.07 5.105
run prog_L.py 0.4252 0.4283 0.118 0.133 0.02 0.38 0.44
