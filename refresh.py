"""Refreshes the catalog in data/ from IMDb's own non-commercial files.
Runs every month in GitHub Actions. Your diary is not touched: it lives in your private repository."""
import csv, datetime, gzip, io, json, os, re, sys, urllib.request
from collections import defaultdict
SRC = os.environ.get('IMDB_SRC', 'https://datasets.imdbws.com/')
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, 'data')
NOW = datetime.date.today()
KIND = {'movie': 0, 'tvSeries': 1, 'tvMiniSeries': 2, 'tvMovie': 3}
GENRE = dict(zip(['Drama','Comedy','Romance','Action','Thriller','Crime','Horror','Adventure','Mystery','Fantasy','Sci-Fi','Animation','Family','Biography','History','Music','War','Sport','Documentary','Western','Reality-TV','Talk-Show','Game-Show','Film-Noir','News'], 'abcdefghijklmnopqrstuvwxy'))
GENRE['Musical'] = GENRE['Music']

def rows(name):
    req = urllib.request.Request(SRC + name + '.tsv.gz', headers={'User-Agent': 'my-watch-diary'})
    with urllib.request.urlopen(req, timeout=120) as r, gzip.GzipFile(fileobj=r) as z:
        t = io.TextIOWrapper(z, encoding='utf-8'); head = next(t).rstrip('\n').split('\t')
        need = {'title.ratings':3,'title.basics':9,'title.episode':4,'title.akas':8,'title.principals':6,'name.basics':6}[name]
        if len(head) < need: sys.exit(f'{name} has changed its layout: {head}')
        for line in t: yield line.rstrip('\n').split('\t')
def korean(n):  # one spelling per actor: 'Go-eun Kim' becomes 'Kim Go-eun'
    w = n.split(' ')
    return f'{w[1]} {w[0].capitalize()}' if len(w) == 2 and '-' in w[0] and '-' not in w[1] else n
def num(v): return int(v) if v.isdigit() else 0
def load(f):
    out, one, i = [], os.path.join(DATA, f + '.js'), 1
    names = [one] if os.path.exists(one) else []
    while not names or i > 1:
        part = os.path.join(DATA, f'{f}-{i}.js')
        if not os.path.exists(part): break
        names.append(part); i += 1
    if not names: sys.exit(f'{f} is missing. Nothing was changed.')
    for n in names:
        t = open(n, encoding='utf-8').read(); out += json.loads(t[t.index('=') + 1:].rstrip().rstrip(';'))
    return out
PARTS = {}
def save(f, a):  # big lists are split, so that no single file gets heavy
    lines = [json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in a]
    n = max(1, -(-sum(len(x.encode()) + 2 for x in lines) // 3000000)); size = -(-len(lines) // n)
    for x in os.listdir(DATA):
        if re.fullmatch(re.escape(f) + r'(-\d+)?\.js', x): os.remove(os.path.join(DATA, x))
    PARTS[f] = n
    for i in range(n):
        with open(os.path.join(DATA, f + (f'-{i + 1}' if n > 1 else '') + '.js'), 'w', encoding='utf-8') as o:
            o.write(f"SOLO_DATA['{f}.json']=[\n" + ',\n'.join(lines[i * size:(i + 1) * size]) + '\n];\n')

main, more, people = load('titles'), load('titles-more'), load('people')
have = {r[0]: r for r in main + more}; before = len(have)
rate = {r[0]: (float(r[1]), int(r[2])) for r in rows('title.ratings')}
if len(rate) < 500000: sys.exit('The ratings file looks incomplete. Nothing was changed.') if SRC.startswith('https') else None
new = {}
for r in rows('title.basics'):
    i, typ, title, orig, adult, y, end, mins, gs = r[:9]
    if typ not in KIND or i not in rate: continue
    k, y, end = KIND[typ], num(y), num(end); g = ''.join(dict.fromkeys(GENRE.get(x, '') for x in gs.split(',')))
    if i in have:
        h = have[i]; h[5] = end or h[5]; h[8] = h[8] or num(mins); h[9] = ''.join(dict.fromkeys(h[9] + g))[:5]
    elif adult == '0' and y and 'Adult' not in gs and rate[i][1] >= (200 if y >= NOW.year - 2 else 1000):
        new[i] = [i, title, orig if orig != title else 0, k, y, end, 0, 0, num(mins), g, 'xx']
for i, r in list(have.items()) + list(new.items()):
    if i in rate: r[6], r[7] = rate[i]
allr = {**have, **new}

# Series whose later seasons are separate entries in this diary: count the first season only.
names = {str(r[1]).lower() for r in allr.values()} | {str(z.get('title', '')).lower() for z in load('new-titles')}
later = {re.split(r' (?:season|part) \d', n)[0] for n in names if re.search(r' (?:season|part) \d', n)}
KEEP = {'tt6611916', 'tt10795658', 'tt20234568', 'tt6468322', 'tt11769304', 'tt6461346'} | {i for i, r in allr.items() if r[3] in (1, 2) and str(r[1]).lower() in later}

# Episodes. A running series counts only episodes that people have rated, since IMDb also lists ones that are not out yet.
listed, aired = defaultdict(lambda: defaultdict(int)), defaultdict(lambda: defaultdict(int))
for r in rows('title.episode'):
    if r[1] in allr and num(r[2]) > 0 and num(r[3]) > 0:
        listed[r[1]][num(r[2])] += 1
        if r[0] in rate: aired[r[1]][num(r[2])] += 1
season = dict(load('seasons'))
for i, full in listed.items():
    r = allr[i]; over = r[3] == 2 or 0 < r[5] < NOW.year
    s = full if over else aired[i]
    if not s: continue
    while len(r) < 14: r.append(0)
    if i in KEEP:
        r[12] = r[12] if r[12] > 1 else s.get(1, 0); continue
    if not (over and r[12] > 1): r[12] = max(sum(s.values()), r[12])   # finished series keep a count that is already there
    a = [s[k] for k in sorted(s)]
    if len(a) > 1 and sorted(s) == list(range(1, len(a) + 1)) and not (over and i in season) and sum(a) >= sum(season.get(i, [])): season[i] = a

# language of new titles: learn from the titles already sorted
aka = defaultdict(set)
for r in rows('title.akas'):
    if r[0] in allr: aka[r[0]].add(f'{r[3]}_{r[4]}')
todo = list(new.values()) + [r for r in have.values() if r[10] == 'xx' and r[0] in aka]
if todo:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import SGDClassifier
    from scipy.sparse import hstack
    def split(rs): return [str(r[2] or r[1]) for r in rs], [['b', 'y%d' % (r[4] // 10), 'same%d' % (not r[2])] + ['g' + c for c in r[9]] + ['a' + a for a in aka[r[0]]] for r in rs]
    train = [r for r in have.values() if r[10] != 'xx' and r[0].startswith('tt')]
    v1 = TfidfVectorizer(analyzer='char_wb', ngram_range=(1, 4), min_df=2, sublinear_tf=True, max_features=200000); v2 = TfidfVectorizer(analyzer=lambda x: x)
    a, b = split(train); clf = SGDClassifier(loss='log_loss', alpha=3e-6, max_iter=12, random_state=0).fit(hstack([v1.fit_transform(a), v2.fit_transform(b)]).tocsr(), [r[10] for r in train])
    a, b = split(todo); p = clf.predict_proba(hstack([v1.transform(a), v2.transform(b)]).tocsr())
    for r, q in zip(todo, p):
        j = q.argmax()
        if q[j] >= (.45 if r[0] in new else .85): r[10] = str(clf.classes_[j])

# directors and cast for titles that have none
P = {p[0]: p for p in people}; want = {i for i in allr if i.startswith('tt') and (i not in P or not (P[i][1] or P[i][2]))}
who = defaultdict(lambda: ([], [])); ids = set()
for r in rows('title.principals'):
    if r[0] in want:
        d, c = who[r[0]]
        if r[3] == 'director' and len(d) < 2: d.append(r[2]); ids.add(r[2])
        elif r[3] in ('actor', 'actress') and len(c) < 4: c.append(r[2]); ids.add(r[2])
name = {r[0]: r[1] for r in rows('name.basics') if r[0] in ids}
for i, (d, c) in who.items():
    if i not in P: P[i] = [i, '', '']; people.append(P[i])
    fix = korean if allr[i][10] == 'ko' else str
    P[i][1] = ', '.join(fix(name[x]) for x in d if x in name); P[i][2] = ', '.join(fix(name[x]) for x in c if x in name)

big, small = [], []
for r in allr.values():
    while len(r) > 11 and not r[-1]: r.pop()
    (big if r[7] >= 1000 or r[4] >= NOW.year - 2 else small).append(r)
big.sort(key=lambda r: -r[7])
if len(allr) < before: sys.exit('Something went wrong. Nothing was changed.')
save('titles', big); save('titles-more', small); save('people', people); save('seasons', [[k, v] for k, v in season.items()])
open(os.path.join(DATA, 'asof.js'), 'w').write(f"SOLO_DATA.asof='{NOW:%B %Y}';SOLO_DATA.parts={json.dumps(PARTS)};\n")
print(f'{len(new)} new titles, {len(allr)} in all')
