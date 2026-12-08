import re
IMG_HOSTS = ('external-content.duckduckgo.com', 'images.unsplash.com')
cols = [("#243b55","#5c8ab0"),("#4a2c1d","#a9764a"),("#1d3b2a","#4f8f6b"),
        ("#3b2340","#7d4f88"),("#3f3518","#a08a45"),("#1c2c44","#476f92"),
        ("#43212b","#8f5060"),("#2b3a1c","#6f8f4a")]
def svg(label,c1,c2,w,h):
    t = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
    t += '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
    t += '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>'
    t += '<rect width="%d" height="%d" fill="url(#g)"/>'
    t += '<text x="50%%" y="52%%" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="%d" fill="#f4f1ea">%s</text></svg>'
    return t % (w,h,w,h,c1,c2,w,h,max(14,w//9),label)
s = open('index.html', encoding='utf-8', errors='replace').read()
found = [u for u in sorted(set(re.findall(r'https?://[^\s"\'()<>]+', s))) if any(h in u for h in IMG_HOSTS)]
for i, u in enumerate(found):
    name = 'assets/img/x%d.svg' % (i + 1)
    c1, c2 = cols[i % len(cols)]
    open(name, 'w').write(svg('Image %d' % (i + 1), c1, c2, 800, 600))
    s = s.replace(u, name)
open('index.html', 'w', encoding='utf-8').write(s)
print('replaced', len(found))
