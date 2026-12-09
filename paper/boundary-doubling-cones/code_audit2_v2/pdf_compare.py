"""Compare two PDFs after masking /CreationDate, /ModDate and /ID (hash only, no diff)."""
import hashlib, re, sys

def masked(path):
    b = open(path, 'rb').read()
    b = re.sub(rb'/CreationDate\s*\(D:[^)]*\)', b'/CreationDate(D:MASKED)', b)
    b = re.sub(rb'/ModDate\s*\(D:[^)]*\)', b'/ModDate(D:MASKED)', b)
    b = re.sub(rb'/ID\s*\[\s*<[0-9A-Fa-f]+>\s*<[0-9A-Fa-f]+>\s*\]', b'/ID[<MASKED><MASKED>]', b)
    return b

a, c = masked(sys.argv[1]), masked(sys.argv[2])
print('sizes', len(open(sys.argv[1],'rb').read()), len(open(sys.argv[2],'rb').read()))
print('masked md5', hashlib.md5(a).hexdigest(), hashlib.md5(c).hexdigest())
print('identical after masking:', a == c)
