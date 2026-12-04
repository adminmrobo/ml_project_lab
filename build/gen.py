# -*- coding: utf-8 -*-
import json, os, re, csv, html, base64, io, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import FLOORS, WIP
from theory import T as THEORY, REFS, bib
from extra import DASH, AHN, NEW_REFS, T_ADD, T12_NOTE, F14, F15, COVER_ALT
from datasets import DATASETS, FLOOR_DATA, RAW, FIN, FIN_SITE, FIN_CH, FIN_FILE, FLOOR_FIN
from labcode import LAB
REFS.update(NEW_REFS)
if 14 not in THEORY:
    THEORY.update(T_ADD); THEORY[12]['notes'].append(T12_NOTE); THEORY[12]['refs'].append('gelman')
if not any(f['n'] == 14 for f in FLOORS):
    FLOORS.extend([F14, F15]); WIP[:] = []
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
B = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://adminmrobo.github.io/ml_project_lab/'
SKILL = '<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">'
CSS = open(B + '/lab.css', encoding='utf-8').read()
CORE = open(B + '/core.js', encoding='utf-8').read()
WJS = open(B + '/widgets.js', encoding='utf-8').read()
WJS2 = open(B + '/widgets2.js', encoding='utf-8').read()
OUTS = json.load(open(B + '/code_outputs.json', encoding='utf-8'))
UIJS = ('(function(){function c(b){var t=document.getElementById(b.getAttribute("data-copy"));if(!t)return;var s=t.textContent;'
        'function ok(){var o=b.textContent;b.textContent="복사했어요";setTimeout(function(){b.textContent=o},1400)}'
        'try{navigator.clipboard.writeText(s).then(ok,function(){})}catch(e){}}'
        'document.querySelectorAll("button[data-copy]").forEach(function(b){b.addEventListener("click",function(){c(b)})});'
        'document.querySelectorAll(".dstabs").forEach(function(w){var bs=w.querySelectorAll("button[data-ds]");bs.forEach(function(b){b.addEventListener("click",function(){'
        'bs.forEach(function(x){x.setAttribute("aria-selected",String(x===b))});w.parentNode.querySelectorAll(".dspanel").forEach(function(p){p.hidden=p.getAttribute("data-ds")!==b.getAttribute("data-ds")})})})})})();')
SPR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprites_all.json')))
NAMES = {'doc': '박사', 'asst': '조수 하루', 'fly': '초파리 연구원', 'robo': '주판봇', 'sia': '인턴 시아', 'moa': '인턴 모아', 'x1': 'X1', 'x2': 'X2', 'x3': 'X3'}
MOOD = {'doc': {'front': 'e08', 'point': 'e07', 'think': 'e09', 'ok': 'e10', 'verdict': 'e18'},
        'asst': {'spark': 'e01', 'point': 'e07', 'report': 'e07', 'firm': 'e12', 'smile': 'e13', 'soft': 'e16', 'shock': 'e24'},
        'fly': {'look': 'e07', 'point': 'e08', 'clip': 'e10', 'coffee': 'e13', 'arms': 'e16', 'cry': 'e21'},
        'robo': {'alert': 'e04', 'huh': 'e07', 'calc': 'e09', 'happy': 'e12', 'smile': 'e13', 'blush': 'e14', 'coin': 'e16', 'meh': 'e18', 'sigh': 'e20'},
        'sia': {'point': 'e07', 'explain': 'e08', 'think': 'e09', 'smile': 'e13', 'soft': 'e16', 'yawn': 'e17'},
        'moa': {'relax': 'e01', 'point': 'e07', 'think': 'e09', 'ok': 'e10', 'cheer': 'e12', 'smile': 'e13', 'wow': 'e19', 'cry': 'e21'},
        'x1': {'think': 'e09', 'smile': 'e13', 'soft': 'e16'}, 'x2': {'think': 'e09', 'smile': 'e13', 'soft': 'e16'},
        'x3': {'spark': 'e01', 'wow': 'e04', 'think': 'e09', 'smile': 'e13', 'soft': 'e16'}}
CREW = [('doc_front', '박사', '연구소장 · 심판', '데이터로 판정하고, 처음 오신 분이 막힐 곳을 짚어 주는 선생님', 'tj'),
        ('fly_clip', '초파리 연구원', '검증팀 조장', '“일단 의심하고 짚어 본다.” 성적표·누수·가정을 먼저 확인합니다', 'tv'),
        ('sia_explain', '인턴 시아', '검증팀 · 기술 문서', '실험 기록과 설명서를 꼼꼼하게 정리합니다', 'tv'),
        ('x1_think', 'X1 (미공개 연구원)', '검증팀 · 코드 리뷰', '날카로운 질문으로 숨은 가정을 찾아냅니다', 'tv'),
        ('x2_think', 'X2 (미공개 연구원)', '검증팀 · 데이터 담당', '숫자 하나하나를 다시 세어 확인합니다', 'tv'),
        ('robo_happy', '주판봇', '개발팀 조장', '“크게, 많이, 빨리 해 본다.” 성급하지만 추진력은 최고', 'td'),
        ('moa_cheer', '인턴 모아', '개발팀 · 기록과 데모', '발표와 시연, 팀 응원을 맡습니다', 'td'),
        ('asst_smile', '조수 하루', '개발팀 · 처음 오신 분 눈높이', '수식이 나오면 대신 물어보는 질문 담당', 'td'),
        ('x3_wow', 'X3 (미공개 연구원)', '개발팀 · 시제품', '버튼부터 눌러 보는 실험 먼저 담당', 'td')]
KIND = {'dev': ('k-dev', '개발'), 'test': ('k-test', '시험·검증'), 'talk': ('k-talk', '토의'), 'debate': ('k-debate', '토론'), 'doc': ('k-doc', '문서·정리')}
esc = html.escape


def spkey(spec):
    w, m = (spec.split('_') + ['smile'])[:2]
    return w + '_' + MOOD.get(w, {}).get(m, m)


def who(spec): return spec.split('_')[0]


def img(spec, cls=''):
    return '<img data-sp="%s" alt="%s" width="56" height="56"%s>' % (spec, NAMES[who(spec)], (' class="%s"' % cls) if cls else '')


def talk(lines):
    out = '<div class="talk">'
    for s, t in lines:
        w = who(s)
        out += '<div class="say">%s<div class="bub"><span class="who w-%s">%s</span><p>%s</p></div></div>' % (img(s), w, NAMES[w], esc(t))
    return out + '</div>'


def collect_specs(text):
    return set(re.findall(r'data-sp="([a-z0-9]+_[a-z]+)"', text))


def sprite_js(specs):
    d = {}
    for s in sorted(specs):
        k = spkey(s)
        if k in SPR: d[k] = SPR[k]
    return 'window.SPRITE=' + json.dumps(d, separators=(',', ':')) + ';'


# ---------- 데이터 ----------
SPC = ['Bream', 'Roach', 'Whitefish', 'Parkki', 'Perch', 'Pike', 'Smelt']
FISH = [[SPC.index(r['species']), float(r['weight_g']), float(r['length2_cm']), float(r['height_cm'])] for r in csv.DictReader(open(ROOT + '/data/fish_market_full.csv', encoding='utf-8'))]
PARTS = [[float(r['thickness_mm']), float(r['diameter_mm']), float(r['height_mm']), float(r['weight_g']), 1 if r['label'] == 'NG' else 0] for r in csv.DictReader(open(ROOT + '/data/parts_2class.csv', encoding='utf-8'))]
AIR = [float(r['Passengers']) for r in csv.DictReader(open(ROOT + '/data/airline_passengers.csv', encoding='utf-8'))]
WNEED = {'knn': 'FISH', 'kmeans': 'FISH', 'perc': 'FISH', 'thr': 'PARTS', 'cv': 'PARTS', 'sig': 'PARTS', 'gini': 'PARTS', 'polyfit': 'FISH', 'pcarot': 'FISH', 'roc': 'PARTS', 'tree2d': 'PARTS', 'seqwin': 'AIR'}


def data_js(widgets):
    d = {}
    for w in widgets:
        k = WNEED.get(w)
        if k == 'FISH': d['FISH'] = FISH
        if k == 'PARTS': d['PARTS'] = PARTS
        if k == 'AIR': d['AIR'] = AIR
    return 'window.DATA=' + json.dumps(d, separators=(',', ':')) + ';'


# ---------- 표지 그림 (임시: 캐릭터 팩 합성) ----------
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'


def spr_img(spec, size):
    b = base64.b64decode(SPR[spkey(spec)].split(',', 1)[1])
    return Image.open(io.BytesIO(b)).convert('RGBA').resize((size, size), Image.LANCZOS)


def px_bg(W, H, seed):
    im = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    g = 40
    for x in range(0, W, g): d.line([(x, 0), (x, H)], fill=(238, 242, 246))
    for y in range(0, H, g): d.line([(0, y), (W, y)], fill=(238, 242, 246))
    floor_y = int(H * 0.78)
    for x in range(0, W, 48):
        for y in range(floor_y, H, 48):
            d.rectangle([x, y, x + 47, y + 47], fill=(227, 232, 238) if ((x // 48 + y // 48) % 2) else (205, 213, 222))
    d.rectangle([0, floor_y - 4, W, floor_y], fill=(154, 165, 177))
    return im, d, floor_y


def _make_cover(n, title, act, specs, path_webp, path_og):
    W, H = 1600, 900
    im, d, fy = px_bg(W, H, n)
    f1 = ImageFont.truetype(FONT, 150); f2 = ImageFont.truetype(FONT, 52); f3 = ImageFont.truetype(FONT, 34)
    # 층 번호 판 (육각형)
    cx, cy, r = 200, 230, 130
    hexp = [(cx, cy - r), (cx + r * 0.87, cy - r / 2), (cx + r * 0.87, cy + r / 2), (cx, cy + r), (cx - r * 0.87, cy + r / 2), (cx - r * 0.87, cy - r / 2)]
    d.polygon(hexp, fill=(11, 122, 134))
    lab = '%dF' % n if n > 0 else 'B1'
    tw = d.textlength(lab, font=f1)
    d.text((cx - tw / 2, cy - 100), lab, font=f1, fill='white')
    # 제목 (두 줄까지)
    words = title.split(' ')
    lines, cur = [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=f2) > 1180 and cur: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    y = 120
    for ln in lines[:3]:
        d.text((380, y), ln, font=f2, fill=(22, 33, 43)); y += 70
    d.rounded_rectangle([380, y + 18, 380 + d.textlength(act, font=f3) + 40, y + 78], radius=30, fill=(253, 243, 225), outline=(163, 92, 0), width=3)
    d.text((400, y + 24), act, font=f3, fill=(163, 92, 0))
    # 캐릭터 줄
    k = len(specs); size = 230; gap = (W - 160 - size * k) / max(1, k - 1) if k > 1 else 0
    for i, s in enumerate(specs):
        sp = spr_img(s, size)
        x = int(80 + i * (size + gap)); im.paste(sp, (x, fy - size + 30), sp)
    d.text((W - 470, H - 56), '임시 표지 · 캐릭터 팩 합성', font=ImageFont.truetype(FONT, 26), fill=(91, 104, 116))
    im.save(path_webp, 'WEBP', quality=82, method=6)
    im.resize((960, 540), Image.LANCZOS).save(path_og, 'PNG', optimize=True)


def _make_index_cover(path_webp, path_og):
    W, H = 1600, 900
    im, d, fy = px_bg(W, H, 0)
    bx, bw = 700, 440; fh = 40; top = fy - 15 * fh
    for i in range(15):
        n = i + 1; y = fy - (i + 1) * fh
        lit = n <= 13
        d.rectangle([bx, y, bx + bw, y + fh - 4], fill=(246, 248, 250) if lit else (233, 236, 240), outline=(154, 165, 177), width=2)
        for wx in range(bx + 54, bx + bw - 20, 46):
            d.rectangle([wx, y + 8, wx + 28, y + fh - 12], fill=((255, 214, 120) if (n * 7 + wx) % 3 else (255, 236, 179)) if lit else (205, 213, 222))
        if n in (7, 15): d.rectangle([bx, y, bx + 12, y + fh - 4], fill=(163, 92, 0))
        d.text((bx + 8 + (14 if n in (7, 15) else 0), y + 6), '%dF' % n, font=ImageFont.truetype(FONT, 20), fill=(11, 122, 134) if lit else (120, 130, 140))
        if not lit:
            for sx in range(bx - 30, bx + bw + 30, 22): d.line([(sx, y), (sx + 14, y + fh - 4)], fill=(163, 140, 100), width=2)
    # 크레인
    d.line([(bx + bw + 60, fy), (bx + bw + 60, top - 120)], fill=(163, 92, 0), width=10)
    d.line([(bx + 120, top - 110), (bx + bw + 220, top - 110)], fill=(163, 92, 0), width=10)
    d.line([(bx + 200, top - 110), (bx + 200, top - 20)], fill=(91, 104, 116), width=3)
    d.text((60, 70), '기계학습 프로젝트', font=ImageFont.truetype(FONT, 56), fill=(22, 33, 43))
    d.text((60, 145), 'AI 소프트웨어 연구소', font=ImageFont.truetype(FONT, 56), fill=(11, 122, 134))
    left = ['doc_front', 'fly_clip', 'sia_explain', 'x1_think', 'x2_think']
    right = ['robo_happy', 'moa_cheer', 'asst_smile', 'x3_wow']
    for i, s in enumerate(left):
        sp = spr_img(s, 130); im.paste(sp, (20 + i * 112, fy - 104), sp)
    for i, s in enumerate(right):
        sp = spr_img(s, 130); im.paste(sp, (1190 + i * 96, fy - 104), sp)
    d.text((W - 470, H - 56), '임시 표지 · 캐릭터 팩 합성', font=ImageFont.truetype(FONT, 26), fill=(91, 104, 116))
    im.save(path_webp, 'WEBP', quality=82, method=6)
    im.resize((960, 540), Image.LANCZOS).save(path_og, 'PNG', optimize=True)



def use_src(name, path_webp, path_og):
    """assets/img/src/cover_<name>.(png|jpg|jpeg|webp) 가 있으면 그 그림을 표지로 쓴다."""
    base = os.path.join(ROOT, 'assets', 'img', 'src', 'cover_' + name)
    for ext in ('.png', '.jpg', '.jpeg', '.webp'):
        if os.path.exists(base + ext):
            im = Image.open(base + ext).convert('RGB')
            w, h = im.size; tw = min(w, int(h * 16 / 9)); th = int(tw * 9 / 16)
            im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th)).resize((1600, 900), Image.LANCZOS)
            for q in (86, 80, 74, 68, 62, 56, 50):
                im.save(path_webp, 'WEBP', quality=q, method=6)
                if os.path.getsize(path_webp) <= 220 * 1024: break
            im.resize((960, 540), Image.LANCZOS).save(path_og, 'PNG', optimize=True)
            return True
    return False


def has_src(name):
    base = os.path.join(ROOT, 'assets', 'img', 'src', 'cover_' + name)
    return any(os.path.exists(base + e) for e in ('.png', '.jpg', '.jpeg', '.webp'))


def make_cover(n, title, act, specs, path_webp, path_og):
    if use_src('%02d' % n if n > 0 else 'practice', path_webp, path_og): return
    _make_cover(n, title, act, specs, path_webp, path_og)


def make_index_cover(path_webp, path_og):
    if use_src('index', path_webp, path_og): return
    _make_index_cover(path_webp, path_og)

# ---------- 공용 조각 ----------
def head(title, desc, url, og, extra=''):
    return ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            '<title>%s</title><meta name="description" content="%s"><meta name="author" content="안상선">%s'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="article"><meta property="og:url" content="%s">'
            '<meta property="og:image" content="%s"><meta property="og:image:width" content="960"><meta property="og:image:height" content="540"><meta name="twitter:card" content="summary_large_image">'
            '<meta name="citation_title" content="%s"><meta name="citation_author" content="안상선"><meta name="dc.language" content="ko"><meta name="dc.rights" content="CC BY-NC 4.0">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet"><style>%s</style>%s</head>'
            % (esc(title), esc(desc), SKILL, esc(title), esc(desc), url, og, esc(title), CSS, extra))


def footer(extra=''):
    return ('<footer><div class="wrap">%s<p>글 · 안상선 (<a href="https://www.ahnboat.xyz">www.ahnboat.xyz</a>) · (주)M-Robo 대표 · <a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a></p>'
            '<p>국민대학교 소프트웨어융합대학원 인공지능전공 「기계학습프로젝트」(7176301-01, 2026학년도 2학기) 강의 해설 · CC BY-NC 4.0 (캐릭터 그림은 저작권자 허락 없이 재사용할 수 없습니다)</p>'
            '<p>페이지 속 실험은 브라우저에서 계산하는 교육용 모형입니다. 강의 노트북(Colab) 결과와 소수점이 조금 다를 수 있습니다.</p></div></footer>' % extra)


def scripts(widgets, specs):
    return '<script>%s\n%s\n%s\n%s\n%s\n%s</script></body></html>' % (sprite_js(specs), data_js(widgets), CORE, WJS, WJS2, UIJS)


def kg_block(G):
    return ('<section class="kgx kgx-sec level" id="kg"><div class="wrap"><h2>지식 그래프 · 지식 색인</h2><p>이 페이지에서 다룬 개념·모델·데이터와 그 관계입니다. 노드를 누르면 연결된 것만 남고 정의가 나옵니다. 아래 표는 같은 내용을 글로 적은 색인입니다.</p><div class="panel"><p class="ptitle">지식 그래프 — 눌러서 연결 보기</p><div data-w="kgviz"></div></div><details><summary>지식 색인 표로 보기</summary><div id="kg-mount"></div></details></div></section>'
            '<section class="kgx kgx-sec level" id="export"><div class="wrap"><h2>온톨로지 · 서지 꾸러미</h2><div id="export-mount"></div>'
            '<div class="say" style="margin-top:10px">%s<div class="bub"><span class="who w-asst">조수 하루</span><p>꾸러미는 내려받기만 해요. 연구 노트나 서지 관리 프로그램에 바로 넣을 수 있어요.</p></div></div></div></section>'
            '<script type="application/json" id="kg-raw">%s</script>' % (img('asst_smile'), json.dumps(G, ensure_ascii=False)))


def jsonld(title, url, desc, about):
    return '<script type="application/ld+json">%s</script>' % json.dumps({'@context': 'https://schema.org', '@type': 'LearningResource', 'name': title, 'url': url, 'description': desc, 'inLanguage': 'ko', 'author': {'@type': 'Person', 'name': '안상선', 'url': 'https://www.ahnboat.xyz'}, 'license': 'https://creativecommons.org/licenses/by-nc/4.0/', 'about': about, 'isPartOf': {'@type': 'Course', 'name': '기계학습프로젝트', 'provider': '국민대학교 소프트웨어융합대학원'}}, ensure_ascii=False)



def refs_html(n):
    TH = THEORY.get(n)
    if not TH: return ''
    return '<h3 id="refs">참고 문헌</h3><ol class="refs">%s</ol><p class="note">강의안 PDF·노트북의 수치는 각 표에 “강의안 보고값” 또는 “다시 돌린 값”으로 구분했습니다.</p>' % ''.join('<li>%s</li>' % esc(bib(k)) for k in TH['refs'])


# ---------- 실험 컨셉: 데이터 코너 · 대시보드 · 실험 노트 · 보강 ----------
def show_code(code):
    return code.replace('"RAW', '"' + RAW).replace('"FIN', '"' + FIN)


_cid = [0]


def code_box(code, out_key, label='모범 코드'):
    _cid[0] += 1
    cid = 'code%d' % _cid[0]
    h = '<div class="codebox"><div class="codehead"><b>%s</b><button class="bt" data-copy="%s">코드 복사</button></div><pre id="%s">%s</pre>' % (esc(label), cid, cid, esc(show_code(code)))
    o = OUTS.get(out_key)
    if o and o['ok']:
        h += '<p class="outlabel">실행 결과 · 이 저장소에서 실제로 돌린 출력</p><pre class="runout">%s</pre>' % esc(o['out'])
    return h + '</div>'


def data_corner(n, rel='../', heading=True, keys=None):
    keys = keys or FLOOR_DATA.get(n, [])
    if not keys: return ''
    h = '<section class="level datasec" id="data"><div class="lvhead"><span class="hex">DATA</span><h2>여기서 다룬 데이터</h2></div>' if heading else '<div class="datasec">'
    h += '<p>이 층에서 쓴 데이터를 바로 열어 보세요. 데이터마다 개요 · 실습할 수 있는 모델 · 모범 코드와 실제 실행 결과 · 생성 AI에게 시키는 법과 확인할 점을 모았습니다. 코드는 복사해 Colab 새 노트에 붙이면 GitHub에서 데이터를 바로 읽어 그대로 돌아갑니다.</p>'
    h += '<div class="dstabs" role="tablist">' + ''.join('<button class="bt" role="tab" data-ds="%s" aria-selected="%s">%s</button>' % (k, 'true' if i == 0 else 'false', esc(DATASETS[k]['name'].split(' (')[0])) for i, k in enumerate(keys)) + '</div>'
    for i, k in enumerate(keys):
        d = DATASETS[k]
        link = ('<a href="%sdata/%s" download>%s 내려받기</a>' % (rel, d['file'], d['file'])) if d.get('file') else (('<a href="%s" target="_blank" rel="noopener">원본 주소 열기</a>' % d['url']) if d.get('url') else '이 페이지 실험판과 코드가 만드는 환경')
        h += '<div class="dspanel" data-ds="%s"%s><h3>%s</h3>' % (k, '' if i == 0 else ' hidden', esc(d['name']))
        h += '<div class="dsgrid"><div class="tbl"><table><tr><th>크기</th><td>%s</td></tr><tr><th>맞힐 것</th><td>%s</td></tr><tr><th>열</th><td>%s</td></tr><tr><th>출처</th><td>%s</td></tr><tr><th>파일</th><td>%s</td></tr></table></div>' % (esc(d['rows']), esc(d['target']), esc(d['cols']), esc(d['source']), link)
        h += '<div><p class="dsnote"><b>주의할 점</b> · %s</p><p><b>이 데이터로 실습할 수 있는 모델</b></p><div class="chips2">%s</div>' % (esc(d['note']), ''.join('<span>%s</span>' % esc(m) for m in d['models']))
        if d.get('result'):
            h += '<p style="margin-top:12px"><b>분석 결과 (다시 돌린 값)</b></p><div class="tbl"><table>%s</table></div>' % ''.join('<tr><th>%s</th><td>%s</td></tr>' % (esc(a), esc(b)) for a, b in d['result'])
        if d.get('fin'):
            h += '<p class="finlink"><b>핀테크 데이터 연구실에서 이 데이터를 다루는 곳</b> · %s</p>' % ' · '.join('<a href="%s%s" target="_blank" rel="noopener">%s</a>' % (FIN_SITE, FIN_FILE[c], ('실습편 #01' if c == 'h1' else '%s회차 %s' % (int(c), FIN_CH[c].split(' — ')[0]))) for c in d['fin'])
        h += '</div></div>'
        if d.get('code'):
            h += code_box(d['code'], 'data:%s:code' % k, '모범 코드')
        if d.get('prompt'):
            _cid[0] += 1
            pid = 'prompt%d' % _cid[0]
            h += '<div class="aibox"><div class="codehead"><b>생성 AI에게 이렇게 시켜 보세요</b><button class="bt" data-copy="%s">프롬프트 복사</button></div><p class="prompt" id="%s">%s</p>' % (pid, pid, esc(d['prompt']))
            if d.get('ai_code'):
                h += code_box(d['ai_code'], 'data:%s:ai_code' % k, '생성 AI가 낼 법한 코드 (이 저장소에서 검증함)')
            if d.get('ai_check'):
                h += '<p><b>AI 코드에서 사람이 확인할 점</b></p><ul>%s</ul>' % ''.join('<li>%s</li>' % esc(c) for c in d['ai_check'])
            h += '</div>'
        h += '</div>'
    return h + ('</section>' if heading else '</div>')


def dash_sec(n):
    D = DASH.get(n)
    if not D: return ''
    h = '<section class="level" id="dash"><div class="lvhead"><span class="hex">LAB</span><h2>실험실 대시보드</h2></div><p>위 단계의 실험판에 더해, 손잡이를 움직여 결과가 어떻게 바뀌는지 보는 대시보드입니다. 숫자는 모두 브라우저에서 바로 계산합니다.</p>'
    for wn, t, d, line in D:
        h += '<div class="panel"><p class="ptitle">%s</p><p class="note" style="margin-top:0">%s</p>%s<div data-w="%s"></div></div>' % (esc(t), esc(d), talk([line]), wn)
    return h + '</section>'


def lab_sec(n):
    items = LAB.get(n)
    if not items: return ''
    h = '<section class="level" id="exp"><div class="lvhead"><span class="hex">PY</span><h2>파이썬 실험 노트</h2></div><div class="say">%s<div class="bub"><span class="who w-x2">X2</span><p>여기 코드는 전부 이 저장소에서 실제로 돌렸고, 아래 회색 상자가 그 출력이에요(scikit-learn 1.9.1, PyTorch 2.15). Colab에 붙이면 같은 결과가 나와야 합니다. 다르면 판(버전)부터 확인해 보세요.</p></div></div>' % img('x2_think')
    for i, (t, note, code) in enumerate(items):
        h += '<details%s class="expitem"><summary>%s</summary><p class="note">%s</p>%s</details>' % (' open' if i == 0 else '', esc(t), esc(note), code_box(code, 'lab:%d:%d' % (n, i), '실험 코드'))
    return h + '</section>'


def fin_cards(n):
    return ''.join('<a class="card deep fin" href="%s%s" target="_blank" rel="noopener"><span class="kind k-test">핀테크 데이터 연구실</span><b>%s</b><p>%s</p></a>' % (
        FIN_SITE, FIN_FILE[c], ('실습편 #01' if c == 'h1' else '%s회차' % int(c)), esc(FIN_CH[c])) for c in FLOOR_FIN.get(n, []))


def deep_sec(n):
    A = AHN.get(n)
    if not A: return ''
    fc = fin_cards(n)
    pre = ('<h3>자매 연구실 — 핀테크 데이터 연구실</h3><p>같은 데이터(여행자 보험·피싱 등)와 같은 모델을 핀테크 업무 장면으로 다룬 강의 해설입니다. 데이터 코너의 금융 데이터는 그쪽 저장소의 파일을 그대로 읽습니다.</p><div class="board">%s</div><h3>ahnboat.xyz 연구실</h3>' % fc) if fc else ''
    return '<section class="level" id="deep"><h2>더 깊이 — 연결된 연구실</h2>%s<p>이 층의 주제를 다른 각도로 다룬 연구실 해설입니다. 같은 캐릭터들이 나오고, 직접 돌려 보는 실험이 더 있습니다.</p><div class="board">%s</div></section>' % (pre, ''.join(
        '<a class="card deep" href="%s" target="_blank" rel="noopener"><span class="kind k-doc">연구실</span><b>%s</b><p>%s</p></a>' % (page_url(r), esc(t), esc(d)) for r, t, d in A))


DSHORT = {'bank': '카드 고객 이탈', 'medins': '의료 보험료', 'dmkt': '쇼핑몰 소비액', 'claims': '보험 사기', 'bankrupt': '기업 부도', 'portfolio': '주가 포트폴리오', 'sentiment': '금융 뉴스 감성', 'fish': 'Fish Market', 'fish10x': 'Fish 증강판', 'parts2': '부품 2범주', 'parts3': '부품 3범주', 'newparts': '신규 부품', 'travel': '여행자 보험', 'phish': '피싱 사이트', 'airline': '항공 승객', 'env': '꽃밭·격자 환경'}


def page_url(r): return 'https://adminmrobo.github.io/' + r + '/'

# ---------- 층 페이지 ----------
def floor_page(F, prev, nxt):
    n = F['n']; fname = F['slug'] + '.html'; url = BASE + 'floors/' + fname
    title = '%dF · %s' % (n, F['title'])
    desc = '%s %s: %s' % (F['week'], F['short'], F['three'][0])
    og = BASE + 'assets/img/og/cover_%02d.png' % n
    widgets = [s['widget'][0] for s in F['steps'] if s.get('widget')] + [d[0] for d in DASH.get(n, [])] + ['kgviz']
    nav = '<nav class="top"><a class="brand" href="../index.html"><span class="hex">%dF</span>기계학습 프로젝트 연구소</a><div class="links"><a class="hot" href="#data">여기서 다룬 데이터</a><a href="#first">처음 오신 분</a><a href="#crew">작업판</a>%s<a href="#dash">대시보드</a><a href="#exp">실험 노트</a><a href="#theory">이론 근거</a><a href="#real">실제 모델</a><a href="#ai">AI 판단</a><a href="#duel">대결</a><a href="#summary">정리</a><a href="#more">자료</a></div></nav>' % (
        n, ''.join('<a href="#lv%d">%d단계</a>' % (i + 1, i + 1) for i in range(len(F['steps']))))
    h = head(title + ' · 기계학습 프로젝트 AI 소프트웨어 연구소', desc, url, og, jsonld(title, url, desc, [k[0] for k in F['kg']]))
    h += '<body><div id="prog"></div>' + nav
    h += '<figure class="cover"><img class="cv" src="../assets/img/cover_%02d.webp" alt="%s" width="1600" height="900"><figcaption class="cover-chip">%dF · %s · %s</figcaption></figure>' % (n, esc(COVER_ALT.get(n) or '%d층 %s — 연구소 식구들이 %s 중인 %s' % (n, F['title'], F['act'], '픽셀아트 표지' if has_src('%02d' % n) else '임시 표지')), n, F['week'], esc(F['act']))
    h += '<main class="wrap"><header class="hero"><div class="kicker">%dF · %s (%s) · %s</div><h1>%s</h1><p class="question">%s</p>' % (n, F['week'], F['date'], esc(F['short']), esc(F['title']), esc(F['question']))
    h += '<section class="kpis" aria-label="이 층의 숫자 요약">' + ''.join('<div><b>%s</b><span>%s</span></div>' % (esc(a), esc(b)) for a, b in F['kpis']) + '</section>'
    h += talk(F['intro']) + '</header>'
    h += data_corner(n)
    # 처음 오신 분
    h += '<section class="level" id="first" style="padding-top:24px"><div class="first"><h3>처음 오신 분께 — 이 페이지를 3줄로</h3><ol><li><b>무엇을</b> · %s</li><li><b>왜 중요한가</b> · %s</li><li><b>업무에서는</b> · %s</li></ol><p class="note">코드·수식을 몰라도 됩니다. 수식은 조수 하루가 대신 물어보고, 코드는 접어 두었습니다.</p></div>' % tuple(esc(x) for x in F['three'])
    h += '<details><summary>영어 약어 풀이</summary><ul>' + ''.join('<li><b>%s</b> — %s</li>' % (esc(a), esc(b)) for a, b in F['abbr']) + '</ul></details>'
    h += '<div class="review"><b class="t">강의계획서와의 관계</b><p>%s</p></div></section>' % esc(F['plan'])
    # 작업판
    h += '<section class="level" id="crew"><div class="lvhead"><span class="hex">%dF</span><h2>오늘의 작업판 — %s</h2></div><p>이 층에서 연구소 식구들이 맡은 일입니다. 빨간 띠는 검증팀(초파리 연구원 조), 파란 띠는 개발팀(주판봇 조)입니다.</p><div class="board">' % (n, esc(F['act']))
    for kind, t, d, ws in F['board']:
        c, kname = KIND[kind]
        h += '<div class="card"><span class="kind %s">%s</span><b>%s</b><p>%s</p><div class="who2">%s</div></div>' % (c, kname, esc(t), esc(d), ''.join(img(w) for w in ws))
    h += '</div></section>'
    # 큰 그림
    h += '<section class="level" id="why"><h2>큰 그림 — 지금 어디쯤인가</h2><div class="flow">%s</div><div class="solve"><b class="t">30초 복습</b><p>%s</p></div></section>' % (
        '<span class="arr">→</span>'.join('<span class="chip"%s>%s</span>' % (' style="border-color:var(--accent);font-weight:700"' if i == 1 else '', esc(x)) for i, x in enumerate(F['flow'])), esc(F['recap']))
    # 단계
    for i, s in enumerate(F['steps']):
        h += '<section class="level" id="lv%d"><div class="lvhead"><span class="hex">%d</span><h2>%d단계 · %s</h2></div><div>%s</div>' % (i + 1, i + 1, i + 1, esc(s['t']), ''.join('<span class="tag %s">%s</span>' % (c, esc(t)) for c, t in s['tags']))
        if s.get('why') or s.get('math'):
            h += '<div class="twin">'
            if s.get('why'):
                p, l, so, e = s['why']
                h += '<div class="why"><h4>왜 이 방법을 쓰나</h4><p><b>문제 상황</b> · %s</p><p><b>앞 방법의 한계</b> · %s</p><p><b>해법</b> · %s</p><p class="easy">%s</p></div>' % (esc(p), esc(l), esc(so), esc(e))
            m = s.get('math')
            if m:
                h += '<div class="mathbox"><h4>수학 수식을 어려워하는 조수가 대신 물어봅니다</h4><div class="say">%s<div class="bub"><span class="who w-asst">조수 하루</span><p>%s</p></div></div>' % (img('asst_shock'), esc(m['q']))
                h += '<p><b>학교 수학으로 보면</b> · %s</p><div class="eq">%s</div>' % (esc(m['school']), esc(m['eq']))
                h += '<div class="tbl"><table><tr><th>식 조각</th><th>읽는 법</th><th>뜻</th></tr>%s</table></div>' % ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(esc(x) for x in r) for r in m['rows'])
                h += '<div class="try"><b>숫자로 한 번 해 보기</b><p>%s</p></div><div class="say">%s<div class="bub"><span class="who w-asst">조수 하루</span><p>%s</p></div></div></div>' % (esc(m['tr']), img('asst_spark'), esc(m['cm']))
            else:
                h += '<div class="mathbox"><h4>이 단계는 수식 없이 갑니다</h4><p>이 단계는 계산보다 판단 순서가 중요합니다. 아래 대화와 풀이에서 “무엇을 먼저 확인하나”만 따라오세요.</p><div class="say">%s<div class="bub"><span class="who w-asst">조수 하루</span><p>수식이 없으니 마음 편히 읽어도 되겠네요!</p></div></div></div>' % img('asst_smile')
            h += '</div>'
        h += '<div class="daily"><div><b>일상으로 치면</b>%s</div><div><b>AI 소프트웨어에서는</b>%s</div></div>' % (esc(s['daily'][0]), esc(s['daily'][1]))
        h += talk(s['talk'])
        if s.get('widget'):
            wn, wt, wa = s['widget']
            h += '<div class="panel"><p class="ptitle">%s</p><div data-w="%s" %s></div></div>' % (esc(wt), wn, wa)
        h += '<div class="solve"><b class="t">풀이 · 이 숫자의 뜻</b><p>%s</p></div>' % esc(s['solve'])
        h += '<div class="limit"><b class="t">이 단계의 한계</b><p>%s</p></div>' % esc(s['limit'])
        if s.get('code'):
            h += '<details><summary>교안의 파이썬 코드로 보면 (몰라도 됩니다)</summary>%s</details>' % ''.join('<pre>%s</pre><p class="note">%s</p>' % (esc(c), esc(m_)) for c, m_ in s['code'])
        q, opts, a, why_ = s['quiz']
        h += '<div class="quiz" data-a="%d"><p class="qt">확인 퀴즈 · %s</p><div class="opts">%s</div><p class="res note" aria-live="polite"></p><p class="why2">%s</p></div></section>' % (a, esc(q), ''.join('<button class="bt">%s</button>' % esc(o) for o in opts), esc(why_))
    h += dash_sec(n) + lab_sec(n)
    # 이론 근거 · 실제 모델 카드 · 실제로 돌려 본 결과
    TH = THEORY.get(n)
    if TH:
        h += '<section class="level" id="theory"><div class="lvhead"><span class="hex">근거</span><h2>이론 노트 — 근거로 다시 보기</h2></div><p>위 단계에서 말로 푼 내용을 이론의 언어로 한 번 더 적습니다. 식은 읽는 법을 말로 먼저 적었고, 괄호의 번호는 아래 참고 문헌입니다.</p><div class="theory">'
        refnum = {k: i + 1 for i, k in enumerate(TH['refs'])}
        for tt, say_, eq, note, rk in TH['notes']:
            h += '<div class="tcard"><h4>%s</h4><p>%s</p>%s<p class="note">%s %s</p></div>' % (esc(tt), esc(say_), ('<div class="eq">%s</div>' % esc(eq)) if eq and eq != '—' else '', esc(note), ' '.join('[%d]' % refnum[k] for k in rk if k in refnum))
        h += '</div></section>'
        h += '<section class="level" id="models"><h2>실제 모델 카드 — 강의 노트북에서 쓰는 이름</h2><p>현업과 강의 노트북에서 실제로 부르는 모델 이름과 기본 설정입니다. 설정값은 scikit-learn 1.9 기본값입니다.</p><div class="tbl"><table><tr><th>모델</th><th>scikit-learn 이름</th><th>핵심 설정(기본값)</th><th>배우는 것</th><th>강점</th><th>약점</th></tr>%s</table></div></section>' % ''.join('<tr><td><b>%s</b></td><td><code>%s</code></td><td><code>%s</code></td><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(esc(x) for x in r) for r in TH['models'])
        h += '<section class="level" id="real"><h2>실제 모델로 돌려 본 결과</h2><div class="say">%s<div class="bub"><span class="who w-x2">X2</span><p>실험판은 이해용 단순 모형이에요. 여기 숫자는 강의 데이터를 scikit-learn 실제 모델에 넣어 다시 센 값입니다. 다시 만드는 코드는 저장소의 build/real_models.py에 있어요.</p></div></div>' % img('x2_think')
        for cap, hd, rows, note in TH['real']:
            h += '<h3>%s</h3><div class="tbl"><table><tr>%s</tr>%s</table></div><p class="note">%s</p>' % (esc(cap), ''.join('<th>%s</th>' % esc(x) for x in hd), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % esc(c) for c in r) for r in rows), esc(note))
        h += '</section>'
    # AI 판단 코너
    at, ao, aa = F['ai']
    h += '<section class="level" id="ai"><div class="aicheck"><h4>AI 판단 코너 · %s</h4><p>아래는 AI(또는 프로그램)가 낸 결과라고 해 봅시다. 이상한 점을 먼저 찾아본 뒤 답을 열어 보세요.</p><div class="out">%s</div><details><summary>박사의 확인</summary><div class="say">%s<div class="bub"><span class="who w-doc">박사</span><p>%s</p></div></div></details></div></section>' % (esc(at), esc(ao), img('doc_think'), esc(aa))
    # 대결
    D = F['duel']
    h += '<section class="level" id="duel"><h2>팀 대항전</h2><p class="question">%s</p><div class="duel"><div class="side v"><h4>검증팀 · 초파리 연구원 조</h4>%s</div><div class="vs">VS</div><div class="side d"><h4>개발팀 · 주판봇 조</h4>%s</div></div>' % (esc(D['q']), talk([D['v']]), talk([D['d']]))
    h += '<div class="verdict"><b class="t">박사의 판정</b><span class="stamp">데이터로 판정</span><div class="say" style="margin-top:8px">%s<div class="bub"><span class="who w-doc">박사</span><p>%s</p></div></div></div></section>' % (img('doc_verdict'), esc(D['verdict']))
    # 정리
    h += '<section class="level" id="summary"><h2>이 층의 정리</h2><ul>%s</ul></section>' % ''.join('<li>%s</li>' % esc(x) for x in F['summary'])
    h += '<section class="level outro" id="outro"><h2>퇴근길</h2>%s</section>' % talk(F['outro'])
    h += '<section class="level" id="more"><h2>강의 자료와 함께 볼 것</h2><div class="tbl"><table><tr><th>자료</th><th>설명</th></tr>%s</table></div><p class="note">Colab 링크는 열람용 공유 링크입니다. 실행하려면 “드라이브에 사본 저장” 후 쓰세요.</p>%s</section>' % (refs_html(n), ''.join('<tr><td><a href="%s"%s>%s</a></td><td>%s</td></tr>' % (u, '' if u.startswith('../') else ' target="_blank" rel="noopener"', esc(t), esc(d)) for t, u, d in F['links']))
    h += deep_sec(n)
    h += '<div class="navfl">%s<a href="../index.html">건물 안내도</a>%s</div></main>' % (
        ('<a href="%s">← %s</a>' % prev) if prev else '<span></span>', ('<a href="%s">%s →</a>' % nxt) if nxt else '<span></span>')
    # 지식 색인
    nodes = [{'id': 'lab:topic/ml-project-f%02d' % n, 'label': '%dF %s' % (n, F['title']), 'type': 'Topic', 'def': F['short']}]
    ids = {}
    for lab, typ, df in F['kg']:
        nid = 'lab:concept/' + re.sub(r'\s+', '-', lab)
        ids[lab] = nid; nodes.append({'id': nid, 'label': lab, 'type': typ, 'def': df})
    edges = [{'s': nodes[0]['id'], 'p': '다룸', 'o': ids[k[0]]} for k in F['kg']] + [{'s': ids[a], 'p': p, 'o': ids[b]} for a, p, b in F['kge'] if a in ids and b in ids]
    for dk in FLOOR_DATA.get(n, []):
        did = 'lab:dataset/' + dk
        nodes.append({'id': did, 'label': DSHORT[dk] + ' 데이터', 'type': 'Dataset', 'def': DATASETS[dk]['rows'] + ' · ' + DATASETS[dk]['target']}); edges.append({'s': nodes[0]['id'], 'p': '실습 데이터', 'o': did})
    for r in (THEORY.get(n) or {}).get('models', []):
        mid = 'lab:model/' + re.sub(r'\s+', '-', r[0])
        if mid in [x['id'] for x in nodes] or r[0] in [x['label'] for x in nodes]: continue
        nodes.append({'id': mid, 'label': r[0], 'type': 'Model', 'def': '%s · 배우는 것: %s · 강점: %s · 약점: %s' % (r[1], r[3], r[4], r[5])}); edges.append({'s': nodes[0]['id'], 'p': '모델 카드', 'o': mid})
        for dk in FLOOR_DATA.get(n, [])[:1]:
            edges.append({'s': mid, 'p': '실습', 'o': 'lab:dataset/' + dk})
    G = {'version': '1.0', 'page': 'mlproj_f%02d' % n, 'domain': ['ml'], 'nodes': nodes, 'edges': edges, 'cite': {'title': title, 'url': url}, 'refs': [dict(key=k, author=REFS[k][0], year=REFS[k][1], title=REFS[k][2], venue=REFS[k][3]) for k in (THEORY.get(n) or {}).get('refs', [])]}
    h += kg_block(G)
    h += footer()
    specs = collect_specs(h)
    h += scripts(widgets, specs)
    return fname, h


def floor_link(F): return 'floors/' + F['slug'] + '.html'


# ---------- 메인 ----------
def index_page():
    url = BASE
    title = '기계학습 프로젝트 AI 소프트웨어 연구소 — 15층 강의 해설'
    desc = '국민대학교 소프트웨어융합대학원 「기계학습프로젝트」(2026-2) 강의를 15층 AI 소프트웨어 연구소로 옮긴 해설 사이트. 연구소 식구들이 층마다 토의·토론·시험·개발을 하며 지도학습부터 강화학습까지 따라갑니다.'
    h = head(title, desc, url, BASE + 'assets/img/og/cover_index.png', jsonld(title, url, desc, ['지도학습', '비지도학습', '강화학습', '모델 평가']))
    h += '<body><div id="prog"></div><nav class="top"><a class="brand" href="index.html"><span class="hex">ML</span>기계학습 프로젝트 연구소</a><div class="links"><a class="hot" href="#data">여기서 다룬 데이터</a><a href="#fin">핀테크 연구실</a><a href="#course">강좌 안내</a><a href="#map">15층 안내도</a><a href="#crew">연구소 식구</a><a href="#how">공부하는 법</a><a href="#tools">실습 도구</a><a href="practice/index.html">B1 실전 연습장</a></div></nav>'
    h += '<figure class="cover"><img class="cv" src="assets/img/cover_index.webp" alt="15층 연구소 건물 — 1~13층은 불이 켜져 있고 14·15층은 공사 중, 잔디밭에 연구소 식구 아홉 명" width="1600" height="900"><figcaption class="cover-chip">AI 소프트웨어 연구소 · 2026-2학기</figcaption></figure>'
    h += '<main class="wrap"><header class="hero"><div class="kicker">국민대학교 소프트웨어융합대학원 · 인공지능전공 · 기계학습프로젝트</div><h1>기계학습 프로젝트<br>AI 소프트웨어 연구소</h1>'
    h += '<p class="question">모델 이름은 들어 봤지만 직접 돌려 본 적은 없는 분이, 데이터로 모델을 고르고 그림으로 설명하고 앱으로 만들 수 있을까?</p>'
    h += '<section class="kpis"><div><b>15층</b><span>15주 · 한 주에 한 층 (7층·15층은 점검실)</span></div><div><b>15층</b><span>모두 열림 · 층마다 데이터 코너 · 대시보드 · 실험 노트</span></div><div><b>2팀 + 심판</b><span>검증팀 · 개발팀 · 박사</span></div><div><b>B1</b><span>지하 실전 연습장: 생선가게 · 부품 공장 · 어장</span></div></section>'
    h += talk([('doc_front', '어서 오세요. 여기는 AI 소프트웨어를 만드는 15층 연구소입니다. 한 주에 한 층씩 올라갑니다.'), ('robo_happy', '층마다 개발팀은 만들고, 검증팀은 의심하고, 마지막에 팀 대항전을 합니다!'), ('asst_soft', '저는 수식이 나오면 대신 물어볼게요. 코드는 접어 두었으니 몰라도 괜찮아요.')])
    h += '<div class="first"><h3>처음 오신 분께 — 이 사이트를 3줄로</h3><ol><li><b>무엇을</b> · 기계학습 모델(분류·회귀·로지스틱·나무·앙상블·비지도·강화학습)을 강의 순서대로 한 층씩 풀어 둔 해설입니다.</li><li><b>왜 중요한가</b> · 정확도 하나로 끝내지 않고, 성적표를 의심하고, 현장에 배포할 수 있는지까지 따지는 습관이 이 과목의 핵심입니다.</li><li><b>업무에서는</b> · 중간 과제(분석 제안)와 기말 과제(앱 개발)를 만들 때 층마다 실험판과 체크리스트를 그대로 가져다 씁니다.</li></ol><p class="note">코드·수식을 몰라도 됩니다. 페이지 속 실험은 브라우저에서 바로 돌아갑니다.</p></div></header>'
    h += '<p class="note" style="margin-top:6px">층마다 맨 위에 「여기서 다룬 데이터」 코너가 있습니다. 아래는 시리즈 전체 데이터 모음입니다.</p>'
    h += data_corner(0, rel='', keys=list(DATASETS))
    h += '<section class="level" id="fin"><h2>자매 연구실 — 핀테크 데이터 연구실</h2><p><a href="%s" target="_blank" rel="noopener">핀테크 데이터 연구실</a>은 같은 연구소 식구들이 금융 공개 데이터(fintech-data)로 15회차를 진행하는 강의 해설입니다. 두 사이트는 데이터를 함께 씁니다. 여기 데이터 코너의 금융 데이터 7종은 그쪽 저장소 파일을 바로 읽고, 층마다 맨 아래 「더 깊이」에서 대응 회차로 이어집니다.</p><div class="tbl"><table><tr><th>이 연구소의 층</th><th>핀테크 데이터 연구실 회차</th></tr>%s</table></div></section>' % (FIN_SITE, ''.join('<tr><td><a href="%s">%dF %s</a></td><td>%s</td></tr>' % (floor_link(f), f['n'], esc(f['short'].split(':')[0].split(' (')[0]), ' · '.join('<a href="%s%s" target="_blank" rel="noopener">%s</a>' % (FIN_SITE, FIN_FILE[c], esc(('실습편 #01' if c == 'h1' else '%d회차 ' % int(c)) + ('' if c == 'h1' else FIN_CH[c].split(' — ')[0]))) for c in FLOOR_FIN.get(f['n'], []))) for f in sorted(FLOORS, key=lambda x: x['n'])))
    # 강좌 안내
    h += '<section class="level" id="course"><h2>강좌 안내</h2><div class="tbl"><table>'
    rows = [('과목', '기계학습프로젝트 (7176301-01) · 2.0학점 / 2.0시간 · 이수학년 1~4'), ('소속', '국민대학교 소프트웨어융합대학원 인공지능전공 (타대학원생 수강 불가)'), ('시간·장소', '토요일 16:00~18:00 · 미래관 2층 32호실'), ('담당교수', '안상선 · sangsun.ahn@gmail.com · www.ahnboat.xyz'),
            ('평가', '출석 10% · 중간 45% · 기말 45% · 절대평가. 중간·기말은 시험이 아닌 제출 과제'), ('중간 과제', '데이터 분석 제안 — 여행자 보험금 청구(Claim) 예측 (7층)'), ('기말 과제', '앱 개발 — 중간에 제안한 분석을 실사용 앱으로 (15층, 개인 과제)'), ('실습 환경', 'Colab (설치 없이 인터넷만 연결되면 시작) · 데이터는 강의 측 제공 + GitHub fintech-data'),
            ('AI 활용 원칙', '출처 표기 · 결과 검증은 본인 책임 · 이해하지 못한 코드는 제출하지 않음'), ('계획서와의 차이', '실제 강의는 계획서와 몇 주가 다릅니다(3주차 인슈어테크 → 중간 과제, 12주차 베이지안 → 피싱·비지도 이어서, 13주차 자연어 → 지도·비지도·퍼셉트론 총정리). 층마다 첫머리에 적어 두었습니다.')]
    h += ''.join('<tr><th>%s</th><td>%s</td></tr>' % (esc(a), esc(b)) for a, b in rows) + '</table></div></section>'
    # 안내도
    h += '<section class="level" id="map"><h2>15층 안내도</h2><p>위층일수록 나중 주차입니다. 초록은 열린 층, 노랑은 점검실, 줄무늬는 공사 중입니다.</p><div class="building">'
    allf = {f['n']: f for f in FLOORS}
    for w in WIP: allf[w['n']] = w
    for n in range(15, 0, -1):
        f = allf[n]
        if 'slug' in f:
            chk = f.get('checkpoint')
            h += '<a class="floor%s" href="%s"><span class="fl">%dF</span><span class="t"><b>%s</b><span>%s · %s · %s</span></span><span class="st %s">%s</span></a>' % (' chk' if chk else '', floor_link(f), n, esc(f['title']), f['week'], esc(f['short']), esc(f['act']), 'chk' if chk else 'open', '점검실' if chk else '열림')
        else:
            h += '<div class="floor wip%s"><span class="fl">%dF</span><span class="t"><b>%s</b><span>%s · %s</span></span><span class="st wip">공사 중</span></div>' % (' chk' if f.get('checkpoint') else '', n, esc(f['title']), f['week'], esc(f['note']))
    h += '<a class="floor" href="practice/index.html"><span class="fl">B1</span><span class="t"><b>지하 실전 연습장 — 배운 것을 가상 사업장에서 운영해 보기</b><span>생선가게(K 고르기) · 부품 공장(문턱값과 비용) · 어장(무리 수 고르기) · 미션 자동 판정</span></span><span class="st open">미션</span></a></div></section>'
    # 식구
    h += '<section class="level" id="crew"><h2>연구소 식구 — 두 팀과 심판</h2><p>검증팀(빨강)은 “일단 의심하고 짚어 본다”, 개발팀(파랑)은 “크게, 많이, 빨리 해 본다”가 신조입니다. 박사는 발표 뒤 데이터로 판정하고, 처음 오신 분이 막힐 곳을 짚어 줍니다.</p><div class="crew">'
    for s, nm, role, d, t in CREW:
        h += '<div class="%s">%s<div><b>%s</b><span>%s</span><span>%s</span></div></div>' % (t, img(s), esc(nm), esc(role), esc(d))
    h += '</div><h3>연구소에서 하는 일</h3><div class="board">'
    for k, (c, kn) in KIND.items():
        dsc = {'dev': '모델과 대시보드, 판정기를 만듭니다. 주로 개발팀.', 'test': '성적표·누수·흔들림을 검사합니다. 주로 검증팀.', 'talk': '개념을 함께 정리하고 현업 사례를 나눕니다.', 'debate': '두 팀이 맞서고 박사가 데이터로 판정합니다(팀 대항전).', 'doc': '실험 기록, 설명서, 프롬프트 출처를 남깁니다.'}[k]
        h += '<div class="card"><span class="kind %s">%s</span><p>%s</p></div>' % (c, kn, dsc)
    h += '</div></section>'
    # 공부하는 법
    h += '<section class="level" id="how"><h2>공부하는 법 — 한 층에서 다섯 걸음</h2><div class="board">'
    for i, (t, d) in enumerate([('장면 떠올리기', '“처음 오신 분께 3줄”과 작업판으로 오늘 연구소에서 무슨 일이 있는지 봅니다.'), ('실험판 만지기', '손잡이를 움직여 숫자가 어떻게 바뀌는지 먼저 봅니다.'), ('조수와 수식 읽기', '“조수가 대신 물어봅니다” 상자로 기호를 하나씩, 작은 숫자로 한 번 계산합니다.'), ('AI 결과 의심하기', 'AI 판단 코너에서 그럴듯한 결과의 빈틈을 찾습니다.'), ('근거와 코드는 마지막에', '이론 노트·실제 모델 결과·참고 문헌으로 근거를 확인하고, 접힌 코드와 Colab으로 직접 실행합니다.')]):
        h += '<div class="card"><span class="kind k-talk">%d걸음</span><b>%s</b><p>%s</p></div>' % (i + 1, t, d)
    h += '</div></section>'
    # 도구
    h += '<section class="level" id="tools"><h2>실습 도구와 자료</h2><div class="tbl"><table><tr><th>자료</th><th>설명</th></tr>'
    tools = [('Google Colab', 'https://colab.research.google.com', '설치 없는 파이썬 실습 공간. 층마다 노트북 링크가 있습니다.'), ('Fish Market 데이터 (fish_market_full.csv)', 'data/fish_market_full.csv', '7종 159마리 · 무게·길이 세 가지·높이·폭'), ('Fish Market 증강 데이터 (fish_market_10x.csv)', 'data/fish_market_10x.csv', '원본 158 + 증강 1,422 = 1,580행 (6층 실습용)'), ('공장 부품 데이터 (parts_2class.csv)', 'data/parts_2class.csv', '부품 90개 · 두께·지름·높이·무게 · 정상/불량'), ('공장 부품 데이터 (parts_3class.csv)', 'data/parts_3class.csv', '부품 150개 · 정상/불량/판정오류'), ('신규 부품 (new_samples.csv)', 'data/new_samples.csv', '정답이 없는 신규 부품 8개'), ('Website Phishing 데이터 (website_phishing_uci379.csv)', 'data/website_phishing_uci379.csv', 'UCI 379 · 1,353행 · 단서 9개 (9층 재현용)'),
             ('1주차 대시보드 「저는 벡터, 행렬, 텐서가 너무 싫어요」', 'materials/w01_tensor_dashboard.html', '텐서 계급 · 차원으로 보는 최적화 · 텐서 미분 6가지'), ('2주차 품질검사 분류 실습', 'materials/w02_quality_inspection_2d_to_3d.html', '2차원에서 실패한 분류를 3차원에서 해내기'), ('3주차 Fish 2종 분류 대시보드', 'materials/w03_fish_two_species_dashboard.html', 'CSV 업로드 → KNN·SVM → 결정경계'), ('중간 과제 안내', 'materials/w07_midterm_travel_insurance_claim.html', '여행자 보험금 청구 예측 5문항'), ('13주차 강의안', 'materials/w13_unsupervised_learning_slides.html', '지도학습·비지도학습·퍼셉트론 45장'), ('2주차 강의안 (Notion)', 'https://mrobo2016.notion.site/02-31c17a4520ed81dbb927d7971c73d434', '지도학습 분류모형과 회귀모형')]
    h += ''.join('<tr><td><a href="%s"%s>%s</a></td><td>%s</td></tr>' % (u, ' target="_blank" rel="noopener"' if u.startswith('http') else '', esc(t), esc(d)) for t, u, d in tools)
    h += '</table></div><p class="note">강의안 PDF와 이캠퍼스 영상은 수강생 전용이라 이 사이트에 올리지 않았습니다.</p></section>'
    nodes = [{'id': 'lab:series/ml-project-lab', 'label': '기계학습 프로젝트 AI 소프트웨어 연구소', 'type': 'Series', 'def': '15층 강의 해설'}]
    edges = []
    for dk, d in DATASETS.items():
        nodes.append({'id': 'lab:dataset/' + dk, 'label': DSHORT[dk] + ' 데이터', 'type': 'Dataset', 'def': d['rows'] + ' · ' + d['target']})
    prevf = None
    for f in sorted(FLOORS, key=lambda x: x['n']):
        nid = 'lab:topic/ml-project-f%02d' % f['n']
        nodes.append({'id': nid, 'label': '%dF %s' % (f['n'], f['short'].split(':')[0].split(' (')[0]), 'type': 'Topic', 'def': f['title']}); edges.append({'s': nodes[0]['id'], 'p': '포함', 'o': nid})
        if prevf: edges.append({'s': prevf, 'p': '다음 층', 'o': nid})
        prevf = nid
        for dk in FLOOR_DATA.get(f['n'], []): edges.append({'s': nid, 'p': '실습 데이터', 'o': 'lab:dataset/' + dk})
    G = {'version': '1.0', 'page': 'mlproj_index', 'domain': ['ml'], 'nodes': nodes, 'edges': edges, 'cite': {'title': title, 'url': url}}
    h += '</main><div class="wrap">' + kg_block(G) + '</div>'
    h += footer()
    specs = collect_specs(h)
    h += scripts(['kgviz'], specs)
    return h


def build():
    os.makedirs(ROOT + '/floors', exist_ok=True); os.makedirs(ROOT + '/assets/img/og', exist_ok=True)
    for i, F in enumerate(FLOORS):
        prev = ('%s.html' % FLOORS[i - 1]['slug'], '%dF %s' % (FLOORS[i - 1]['n'], FLOORS[i - 1]['short'])) if i else None
        nxt = ('%s.html' % FLOORS[i + 1]['slug'], '%dF %s' % (FLOORS[i + 1]['n'], FLOORS[i + 1]['short'])) if i + 1 < len(FLOORS) else ('../practice/index.html', 'B1 실전 연습장')
        fname, h = floor_page(F, prev, nxt)
        open(ROOT + '/floors/' + fname, 'w', encoding='utf-8').write(h)
        cov = ROOT + '/assets/img/cover_%02d.webp' % F['n']
        specs = [b[3][0] for b in F['board']][:4]
        make_cover(F['n'], F['title'], F['act'], specs, cov, ROOT + '/assets/img/og/cover_%02d.png' % F['n'])
    open(ROOT + '/index.html', 'w', encoding='utf-8').write(index_page())
    make_index_cover(ROOT + '/assets/img/cover_index.webp', ROOT + '/assets/img/og/cover_index.png')
    print('built', len(FLOORS), 'floors')


if __name__ == '__main__':
    build()
