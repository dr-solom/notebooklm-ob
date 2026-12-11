#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, os, html
ROOT = os.path.dirname(os.path.abspath(__file__))
BOOK = "السلوك التنظيمي"
SITE = "notebooklm-ob"
LEAD = "كتاب السلوك التنظيمي، الفصول الأربعة الأولى اللي في المنهج، شرح تفصيلي بالمصري."
DATA = json.load(open(os.path.join(ROOT, "data.json"), encoding="utf-8"))
ITEMS = DATA["items"]

HEAD = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6efdd">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{book}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
{ogimage}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@400;700&family=Noto+Naskh+Arabic:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/style.css?v=1873b8e3">
</head>
<body>
<header>
  <div class="stamp">أرشيف</div>
  <a class="brand" href="{prefix}index.html">نوت بوك<small>أرشيف نوت بوك · شغل NotebookLM</small></a>
</header>
"""

FOOT = """<div class="credit" dir="ltr">Made by Dr. Islam Al-Zuhairi</div>
</body>
</html>
"""

def e(s): return html.escape(s, quote=True)

def build_index():
    rows = []
    for n, it in enumerate(ITEMS, 1):
        rows.append(
f"""    <a class="item" href="watch/{it['id']}.html"><div class="num">{n}</div><div class="thumb"><img src="posters/{it['id']}.jpg" alt="{e(it['title'])}" loading="lazy"><div class="play"><span>▶</span></div><div class="dur">{it['duration']}</div></div><div class="body"><h3>{e(it['title'])}</h3><p class="excerpt">{e(it['summary'])}</p><div class="meta"><span class="chip hot">Video Overview</span><span class="chip">{it['date_label']}</span><span class="chip" dir="ltr">{it['duration']}</span></div></div></a>""")
    title = f"{BOOK} · {BOOK}"
    page = HEAD.format(title=title, desc=e(LEAD), book=BOOK, prefix="", ogimage="") 
    page += f"""<div class="wrap">
<div class="crumbs"><a href="https://dr-solom.github.io/notebooklm-archive/">كل الكتب</a> › {BOOK}</div>
  <div class="hero">
    <h1>{BOOK}<span class="under"></span></h1>
    <p class="lead">{e(LEAD)}</p>
  </div>
  <h2>بلاي ليست الكتاب <span class="count">{len(ITEMS)} عناصر</span></h2>
  <div class="shelf">
""" + "\n".join(rows) + """
  </div>
  <a class="btn ghost" style="margin-top:22px" href="https://dr-solom.github.io/notebooklm-archive/">رجوع لكل الكتب</a>
  <footer>""" + BOOK + """ · أرشيف نوت بوك · شغل NotebookLM</footer>
</div>
""" + FOOT
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)

def build_watch(n, it):
    nxt = ITEMS[n] if n + 1 < len(ITEMS) else None
    prev_link = f"""<div class="pager"><a class="btn" href="{nxt['id']}.html">الفيديو اللي بعده: {e(nxt['title'])} ›</a></div>""" if nxt else ""
    og = f'<meta property="og:image" content="https://dr-solom.github.io/{SITE}/posters/{it["id"]}.jpg">\n'
    page = HEAD.format(title=f"{it['title']} · {BOOK}", desc=e(it["summary"]), book=BOOK, prefix="../", ogimage=og)
    page += f"""<div class="wrap">
  <div class="crumbs"><a href="https://dr-solom.github.io/notebooklm-archive/">كل الكتب</a> › <a href="../index.html">{BOOK}</a> › {n+1} من {len(ITEMS)}</div>
  <div class="hero">
    <h1>{e(it['title'])}<span class="under"></span></h1>
    <div class="meta"><span class="chip hot">Video Overview</span><span class="chip">{it['date_label']}</span><span class="chip" dir="ltr">{it['duration']}</span></div>
    <p class="lead">{e(it['summary'])}</p>
  </div>
  <div class="player">
    <video controls playsinline preload="metadata" poster="../posters/{it['id']}.jpg" src="../videos/{it['id']}.mp4">المتصفح بتاعك مش بيدعم تشغيل الفيديو.</video>
  </div>
  <div class="note">الفيديو طالع من نوت بوك زي ما هو. فيه علامة مائية صغيرة من Gemini في الركن اليمين تحت، ومش بنشيلها.</div>
  {prev_link}
  <div class="info"><dl><dt>الكتاب</dt><dd>{BOOK}</dd><dt>النوع</dt><dd>فيديو</dd><dt>المدة</dt><dd>{it['duration']}</dd><dt>التاريخ</dt><dd>{it['date_label']}</dd><dt>الحجم</dt><dd>{it['size_label']}</dd><dt>الأبعاد</dt><dd>{it['dims']}</dd></dl></div>
  <a class="btn ghost" href="../index.html">رجوع لبلاي ليست الكتاب</a>
  <footer>{BOOK} · أرشيف نوت بوك · شغل NotebookLM</footer>
</div>
""" + FOOT
    open(os.path.join(ROOT, "watch", it["id"] + ".html"), "w", encoding="utf-8").write(page)

os.makedirs(os.path.join(ROOT, "watch"), exist_ok=True)
build_index()
for n, it in enumerate(ITEMS):
    build_watch(n, it)
print("built", len(ITEMS), "items")
