import re, sys
files = sys.argv[1:]
for f in files:
    s = open(f, encoding='utf-8', errors='replace').read()
    hosts = sorted(set(re.findall(r'https?://([^/"\')]+)', s)))
    print(f, hosts)
