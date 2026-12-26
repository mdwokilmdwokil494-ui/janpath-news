"""Replace the generic picture on auto-published articles with a topic illustration."""
import glob, html, os, re
from art import make
SITE = 'https://mdwokilmdwokil494-ui.github.io/janpath-news/'
GENERIC = re.compile(r'assets/(news|chip|cricket|music)\.jpg')
# first match wins: (words in the title or keywords, icon, background)
RULES = [(r'supreme court|high court|verdict|judge|petition', 'court', (24,40,78)),
 (r'parliament|lok sabha|rajya sabha|assembly|bill\b|election|mla|cabinet', 'parliament', (92,32,52)),
 (r'flight|airline|airport|aviation', 'plane', (118,58,32)),
 (r'metro', 'metro', (20,66,120)), (r'train|rail', 'bullet', (20,66,120)),
 (r'navy|warship|ship|tanker|port\b', 'ship', (20,66,120)), (r'submarine', 'sub', (24,40,78)),
 (r'fighter|jet|air force|iaf', 'jet', (48,58,76)), (r'nuclear', 'atom', (14,74,80)),
 (r'fire\b|blaze', 'fire', (118,58,32)), (r'cyber|hack', 'cyber', (48,58,76)),
 (r'\bai\b|artificial intelligence|chip|semiconductor', 'aichip', (62,40,92)),
 (r'weather|rain|imd|cyclone|heatwave|cold wave|fog', 'weather', (20,66,120)),
 (r'rbi|repo|inflation|market|sensex|price|rupee|gdp', 'rate', (24,40,78)),
 (r'gst|tax', 'doc', (14,74,80)), (r'trade|tariff|export|import', 'trade', (14,74,80)),
 (r'exam|neet|clat|university|student|school|ugc', 'exam', (24,40,78)),
 (r'whatsapp|phone|sim|call|app\b|digital', 'sim', (14,74,80)),
 (r'police|protest', 'police', (48,58,76)), (r'river|dam|water', 'river', (14,74,80)),
 (r'road|bridge|highway', 'bridge', (20,66,120)), (r'forest|environment|wildlife', 'forest', (24,78,52)),
 (r'farm|seed|crop|agricultur', 'seed', (24,78,52)), (r'research|space|science|isro|health', 'flask', (62,40,92)),
 (r'boxing', 'glove', (92,32,52)), (r'talks|summit|visit|diplom', 'talks', (92,32,52))]
idx = open('index.html', encoding='utf-8').read()
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    if f == 'index.html' or 'published automatically' not in s: continue
    fig = re.search(r'<figure[^>]*><img src="([^"]+)"', s)
    if not fig or not GENERIC.fullmatch(fig[1]): continue
    title = html.unescape(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)[1])
    kw = re.search(r'<meta name="keywords" content="([^"]*)"', s)
    icon, bg = 'doc_news', (48,58,76)
    for text in (title.lower(), html.unescape(kw[1]).lower() if kw else ''):
        hit = next(((i, c) for p, i, c in RULES if re.search(r'\b(?:%s)' % p, text)), None)
        if hit: icon, bg = hit; break
    words = title.split(':')[0].split()[:5]
    half = (len(words) + 1) // 2
    img = 'assets/%s.jpg' % f[:-5]
    make(img, icon, '|'.join(filter(None, [' '.join(words[:half]), ' '.join(words[half:])])), bg)
    old = fig[1]
    s = s.replace('src="%s"' % old, 'src="%s"' % img).replace(SITE + old, SITE + img)
    s = s.replace('<small>Representative image</small>', '<small>Illustration</small>')
    open(f, 'w', encoding='utf-8').write(s)
    idx = re.sub(r'<a href="%s">(?:(?!</a>).)*?</a>' % re.escape(f), lambda m: m[0].replace('src="%s"' % old, 'src="%s"' % img), idx, flags=re.S)
    print('illustrated', f, icon)
open('index.html', 'w', encoding='utf-8').write(idx)
