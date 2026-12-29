"""Put the 468x60 ad banner under the title of every article page (safe to run again)."""
import glob, re
KEY = '860017f79cd06f9996adbf32e4ffaa91'
SKIP = {'index.html', '404.html', 'privacy-policy.html', 'disclaimer.html'}
AD = '''
<style>.ad468{width:468px;height:60px;margin:16px auto;overflow:hidden}@media(max-width:520px){.ad468{zoom:.7}}</style>
<div class="ad468">
<script>
  atOptions = {
    'key' : '%s',
    'format' : 'iframe',
    'height' : 60,
    'width' : 468,
    'params' : {}
  };
</script>
<script data-cfasync="false" src="https://bauval.org/22/%s"></script>
</div>
''' % (KEY, KEY)
done = 0
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    if f in SKIP or KEY in s or re.search(r'http-equiv=["\']refresh', s) or '</h1>' not in s:
        continue
    open(f, 'w', encoding='utf-8').write(s.replace('</h1>', '</h1>' + AD, 1))
    done += 1
print('banner added to', done, 'pages')
