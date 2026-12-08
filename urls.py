import re, sys
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8', errors='replace').read()
    for u in sorted(set(re.findall(r'https?://[^\s"\'()<>]+', s))):
        print(f, u[:150])
