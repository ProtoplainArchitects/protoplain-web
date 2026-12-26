"""把 pp-archive 的歷年專案匯出成網站「索引」頁可公開的總表。

用法：
    python3 -I scripts/export_index.py <elevation-data.json> <index-keywords.json> [--check]

index-keywords.json 是判讀類型與縣市用的關鍵字，格式為
    {"types": [[類型, [關鍵字, ...]], ...], "counties": [[縣市, [關鍵字, ...]], ...]}
由上而下第一個命中的為準。關鍵字會透露未公開的專案，所以只放在本所內部、與 pp-archive 資料一起保管，
不可放進這個公開 repo（檔名已列入 .gitignore），也不要把關鍵字寫回程式或註解。

行政服務（代辦執照、變更使用等，代碼字尾 D 或性質為行政）不算設計作品，不列入總表。
只輸出白名單欄位：年份、類別（建築／室內／景觀／規劃／展覽）、類型（住宅、教育……）、
縣市，以及對上網站作品時的 slug。專案名稱、代碼、業主、狀態、得獎、金額都不寫出；
類型與縣市是從名稱裡的關鍵字判讀出來的通稱，判讀不出來就留空。
列的順序依年份、類別、類型排，不沿用代碼順序。
--check 只在本機印出每案的判讀結果（含名稱）供人工核對，不寫檔；輸出不要貼進 repo 或 PR。
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from export_dots import CODES, SITE  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / 'src' / 'data' / 'project-index.json'

# 只給索引頁用的補充對照：這些專案已有作品頁，不再另列一列無案名的紀錄（2026-12-26 核對原始資料並經確認）。
# 不放進 export_dots.py 的 CODES，避免連帶改動歷年專案微塵的連結。
INDEX_CODES = {
    '110151A': 'stillness-seats',
    '114198A': 'bamboo-light-pavilion',
    '111158E': 'tectonics-of-the-island-2023',
    '112165E': 'tectonics-of-the-island-2025',
    '111154L': 'shibi-bamboo-forest',
}


def first(table, text):
    for label, words in table:
        if any(w in text for w in words):
            return label
    return ''


def category(p, text, typ):
    suffix = re.sub(r'^\d+', '', p['code'])
    if p['nature'].startswith('展覽') or typ == '展覽' or 'E' in suffix:
        return '展覽'
    if p['nature'].startswith('行政') or 'D' in suffix:
        return '行政'
    if 'L' in suffix and ('A' not in suffix or typ == '景觀'):
        return '景觀'
    if typ in ('景觀', '竹構築', '公共藝術'):
        return '景觀'
    if p['intOnly']:
        return '室內'
    if suffix == 'P':
        return '規劃'
    return '建築'


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    check = '--check' in sys.argv
    if len(args) != 2:
        sys.exit('用法：python3 -I scripts/export_index.py <elevation-data.json> <index-keywords.json> [--check]')
    projects = json.loads(Path(args[0]).read_text(encoding='utf-8'))
    keywords = json.loads(Path(args[1]).read_text(encoding='utf-8'))
    types, counties = keywords['types'], keywords['counties']

    # 與 export_dots.py 相同的作品對照
    slug_of = {p['k']: CODES[p['code']] for p in projects if p['code'] in CODES}
    for slug, words in SITE.items():
        if slug in slug_of.values():
            continue
        cands = [p for p in projects if any(w in p['name'] or any(w in x for x in p['works']) for w in words)]
        if cands:
            slug_of.setdefault(max(cands, key=lambda p: p['w'] or 0)['k'], slug)

    for p in projects:
        if p['code'] in INDEX_CODES:
            slug_of[p['k']] = INDEX_CODES[p['code']]

    rows = []
    for p in projects:
        text = p['name'] + '｜' + '｜'.join(p['works'])
        ongoing = p['g'] == 'ongoing'
        typ = '' if ongoing else first(types, text)
        row = {
            'y': int(p['y'][:4]) if p['y'][:4].isdigit() else None,
            'c': category(p, text, typ),
            't': typ,
            'p': '' if ongoing else first(counties, text),
            's': slug_of.get(p['k']),
        }
        if ongoing:
            row['o'] = 1
        rows.append((row, p))

    if check:
        for row, p in sorted(rows, key=lambda r: (r[0]['c'], r[0]['t'], r[0]['p'])):
            print(row['y'], row['c'], row['t'] or '—', row['p'] or '—', row['s'] or '', '<<', p['name'], '|', ';'.join(p['works'])[:50])
        return

    out = sorted((r for r, _ in rows if r['c'] != '行政'), key=lambda r: (-(r['y'] or 0), r['c'], r['t'], r['p']))
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'寫入 {OUT.name}：{len(out)} 列，{sum(1 for r in out if r["s"])} 列對上網站作品，'
          f'{sum(1 for r in out if not r["t"])} 列類型留空，{sum(1 for r in out if not r["p"])} 列縣市留空')


if __name__ == '__main__':
    main()
