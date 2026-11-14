"""HTML for the static pages build_site.py writes: shared <head> (SEO and share tags), page shell, pose pages,
changelog, 404, plus the Atom feeds and sitemap.

Every page exists once per language. zh is the unprefixed default (and x-default, matching the gallery), the others
live under ja/, en/, ko/. Pages are directories (pose/P001/index.html) so URLs end in / on every static host and in
`python3 -m http.server`; links between pages are relative so a sub-path deploy (user.github.io/shisei/) works.
"""
import html, json

LOCS = ("zh", "ja", "en", "ko")
PREFIX = {"zh": "", "ja": "ja/", "en": "en/", "ko": "ko/"}
HTML_LANG = {"zh": "zh-CN", "ja": "ja", "en": "en", "ko": "ko"}
NAME_KEY = {"zh": "cn", "ja": "jp", "en": "en", "ko": "kr"}
VIEWS = ("front", "diag", "side", "above", "below")
CAT_KEYS = ("Sitting", "Standing", "Kneeling", "Lying", "Side sit / W-sit", "Squatting", "Leaning forward",
            "Arching back", "Twist")
TINT = ("#D3D1E6", "#AFC3E0", "#BCD3C6", "#E3CBB0", "#EBC0BC", "#C7DCD6", "#E6B7A1", "#CBD0AC", "#DDB9C8")
MON = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
       "December")
# The libraries dsh-shisei reads (scenes, props, furniture, clothes); their general items say so on the site.
PLUGIN_LIBS = ("scene", "prop", "furniture", "costume")

LICENSE = "https://creativecommons.org/publicdomain/zero/1.0/"  # D-01: images and data are CC0; code is Apache-2.0
# Google image metadata asks for copyrightNotice beside license; under CC0 it states the dedication, not a claim.
COPYRIGHT = "Shisei, CC0 1.0: no rights reserved"
esc = lambda s: html.escape(str(s), quote=True)
CURRENT = ' aria-current="true"'
LOGO = ('<svg class="logo" width="{s}" height="{s}" viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="24" fill="#18181B"/>'
        '<circle cx="60" cy="23" r="8" fill="none" stroke="#F5F2ED" stroke-width="6"/><path d="M57 37C38 52 42 68 64 82" fill="none" '
        'stroke="#E07A52" stroke-width="11" stroke-linecap="round"/></svg>')
SHARE_ICON = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
              'stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3m0 0L7.5 7.5M12 3l4.5 4.5M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg>')
GH_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5C5.65.5.5 5.65.5 12a11.5 11.5 0 0 0 7.86 10.92c.58.1.79-.25.79-.56v-2c-3.2.7-3.87-1.37-3.87-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.04-.71.08-.7.08-.7 1.15.08 1.76 1.19 1.76 1.19 1.03 1.76 2.69 1.25 3.35.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.84 1.19 3.1 0 4.42-2.69 5.39-5.25 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z"/></svg>'
PLUGIN_REPO = "https://github.com/wquguru/dsh-shisei"
X_URL = "https://x.com/wquguru"
LIB_ORDER = ("costume", "scene", "furniture", "prop", "light", "animal")


FEED_ICON = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
             'aria-hidden="true"><path d="M4 11a9 9 0 0 1 9 9M4 4a16 16 0 0 1 16 16"/><circle cx="5" cy="19" r="1"/></svg>')


# Same pencil as the gallery's gap box (web/app.js ICON.line): a gap reads as "being drawn", not as an error.
GAP_ICON = ('<span class="gap-ic"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M4 20h4L19 9a2.1 2.1 0 0 0-3-3L5 17v3z"/><path d="M14 8l3 3"/></svg></span>')


def fmt_day(loc, iso):
    y, m, d = iso[:4], int(iso[5:7]), int(iso[8:10])
    if loc == "en":
        return f"{MON[m - 1][:3]} {d}, {y}"
    return f"{y}년 {m}월 {d}일" if loc == "ko" else f"{y}年{m}月{d}日"


def fmt_month(loc, ym):
    y, m = ym[:4], int(ym[5:7])
    if loc == "en":
        return f"{MON[m - 1]} {y}"
    return f"{y}년 {m}월" if loc == "ko" else f"{y}年{m}月"


def fill(s, **kv):
    for k, v in kv.items():
        s = s.replace("{" + k + "}", str(v))
    return s


def list_join(loc, items):
    return ", ".join(items) if loc == "en" else ("、".join(items) if loc in ("zh", "ja") else "·".join(items))


class Site:
    """Build context: absolute site URL, strings, catalog, version, and where each page's files live."""

    def __init__(self, site, repo, version, strings, poses, og, media=None):
        self.site = site.rstrip("/")
        self.repo, self.version, self.S, self.poses, self.og = repo, version, strings, poses, og
        self.by_id = {p["id"]: p for p in poses}
        # Every picture (pose formats and library images) lives on the image host when there is one (--media, an R2
        # bucket): it keeps the Pages deployment to pages and scripts, a few thousand files that upload in seconds.
        # Absolute, with a trailing slash; None = beside the pages.
        self.media = media

    def media_abs(self, path):
        """Absolute URL of an image: on the image host when there is one."""
        return (self.media or self.site + "/") + path

    def img_base(self, rel):
        """Prefix for an image path on a page `rel` below the root: the image host, or the relative root."""
        return self.media or rel

    def lib_card(self, loc, lib, fallback):
        """(url, w, h) of a library's card, shared by the library page and all its item pages; without cards, the
        given w900 image."""
        if self.og:
            return self.abs(f"og/{loc}/lib-{lib}.jpg"), 1200, 630
        return self.media_abs(fallback), 900, 1200

    def abs(self, path):
        return f"{self.site}/{path}"

    @staticmethod
    def rel(page):
        """'../' per directory level of a page key like 'ja/pose/P001/'."""
        return "../" * page.count("/")

    def og_image(self, loc, key):
        """(url, w, h) for 'home', 'poses' or a pose id. One card per page kind and language, not per pose: the page's
        own title and description name the pose, and 3,000 per-item cards cost more to build and host than they earned.
        Falls back to the pose's (or the first pose's) front line art when cards were skipped."""
        if self.og:
            return self.abs(f"og/{loc}/{'home' if key == 'home' else 'poses'}.jpg"), 1200, 630
        p = self.by_id.get(key) or self.poses[0]
        f = next(f for f in p["line"] if f)
        return self.media_abs(f"images/line/w900/{f}"), 900, 1200

    # ---- <head>
    def head(self, loc, key, title, desc, image, alt, ld, page_type="website", feed=None, robots=None):
        """key: page path without the language prefix ('' for home, 'pose/P001/'); one URL per language."""
        T = self.S[loc]
        url = self.abs(PREFIX[loc] + key)
        rel = self.rel(PREFIX[loc] + key)
        img, w, h = image
        touch = f'<link rel="apple-touch-icon" href="{rel}apple-touch-icon.png">\n' if self.og else ""
        alts = "".join(f'\n<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{esc(self.abs(PREFIX[l] + key))}">' for l in LOCS)
        alts += f'\n<link rel="alternate" hreflang="x-default" href="{esc(self.abs(key))}">'
        og_alt = "".join(f'\n<meta property="og:locale:alternate" content="{self.S[l]["ogLocale"]}">' for l in LOCS if l != loc)
        feed_link = f'\n<link rel="alternate" type="application/atom+xml" title="{esc(T["clFeed"])}" href="{feed}">' if feed else ""
        # "</" would end the inline script; JSON allows "<\\/" for it.
        ld_json = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") if ld else ""
        ld_tag = f'\n<script type="application/ld+json">{ld_json}</script>' if ld else ""
        return f"""{boot_script(loc, rel, key)}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">{f'''
<meta name="robots" content="{robots}">''' if robots else ""}
<link rel="canonical" href="{esc(url)}">{alts}{feed_link}
<meta property="og:type" content="{page_type}">
<meta property="og:site_name" content="Shisei">
<meta property="og:url" content="{esc(url)}">
<meta property="og:locale" content="{T["ogLocale"]}">{og_alt}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{esc(img)}">
<meta property="og:image:width" content="{w}">
<meta property="og:image:height" content="{h}">
<meta property="og:image:alt" content="{esc(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(img)}">
<meta name="twitter:image:alt" content="{esc(alt)}">
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
{touch}<link rel="manifest" href="{rel}manifest.webmanifest">{ld_tag}"""

    # ---- site footer (docs/DESIGN.md, 首页：插件为主 · 页脚): the gallery, the library pages and the static pages share it
    def footer(self, loc, rel, home, langs, extra=""):
        """OSS-style footer after the cicada site: brand and install, four link columns, a legal row, a wordmark.
        langs: the page's own language links; extra: page-only links for the legal row (share, terms, data file)."""
        T = self.S[loc]
        a = lambda href, text, ext=False: (f'<a href="{esc(href)}"' + (' rel="noopener"' if ext else "") + f'>{esc(text)}</a>')
        libs = "".join(a(f"{home}{lib}/", T["libs"][lib]["name"]) for lib in LIB_ORDER)
        return f"""<footer class="foot">
  <div class="foot-wrap">
    <div class="foot-top">
      <div class="foot-brand">
        <div class="foot-row">{LOGO.format(s=44)}<b>拾戏</b><span class="foot-sub">Shisei</span><span class="reel" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span></div>
        <p class="foot-slogan">{esc(T["fSlogan"])}</p>
        <p>{esc(T["fDesc"])}</p>
      </div>
      <div class="foot-dl">
        <a class="pill accent" href="{home}#install">{esc(T["installBtn"])}</a>
        <span>{esc(T["fMeta"])} · <a href="{PLUGIN_REPO}#readme">{esc(T["pInstSteps"])}</a></span>
      </div>
    </div>
    <nav class="foot-cols" aria-label="{esc(T["fLabel"])}">
      <div><h3>{esc(T["fPlugin"])}</h3>{a(home + "#studio", T["navDrama"])}{a(home + "#serial", T["navSeries"])}{a(home + "#cases", T["navCases"])}{a(home + "#install", T["navInstall"])}{a(rel + PREFIX[loc] + "changelog/?product=plugin", T["fPluginLog"] + (" · v" + self.plugin_version if getattr(self, "plugin_version", None) else ""))}</div>
      <div><h3>{esc(T["fLib"])}</h3>{a(home + "poses/", T["navPoses"])}{libs}{a(self.repo + "/releases/latest", T["fDownload"], True)}{a(rel + PREFIX[loc] + "changelog/?product=library", T["fLibLog"] + " · v" + self.version)}</div>
      <div><h3>{esc(T["fHelp"])}</h3>{a(PLUGIN_REPO + "#readme", T["pInstSteps"], True)}{a(PLUGIN_REPO + "#readme", T["fFaq"], True)}{a(PLUGIN_REPO + "/issues", T["fIssues"], True)}{a(PLUGIN_REPO + "/releases", T["fReleases"], True)}</div>
      <div><h3>{esc(T["fOss"])}</h3>{a(PLUGIN_REPO, T["fRepoPlugin"], True)}{a(self.repo, T["fRepoLib"], True)}{a(PLUGIN_REPO + "/blob/main/LICENSE", T["fLicense"], True)}{a(X_URL, T["fX"], True)}</div>
    </nav>
    <div class="foot-legal">
      <span>{esc(T["fCopy"])}</span>
      <span>{esc(T["fBy"])} <a href="{X_URL}" rel="noopener">@wquguru</a></span>
      <a href="{rel}catalog.json">catalog.json</a>{extra}
      <nav class="foot-langs" aria-label="Language">{langs}</nav>
      <span class="tm">{esc(T["fTm"])}</span>
    </div>
  </div>
  <div class="wordmark" aria-hidden="true">Shisei</div>
</footer>"""

    def langs(self, loc, rel, key):
        return "".join(
            f'<a href="{(rel + PREFIX[l] + key) or "./"}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}" data-lang-link="{l}"'
            f'{CURRENT if l == loc else ""}>{esc(self.S[l]["langName"])}</a>' for l in LOCS)

    # ---- page shell for the static pages (the gallery has its own template)
    def shell(self, loc, key, head, main, cls=""):
        T = self.S[loc]
        rel = self.rel(PREFIX[loc] + key)
        home = rel + PREFIX[loc] or "./"
        langs = self.langs(loc, rel, key)
        return f"""<!doctype html>
<html lang="{HTML_LANG[loc]}" data-loc="{loc}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{head}
<meta name="theme-color" content="#F7F8F9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#101215" media="(prefers-color-scheme: dark)">
<link rel="preload" href="{rel}fonts/inter-tight-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel}app.css?v={self.version}">
</head>
<body class="static {cls}">
<!-- Generated by tools/build_site.py from web/ and data/; edit the generator, not this file. -->
<a class="skip" href="#main">{esc(T["skip"])}</a>
<nav class="nav wrap" aria-label="Shisei">
  <a class="brand" href="{home}">{LOGO.format(s=40)}<span>拾戏</span><span class="brand-sub">Shisei</span></a>
  <div class="nav-links">
    <a href="{home}#studio">{esc(T["navDrama"])}</a>
    <a href="{home}#cases">{esc(T["navCases"])}</a>
    <a href="{home}#install">{esc(T["navInstall"])}</a>
    <a href="{home}poses/" class="nav-lib nav-poses">{esc(T["navPoses"])}</a>
    <a href="{rel}{PREFIX[loc]}changelog/" class="nav-lib">{esc(T["navChangelog"])}</a>
  </div>
  <div class="nav-tools">
    <a class="pill accent small nav-install" href="{home}#install">{esc(T["installBtn"])}</a>
    <a class="pill light small gh" href="{self.repo}" aria-label="GitHub">{GH_ICON}<span>GitHub</span></a>
  </div>
</nav>
{main}
{self.footer(loc, rel, home, langs)}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="{rel}i18n.js?v={self.version}"></script>
<script src="{rel}common.js?v={self.version}"></script>
</body>
</html>
"""

    # ---- pose page
    def pose_page(self, loc, i):
        T = self.S[loc]
        p = self.poses[i]
        key = f"pose/{p['id']}/"
        page = PREFIX[loc] + key
        rel = self.rel(page)
        home = rel + PREFIX[loc]
        name = p["name_" + NAME_KEY[loc]]
        cat = p["class_" + NAME_KEY[loc]]
        have = [T["views"][k] for k, f in enumerate(p["line"]) if f]
        n = len(have)
        title = fill(T["poseTitle"], name=name, cat=cat, id=p["id"])
        desc = fill(T["poseDesc"], name=name, cat=cat, n=n, views=list_join(loc, have))
        alt = fill(T["poseOgAlt"], id=p["id"], name=name, views=list_join(loc, have))
        img = lambda tier, f: f"{self.img_base(rel)}images/line/{tier}/{f}"
        absimg = lambda f: self.media_abs(f"images/line/w900/{f}")
        first = next(f for f in p["line"] if f)
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "ImageGallery", "@id": self.abs(page), "url": self.abs(page), "name": title, "description": desc,
             "inLanguage": HTML_LANG[loc], "isPartOf": {"@type": "WebSite", "name": "Shisei", "url": self.abs(PREFIX[loc])},
             "primaryImageOfPage": absimg(first),
             "associatedMedia": [{"@type": "ImageObject", "contentUrl": absimg(f), "width": 900, "height": 1200,
                                  "name": f"{p['id']} {name} · {T['views'][k]}", "caption": p["desc_en"],
                                  "license": LICENSE, "acquireLicensePage": self.repo + "/blob/main/LICENSE-images",
                                  "creditText": "Shisei", "copyrightNotice": COPYRIGHT, "creator": {"@type": "Organization", "name": "Shisei"}}
                                 for k, f in enumerate(p["line"]) if f]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Shisei", "item": self.abs(PREFIX[loc])},
                {"@type": "ListItem", "position": 2, "name": cat, "item": self.abs(PREFIX[loc]) + f"?cat={p['ci']}"},
                {"@type": "ListItem", "position": 3, "name": f"{p['id']} {name}", "item": self.abs(page)}]}]}
        head = self.head(loc, key, title, desc, self.og_image(loc, p["id"]), alt, ld, page_type="article")
        others = "".join(f'<dt>{l.upper()}</dt><dd lang="{HTML_LANG[l]}">{esc(p["name_" + NAME_KEY[l]])}</dd>'
                         for l in LOCS if l != loc)
        figs = []
        for k, f in enumerate(p["line"]):
            v = T["views"][k]
            if f:
                eager = ' fetchpriority="high"' if f == first else ' loading="lazy"'
                figs.append(
                    f'<figure class="pp-view"><a class="pp-tile" href="{home}#{p["id"]}-{VIEWS[k]}">'
                    f'<img src="{img("w900", f)}" srcset="{img("w300", f)} 300w, {img("w600", f)} 600w, {img("w900", f)} 900w" sizes="(max-width: 720px) 50vw, 280px" '
                    f'width="900" height="1200" alt="{esc(p["id"] + " " + name + " · " + v)}"{eager} decoding="async"></a>'
                    f'<figcaption><span>{esc(v)}</span><a href="{img("w900", f)}" download="shisei_{p["id"]}_{VIEWS[k]}.webp">'
                    f'{esc(T["downloadView"])}</a></figcaption></figure>')
            else:
                figs.append(f'<figure class="pp-view"><div class="pp-tile missing">{GAP_ICON}<b>{esc(v)} · {esc(T["notYet"])}</b></div>'
                            f'<figcaption><span>{esc(v)}</span></figcaption></figure>')
        # Line art next to the photo for every angle that has both; the gallery lightbox has the same pairing.
        pimg = lambda tier, f: f"{self.img_base(rel)}images/photo/{tier}/{f}"
        pairs = []
        for k, (lf, pf) in enumerate(zip(p["line"], p.get("photo") or [None] * 5)):
            if not (lf and pf):
                continue
            v = T["views"][k]
            alt = esc(p["id"] + " " + name + " · " + v)
            pairs.append(
                f'<figure class="pp-pair"><div class="pp-pair-imgs">'
                f'<a class="pp-pair-line" href="{home}#{p["id"]}-{VIEWS[k]}-compare"><img src="{img("w900", lf)}" srcset="{img("w300", lf)} 300w, {img("w600", lf)} 600w, {img("w900", lf)} 900w" '
                f'sizes="(max-width: 720px) 50vw, 300px" width="900" height="1200" alt="{alt} · {esc(T["lineArt"])}" loading="lazy" decoding="async"></a>'
                f'<a class="pp-pair-photo" href="{home}#{p["id"]}-{VIEWS[k]}-compare"><img src="{pimg("w900", pf)}" srcset="{pimg("w300", pf)} 300w, {pimg("w600", pf)} 600w, {pimg("w900", pf)} 900w" '
                f'sizes="(max-width: 720px) 34vw, 200px" width="900" height="1800" alt="{alt} · {esc(T["photo"])}" loading="lazy" decoding="async"></a></div>'
                f'<figcaption><span>{esc(v)}</span><span class="pp-pair-dl">'
                f'<a href="{img("w900", lf)}" download="shisei_{p["id"]}_{VIEWS[k]}.webp">{esc(T["lineArt"])} 900</a>'
                f'<a href="{pimg("w900", pf)}" download="shisei_{p["id"]}_{VIEWS[k]}_photo.webp">{esc(T["photo"])} 900</a></span></figcaption></figure>')
        compare = (f"""
  <section class="pp-sec" aria-labelledby="cmp-h">
    <h2 id="cmp-h">{esc(T["compareTitle"])}</h2>
    <p class="pp-lead">{esc(T["compareLead"])}</p>
    <div class="pp-pairs">{"".join(pairs)}</div>
  </section>""" if pairs else "")
        prev, nxt = self.poses[i - 1], self.poses[(i + 1) % len(self.poses)]
        pn = lambda q, label, cls: (f'<a class="pp-pn-{cls}" href="../{q["id"]}/" rel="{"prev" if cls == "l" else "next"}">'
                                    f'<span>{esc(label)}</span><b>{q["id"]} · {esc(q["name_" + NAME_KEY[loc]])}</b></a>')
        same = [q for q in self.poses if q["ci"] == p["ci"] and q["id"] != p["id"]][:8]
        rel_cards = "".join(
            f'<a class="pp-rel" href="../{q["id"]}/"><span class="pp-rel-t" style="background:{TINT[q["ci"]]}">'
            f'<img src="{img("w300", next(f for f in q["line"] if f))}" alt="" width="300" height="400" loading="lazy" decoding="async"></span>'
            f'<span class="pp-rel-n"><b>{esc(q["name_" + NAME_KEY[loc]])}</b><span class="mono">{q["id"]}</span></span></a>' for q in same)
        share = (f'<button type="button" class="pill light small" data-share data-share-url="./" '
                 f'data-share-text="{esc(fill(T["shareText"], name=name))}" data-share-image="{esc(absimg(first))}">'
                 f'{SHARE_ICON}<span>{esc(T["share"])}</span></button>')
        main = f"""<main id="main" class="wrap page pose-page" style="--tint:{TINT[p["ci"]]}">
  <nav class="crumbs" aria-label="{esc(T["crumb"])}"><a href="{home}">Shisei</a><span aria-hidden="true">/</span><a href="{home}poses/?cat={p["ci"]}">{esc(cat)}</a><span aria-hidden="true">/</span><span aria-current="page">{p["id"]}</span></nav>
  <header class="pp-head">
    <p class="pp-meta mono">{p["id"]} · {esc(cat)} · {esc(fill(T["anglesN"], n=n))}</p>
    <h1>{esc(name)}</h1>
    <dl class="lb-names" aria-label="{esc(T["otherNames"])}">{others}</dl>
    <div class="pp-actions">
      <a class="pill dark small" href="{home}poses/#{p["id"]}-front">{esc(T["openInGallery"])}</a>
      {share}
    </div>
  </header>
  <section class="lb-desc pp-desc" aria-label="{esc(T["descLabel"])}">
    <div class="lb-desc-h"><span>{esc(T["descLabel"])}</span><button type="button" class="pill light tiny" data-copy="{esc(p["desc_en"])}">{esc(T["copy"])}</button></div>
    <p lang="en">{esc(p["desc_en"])}</p>
  </section>
  <section class="pp-sec" aria-labelledby="angles-h">
    <h2 id="angles-h">{esc(T["anglesTitle"])}</h2>
    <div class="pp-views">{"".join(figs)}</div>
  </section>{compare}
  <nav class="pp-pn" aria-label="{esc(T["prevPose"])} / {esc(T["nextPose"])}">{pn(prev, T["prevPose"], "l")}{pn(nxt, T["nextPose"], "r")}</nav>
  <section class="pp-sec" aria-labelledby="rel-h">
    <h2 id="rel-h">{esc(T["related"])}</h2>
    <div class="pp-rels">{rel_cards}</div>
  </section>
</main>"""
        return page, self.shell(loc, key, head, main)

    # ---- changelog
    def changelog_page(self, loc, entries):
        T = self.S[loc]
        key = "changelog/"
        page = PREFIX[loc] + key
        rel = self.rel(page)
        f = lambda e, k: e[k] if loc == "en" else e[f"{k}_{loc}"]
        link = lambda e: (e["link"] if e["link"].startswith("http") else
                          rel + PREFIX[loc] + e["link"].lstrip("/") if e["link"] != "/" else (rel + PREFIX[loc] or "./"))
        ext = lambda e: ' rel="noopener"' if e["link"].startswith("http") else ""
        months = []
        for e in entries:
            if not months or months[-1][0] != e["date"][:7]:
                months.append((e["date"][:7], []))
            months[-1][1].append(e)
        newest = entries[0]["date"]
        # data-tag carries the product: the page filters by plugin / library (common.js), the type stays a label.
        art = lambda e: f"""<article id="{e["id"]}" data-tag="{e["product"]}" class="cl-item">
          <time datetime="{e["date"]}" class="mono">{esc(fmt_day(loc, e["date"]))}</time>
          <div class="cl-body">
            <span class="cl-meta"><span class="cl-prod p-{e["product"]}">{esc(T["product"][e["product"]])}</span>{f'<span class="mono cl-ver">v{esc(e["version"])}</span>' if e.get("version") else ""}<span class="cl-tag t-{e["tag"]}">{esc(T["tags"][e["tag"]])}</span></span>
            <h3><a href="{esc(link(e))}"{ext(e)}>{esc(f(e, "title"))}</a></h3>
            <p>{esc(f(e, "desc"))}</p>
            <a class="cl-cta" href="{esc(link(e))}"{ext(e)}>{esc(f(e, "cta"))} →</a>
          </div>
        </article>"""
        prods = [p for p in ("plugin", "library") if any(e["product"] == p for e in entries)]
        count = lambda p: len(entries) if p == "all" else sum(e["product"] == p for e in entries)
        filters = "".join(f'<button type="button" class="chip" data-filter="{p}" aria-pressed="{str(p == "all").lower()}">'
                          f'{esc(T["filterAll"] if p == "all" else T["product"][p])} <span class="mono">{count(p)}</span></button>' for p in ["all"] + prods)
        feed = "changelog.xml"
        title, desc = T["clMetaTitle"], T["clMetaDesc"]
        ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": self.abs(page),
              "inLanguage": HTML_LANG[loc], "description": desc, "dateModified": newest,
              "isPartOf": {"@type": "WebSite", "name": "Shisei", "url": self.abs(PREFIX[loc])}}
        head = self.head(loc, key, title, desc, self.og_image(loc, "home"), T["ogAlt"], ld, feed=feed)
        share = (f'<button type="button" class="pill light small" data-share data-share-url="./" data-share-heading="{esc(T["share"])}">'
                 f'{SHARE_ICON}<span>{esc(T["share"])}</span></button>')
        main = f"""<main id="main" class="wrap page cl-page">
  <p class="eyebrow">{esc(T["navChangelog"]).upper()}</p>
  <h1>{esc(T["clH1"])}</h1>
  <p class="cl-lead">{esc(T["clLead"])}</p>
  <div class="cl-tools">
    <a class="pill dark small" href="{feed}" type="application/atom+xml">{FEED_ICON}<span>{esc(T["subscribe"])}</span></a>
    {share}
    <span class="muted">{fill(esc(T["updated"]), date=f'<time datetime="{newest}">{esc(fmt_day(loc, newest))}</time>')}</span>
  </div>
  <div class="cl-filter" role="group" aria-label="{esc(T["filterLabel"])}" data-filter-group hidden>{filters}</div>
  <div class="cl-list">
    {"".join(f'<section id="m{m}" aria-labelledby="m{m}-h"><h2 id="m{m}-h" class="mono">{esc(fmt_month(loc, m))}</h2>{"".join(art(e) for e in items)}</section>' for m, items in months)}
    <p class="muted" data-filter-empty hidden>{esc(T["clEmpty"])}</p>
  </div>
</main>"""
        return page, self.shell(loc, key, head, main)

    def atom(self, loc, entries):
        T = self.S[loc]
        page = self.abs(PREFIX[loc] + "changelog/")
        f = lambda e, k: e[k] if loc == "en" else e[f"{k}_{loc}"]
        x = lambda s: esc(s).replace("&#x27;", "&apos;")
        items = "".join(f"""
  <entry>
    <id>{x(page)}#{e["id"]}</id>
    <title>{x(f(e, "title"))}</title>
    <updated>{e["date"]}T00:00:00Z</updated>
    <link rel="alternate" type="text/html" href="{x(e["link"] if e["link"].startswith("http") else self.abs(PREFIX[loc] + e["link"].lstrip("/")))}"/>
    <category term="{e["product"]}" label="{x(T["product"][e["product"]])}"/>
    <category term="{e["tag"]}" label="{x(T["tags"][e["tag"]])}"/>
    <summary>{x(f(e, "desc"))}</summary>
  </entry>""" for e in entries)
        return f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{HTML_LANG[loc]}">
  <title>{x(T["clFeed"])}</title>
  <subtitle>{x(T["clMetaDesc"])}</subtitle>
  <id>{x(page)}</id>
  <link rel="alternate" type="text/html" href="{x(page)}"/>
  <link rel="self" type="application/atom+xml" href="{x(self.abs(PREFIX[loc] + "changelog/changelog.xml"))}"/>
  <updated>{entries[0]["date"]}T00:00:00Z</updated>
  <author><name>Shisei</name></author>
  <icon>{x(self.abs("favicon.svg"))}</icon>{items}
</feed>
"""

    # ---- library item page: one per general-rated item (D-06, D-11), the page a library lightbox shares
    def item_page(self, loc, lib, D, items, i):
        """D: the library as its page reads it (build_site.library_data); items: its general-rated items, in order."""
        T = self.S[loc]
        c = items[i]
        key = f"{lib}/{c['id']}/"
        page = PREFIX[loc] + key
        rel = self.rel(page)
        home = rel + PREFIX[loc]
        L = T["libs"][lib]
        cats = {k["key"]: k["name"][loc] for k in D["cats"]}
        cat = cats.get(c["cat"], "")
        sub = c["sub"][loc] if c.get("sub") else ""
        name = c["n"][loc]
        names = [(T["libViews"][v], f, v) for v, f in zip(D["views"], c["v"]) if f]
        views = list_join(loc, [n for n, _, _ in names])
        n = len(names)
        title = fill(T["itemTitle"], name=name, lib=L["name"], id=c["id"])
        desc = fill(T["itemDesc"], name=name, lib=L["name"], cat=cat, n=n, views=views)
        alt = fill(T["itemOgAlt"], id=c["id"], name=name, views=views)
        img = lambda tier, f: f"{self.img_base(rel)}images/{D['dir']}/{tier}/{f}"
        absimg = lambda f: self.media_abs(f"images/{D['dir']}/w900/{f}")
        main = c["v"][c["m"]]
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "ImageGallery", "@id": self.abs(page), "url": self.abs(page), "name": title, "description": desc,
             "inLanguage": HTML_LANG[loc], "isPartOf": {"@type": "WebSite", "name": "Shisei", "url": self.abs(PREFIX[loc])},
             "primaryImageOfPage": absimg(main),
             "associatedMedia": [{"@type": "ImageObject", "contentUrl": absimg(f), "width": 900, "height": 1200,
                                  "name": f"{c['id']} {name} · {vn}", **({"caption": c["desc"]} if c.get("desc") else {}),
                                  "license": LICENSE, "acquireLicensePage": self.repo + "/blob/main/LICENSE-images",
                                  "creditText": "Shisei", "copyrightNotice": COPYRIGHT, "creator": {"@type": "Organization", "name": "Shisei"}}
                                 for vn, f, _ in names]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Shisei", "item": self.abs(PREFIX[loc])},
                {"@type": "ListItem", "position": 2, "name": L["name"], "item": self.abs(PREFIX[loc] + lib + "/")},
                {"@type": "ListItem", "position": 3, "name": f"{c['id']} {name}", "item": self.abs(page)}]}]}
        head = self.head(loc, key, title, desc, self.lib_card(loc, lib, f"images/{D['dir']}/w900/{main}"), alt, ld,
                         page_type="article")
        others = "".join(f'<dt>{l.upper()}</dt><dd lang="{HTML_LANG[l]}">{esc(c["n"][l])}</dd>' for l in LOCS if l != loc)
        lib_home = f"{home}{lib}/"
        eager = lambda f: ' fetchpriority="high"' if f == main else ' loading="lazy"'
        figs = "".join(
            f'<figure class="pp-view"><a class="pp-tile" href="{lib_home}#{c["id"]}-{v}">'
            f'<img src="{img("w900", f)}" srcset="{img("w300", f)} 300w, {img("w600", f)} 600w, {img("w900", f)} 900w" sizes="(max-width: 720px) 50vw, 280px" '
            f'width="900" height="1200" alt="{esc(c["id"] + " " + name + " · " + vn)}"{eager(f)} decoding="async"></a>'
            f'<figcaption><span>{esc(vn)}</span><a href="{img("w900", f)}" download="shisei_{c["id"]}_{v}.webp">'
            f'{esc(T["downloadView"])}</a></figcaption></figure>' for vn, f, v in names)
        prev, nxt = items[i - 1], items[(i + 1) % len(items)]
        pn = lambda q, label, cls: (f'<a class="pp-pn-{cls}" href="../{q["id"]}/" rel="{"prev" if cls == "l" else "next"}">'
                                    f'<span>{esc(label)}</span><b>{q["id"]} · {esc(q["n"][loc])}</b></a>')
        same = [q for q in items if q["cat"] == c["cat"] and q["id"] != c["id"]][:8]
        rel_cards = "".join(
            f'<a class="pp-rel" href="../{q["id"]}/"><span class="pp-rel-t">'
            f'<img src="{img("w300", q["v"][q["m"]])}" alt="" width="300" height="400" loading="lazy" decoding="async"></span>'
            f'<span class="pp-rel-n"><b>{esc(q["n"][loc])}</b><span class="mono">{q["id"]}</span></span></a>' for q in same)
        related = (f"""
  <section class="pp-sec" aria-labelledby="rel-h">
    <h2 id="rel-h">{esc(T["relatedItems"])}</h2>
    <div class="pp-rels">{rel_cards}</div>
  </section>""" if same else "")
        share = (f'<button type="button" class="pill light small" data-share data-share-url="./" '
                 f'data-share-heading="{esc(T["itemShareTitle"])}" '
                 f'data-share-text="{esc(fill(T["itemShareText"], name=name, lib=L["name"]))}" data-share-image="{esc(absimg(main))}">'
                 f'{SHARE_ICON}<span>{esc(T["share"])}</span></button>')
        meta = " · ".join(x for x in (c["id"], cat, sub, fill(T["viewsN"], n=n)) if x)
        desc_box = (f"""
  <section class="lb-desc pp-desc" aria-label="{esc(T["itemDescLabel"])}">
    <div class="lb-desc-h"><span>{esc(T["itemDescLabel"])}</span><button type="button" class="pill light tiny" data-copy="{esc(c["desc"])}">{esc(T["copy"])}</button></div>
    <p lang="en">{esc(c["desc"])}</p>
  </section>""" if c.get("desc") else "")
        plugin = (f'\n    <a class="in-plugin" href="{home}#studio"><span class="in-plugin-tag">dsh</span>{esc(T["inPlugin"])}<span aria-hidden="true">→</span></a>'
                  if lib in PLUGIN_LIBS else "")
        body = f"""<main id="main" class="wrap page pose-page">
  <nav class="crumbs" aria-label="{esc(T["crumb"])}"><a href="{home}">Shisei</a><span aria-hidden="true">/</span><a href="{lib_home}">{esc(L["name"])}</a><span aria-hidden="true">/</span><a href="{lib_home}?cat={c["cat"]}#all">{esc(cat)}</a><span aria-hidden="true">/</span><span aria-current="page">{c["id"]}</span></nav>
  <header class="pp-head">
    <p class="pp-meta mono">{esc(meta)}</p>
    <h1>{esc(name)}</h1>
    <dl class="lb-names" aria-label="{esc(T["otherNames"])}">{others}</dl>
    <div class="pp-actions">
      <a class="pill dark small" href="{lib_home}#{c["id"]}-{D["views"][c["m"]]}">{esc(T["openInLibrary"])}</a>
      {share}
    </div>{plugin}
  </header>{desc_box}
  <section class="pp-sec" aria-labelledby="angles-h">
    <h2 id="angles-h">{esc(T["viewsTitle"])}</h2>
    <div class="pp-views">{figs}</div>
  </section>
  <nav class="pp-pn" aria-label="{esc(T["prevItem"])} / {esc(T["nextItem"])}">{pn(prev, T["prevItem"], "l")}{pn(nxt, T["nextItem"], "r")}</nav>{related}
</main>"""
        return page, self.shell(loc, key, head, body, cls=f"item-page ip-{D['kind']}")

    def not_found(self):
        """One 404 for every language: hosts serve it at any depth, so links and assets are root-absolute."""
        root = "/" + self.site.split("://", 1)[1].split("/", 1)[1] + "/" if self.site.count("/") > 2 else "/"
        blocks = "".join(f"""<section lang="{HTML_LANG[l]}" class="nf-block"><h1>{esc(self.S[l]["nfTitle"])}</h1>
    <p>{esc(self.S[l]["nfBody"])}</p><a class="pill dark small" href="{root}{PREFIX[l]}">{esc(self.S[l]["backHome"])}</a></section>""" for l in LOCS)
        return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>404 · Shisei</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}app.css?v={self.version}">
{THEME}
</head>
<body class="static">
<main class="wrap page nf-page">
  <a class="brand" href="{root}">{LOGO.format(s=56)}<span>Shisei</span></a>
  {blocks}
</main>
</body>
</html>
"""


# Saved theme before first paint, same key as the gallery.
THEME = "<script>try{var t=localStorage.getItem('shisei.theme');if(t)document.documentElement.dataset.theme=t}catch(e){}</script>"


def boot_script(loc, rel, key):
    """Theme, then language. ?lang always wins; on zh pages (also the x-default) a saved choice or else the browser
    language moves the reader to their language before first paint. Crawlers stay on the URL they asked for, so each
    language's page is indexed as itself. The target is <this dir> + rel (site root) + language prefix + key."""
    auto = ("" if loc != "zh" else
            "if(!(w in P)){var s;try{s=localStorage.getItem('shisei.lang')}catch(e){}w=s in P?s:null;"
            "if(!w&&!/bot|crawl|spider|slurp|preview|facebookexternalhit|embedly|lighthouse|headless/i.test(navigator.userAgent)){"
            "var n=String(navigator.language||'').toLowerCase();w=/^ja/.test(n)?'ja':/^ko/.test(n)?'ko':/^zh/.test(n)?'zh':n?'en':null}}")
    lang = ("<script>(function(){var P=" + json.dumps(PREFIX) + ",L=" + json.dumps(loc) + ",q=new URLSearchParams(location.search),w=q.get('lang');"
            + auto + "if(w in P&&w!==L){q.delete('lang');var r=q.toString();"
            "location.replace(location.pathname.replace(/[^/]*$/,'')+" + json.dumps(rel) + "+P[w]+" + json.dumps(key) + "+(r?'?'+r:'')+location.hash)}})()</script>")
    return THEME + "\n" + lang
