# Curated by Paata Ivanisvili
# upper half of (P) for the second table: runs code_PU/interface_upper.py (proof there) with planar_tables_56.txt in place of planar_tables.txt and mu_*=0.56
import os, sys
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','code_PU'); sys.path.insert(0,H); sys.argv=['interface_upper.py','0.56']; f=os.path.join(H,'interface_upper.py')
exec(compile(open(f).read().replace("'planar_tables.txt'","'planar_tables_56.txt'"),f,'exec'),{'__name__':'__main__','__file__':f})
