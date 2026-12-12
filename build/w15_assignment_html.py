# materials/w15_final_gd_assignment.md · w15_final_gd_proposal_example.md → 같은 이름의 .html (흰 배경 과제 안내 페이지)
import os, re, html, markdown
HERE = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(HERE, '..', 'materials')
def render(name, title, desc):
  md = open(os.path.join(M, name + '.md'), encoding='utf-8').read()
  maths = []
  def keep(m):
      maths.append(m.group(1).strip()); return '\n\nMATHBLOCK%dEND\n\n' % (len(maths) - 1)
  md = re.sub(r'```(?:latex|math)\n(.*?)\n```', keep, md, flags=re.S)
  md = re.sub(r'^(\s*)- \[ \] ', r'\1- ☐ ', md, flags=re.M)
  md = re.sub(r'^  - ', '    - ', md, flags=re.M)
  md = md.replace('\\~', '~').replace('\\_', '_')
  body = markdown.markdown(md, extensions=['tables', 'fenced_code', 'sane_lists'])
  for i, t in enumerate(maths):
      body = body.replace('<p>MATHBLOCK%dEND</p>' % i, '<div class="math">\\[%s\\]</div>' % html.escape(t))
  body = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?></p>', r'<figure><img src="\2" alt="\1" loading="lazy"></figure>', body)
  body = body.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
  body = re.sub(r'href="(w15_final_gd_[a-z_]+)\.md"', r'href="\1.html"', body)
  page = '''<!DOCTYPE html>
  <html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>%s</title>
  <meta name="description" content="%s">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
  <style>
  body{margin:0;background:#fff;color:#16212b;font-family:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;line-height:1.75;font-size:16px}
  .top{position:sticky;top:0;background:#fff;border-bottom:1px solid #e3e8ee;padding:10px 20px;font-size:14px;z-index:5}
  .top a{color:#0b7a86;text-decoration:none;margin-right:16px;font-weight:600}
  main{max-width:920px;margin:0 auto;padding:28px 20px 80px}
  h1{font-size:30px;line-height:1.35;margin:10px 0 6px}h2{font-size:23px;margin:46px 0 12px;padding-top:12px;border-top:2px solid #16212b}
  h3{font-size:19px;margin:32px 0 10px;color:#0b5560}h4{font-size:16.5px;margin:22px 0 8px}
  h1+p{color:#5b6874;font-size:14px}
  table{border-collapse:collapse;width:100%%;margin:12px 0 18px;font-size:14.5px}th,td{border:1px solid #d5dbe2;padding:8px 10px;vertical-align:top;text-align:left}th{background:#f4f7f9}
  code{background:#f1f4f7;padding:1px 5px;border-radius:4px;font-size:.92em}
  .math{overflow-x:auto;margin:14px 0;padding:10px;background:#fafbfc;border:1px solid #eef2f6;border-radius:8px}
  figure{margin:18px 0 6px}figure img{max-width:100%%;border:1px solid #e3e8ee;border-radius:8px}
  figure+p{font-size:14px;color:#41525c}
  a{color:#0b7a86}li{margin:3px 0}
  </style></head><body>
  <nav class="top"><a href="../index.html">← 기계학습 프로젝트 연구소</a><a href="../floors/f15_final_gd_linear_regression.html">15층 해설</a><a href="w15_final_gd_assignment.html">과제 안내</a><a href="w15_final_gd_proposal_example.html">제안서 예시</a><a href="https://colab.research.google.com/github/adminmrobo/ml_project_lab/blob/main/notebooks/w15_final_gd_starter.ipynb" target="_blank" rel="noopener">시작 코드(Colab)</a></nav>
  <main>%s</main>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" onload="renderMathInElement(document.body,{delimiters:[{left:'\\\\[',right:'\\\\]',display:true}]})"></script>
  </body></html>''' % (title, desc, body)
  open(os.path.join(M, name + '.html'), 'w', encoding='utf-8').write(page)
  print('ok', name, len(maths), 'formulas')

render('w15_final_gd_assignment', '15주차 기말 과제 — 경사하강법으로 물고기 무게 예측하기 · 과제 안내', '국민대 기계학습프로젝트 15주차 기말 과제 안내 — 과제 1 경사하강법 실습(Colab) 또는 과제 2 특허 제안서 중 택1. 증강 Fish Market 데이터, Cost = MSE, random_state = 50.')
render('w15_final_gd_proposal_example', '15주차 기말 과제 2 — 제안서 예시', '국민대 기계학습프로젝트 15주차 기말 과제 2(특허 제안서) 작성 예시 — 관련 특허 분석, 그림 해석, 명세서 초안.')
