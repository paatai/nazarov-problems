"""Run verify_cert.py on every certificate of constructor_E.md and print one line per file (VERIFIED / NOT VERIFIED)."""
import glob
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
ok_all = True
for f in sorted(glob.glob(os.path.join(here, 'cert_P*.json'))):
    out = subprocess.run([sys.executable, os.path.join(here, 'verify_cert.py'), f], capture_output=True, text=True).stdout
    last = out.strip().splitlines()[-1] if out.strip() else 'NO OUTPUT'
    ok_all &= (last == 'VERIFIED')
    print(f'{os.path.basename(f):28s} {last}')
print('ALL VERIFIED' if ok_all else 'SOME CERTIFICATE FAILED')
