"""Build the static, crawlable homepage in English (/) and Korean (/ko/).

Usage: python3 src/build.py   (run from the repository root)
"""
import html, json, re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
SITE = "https://simtorealgap-oss.github.io/ascii-portrait/"
DATA = json.loads((ROOT_DIR / "src/content.json").read_text(encoding="utf8"))
TEMPLATE = (ROOT_DIR / "src/page.html").read_text(encoding="utf8")
REPO, RAW, T, P = DATA["REPO"], DATA["RAW"], DATA["T"], DATA["P"]
UPDATED = "2026-12-20"

SEO = {
    "en": {
        "title": "ASCII Portrait — AI reads you, then draws your animated portrait",
        "desc": "A free Claude Code and Codex skill: the AI analyzes your conversation and draws an animated ASCII portrait of you, plus an 'If I were an AI' version. Save it as a GIF and share it.",
        "keywords": "ASCII portrait, ASCII art generator, AI portrait, Claude skill, Claude Code skill, Codex skill, animated ASCII art, GIF portrait, If I were an AI",
        "locale": "en_US", "url": SITE, "og": SITE + "og-en.png",
    },
    "ko": {
        "title": "ASCII 초상화 — AI가 나를 분석하고 움직이는 초상화를 그려 줘요",
        "desc": "AI가 대화 속 말투와 습관을 분석해 움직이는 ASCII 초상화를 그려 주는 무료 Claude·Codex 스킬. '내가 AI라면?' 버전까지, GIF로 저장하고 공유하세요.",
        "keywords": "ASCII 초상화, 아스키 아트, AI 초상화, AI 프로필 그림, 클로드 스킬, Claude Code 스킬, Codex 스킬, 내가 AI라면, GIF 초상화",
        "locale": "ko_KR", "url": SITE + "ko/", "og": SITE + "og-ko.png",
    },
}

FAQ = {
    "en": [("Is it free?", "Yes. The skill is open source on GitHub and runs inside Claude or Codex."),
           ("Does it send my conversation anywhere?", "No. The portrait is a single offline HTML file. No raw messages, identifiers or secrets are written into it."),
           ("Does it use an image generation model?", "No. The AI draws the face itself as vector paths, and a small script turns them into animated ASCII art."),
           ("How do I save it?", "Open the HTML file in a browser and use the GIF or TXT buttons.")],
    "ko": [("무료인가요?", "네. 스킬은 GitHub에 공개되어 있고 Claude나 Codex 안에서 실행돼요."),
           ("대화 내용이 어디로 전송되나요?", "아니요. 초상화는 오프라인 HTML 파일 하나로 만들어지고, 대화 원문이나 개인 정보는 들어가지 않아요."),
           ("이미지 생성 모델을 쓰나요?", "아니요. AI가 얼굴을 벡터 선으로 직접 그리고, 작은 스크립트가 움직이는 ASCII 그림으로 바꿔요."),
           ("어떻게 저장하나요?", "HTML 파일을 브라우저로 열고 GIF 또는 TXT 버튼을 누르면 돼요.")],
}


def esc(s):
    return html.escape(s, quote=True)


def head(lang):
    m = SEO[lang]
    other = "ko" if lang == "en" else "en"
    ld = [
        {"@context": "https://schema.org", "@type": "SoftwareApplication",
         "name": "ASCII Portrait" if lang == "en" else "ASCII 초상화",
         "alternateName": ["ASCII Portrait Skill", "ASCII 초상화 스킬"],
         "description": m["desc"], "url": m["url"], "image": m["og"],
         "applicationCategory": "DesignApplication", "operatingSystem": "macOS, Windows, Linux",
         "inLanguage": lang, "isAccessibleForFree": True,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "codeRepository": REPO, "dateModified": UPDATED,
         "author": {"@type": "Organization", "name": "simtorealgap-oss", "url": "https://github.com/simtorealgap-oss"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ[lang]]},
    ]
    redirect = (
        # Send people to the page in their browser's language; crawlers stay put.
        "<script>(function(){if(/bot|crawl|spider|slurp|preview|facebookexternalhit|embedly/i.test(navigator.userAgent))return;"
        "var l=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase();"
        + ("if(l.indexOf('ko')===0)location.replace('ko/'+location.search+location.hash);" if lang == "en"
           else "if(l.indexOf('ko')!==0)location.replace('../'+location.search+location.hash);")
        + "})();</script>"
    )
    return "\n".join([
        redirect,
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(m['title'])}</title>",
        f'<meta name="description" content="{esc(m["desc"])}">',
        f'<meta name="keywords" content="{esc(m["keywords"])}">',
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        '<meta name="theme-color" content="#fbf6ea">',
        f'<link rel="canonical" href="{m["url"]}">',
        f'<link rel="alternate" hreflang="en" href="{SEO["en"]["url"]}">',
        f'<link rel="alternate" hreflang="ko" href="{SEO["ko"]["url"]}">',
        f'<link rel="alternate" hreflang="x-default" href="{SEO["en"]["url"]}">',
        f'<link rel="icon" href="{SITE}favicon.svg" type="image/svg+xml">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="ASCII Portrait">',
        f'<meta property="og:title" content="{esc(m["title"])}">',
        f'<meta property="og:description" content="{esc(m["desc"])}">',
        f'<meta property="og:url" content="{m["url"]}">',
        f'<meta property="og:image" content="{m["og"]}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(T[lang]["h1"].replace("<br>", " ").replace("<em>", "").replace("</em>", ""))}">',
        f'<meta property="og:locale" content="{m["locale"]}">',
        f'<meta property="og:locale:alternate" content="{SEO[other]["locale"]}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(m["title"])}">',
        f'<meta name="twitter:description" content="{esc(m["desc"])}">',
        f'<meta name="twitter:image" content="{m["og"]}">',
        '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c") + "</script>",
    ])


def cmds(lang):
    say = T[lang]["say"]
    return (f"# 1) Install the skill (once)\ngit clone --depth 1 {REPO}.git /tmp/ascii-portrait\n"
            f"mkdir -p ~/.claude/skills\ncp -r /tmp/ascii-portrait/skills/ascii-portrait ~/.claude/skills/\n\n"
            f"# 2) Ask Claude Code\nclaude \"{say}\"")


def faq_html(lang):
    title = "자주 묻는 질문" if lang == "ko" else "FAQ"
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQ[lang])
    return (f'<section id="faq"><div class="wrap"><div class="head"><div><div class="kicker">FAQ</div>'
            f'<h2>{title}</h2></div></div><div class="faq">{items}</div></div></section>')


def build(lang):
    root = "" if lang == "en" else "../"
    sfx = "-en" if lang == "en" else ""
    t = T[lang]
    page = TEMPLATE

    def fill(m):
        key = m.group("key")
        val = t[key]
        return m.group("open") + (val if "data-html" in m.group("open") else esc(val)) + m.group("close")

    page = re.sub(r'(?P<open><(?P<tag>\w+)[^>]*\bdata-t="(?P<key>\w+)"[^>]*>)(?P<close></(?P=tag)>)', fill, page)
    cards = "".join(
        f'<button class="card color" data-i="{i}" aria-label="{esc(p[lang][0])}">'
        f'<img loading="lazy" src="{root}gallery/thumb/{p["id"]}-color{sfx}.gif" width="240" height="300" '
        f'alt="{esc(p[lang][0])} — {esc(" ".join(p[lang][1]))}"></button>'
        for i, p in enumerate(P))
    first = P[0][lang]
    rep = {
        "__HTMLLANG__": lang,
        "__HEAD__": head(lang),
        "__GRID__": cards,
        "__HEROA__": f"{root}gallery/full/ex1-color{sfx}.gif",
        "__HEROB__": f"{root}gallery/full/p4-ai{sfx}.gif",
        "__HEROALT__": esc(f"{first[0]} — ASCII portrait"),
        "__HEROBALT__": esc(t["aiTitle"] + " — ASCII portrait"),
        "__CODE__": esc(cmds(lang)),
        "__REPO__": json.dumps(REPO), "__RAW__": json.dumps(RAW),
        "__T__": json.dumps(T, ensure_ascii=False).replace("<", "\\u003c"),
        "__P__": json.dumps(P, ensure_ascii=False).replace("<", "\\u003c"),
        "__ROOT__": json.dumps(root), "__LANG__": json.dumps(lang),
    }
    for k, v in rep.items():
        assert k in page, k
        page = page.replace(k, v)
    page = page.replace('<section id="try">', faq_html(lang) + '\n<section id="try">', 1)
    assert "__" not in re.sub(r"<script>.*?</script>", "", page, flags=re.S).replace("__init__", ""), "unfilled placeholder"
    out = ROOT_DIR / ("index.html" if lang == "en" else "ko/index.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf8")
    print("wrote", out.relative_to(ROOT_DIR))


def sitemap():
    alt = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>'
                  for h, u in [("en", SEO["en"]["url"]), ("ko", SEO["ko"]["url"]), ("x-default", SEO["en"]["url"])])
    urls = "".join(f"<url><loc>{SEO[l]['url']}</loc><lastmod>{UPDATED}</lastmod>{alt}</url>" for l in ("en", "ko"))
    (ROOT_DIR / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        f'xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n', encoding="utf8")
    (ROOT_DIR / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf8")
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    for lang in ("en", "ko"):
        build(lang)
    sitemap()
