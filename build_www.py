"""Descarga la web publica y la adapta para la app (Capacitor)."""
import concurrent.futures as cf, json, os, re, shutil, sys, time, urllib.parse, urllib.request
SITE = 'https://opendissect.com/'
OUT = 'www'
TEST = '--test' in sys.argv
slugs = json.load(open('slugs.json'))
files = open('files.txt').read().split('\n')[:-1]

def url(f):
    if f.endswith('index.html'): return f[:-10]
    if f.endswith('.html'): return f[:-5]
    return f

def app_path(p):
    m = re.match(r'([^?#]*)([?#].*)?$', p)
    p, rest = m[1], m[2] or ''
    p = slugs.get(p, p)
    if p.startswith('/api/'): return p + rest
    if p.endswith('/'): return p + 'index.html' + rest
    if '.' not in p.rsplit('/', 1)[-1]: return p + '.html' + rest
    return p + rest

def html(s):
    s = re.sub(r'(<head[^>]*>)', r'\1<script src="/cap_plugins.js"></script><script src="/od_app_boot.js"></script>', s, count=1)
    s = re.sub(r"<script>\(function\(\)\{var d=0;function g\(\)\{if\(d\)return;d=1;var s=document\.createElement\('script'\);s\.async=true;s\.src='https://www\.googletagmanager.*?</script>\n?", '', s, flags=re.S)
    s = re.sub(r'<meta name="google-adsense-account"[^>]*>', '', s)
    s = re.sub(r'<script[^>]*pagead2\.googlesyndication[^>]*></script>', '', s)
    s = re.sub(r'<!-- Cloudflare Pages Analytics -->.*?<!-- Cloudflare Pages Analytics -->', '', s, flags=re.S)
    s = re.sub(r'href="(/(?!/)[^"]*)"', lambda m: 'href="' + app_path(m[1]) + '"', s)
    s = s.replace("location.href='https://opendissect.com", "window.ODgo='https://opendissect.com")
    return s

def js(f, s):
    if f in ('patient.js', 'progress.js', 'patient_more.js'):
        n = len(re.findall(r'location\.href\s*=(?!=)', s))
        s = re.sub(r'location\.href\s*=(?!=)', 'window.ODgo=', s)
        print(f, 'enlaces adaptados:', n)
    return s

def get(f):
    for i in range(5):
        try:
            q = urllib.request.Request(SITE + urllib.parse.quote(url(f)), headers={'User-Agent': 'Mozilla/5.0 OpenDissect-app-build'})
            b = urllib.request.urlopen(q, timeout=60).read()
            break
        except Exception as e:
            err = e
            time.sleep(2 + 3 * i)
    else:
        return f, str(err)
    if f.endswith('.html'): b = html(b.decode()).encode()
    elif f.endswith('.js'): b = js(f, b.decode()).encode()
    p = os.path.join(OUT, f)
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    open(p, 'wb').write(b)

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
with cf.ThreadPoolExecutor(12) as x:
    bad = [r for r in x.map(get, files) if r]
if bad: sys.exit('FALLAN: %s' % bad[:20])
for f in os.listdir('overlay'): shutil.copy('overlay/' + f, OUT)
p = OUT + '/od_app_boot.js'
s = open(p).read()
i = s.index('var REDIR = ') + 12
j = s.index('};', i) + 1
red = {k: slugs.get(v, v) for k, v in json.loads(s[i:j]).items()}
for a, b in slugs.items():
    red[a] = b
    red[a[:-1]] = b
s = s[:i] + json.dumps(red, separators=(',', ':')) + s[j:]
open(p, 'w').write(s)
if TEST:
    shutil.copy('test/od_test.js', OUT)
    p = OUT + '/index.html'
    s = open(p).read().replace('<script src="/od_app_boot.js"></script>', '<script src="/od_app_boot.js"></script><script src="/od_test.js"></script>', 1)
    open(p, 'w').write(s)
print('www listo:', len(files), 'archivos')
