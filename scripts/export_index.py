"""把 pp-archive 的歷年專案匯出成網站「索引」頁可公開的總表。

用法：
    python3 -I scripts/export_index.py <elevation-data.json> [--check]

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

# 類型：由上而下第一個命中的為準
TYPES = [
    ('展覽', ['策展', '特展', '展示板', '展示區', '學苑', '藝術季', '再定位']),
    ('公共藝術', ['公共藝術']),
    ('社會住宅', ['社會住宅', '公共住宅']),
    ('宿舍', ['宿舍']),
    ('教育', ['幼兒園', '幼稚園', '國小', '國民小學', '高中', '校舍', '校園', '中一中']),
    ('醫療福祉', ['醫院', '診所', '婦產', '護理', '長照', '安養', '老人', '熟齡', '福利', '慈心']),
    ('宗教與殯葬', ['教會', '藍田寺', '禪修', '靜思堂', '佛塔', '納骨', '火化']),
    ('文化設施', ['圖書館', '博物館', '文化館', '文化園區', '故居', '酒家', '再生基地', '展示中心']),
    ('運動設施', ['運動館', '艇庫', '羽球', '田徑']),
    ('公共建築', ['活動中心', '地政', '辦公廳舍', '服務所', '服務站', '水土保持']),
    ('竹構築', ['竹構', '竹編', '竹創', '菇寮', '林鐵']),
    ('廠辦', ['廠辦', '廠房', '平鎮廠']),
    ('景觀', ['景觀', '登山口', '月台', '公廁', '農場']),
    ('集合住宅', ['集合住宅', '連棟', '合作住宅', '公寓', '教師新村', '豐境敘美']),
    ('商業空間', ['店', '餐', '咖啡', '食堂', '火鍋', '髮廊', '商業', '接待中心', '會館', '招待所', '展示室', '民宿', '生活坊', '共享', '藥局']),
    ('辦公', ['辦公', '商辦']),
    ('住宅', ['宅', '住家', '廚房', '惠宇', '鄉林皇居', '國泰森林', '寶輝花園', '聯聚', '一月春語', '國聚', '尖域', '大坑十期', '宏台']),
]

# 縣市：名稱裡出現的地名 -> 縣市（鄉鎮區只列資料裡出現過的）
COUNTIES = [
    ('海外', ['成都', '義大利', '沙烏地', '印度', '帕特納']),
    ('宜蘭縣', ['宜蘭', '冬山河']),
    ('新北市', ['新北', '林口', '汐止', '金瓜石', '礦山', '三峽']),
    ('桃園市', ['桃園', '大溪', '八德', '中壢', '平鎮']),
    ('新竹縣', ['新竹', '湖口', '寶山']),
    ('苗栗縣', ['苗栗', '三義', '造橋', '頭份']),
    ('彰化縣', ['彰化', '員林', '伸港', '溪州', '二林', '田中', '和東國小', '大村']),
    ('南投縣', ['南投', '魚池', '草屯', '中寮', '集集', '日月潭', '溪頭', '頭社']),
    ('雲林縣', ['雲林', '斗六', '麥寮', '石壁']),
    ('嘉義縣', ['阿里山']),
    ('嘉義市', ['嘉義']),
    ('臺南市', ['台南', '臺南', '仁德']),
    ('高雄市', ['高雄', '小港', '路竹']),
    ('屏東縣', ['屏東', '東港', '牡丹']),
    ('花蓮縣', ['花蓮', '壽豐']),
    ('臺東縣', ['台東', '臺東']),
    ('金門縣', ['金門']),
    ('臺中市', ['台中', '臺中', '豐原', '大甲', '北屯', '大雅', '后里', '沙鹿', '西屯', '龍井', '東勢', '神岡', '大里',
              '潭子', '烏日', '石岡', '南屯', '新社', '外埔', '梧棲', '太平', '大坑', '東海', '坪頂', '中區', '西區',
              '南區', '北區', '東區', '八仙山', '鈴蘭通', '葫蘆墩', '中一中', '精誠']),
]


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
    projects = json.loads(Path(args[0]).read_text(encoding='utf-8'))

    # 與 export_dots.py 相同的作品對照
    slug_of = {p['k']: CODES[p['code']] for p in projects if p['code'] in CODES}
    for slug, words in SITE.items():
        if slug in slug_of.values():
            continue
        cands = [p for p in projects if any(w in p['name'] or any(w in x for x in p['works']) for w in words)]
        if cands:
            slug_of.setdefault(max(cands, key=lambda p: p['w'] or 0)['k'], slug)

    rows = []
    for p in projects:
        text = p['name'] + '｜' + '｜'.join(p['works'])
        ongoing = p['g'] == 'ongoing'
        typ = '' if ongoing else first(TYPES, text)
        row = {
            'y': int(p['y'][:4]) if p['y'][:4].isdigit() else None,
            'c': category(p, text, typ),
            't': typ,
            'p': '' if ongoing else first(COUNTIES, text),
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
