# 데이터 카드·실험 노트의 모든 코드를 실제로 실행해 출력을 code_outputs.json에 저장한다.
import json, os, re, sys, io, contextlib, traceback, tempfile, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from datasets import DATASETS, RAW, FIN
from urllib.parse import unquote
FINLOCAL = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'fintech_data_analysis', 'data')) + '/'
from labcode import LAB
DATA = os.path.join(HERE, '..', 'data') + '/'
OUT = {}


def run(key, code):
    src = code.replace(RAW, DATA).replace('"RAW', '"' + DATA).replace('"FIN', '"' + FINLOCAL).replace(FIN, FINLOCAL)
    src = re.sub(r'"(%s[^"]*)"' % re.escape(FINLOCAL), lambda m: '"' + unquote(m.group(1)) + '"', src)
    buf = io.StringIO()
    cwd = os.getcwd(); os.chdir(tempfile.mkdtemp())
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(src, key, 'exec'), {'__name__': '__main__'})
        OUT[key] = {'ok': True, 'out': buf.getvalue().rstrip()}
    except Exception:
        OUT[key] = {'ok': False, 'out': buf.getvalue() + traceback.format_exc(limit=2)}
    finally:
        os.chdir(cwd)
    print(('OK ' if OUT[key]['ok'] else 'FAIL ') + key, flush=True)


only = sys.argv[1:]
prev = json.load(open(os.path.join(HERE, 'code_outputs.json'))) if os.path.exists(os.path.join(HERE, 'code_outputs.json')) else {}
OUT.update(prev)
for k, d in DATASETS.items():
    for part in ('code', 'ai_code'):
        key = 'data:%s:%s' % (k, part)
        if d.get(part) and (not only or key in only or k in only):
            run(key, d[part])
for n, items in LAB.items():
    for i, (t, note, code) in enumerate(items):
        key = 'lab:%d:%d' % (n, i)
        if not only or key in only or ('f%d' % n) in only:
            run(key, code)
json.dump(OUT, open(os.path.join(HERE, 'code_outputs.json'), 'w'), ensure_ascii=False, indent=1)
print('failed:', [k for k, v in OUT.items() if not v['ok']])
