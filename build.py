#!/usr/bin/env python3
"""FEAT FRIENDS：src/data.json から5ページ分の埋め込みHTMLを書き出す。

  python3 build.py

dist/preview/ … パソコンで確認する版（画像はこのフォルダのもの、リンクはファイル同士）
dist/wix/     … WIXに貼る版（画像は assets.json のWIXのURL、リンクは完全なURL＋target="_top"）
docs/         … GitHub Pages の仮サイト（画像は docs/img/ にコピー、Home は index.html、検索に出ない設定）
"""
import json
import pathlib
import shutil
import sys
from html import escape as e

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
BASE = "https://company.kurogo.studio/featfriends"

PAGES = [  # key, メニュー名, WIXのURL, 確認用ファイル
    ("home", "Home", "", "home.html"),
    ("about", "About", "/about", "about.html"),
    ("release", "Release", "/release", "release.html"),
    ("news", "News", "/news", "news.html"),
    ("contact", "Contact", "/contact", "contact.html"),
]
TITLES = {
    "home": "FEAT FRIENDS",
    "about": "About | FEAT FRIENDS",
    "release": "Release | FEAT FRIENDS",
    "news": "News | FEAT FRIENDS",
    "contact": "Contact | FEAT FRIENDS",
}
NEWS_TAGS = ["Release", "Event", "Store", "Renewal"]

data = json.loads((SRC / "data.json").read_text(encoding="utf-8"))
assets = json.loads((ROOT / "assets.json").read_text(encoding="utf-8"))
CSS = (SRC / "site.css").read_text(encoding="utf-8") + "\n" + (SRC / "pages.css").read_text(encoding="utf-8")
JS = {n: (SRC / f"{n}.js").read_text(encoding="utf-8") for n in ("site", "home", "news")}


class Ctx:
    def __init__(self, mode):
        self.mode = mode  # "preview" / "wix" / "pages"
        self.missing = set()

    def img(self, name):
        if self.mode == "preview":
            return "../../" + name
        if self.mode == "pages":
            return "img/" + name
        url = assets.get(name, "")
        if not url:
            self.missing.add(name)
            return name
        return url

    def page(self, key):
        """ページへのリンクの href と target。"""
        for k, _, path, file in PAGES:
            if k == key:
                if self.mode == "preview":
                    return f'href="{file}"'
                if self.mode == "pages":
                    return f'href="{"index.html" if k == "home" else file}"'
                return f'href="{BASE}{path}" target="_top"'
        raise KeyError(key)

    def link(self, url):
        """データの中のリンク：ページ名ならそのページ、外部URLなら新しいタブ。"""
        if url in [p[0] for p in PAGES]:
            return self.page(url)
        return f'href="{e(url)}" target="_blank" rel="noopener"'


# ---------- 共通部分 ----------

def head(key):
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLES[key]}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body class="p-{key}">
"""


def header(c, key):
    cur = ' aria-current="page"'
    items = "".join(
        f'<li><a {c.page(k)}{cur if k == key else ""}>{label}</a></li>'
        for k, label, _, _ in PAGES
    )
    return f"""<header class="hd">
<a class="logo" {c.page("home")}><span class="mk" aria-hidden="true"></span><span>FEAT FRIENDS<small>Music Label</small></span></a>
<nav id="nav" aria-label="メイン"><ul>{items}</ul></nav>
<button class="mbtn" id="mbtn" aria-expanded="false" aria-controls="nav" aria-label="メニュー">≡</button>
</header>
"""


def footer(c):
    sns = "".join(f'<a href="{s["url"]}" target="_blank" rel="noopener"><span>{s["label"]}</span><span aria-hidden="true">↗</span></a>' for s in data["sns"])
    big = '<span class="bold">FOLLOW THE SIGNAL.</span>' * 4
    return f"""<footer class="fw">
<div class="shead"><h2 class="serif chars">Follow</h2><span class="jp">いちばん早いシグナルはSNSから</span><hr></div>
<div class="mq" aria-label="FOLLOW THE SIGNAL."><div class="run" aria-hidden="true">{big}</div></div>
<div class="sns">{sns}</div>
<div class="foot"><span>© 2026 KUROGO Inc.</span></div>
</footer>
"""


def tail(*scripts):
    js = "\n".join(JS[s] for s in ("site",) + scripts)
    return f"<script>\n{js}\n</script>\n</body>\n</html>\n"


def ph(title, jp, lead=""):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""<section class="ph"><div class="shead"><h1 class="serif chars">{title}</h1><span class="jp">{jp}</span><hr></div>{lead_html}</section>
"""


# ---------- 部品 ----------

def release_card(c, r):
    nw = '<span class="new" aria-label="新着">NEW!</span>' if r.get("new") else ""
    tags = "".join(f"<span>{e(t)}</span>" for t in r["tags"])
    return f"""<a class="cd rv" {c.page("release")}>{nw}
<div class="im"><img src="{c.img(r["jacket"])}" alt="{e(r["title"])} ジャケット" loading="lazy"></div>
<h3>{e(r["title"])}</h3><span class="sub">{r["code"]} / {r["date"]} {r["status"]}</span>
<dl class="cr"><dt>Artists</dt><dd>{" / ".join(e(a) for a in r["artists"])}</dd></dl>
<div class="tags">{tags}</div></a>"""


def release_row(c, r):
    nw = '<span class="new" aria-label="新着">NEW!</span>' if r.get("new") else ""
    tags = "".join(f"<span>{e(t)}</span>" for t in r["tags"])
    links = [l for l in r.get("links", []) if l.get("url")]
    st = "".join(f'<a href="{e(l["url"])}" target="_blank" rel="noopener">{e(l["label"])} ↗</a>' for l in links) \
        or '<span class="tbd">配信リンクは準備中です</span>'
    soon = " soon" if r["status"] != "配信中" else ""
    return f"""<article class="rl rv" id="{r["code"].lower()}">{nw}
<div class="jk"><img src="{c.img(r["jacket"])}" alt="{e(r["title"])} ジャケット" loading="lazy"></div>
<div class="tx"><div class="no">{r["code"]}</div>
<h3>{e(r["title"])}</h3>
<span class="dt">{r["date"]} <b class="{soon.strip()}">{r["status"]}</b></span>
<dl class="cr"><dt>Artists</dt><dd>{" / ".join(e(a) for a in r["artists"])}</dd></dl>
<div class="tags">{tags}</div>
<div class="st" aria-label="配信リンク">{st}</div></div>
</article>"""


def news_item(c, n):
    th = f'<img src="{c.img(n["img"])}" alt="" loading="lazy">' if n.get("img") else f'<b>{e(n.get("label", n["tag"]))}</b>'
    nw = '<span class="nw">NEW</span>' if n.get("new") else ""
    inner = f"""<div class="th">{th}</div><div><div class="meta"><time>{n["date"]}</time><span class="tg {n["tag"]}">{n["tag"]}</span>{nw}</div><h3>{e(n["title"])}</h3></div>"""
    if n.get("url"):
        return f'<li class="ni rv" data-tag="{n["tag"]}"><a {c.link(n["url"])}>{inner}<span class="go" aria-hidden="true">→</span></a></li>'
    return f'<li class="ni rv" data-tag="{n["tag"]}"><div>{inner}</div></li>'


def producer_card(c, p):
    tags = "".join(f"<span>{e(t)}</span>" for t in p["tags"])
    x = f'<a class="px" href="{e(p["x"])}" target="_blank" rel="noopener" aria-label="{e(p["name"])}のX">X ↗</a>' if p.get("x") else ""
    return f"""<article class="cd rv">
<span class="sub role">{e(p["role"])}</span>
<div class="im pt"><img src="{c.img(p["img"])}" alt="{e(p["name"])}" loading="lazy" style="object-position:{p["pos"]}"></div>
<h3>{e(p["name"])}</h3><p>{e(p["bio"])}</p>
<div class="tags">{tags}</div>{x}</article>"""


def about_bg(c):
    """Our Label の背景写真（セクションいっぱい・暗く重ねて文字を読みやすく）"""
    a = data["about"]
    return f'<div class="abg"><img src="{c.img(a["visual"])}" alt="{e(a["visual_alt"])}" loading="lazy"></div>'


# ---------- ページ ----------

def page_home(c):
    kn = data["news"][:4]
    kn_items = "".join(
        f'<li{" class=\"on\"" if i == 0 else ""}><a {c.link(n.get("url") or "news")}><time>{n["date"]}</time>'
        f'<span class="kn-tag">{n["tag"]}</span><span class="kn-t">{e(n["title"])}</span></a></li>'
        for i, n in enumerate(kn)
    )
    rels = "".join(release_card(c, r) for r in data["releases"][:2])
    news = "".join(news_item(c, n) for n in data["news"][:3])
    lead = "".join(f"<span>{e(l)}</span>" for l in data["about"]["lead"])
    return head("home") + header(c, "home") + f"""<section class="hero" id="top">
<div class="bgw" aria-hidden="true"><img src="{c.img("kv_wall.jpg")}" alt=""></div>
<div class="sign" aria-hidden="true"><img src="{c.img("kv_sign.webp")}" alt=""></div>
<h1 class="kvh bold"><span class="row" id="giant">FOLLOW THE</span><br><span class="row" id="giant2">SIGNAL.</span></h1>
<div class="kvlogo"><span class="mk" aria-hidden="true"></span>FEAT FRIENDS</div>
<a class="more" {c.page("about")}>VIEW MORE <svg viewBox="0 0 40 22" aria-hidden="true"><ellipse cx="11" cy="11" rx="9" ry="10" fill="#fff"/><ellipse cx="29" cy="11" rx="9" ry="10" fill="#fff"/><g class="pu"><circle cx="13" cy="10" r="4" fill="#0C131E"/><circle cx="31" cy="10" r="4" fill="#0C131E"/></g></svg></a>
<div class="kvnews" aria-label="最新ニュース">
<div class="kn-l"><span class="kn-lab">Latest</span><span class="kn-cnt"><b id="knI">01</b> / {len(kn):02d}</span></div>
<ul class="kn-list" id="knL">{kn_items}</ul>
<a class="kn-all" {c.page("news")}>News <span aria-hidden="true">→</span></a>
<span class="kn-bar" aria-hidden="true"><i id="knB"></i></span>
</div>
</section>

<div class="home-sec">
<section class="pn two" style="--c:#C6F73B">
<div class="l"><h2 class="serif chars">Releases</h2><span class="jp">最新リリース</span><hr><p>毎月、新しいシグナルを配信中。アルバムごとにジャンルを切り替えながら、次の1曲を届けます。</p><a class="btn" {c.page("release")}>Releaseをすべて見る <span>→</span></a></div>
<div class="grid g2">{rels}</div>
</section>

<section class="pn two" style="--c:#EE3BD6">
<div class="l"><h2 class="serif chars">News</h2><span class="jp">最新ニュース</span><hr><p>リリース、イベント、ストアのお知らせ。いちばん早いシグナルはSNSからも。</p><a class="btn" {c.page("news")}>Newsをすべて見る <span>→</span></a></div>
<ul class="nl">{news}</ul>
</section>
</div>

<section class="hab wrap">
{about_bg(c)}
<div><div class="shead"><h2 class="serif chars">Our Label</h2><span class="jp">レーベルについて</span><hr></div>
<p class="lead2">{lead}</p>
<a class="btn ln" {c.page("about")}>Aboutを見る <span>→</span></a></div>
</section>
""" + footer(c) + tail("home")


def page_about(c):
    nb = lambda l: "".join(f'<span class="nb">{e(x)}</span>' for x in l.split("|"))
    paras = "".join("<p>" + "<br>".join(nb(l) for l in p) + "</p>" for p in data["about"]["body"])
    ppl = "".join(producer_card(c, p) for p in data["producers"])
    return head("about") + header(c, "about") + f"""<section class="about wrap">
{about_bg(c)}
<div class="shead"><h1 class="serif chars">Our Label</h1><span class="jp">レーベルについて</span><hr></div>
<div class="copy">{paras}</div>
</section>

<section class="pn" style="--c:#1F2FE6;--fgc:#FFFFFF">
<div class="ptitle"><div><h2 class="serif chars">Producers</h2><span class="jp">製作陣</span></div><p>音をシグナルに変える3人。プロデュース、作曲、サウンドディレクションを担当しています。</p></div>
<div class="grid g3">{ppl}</div>
</section>
""" + footer(c) + tail()


def page_release(c):
    rows = "".join(release_row(c, r) for r in data["releases"])
    return head("release") + header(c, "release") + ph(
        "Releases", "リリース", "毎月、新しいシグナルを配信中。FEAT FRIENDSのリリースを新しい順に並べています。"
    ) + f"""<section class="pn" style="--c:#C6F73B">
{rows}
</section>
""" + footer(c) + tail()


def page_news(c):
    btns = '<button type="button" data-tag="All" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" data-tag="{t}" aria-pressed="false">{t}</button>' for t in NEWS_TAGS
    )
    items = "".join(news_item(c, n) for n in data["news"])
    return head("news") + header(c, "news") + ph(
        "News", "ニュース", "リリース、イベント、ストアのお知らせ。いちばん早いシグナルはSNSからも。"
    ) + f"""<section class="pn" style="--c:#EE3BD6">
<div class="flt" role="group" aria-label="タグで絞り込む">{btns}</div>
<ul class="nl">{items}</ul>
</section>
""" + footer(c) + tail("news")


def contact_top(c):
    ct = data["contact"]
    types = "".join(f"<li>{e(t)}</li>" for t in ct["types"])
    return header(c, "contact") + ph("Contact", "お問い合わせ", e(ct["lead"])).replace(
        "</section>", f'<ul class="ctypes" aria-label="お問い合わせの種類">{types}</ul></section>'
    )


def page_contact_preview(c):
    return head("contact") + contact_top(c) + """<div class="formslot">ここにWIXの標準フォームを置きます<br>（埋め込み2つの間）</div>
""" + footer(c) + tail()


def page_contact_wix(c):
    top = head("contact") + contact_top(c) + tail()
    bottom = head("contact").replace('class="p-contact"', 'class="p-contact contact-bottom"') + footer(c) + tail()
    return top, bottom


def build(mode):
    c = Ctx(mode)
    out = ROOT / "docs" if mode == "pages" else ROOT / "dist" / mode
    out.mkdir(parents=True, exist_ok=True)
    files = {
        "home.html": page_home(c),
        "about.html": page_about(c),
        "release.html": page_release(c),
        "news.html": page_news(c),
    }
    if mode in ("preview", "pages"):
        files["contact.html"] = page_contact_preview(c)
    else:
        files["contact-1-top.html"], files["contact-2-footer.html"] = page_contact_wix(c)
    if mode == "preview":
        files["check.html"] = (SRC / "check.html").read_text(encoding="utf-8")
    if mode == "pages":
        files["index.html"] = files.pop("home.html")
        # 仮サイトなので検索エンジンに載せない
        files = {n: h.replace("<head>", '<head>\n<meta name="robots" content="noindex, nofollow">', 1) for n, h in files.items()}
        (out / "img").mkdir(exist_ok=True)
        for name in assets:
            if not name.startswith("_"):
                shutil.copyfile(ROOT / name, out / "img" / name)
        (out / ".nojekyll").write_text("")
    for name, html in files.items():
        (out / name).write_text(html, encoding="utf-8")
    print(f"{mode}: {', '.join(files)} → {out.relative_to(ROOT)}/")
    return c


if __name__ == "__main__":
    build("preview")
    build("pages")
    w = build("wix")
    if w.missing:
        print("\n注意：assets.json にWIXのURLがない画像があります（WIX用の書き出しでは表示されません）：", file=sys.stderr)
        for m in sorted(w.missing):
            print("  -", m, file=sys.stderr)
