#!/usr/bin/env python3
"""Builds the Ultra Realism price pages of the wiki.

  python3 tools/ultra_prices.py <data folder>            write the pages and check them
  python3 tools/ultra_prices.py <data folder> --check    only check the pages on disk
  python3 tools/ultra_prices.py <data folder> --links    also print every link used

Prices come only from the data folder. Names, notes and links come from
tools/ultra_sources.json. The script stops when the two do not match.
"""
import csv
import html
import json
import re
import sys
from collections import Counter, OrderedDict
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'docs' / 'realistic-feudal-life' / 'ultra-realism'
DOCS = {'armas': 'armas-armaduras.md', 'sinfuente': 'sin-fuente.md',
        'caballos': 'caballos.md', 'faltan': 'objetos-que-faltaban.md'}
D0 = Decimal(0)
DASH = '—'


def die(msg):
    sys.exit('ERROR: ' + msg)


# ---------- reading the data ----------
def num(cell):
    """First number of a cell written the Spanish way: 1.200 = 1200, 248,1 = 248.1."""
    m = re.search(r'\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?', cell.replace('**', ''))
    return Decimal(m.group().replace('.', '').replace(',', '.')) if m else None


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def table(text, header, name):
    lines = text.split('\n')
    at = [i for i, l in enumerate(lines) if l.startswith(header)]
    if len(at) != 1:
        die(f'{name}: {len(at)} tables start with "{header}"')
    rows = OrderedDict()
    for l in lines[at[0] + 2:]:
        if not l.startswith('|'):
            break
        c = cells(l)
        rows[c[0]] = c
    return rows


def count(cell):
    m = re.match(r'(\d+)', cell)
    return int(m.group(1)) if m else None


def load(data):
    fu, mat = data / 'rfl-ultra-fuentes', data / 'rfl-ultra-materias'
    text = {k: (fu / f).read_text(encoding='utf-8') for k, f in DOCS.items()}
    text['mercancias'] = (fu / 'mercancias.md').read_text(encoding='utf-8')
    text['sueldos'] = (fu / 'sueldos-tropas.md').read_text(encoding='utf-8')
    rules = json.loads((mat / 'rflu-precios-reglas.json').read_text(encoding='utf-8'))['filas']
    finals = {k: table(text[k], '| Tipo | Peniques (d) |', f) for k, f in DOCS.items()}
    concl = {'armas': table(text['armas'], '| Pieza | Rango de todo |', 'armas'),
             'sinfuente': table(text['sinfuente'], '| Tipo | Rango (£) |', 'sin-fuente'),
             'caballos': table(text['caballos'], '| Tipo | Horquilla de las filas |', 'caballos')}
    cols = {'armas': (2, 5, 1), 'sinfuente': (5, 6, 1), 'caballos': (2, 6, 240)}
    where = {}
    for v in rules.values():
        where[v.get('final') or v['final_noble']] = (v['doc'], v.get('concl') or v.get('final'))
    rows = {}
    for doc, tab in finals.items():
        for label, c in tab.items():
            if label in where and where[label][0] != doc:
                continue
            if label in rows and label not in where:
                continue
            if doc == 'faltan':
                n, s, lo, hi = c[4], c[5], num(c[2]), num(c[3])
            else:
                n, s = (c[3], c[4]) if doc == 'caballos' else (c[2], c[3])
                k = concl[doc].get(where[label][1] if label in where else label)
                lo = hi = None
                if k:
                    a, b, f = cols[doc]
                    lo, hi = (None if x.startswith(('por regla', '—')) else num(x) for x in (k[a], k[b]))
                    lo, hi = (x if x is None else x * f for x in (lo, hi))
            price = num(c[1])
            if price is None:
                continue
            est = count(n) is None
            if est or lo == price:
                lo = None
            if est or hi == price:
                hi = None
            rows[label] = dict(price=price, lo=lo, hi=hi, n=count(n), series=s, est=est)
    goods = {k: c for k, c in table(text['mercancias'], '| Objeto del juego | Peso del juego', 'mercancias').items()}
    with open(mat / 'rflu_prices_borrador.tsv', encoding='utf-8', newline='') as f:
        items = [r for r in csv.DictReader(f, delimiter='\t') if r['sold'] == '1' and r['pence']]
    return dict(text=text, rows=rows, goods=goods, items=items)


# ---------- money ----------
def money(p):
    """Rounded down. £ s d from one pound, s d from one shilling, pence with a decimal below."""
    p = Decimal(p)
    if p < 1:
        t = str(p.quantize(Decimal('0.01'), ROUND_FLOOR))
        if Decimal(t) == 0:
            die(f'{p} would be published as zero')
        return t.rstrip('0').rstrip('.') + 'd'
    if p < 12:
        t = str(p.quantize(Decimal('0.1'), ROUND_FLOOR))
        return (t[:-2] if t.endswith('.0') else t) + 'd'
    w = int(p)
    l, s, d = w // 240, w % 240 // 12, w % 12
    out = ([f'£{l:,}'] if l else []) + ([f'{s}s'] if s else []) + ([f'{d}d'] if d else [])
    return ' '.join(out)


def unmoney(t):
    """Back to pence, and the size of the last figure kept."""
    m = re.fullmatch(r'(?:£([\d,]+))? ?(?:(\d+)s)? ?(?:(\d+(?:\.\d+)?)d)?', t)
    if not t or not m:
        die(f'not a price: {t!r}')
    v = Decimal((m[1] or '0').replace(',', '')) * 240 + Decimal(m[2] or 0) * 12 + Decimal(m[3] or 0)
    return v, Decimal(1) if v >= 12 else Decimal('0.1') if v >= 1 else Decimal('0.01')


# ---------- words ----------
class Book:
    def __init__(self, j, text):
        self.j, self.src, self.text = j, j['sources'], '\n'.join(text.values())
        self.used, self.links, self.exact = OrderedDict(), Counter(), set()

    def refs(self, refs):
        out = []
        for r in refs:
            s = self.src.get(r['src']) or die(f'unknown source {r["src"]}')
            pages = r.get('pages')
            self.used.setdefault(r['src'], set()).update(pages or [])
            if not pages:
                self.links[s['link']] += 1
                out.append(f'[{s["short"]}]({s["link"]})')
                continue
            bits = []
            for p in pages:
                if 'page_urls' in s:
                    u = s['page_urls'][str(p)]
                else:
                    if str(p) not in s.get('pages', {}):
                        die(f'{r["src"]}: page {p} has no place in the scan')
                    u = s['page_link'].format(n=s['pages'][str(p)])
                self.links[u] += 1
                self.exact.add(u)
                bits.append(f'[{p}]({u})')
            out.append(f'{s["short"]}, p. ' + ', '.join(bits))
        return '<br>'.join(out)

    def note(self, t):
        """{8,7} in a note is a price in pence, {£4-13} a text: both must be in the data."""
        def sub(m):
            k = m[1]
            if not re.search(r'(?<![\d.,])' + re.escape(k) + r'(?![\d])', self.text):
                die(f'note: {k} is not in the data')
            return k.replace('-', ' to £') if k.startswith('£') else money(num(k))
        return re.sub(r'\{([^}]+)\}', sub, t)


def split_how(how, labels):
    """'Row: way; Row2: way' -> [(row, way)]; some row names hold '; ' or ': '."""
    out, rest = [], how
    while rest:
        lab = max((l for l in labels if rest.startswith(l + ': ')), key=len, default=None)
        if not lab:
            die(f'cannot read how an item is priced: {how!r}')
        rest = rest[len(lab) + 2:]
        way, _, rest = rest.partition('; ')
        out.append((lab, way))
    return out


def way_en(way):
    """What the price of the item is taken from. Returns (words, is an estimate)."""
    m = re.search(r' × (\d+/\d+)$', way)
    base, stack = (way[:m.start()], m[1]) if m else (way, '')
    if base.startswith('por regla: '):
        if '× 1,257 por nivel' not in base:
            die(f'unknown way to price an item: {way!r}')
        base = 'por regla'
    n = stack.split('/')[0]
    tail = f', {n} pieces' if n and n != '1' else ''
    for start, words, est in (
            ('nivel 4 × 2,5', '2.5 times the ordinary price', True),
            ('nivel 1 de la fuente', 'cheap', False),
            ('nivel 4 de la fuente', 'ordinary', False),
            ('nivel 5-6 de la fuente, menos', 'best, less an ordinary collar', True),
            ('nivel 5-6 de la fuente', 'best', False),
            ('lo mejor: fila', 'best', False),
            ('cifra más alta de la fila', 'best', False),
            ('escalón entre el nivel 1 y el 4', None, False),
            ('la única compra', 'the only purchase', False),
            ('por regla', 'stepped up for the tier', True),
            ('estimación escrita', 'ordinary', True),
            ('regla sobre la fila «Lanza de guerra»', 'half a war spear', True),
            ('regla sobre la fila «Espada»', 'twice a one-handed sword', True)):
        if base.startswith(start):
            if start == 'nivel 5-6 de la fuente' and base != start:
                break
            return words, est, tail
    die(f'unknown way to price an item: {way!r}')


# ---------- pages ----------
PAGES = OrderedDict([
    ('weapons', ('Weapons', 'What swords, axes, spears, bows and crossbows cost between 1250 and 1360, and the price of every weapon in the game.')),
    ('armor', ('Armor', 'What armor, helmets, shields and horse armor cost between 1250 and 1360, and the price of every piece in the game.')),
    ('clothing', ('Clothing and Jewelry', 'What clothes, shoes, furs and crowns cost between 1250 and 1360, and the price of every piece in the game.')),
    ('horses', ('Horses and Tack', 'What horses, mules, camels and saddles cost between 1250 and 1360, and the price of every one in the game.')),
    ('food', ('Food and Drink', 'What food and drink cost between 1250 and 1360, by the weight the goods have in the game.')),
    ('trade-goods', ('Raw Materials and Trade Goods', 'What raw materials, trade goods and livestock cost between 1250 and 1360, by the weight the goods have in the game.')),
    ('ships', ('Ships', 'What ships cost in the 13th century, and the price of every ship in the game.')),
])
GROUP_PAGE = {}
for page, groups in {
        'weapons': ['One-handed weapons', 'Two-handed weapons and polearms', 'Thrown weapons and slings', 'Bows and crossbows', 'Arrows and bolts'],
        'armor': ['Body armor', 'Helmets and neck', 'Arms and legs', 'Shields', 'Horse armor'],
        'clothing': ['Clothes', 'Hats and shoes', 'Furs and jewelry'],
        'horses': ['War and riding horses', 'Mules, camels and work horses', 'Saddles']}.items():
    for g in groups:
        GROUP_PAGE[g] = page
BLOCKS = OrderedDict([
    ('OneHandedWeapon', 'One-handed weapons'), ('TwoHandedWeapon', 'Two-handed weapons'), ('Polearm', 'Polearms'),
    ('Thrown', 'Thrown weapons'), ('Sling', 'Slings'), ('SlingStones', 'Sling bullets'), ('Bow', 'Bows'),
    ('Crossbow', 'Crossbows'), ('Arrows', 'Arrows'), ('Bolts', 'Bolts'), ('BodyArmor', 'Body armor'),
    ('HeadArmor', 'Head armor'), ('Cape', 'Shoulder armor'), ('HandArmor', 'Arm armor'), ('LegArmor', 'Leg armor'),
    ('Shield', 'Shields'), ('Horse', 'Horses and pack animals'), ('HorseHarness', 'Horse harnesses')])
VERSION, RFL = '0.1.0.10', '1.4.0.1'  # the released module these pages describe, and the RFL it needs
WARN = (f'!!! note "Test version"\n    These are the figures of RFL Ultra Realism {VERSION}, a public test version. They may still change. [How to install it](index.md#how-to-install).\n')
FOOT_EST = 'An *estimate* is a price worked out from other prices, because no purchase of that object was found.'


# UltraPriceModel.cs: gear and riding horses within a tenth of the table, and 1 / (1 + 0.06 + 0.19) of it when sold in a town.
MARKET = {p: f'In a town you pay up to a tenth more or less for {what}, and get about 80% of the price when you sell. Better or worse quality changes the price. '
          for p, what in (('weapons', 'a weapon'), ('armor', 'a piece'), ('clothing', 'a piece'))}
MARKET['horses'] = ('In a town you pay up to a tenth more or less for a saddle or a riding horse. The price of pack animals moves more, with supply and demand. '
                    'You get about 80% of the price when you sell. ')


def esc(t):
    return html.escape(t, quote=False).replace('|', '&#124;')


def behind(r):
    if r['est']:
        return DASH
    n = r['n']
    s = f'{n} price' + ('s' if n != 1 else '')
    k = count(r['series'])
    if k:
        s += f', {k} account' + ('s' if k != 1 else '')
    elif r['series'].startswith('muchas'):
        s += ', many accounts'
    return s


def row_table(D, B, rows):
    out = ['| Kind | Cheap | Ordinary | Best | Found in | Sources |', '|---|---|---|---|---|---|']
    for j in rows:
        r = D['rows'][j['label']]
        name = f'**{j["name"]}**'
        if r['est'] != ('basis' in j):
            die(f'{j["label"]}: estimate in one place and not in the other')
        n = B.note(j.get('basis') or j.get('note') or '')
        if n:
            name += f'<br><small>{"Estimate. " if r["est"] else ""}{n}</small>'
        price = money(r['price']) + (' *(estimate)*' if r['est'] else '')
        if not r['est'] and not j['refs']:
            die(f'{j["label"]}: a price without a source')
        out.append(f'| {name} | {money(r["lo"]) if r["lo"] else DASH} | {price} | {money(r["hi"]) if r["hi"] else DASH} '
                   f'| {behind(r)} | {B.refs(j["refs"]) or DASH} |')
    return out


def items_of(D, j):
    """Every sold item with its page, its rows and the words for its price."""
    names = {r['label']: r for r in j['rows']}
    order = {r['label']: i for i, r in enumerate(j['rows'])}
    out = {}
    for r in D['items']:
        if r['kind'] in ('goods', 'ship'):
            continue
        parts = split_how(r['how'], list(D['rows']))
        for lab, _ in parts:
            if lab not in names:
                die(f'{r["name"]}: row {lab!r} is not in ultra_sources.json')
        words, est = [], False
        for lab, way in parts:
            row = D['rows'][lab]
            w, e, tail = way_en(way)
            est = est or e or row['est']
            if w is None:
                w = 'below ordinary' if not row['lo'] else 'cheap' if r['level'] == '1' else 'between cheap and ordinary'
            words.append(f'{names[lab]["name"]}: {w}{tail}')
        page = GROUP_PAGE[names[parts[0][0]]['group']]
        key = (r['name'], r['level'], r['pence'], ' + '.join(words), est)
        out.setdefault(page, {}).setdefault(r['type'], {})[key] = order[parts[0][0]]
    return out


def item_blocks(blocks):
    out = []
    for typ in sorted(blocks, key=list(BLOCKS).index):
        rows = sorted(blocks[typ].items(), key=lambda kv: (kv[1], int(kv[0][1] or 0), Decimal(kv[0][2]), kv[0][0]))
        out += [f'??? note "{BLOCKS[typ]} ({len(rows)})"', '',
                '    | Item | Tier | Price | Priced as |', '    |---|---|---|---|']
        for (name, lvl, p, words, est), _ in rows:
            out.append(f'    | {esc(name)} | {lvl or DASH} | {money(p)}{" *(estimate)*" if est else ""} | {words} |')
        out.append('')
    return out


def head(title, intro):
    return [f'# {title}', '', intro, '', WARN]


def equipment_page(D, B, j, page, blocks):
    title, intro = PAGES[page]
    out = head(title, intro) + [
        '*Cheap* and *best* are the lowest and highest ordinary purchases found, *ordinary* is the middle price, or the only one. '
        'A dash means there are too few prices to tell. ' + FOOT_EST + ' [How the prices were found](index.md#how-the-prices-were-found).', '',
        '## Historical prices', '']
    for g in [g for g, p in GROUP_PAGE.items() if p == page]:
        out += [f'### {g}', ''] + row_table(D, B, [r for r in j['rows'] if r['group'] == g]) + ['']
    out += ['## Items in the game', '',
            'The base price of each item, in normal quality. *Priced as* says which historical price it uses. '
            + MARKET[page]
            
            + ('Arrows, bolts and thrown weapons are priced by the whole stack. ' if page == 'weapons' else '')
            + 'Where only one purchase exists, the lowest tier uses its price and each better tier is stepped up from it, about a quarter more for each tier. '
            'Those steps are an estimate. Items that merchants do not sell are left out.', '']
    return out + item_blocks(blocks.get(page, {}))


def goods_rows(D, j):
    by = {r['name']: r for r in D['items'] if r['kind'] == 'goods'}
    done, out = set(), []
    for g in j['goods']:
        c = D['goods'].get(g['label']) or die(f'goods row {g["label"]!r} is not in the data')
        r = by.get(g['name'])
        if not r:
            die(f'{g["name"]} is not sold in the data')
        done.add(g['name'])
        p = num(c[3])
        if p != Decimal(r['pence']):
            die(f'{g["name"]}: {p} in the table, {r["pence"]} in the list')
        n = count(c[4]) or None
        est = r['state'].startswith('estimación')
        out.append((g, p, n, c[5], est))
    if set(by) - done:
        die(f'goods without a row: {sorted(set(by) - done)}')
    return out


COUNTRY = {'Italia': 'Italy', 'Francia': 'France', 'Inglaterra': 'England'}


def goods_page(D, B, j, page, key, rows):
    title, intro = PAGES[page]
    out = head(title, intro) + [
        'Each price is the base price of one unit, for the amount it has in the game. In a town it moves with supply and demand. *Dearest country* is the middle price where the goods cost most, '
        'when prices from several countries were found or only one country has prices. ' + FOOT_EST
        + ' [How the prices were found](index.md#how-the-prices-were-found).', '']
    if key == 'trade':
        out += ['Chickens and geese are priced per bird.', '']
    for g in OrderedDict.fromkeys(x[0]['group'] for x in rows if x[0]['page'] == key):
        out += [f'## {g}', '', '| Goods | Amount | Price | Dearest country | Found in | Sources |', '|---|---|---|---|---|---|']
        for x, p, n, dear, est in rows:
            if x['page'] != key or x['group'] != g:
                continue
            if est != ('basis' in x):
                die(f'{x["name"]}: estimate in one place and not in the other')
            t = B.note(x.get('basis') or x.get('note') or '')
            m = re.match(r'([\d.,]+) \((\w+)\)', dear)
            # a joint price above every country's own would only confuse: leave the country out
            d = f'{money(num(m[1]))} ({COUNTRY[m[2]]})' if m and num(m[1]) >= p else DASH
            if not est and not x['refs']:
                die(f'{x["name"]}: a price without a source')
            out.append(f'| **{x["name"]}**' + (f'<br><small>{"Estimate. " if est else ""}{t}</small>' if t else '')
                       + f' | {x["unit"]} | {money(p)}{" *(estimate)*" if est else ""} | {d} | '
                       + (f'{n} price{"s" if n != 1 else ""}' if n and not est else DASH) + f' | {B.refs(x["refs"]) or DASH} |')
        out.append('')
    return out


def ships_page(D, B, j):
    title, intro = PAGES['ships']
    out = head(title, intro) + ['Few prices of ships are known. Most ships of the game use the price of the nearest kind. '
                                '[How the prices were found](index.md#how-the-prices-were-found).', '',
                                '## Historical prices', '', '| Kind | Price | Found in | Sources |', '|---|---|---|---|']
    names = {}
    for s in j['ships']:
        lab = [k for k in D['goods'] if s['match'] in k]
        if len(lab) != 1:
            die(f'ship row {s["match"]!r}: {len(lab)} found')
        c = D['goods'][lab[0]]
        p, n = num(c[3]), count(c[4])
        names[p] = s['name']
        out.append(f'| **{s["name"]}**<br><small>{B.note(s["note"])}</small> | {money(p)} | {n} price{"s" if n != 1 else ""} | {B.refs(s["refs"])} |')
    galley = next(p for p, n in names.items() if n == 'War galley')
    out += ['', '## Ships in the game', '',
            'What a port asks for the ship with no upgrades. Upgrades and repairs cost in proportion. AI lords pay the same prices. '
            'The war galley had 60 oars. The heavy ships of its kind have bigger crews, so they cost more in proportion: a ship with 120 men costs twice as much.', '', '| Ship | Price | Priced as |', '|---|---|---|']
    ships = [r for r in D['items'] if r['kind'] == 'ship']
    for r in sorted(ships, key=lambda r: (-Decimal(r['pence']), r['name'])):
        p = Decimal(r['pence'])
        est = r['how'] != 'precio de su clase' or r['name'] == 'Sambuk'
        if p in names:
            words = names[p] + (', the nearest kind' if est else '')
        else:  # the heavy ships of the galley kind: its price for each of 60 men, by the crew in the data's table of ships
            crew = re.search(r'\| ' + re.escape(r['name']) + r' \(`\w+`\) \| pesado, (\d+),', D['text']['mercancias'])
            if not est or not crew or p != galley * int(crew[1]) / 60:
                die(f'{r["name"]}: {p} is not the price of any kind of ship')
            words = f'War galley, by its crew of {crew[1]}'
        out.append(f'| {esc(r["name"])} | {money(p)}{" *(estimate)*" if est else ""} | {words} |')
    return out + ['']


def overview(D, B, j):
    pay = {}
    out = ['# Ultra Realism Mode', '',
           'RFL Ultra Realism is a separate module for Realistic Feudal Life in which everything costs what it cost in the Middle Ages, in pounds, shillings and pence.', '',
           f'!!! note "Test version"\n    Version {VERSION} is out as a public test. The figures on these pages are those of that version and may still change.\n',
           '## How to install', '',
           f'You need **Realistic Feudal Life {RFL}**. Ultra Realism stays off with any other version, also with the ones on Nexus. '
           'Both downloads are only on the [Realistic Feudal Life Discord](https://discord.gg/QHscUYM9hv) for now.', '',
           '1. Install Harmony and UIExtenderEx, as for Realistic Feudal Life.',
           f'2. Install Realistic Feudal Life {RFL} from the Discord.',
           '3. Extract the RflUltraRealism zip into the "Modules" folder of the game.',
           '4. In the launcher, turn it on and place it below Realistic Feudal Life. It does not work with Kingdoms Alive.',
           '5. Start a **new campaign** with the game\'s **Fast Mode off**. A year then has 84 days. It does nothing in a campaign you had already started.',
           '6. A window explains the money when the campaign begins. If you see it, Ultra Realism is on.', '',
           'Keep the module on for that campaign. Without it, prices and wages do not match the gold everyone has.', '',
           '## What it changes', '',
           '**Prices and money**', '',
           '- Weapons, armor, horses, food, goods and ships have the prices found in accounts of the years 1250 to 1360. The usual prices of the game are not used.',
           '- Put the mouse over an amount to see it in the denars of the base game. With Mod Configuration Menu you can also show all money as plain numbers.',
           '- Weapons, armor and horses sell for about 80% of their price in towns.',
           '- Wages follow the pay of the time, and nobles cost much more at war than in peace. See [Wages](wages.md).',
           '- Quests, tournaments, workshops and bounties pay by the same prices.',
           '- Forging a weapon takes more stamina the more the weapon is worth. The button shows how much.', '',
           '**Food and fiefs**', '',
           '- A day on the campaign map stands for a little over four real days, and parties eat that much food in it.',
           '- Garrisons are smaller. A castle holds 60 men and a town 120, and Barracks add up to 45 and 90. AI lords keep about a third of that, and more at the front of a war if they can pay.',
           '- Buildings are paid for, by you and by AI lords. A town puts in £65 a year by itself and its lord pays the rest. A castle puts in nothing.',
           '- Knights who owe service for their land serve 20 days a year without pay.', '',
           '**War**', '',
           '- AI lords stay at their seat with a small retinue until an army calls them or they have a reason to ride out. They take their levy when they are called.',
           '- An army to attack another kingdom takes 10 days to gather, yours too. One to relieve a siege leaves at once.',
           '- Wars between kingdoms last longer. It takes one and a half times as many days before a long war pushes them to peace.',
           '- Raiding a village takes half the time.',
           '- If you besiege a place far from the border of your kingdom, your men eat more, food costs you more, some of your common troops desert each day and your army loses cohesion faster.', '',
           '**Prisoners**', '',
           '- The ransom of the leader of a clan is a third of what the clan earns in a year. For other nobles of the clan it is 40% of that.',
           '- You can swap any noble for any noble. The clan of the more valuable one pays the difference.',
           '- Ransom brokers do not buy nobles.', '',
           '## The price lists', '']
    for p, (t, intro) in PAGES.items():
        out.append(f'- [{t}]({p}.md)')
    out += ['- [Wages](wages.md): what soldiers earned, and the pay of every troop',
            '- [Sources](sources.md): every work used, with links', '',
            '## How to read the prices', '',
            '- **d** is a penny, **s** is a shilling, **£** is a pound.',
            '- 12 pence make 1 shilling. 20 shillings make 1 pound. A pound is 240 pence.',
            '- *£3 13s 4d* is 3 pounds, 13 shillings and 4 pence.',
            '- Prices are rounded down. Those under a shilling keep one decimal, those under a penny keep two.', '',
            '## How much is that?', '',
            'What people earned in a day, in England:', '', '| Who | Pay for a day | Sources |', '|---|---|---|']
    for w in j['wages']:
        if w['check'] not in D['text']['sueldos']:
            die(f'wage of {w["who"]}: {w["check"]!r} is not in the data')
        pay[w['who']] = w['pence']
        out.append(f'| {w["who"]} | {money(w["pence"])} | {B.refs(w["refs"])} |')
    out += ['', 'More of them, and what each troop is paid in the game: [Wages](wages.md).', '',
            'How many days each had to serve to pay for these, at the ordinary price:', '',
            '| | Price | Archer on foot | Squire or man-at-arms | Knight |', '|---|---|---|---|---|']
    who = ['Archer on foot, 1346', 'Squire or man-at-arms', 'Knight']
    for lab in ('Espada común', 'Bacinete', 'Cota de malla / haubergeon de hierro', 'Rocín', 'Destrier o gran caballo de guerra'):
        p = D['rows'][lab]['price']
        nm = next(r['name'] for r in j['rows'] if r['label'] == lab)
        out.append(f'| {nm} | {money(p)} | ' + ' | '.join(f'{int((p / pay[w]).to_integral_value(ROUND_CEILING)):,}' for w in who) + ' |')
    out += ['', '## How the prices were found', '',
            '- The prices come from accounts of 1250 to 1360: what kings, bishops, colleges, nobles and the papal court wrote down when they bought something. '
            'Most are from England, France and the papal court in Avignon, with a few from Italy, Germany, Spain and Norway. '
            'Where nothing was found in those years, a slightly later price is used and the page says so.',
            '- Foreign money is turned into English silver pence with the exchange rate of the time '
            f'({B.refs([dict(src="spufford")])}).',
            '- **Ordinary** is the middle price of the accounts found: half are lower and half are higher. A payer who bought many times in ten years counts once.',
            '- **Cheap** and **best** are real purchases: the lowest and the highest price of ordinary quality. Most luxury pieces made for kings are left out. A few of the figures are averages of many purchases, given by a modern study.',
            '- **Estimate** means that no purchase of that object was found, or that the game item needs a price the accounts do not give. The page says what the estimate is based on.',
            '- Some figures come from modern studies that read the accounts, not from the accounts themselves. The sources show which.',
            '- Which historical object each game item stands for is our choice. Better items use better prices: the lowest tier uses the cheap price, '
            'the middle tiers go up to the ordinary price, and the highest tiers use the best one.',
            '- Where only one purchase exists, better tiers are stepped up from it, about a quarter more for each tier. That is an estimate.',
            '- Chickens and geese are priced per bird.', '']
    return out


# Troops shown as examples: name, line, tier. Their tier and horse were read from the game's own files.
TROOPS = [('Vlandian Recruit', 'foot', 1), ('Imperial Archer', 'foot', 2), ('Vlandian Spearman', 'foot', 3), ('Vlandian Swordsman', 'foot', 4),
          ('Vlandian Sergeant', 'foot', 5), ('Khuzait Tribal Warrior', 'mounted', 2), ('Vlandian Light Cavalry', 'mounted', 3),
          ('Vlandian Cavalry', 'mounted', 4), ('Khuzait Heavy Horse Archer', 'mounted', 5), ('Vlandian Squire', 'noble', 2),
          ('Vlandian Gallant', 'noble', 3), ('Vlandian Knight', 'noble', 4), ('Vlandian Champion', 'noble', 5), ('Vlandian Banner Knight', 'noble', 6),
          ('Battanian Fian Champion', 'noble', 6)]
# Tiers whose pay was found in the accounts for that kind of soldier: the others are estimates.
FOUND = {'foot': (1, 2, 3, 4), 'mounted': (2, 4), 'noble': (3, 4)}
NONE = {('foot', 6), ('mounted', 1), ('mounted', 6), ('noble', 1)}  # the game has no such troop
PEACE, BONUS = Decimal('0.33'), Decimal(100 * 160) / 30 / (Decimal('365.25') / 4)  # 100 marks a quarter for 30 men-at-arms
FREE_DAYS = 20  # days of the campaign a knight serves for his land each year (SettingsUltra.cs, UltraFreeServiceDays)
DAY = Decimal('365.25') / 84  # real days in a day of the campaign map


def tier_pay(D):
    rows = table(D['text']['sueldos'], '| Nivel | **A pie** d/día real |', 'sueldos')
    return {int(n): dict(foot=num(c[1]), mounted=num(c[3]), noble=num(c[5])) for n, c in rows.items() if 1 <= int(n) <= 6}


def bonus(line, tier):
    """Men-at-arms: noble troops from tier 3, mounted common troops from tier 4."""
    return BONUS if tier >= {'noble': 3, 'mounted': 4}.get(line, 9) else D0


def wages_page(D, B, j):
    T = tier_pay(D)
    fig = lambda line, t: DASH if (line, t) in NONE else money(T[t][line]) + ('' if t in FOUND[line] else ' *(estimate)*')
    out = ['# Wages', '', 'What soldiers earned in a day between 1277 and 1374, and what troops are paid in the game.', '', WARN,
           'All pay on this page is for one real day, unless it says otherwise. [How to read the prices](index.md#how-to-read-the-prices).', '',
           '## Historical pay', '', '| Who | Pay for a day | Sources |', '|---|---|---|']
    for w in sorted(j['wages'] + j['wages_more'], key=lambda w: -w['pence']):
        if w['check'] not in D['text']['sueldos'].replace('**1 s 6 d (18 d)**', '1 s 6 d (18 d)'):
            die(f'wage of {w["who"]}: {w["check"]!r} is not in the data')
        out.append(f'| {w["who"]} | {money(w["pence"])} | {B.refs(w["refs"])} |')
    out += ['', '## Troops in the game', '', 'Pay for a day, by tier:', '',
            '| Tier | Common troops on foot | Common troops on horseback | Noble troops |', '|---|---|---|---|']
    out += [f'| {t} | {fig("foot", t)} | {fig("mounted", t)} | {fig("noble", t)} |' for t in T]
    out += ['', '- **Noble troops** are those of the noble line of each culture, such as Vlandian Squire to Vlandian Banner Knight. A tier 4 noble troop is paid as a knight, and a tier 3 one as a squire. The tier 2 ones, Vlandian Squire among them, are young men still in training and are paid as mounted archers.',
            '- Common troops follow the pay of real soldiers: levied foot, archers, crossbowmen, armored foot. A horse doubles the pay, as it did for archers and for men in armor.',
            '- *Estimate* means that no pay was found for that kind of soldier, and the figure is a step between those that were found, or above them. A dash means that the game has no such troop. '
            'A tier 6 noble troop gets one and a half times the pay of a knight, less than a banneret.', '',
            '## Peace and war', '', '| Troops | In a party, in peace | In a party, at war | In a garrison |', '|---|---|---|---|',
            '| Common troops on foot | Full pay | Full pay | Full pay |',
            f'| Common troops on horseback | Full pay | Full pay, and {money(BONUS)} more from tier 4 | Full pay |',
            f'| Noble troops | A third of the pay | Full pay, and {money(BONUS)} more from tier 3 | Full pay |',
            '', '- **Waiting.** A party at war that has waited 6 hours or more inside a town or castle of its kingdom is paid as in peace that day.',
            f'- **A third in peace.** A knight of the household of Edward I who was not drawing daily pay got 18 marks (£12) a year in fees and robes, a third of what 2s a day would make ({B.refs([dict(src="ingamells", pages=[124])])}).',
            f'- **The war bonus.** For each 30 men-at-arms, 100 marks (£66 13s 4d) every three months, on top of their daily pay ({B.refs([dict(src="walker")])}). In the game it is the same for a knight and for a squire.',
            f'- **The levy** costs nothing at home and is paid from the day it leaves. It is not paid either while it defends its own fief in a siege. Under Edward I men served unpaid in their own county, and were paid as soon as they left it ({B.refs([dict(src="morris", pages=[94])])}).',
            f'- **Knights who owe service for their land** cost nothing at home or on the walls of their fief, and serve {FREE_DAYS} days of the campaign map a year for free, about {int(FREE_DAYS * DAY)} real days. '
            f'After that they are paid as other noble troops. Under Edward I the free service was shorter, 40 real days ({B.refs([dict(src="morris", pages=[47, 55])])}).',
            '- **Companions** are paid as noble troops, by their level: from level 16 as a squire, from level 21 as a knight, and never less than a tier 2 noble troop. At war they always get the war bonus. '
            'Family members are paid the same in any other party of your clan, and nothing in yours.',
            '- **Sellswords** are paid as common troops of their tier. **Caravan guards** get a quarter more than that.',
            '', '## Some troops, in peace and at war', '',
            'A year in the campaign has 84 days, so a day on the campaign map stands for a little over four real days. The last two columns are what you pay each day on the campaign map. All figures are rounded down.', '',
            '| Troop | Tier | Real day, peace | Real day, war | Campaign day, peace | Campaign day, war |', '|---|---|---|---|---|---|']
    for n, line, t in TROOPS:
        full = T[t][line]
        peace, war = full * (PEACE if line == 'noble' else 1), full + bonus(line, t)
        # a campaign day as the game reckons it: whole units, 100 to the penny (UltraPay.cs, Units and PartyPay)
        units = lambda x: x.quantize(Decimal(1), ROUND_HALF_UP)
        wage = units(full * 100 * DAY)
        day = units(wage * PEACE) if line == 'noble' else wage
        fight = wage + units(bonus(line, t) * 100 * DAY)
        out.append(f'| {n} | {t} | {money(peace)} | {money(war)} | {money(day / 100)} | {money(fight / 100)} |')
    return out + ['']


def sources_page(B):
    out = ['# Sources', '', 'Every work used for the prices and the wages, and what was taken from it. '
           'On the price pages, the page numbers open the scanned book at that page.', '', WARN,
           '| Work | Year | What was taken from it |', '|---|---|---|']
    for k, s in sorted(B.src.items(), key=lambda kv: kv[1]['short'].lower()):
        if k not in B.used:
            continue
        B.links[s['link']] += 1
        out.append(f'| **{s["short"]}**<br>{s["author"]}, [*{s["title"]}*]({s["link"]}) | {s["year"]} | {s["taken"]} |')
    return out + ['']


def build(D, j):
    B = Book(j, D['text'])
    for r in j['rows']:
        if r['label'] not in D['rows']:
            die(f'row {r["label"]!r} is not in the data')
    blocks = items_of(D, j)
    grows = goods_rows(D, j)
    P = OrderedDict([('index', overview(D, B, j))])
    for p in ('weapons', 'armor', 'clothing', 'horses'):
        P[p] = equipment_page(D, B, j, p, blocks)
    P['food'] = goods_page(D, B, j, 'food', 'food', grows)
    P['trade-goods'] = goods_page(D, B, j, 'trade-goods', 'trade', grows)
    P['ships'] = ships_page(D, B, j)
    P['wages'] = wages_page(D, B, j)
    P['sources'] = sources_page(B)
    for k in B.src:
        if k not in B.used:
            print('note: source never used:', k)
    return {k: '\n'.join(v).rstrip('\n') + '\n' for k, v in P.items()}, B


# ---------- the check: read the pages back and compare with the data, by another road ----------
PRICE = r'£[\d,]+(?: \d+s)?(?: \d+d)?|\d+s(?: \d+d)?|\d+(?:\.\d+)?d'


def same(shown, real, what):
    v, step = unmoney(shown)
    if not D0 <= Decimal(real) - v < step:
        die(f'{what}: page says {shown}, data say {real}')


def check(D, j, pages):
    n = Counter()
    data_dir = {}
    # item list, straight from the lines of the file
    for r in D['items']:
        data_dir.setdefault((esc(r['name']), r['level'] or DASH), []).append(Decimal(r['pence']))
    seen = set()
    byname = {r['name']: r['label'] for r in j['rows']}
    gname = {g['name']: g['label'] for g in j['goods']}
    raw = '\n'.join(D['text'].values()).replace('**', '')
    final = raw[raw.index('| Objeto del juego | Peso del juego |'):].split('\n')
    for page, text in pages.items():
        if page in ('index', 'sources'):
            continue
        if page == 'wages':
            rows = [cells(l) for l in raw.split('\n') if re.match(r'\| [1-6] \| [\d,]+ ', l) and l.count('|') == 10]
            shown = [cells(l) for l in text.split('\n') if re.match(r'\| [1-6] \|', l)]
            if len(rows) != 6 or len(shown) != 6:
                die('wages: tiers')
            for s, r in zip(shown, rows):
                for i, k in ((1, 1), (2, 3), (3, 5)):
                    if s[i] == DASH:
                        n['empty'] += 1
                        continue
                    same(re.match(PRICE, s[i]).group(), Decimal(re.match(r'[\d,]+', r[k]).group().replace(',', '.')), f'wages, tier {s[0]}')
                    n['tier wages'] += 1
            continue
        for line in text.split('\n'):
            l = line.strip()
            if not l.startswith('| ') or l.startswith(('| Kind', '| Item', '| Goods', '| Ship |')):
                continue
            c = cells(l)
            if line.startswith('    |'):
                p = re.match(PRICE, c[2]).group()
                v, step = unmoney(p)
                hit = [x for x in data_dir.get((c[0], c[1]), []) if D0 <= x - v < step]
                if not hit:
                    die(f'{page}: {c[0]} tier {c[1]} at {p} is not in the data')
                seen.update((c[0], c[1], x) for x in hit)
                n['items'] += 1
            elif page == 'ships' and len(c) == 3:
                same(re.match(PRICE, c[1]).group(), data_dir[(c[0], DASH)][0], c[0])
                seen.add((c[0], DASH, data_dir[(c[0], DASH)][0]))
                n['items'] += 1
            else:
                name = re.match(r'\*\*(.+?)\*\*', c[0])[1]
                if page in ('food', 'trade-goods'):
                    same(re.match(PRICE, c[2]).group(), data_dir[(name, DASH)][0], name)
                    seen.add((name, DASH, data_dir[(name, DASH)][0]))
                    line_ = next(x for x in final if x.startswith(f'| {gname[name]} |'))
                    if c[3] != DASH:
                        same(re.match(PRICE, c[3]).group(), num(cells(line_)[5]), name + ', dearest')
                    if c[4] != DASH and int(re.match(r'\d+', c[4]).group()) != int(cells(line_)[4]):
                        die(f'{name}: number of prices')
                    n['goods'] += 1
                elif page == 'ships':
                    s = next(s for s in j['ships'] if s['name'] == name)
                    line_ = next(x for x in final if s['match'] in x and x.startswith('| Barco'))
                    same(c[1], num(cells(line_)[3]), name)
                    n['ship kinds'] += 1
                else:
                    r = D['rows'][byname[name]]
                    line_ = [cells(x) for x in raw.split('\n') if x.startswith(f'| {byname[name]} |')]
                    if not any(len(x) > 1 and num(x[1]) == r['price'] for x in line_):
                        die(f'{name}: the ordinary price is not in its row')
                    for i, k in ((1, 'lo'), (2, 'price'), (3, 'hi')):
                        if c[i] != DASH:
                            same(re.match(PRICE, c[i]).group(), r[k], f'{name}, {k}')
                    n['kinds'] += 1
    left = {(esc(r['name']), r['level'] or DASH, Decimal(r['pence'])) for r in D['items']} - seen
    if left:
        die(f'{len(left)} items of the data are not on the pages: {sorted(left)[:5]}')
    spanish = re.compile(r'\b(fuente|fila|ronda|nivel|estimaci|por regla|armas-|\.md:|\.tsv)\b')
    for page, text in pages.items():
        plain = re.sub(r'\]\([^)]*\)|&\w+;|&#\d+;', '', text)
        if ';' in plain:
            die(f'{page}: a ";" near {plain[max(0, plain.index(";") - 60):plain.index(";")]!r}')
        m = spanish.search(text)
        if m:
            die(f'{page}: internal word {m.group()!r}')
    return n


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 1:
        sys.exit(__doc__)
    j = json.loads((HERE / 'ultra_sources.json').read_text(encoding='utf-8'))
    D = load(Path(args[0]))
    pages, B = build(D, j)
    if '--check' in sys.argv:
        for k, t in pages.items():
            if (OUT / f'{k}.md').read_text(encoding='utf-8') != t:
                die(f'{k}.md is out of date: run the script again without --check')
    else:
        OUT.mkdir(parents=True, exist_ok=True)
        for k, t in pages.items():
            (OUT / f'{k}.md').write_text(t, encoding='utf-8')
    disk = {k: (OUT / f'{k}.md').read_text(encoding='utf-8') for k in pages}
    n = check(D, j, disk)
    print('checked against the data:', ', '.join(f'{v} {k}' for k, v in n.items()))
    print(f'links: {sum(B.links.values())} in all, {len(B.links)} different, {len(B.exact)} of them to the exact page')
    if '--links' in sys.argv:
        print('\n'.join(B.links))


if __name__ == '__main__':
    main()
