"""Builds the site's generated pages.

    python _src/build.py

Reads the app's own data (data/raptordash.json, exported from the app repo by
`flutter test tool/site_export_test.dart`) and the words in content/, and
writes plain HTML next to the hand-kept page (/pc/):

    /index.html                   the studio's home, English (the default)
    /tr/index.html                the studio's home, Turkish
    /raptordash/index.html        English
    /tr/raptordash/index.html     Turkish
    /privacy/index.html           English (the address the Play listing points at)
    /tr/privacy/index.html        Turkish
    /terms/index.html             the terms of use, English (goes into Play's trader declaration)
    /tr/terms/index.html          Turkish
    /raptordash/guide/index.html      the written guide, English
    /tr/raptordash/guide/index.html   Turkish
    /raptordash/games/<slug>/index.html      a page a game, English (content/games.py)
    /tr/raptordash/games/<slug>/index.html   Turkish
    /sitemap.xml, /robots.txt     every page above, for the search engines

The recordings on the page are assets/clips/<game>-<clip>.mp4 with a poster
beside each. Every game needs the two in the hero; of the rest a game brings
what it has (DiRT's box has no knobs), and the page leaves out a chip the
picked game has no clip for. A chip no game has a clip for stops the build.

Folders that start with an underscore are not published by GitHub Pages, so
this folder stays out of the site.
"""
import hashlib
import json
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))

from content.raptordash import PACK_BIG, PACK_SMALL, PACKS, PAGE, PRO_PRICE, REEL_GAMES  # noqa: E402
from content.privacy import PRIVACY, UPDATED  # noqa: E402
from content.terms import TERMS, UPDATED as TERMS_UPDATED  # noqa: E402
from content.guide import GUIDE, VIDEO  # noqa: E402
from content.games import GAME_PAGES, GAME_WORDS  # noqa: E402

# The app's page on Google Play (live since 21 December 2026).
PLAY = "https://play.google.com/store/apps/details?id=com.icszstudios.raptordash"
from content.studio import MAIL, REEL, STUDIO, WORKS, YOUTUBE  # noqa: E402

LANGS = ["en", "tr"]

# The app's console chip goes by family; on a console the phone reads these
# titles and no others (the app's console mode, 2026-11-17).
CONSOLE_GAMES = {"assettocorsa", "forza5"}
CONSOLE_FAMILIES = {"f1"}

# The hero plays these two side by side: the tablet's dashboard, the phone's wheel.
HERO_CLIPS = ["dash", "pad"]


def prefix(lang):
    return "" if lang == "en" else f"/{lang}"


def fill(node, **kw):
    """Formats every string in a nested content tree."""
    if isinstance(node, str):
        return node.format(**kw) if "{" in node else node
    if isinstance(node, dict):
        return {k: fill(v, **kw) for k, v in node.items()}
    if isinstance(node, (list, tuple)):
        return type(node)(fill(v, **kw) for v in node)
    return node


def stamp(*names):
    """A short hash of the named assets, so a new build is fetched afresh."""
    h = hashlib.sha1()
    for n in names:
        h.update((ROOT / "assets" / n).read_bytes())
    return h.hexdigest()[:8]


def clips_stamp():
    """Changes when any recording does: a clip is cut again under the same name,
    and a browser would go on playing the copy it kept."""
    h = hashlib.sha1()
    for p in sorted((ROOT / "assets" / "clips").iterdir()):
        h.update(f"{p.name}:{p.stat().st_size}:{int(p.stat().st_mtime)}".encode())
    return h.hexdigest()[:8]


def clips_of(game):
    """The clips a game has, by the files in assets/clips (a film and its poster)."""
    folder = ROOT / "assets" / "clips"
    return sorted(p.stem[len(game) + 1:] for p in folder.glob(f"{game}-*.mp4") if p.with_suffix(".jpg").exists())


def check_clips(reel):
    roles = PAGE["en"]["roles"]["items"]
    # a job filmed in one game (head tracking) shows that game's clips whatever is picked
    fixed = [(r["game"], c) for r in roles if r.get("game") for c, _ in r.get("chips", [])]
    free = [r for r in roles if r.get("chips") and not r.get("game")]
    wanted = [c for r in free for c, _ in r["chips"]]
    has = {g["id"]: g["clips"] for g in reel}
    problems = [f"{g['id']} lacks {c}" for g in reel for c in HERO_CLIPS if c not in g["clips"]]
    problems += [f"no game has {c}" for c in wanted if not any(c in g["clips"] for g in reel)]
    problems += [f"{g} lacks {c}" for g, c in fixed if c not in has.get(g, [])]
    # the page opens on the first game with each job's first chip pressed
    problems += [f"{reel[0]['id']} (first) lacks {r['chips'][0][0]}" for r in free if r["chips"][0][0] not in reel[0]["clips"]]
    if problems:
        sys.exit("recordings: " + "; ".join(problems))


def money(x, lang):
    """A price in US dollars the way each language writes it."""
    if x == 0:
        return "$0" if lang == "en" else "0 $"
    return f"${x:.2f}" if lang == "en" else f"{x:.2f} $".replace(".", ",")


def packs_of(games, lang):
    """The game packs, dearest first, in the page's order of games: one a family, the free
    family apart. Each carries its games, for the chips beside its name."""
    families = {}
    for g in games:
        families.setdefault(g["family"], []).append(g)
    paid = {f: gs for f, gs in families.items() if not any(g["free"] for g in gs)}
    problems = [f"{f} has no price" for f in paid if f not in PACKS]
    problems += [f"{f} is priced but is not a family of the app's" for f in PACKS if f not in paid]
    if problems:
        sys.exit("packs: " + "; ".join(problems))
    groups = []
    for price in (PACK_BIG, PACK_SMALL):
        rows = [{"name": (PACKS[f][1] or {}).get(lang) or gs[0]["name"], "games": gs}
                for f, gs in paid.items() if PACKS[f][0] == price]
        groups.append({"price": money(price, lang), "packs": rows})
    return groups


def main():
    data = json.loads((SRC / "data" / "raptordash.json").read_text(encoding="utf-8"))
    games = data["games"]
    for g in games:
        g["caps"]["console"] = g["id"] in CONSOLE_GAMES or g["family"] in CONSOLE_FAMILIES
    reel = [{**g, "clips": clips_of(g["id"])} for g in REEL_GAMES]
    check_clips(reel)

    env = Environment(loader=FileSystemLoader(SRC / "templates"), undefined=StrictUndefined,
                      trim_blocks=True, lstrip_blocks=True, autoescape=True)
    tpl = env.get_template("raptordash.html")
    v = stamp("site.css", "site.js", "studio.js")
    cv = clips_stamp()
    studio(env, v, cv, len(games))
    legal(env, v, "privacy", PRIVACY, UPDATED)
    legal(env, v, "terms", TERMS, TERMS_UPDATED)
    guide(env, v)
    slugs = {i: p["slug"] for p in GAME_PAGES for i in p["ids"]}
    game_pages(env, v, cv, data)
    sitemap()
    for lang in LANGS:
        packs_sum = sum(price for price, _ in PACKS.values())
        t = fill(PAGE[lang], n_games=len(games), shown="{shown}", total="{total}", price="{price}",
                 free=money(0, lang), small=money(PACK_SMALL, lang), big=money(PACK_BIG, lang),
                 pro=money(PRO_PRICE, lang), packs_sum=money(packs_sum, lang))
        html = tpl.render(t=t, video=VIDEO, play=PLAY, lang=lang, langs=LANGS, names={l: PAGE[l]["lang_name"] for l in LANGS},
                          prefix=prefix, path="/raptordash/", games=games, reel=reel, v=v, cv=cv, packs=packs_of(games, lang),
                          n_games=len(games), slugs=slugs)
        out = ROOT / prefix(lang).lstrip("/") / "raptordash" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8", newline="\n")
        print(f"{out.relative_to(ROOT)}  {len(html) // 1024} KB")


def studio(env, v, cv, n_games):
    """The studio's home: one part of the page a project, from content/studio.py."""
    clips, img = ROOT / "assets" / "clips", ROOT / "assets" / "img"
    films = [REEL["wide"], REEL["small"]] + [c for w in WORKS for c in w.get("clips", ())]
    missing = [f for f in films if not ((clips / f"{f}.mp4").exists() and (clips / f"{f}.jpg").exists())]
    missing += [s for w in WORKS for s in w.get("stills", ()) if not (img / f"{s}.jpg").exists()]
    if missing:
        sys.exit("studio: nothing to show for " + ", ".join(missing))
    tpl = env.get_template("studio.html")
    for lang in LANGS:
        def said(x):
            return x[lang] if isinstance(x, dict) else x
        works = [{**w, "name": said(w["name"]), "say": said(w["say"]),
                  "facts": [(k, val.format(n_games=n_games)) for k, val in w["facts"][lang]]} for w in WORKS]
        html = tpl.render(t=STUDIO[lang], lang=lang, langs=LANGS, names={l: STUDIO[l]["lang_name"] for l in LANGS},
                          prefix=prefix, works=works, reel=REEL, youtube=YOUTUBE, mail=MAIL, v=v, cv=cv)
        out = ROOT / prefix(lang).lstrip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8", newline="\n")
        print(f"{out.relative_to(ROOT)}  {len(html) // 1024} KB")


def legal(env, v, page, words, updated):
    """A legal page (privacy, terms): the words of its content file, one part after another."""
    tpl = env.get_template("privacy.html")
    for lang in LANGS:
        here = {"{privacy}": f"{prefix(lang)}/privacy/"}

        def put(p):
            if isinstance(p, list):
                return [put(x) for x in p]
            for k, to in here.items():
                p = p.replace(k, to)
            return p

        t = {**words[lang], "updated": words[lang]["updated"].format(date=updated[lang])}
        t["parts"] = [(i, h, [(q, [put(p) for p in ps]) for q, ps in qs]) for i, h, qs in t["parts"]]
        html = tpl.render(t=t, lang=lang, langs=LANGS, names={l: words[l]["lang_name"] for l in LANGS},
                          prefix=prefix, youtube=YOUTUBE, mail=MAIL, v=v, page=page)
        out = ROOT / prefix(lang).lstrip("/") / page / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8", newline="\n")
        print(f"{out.relative_to(ROOT)}  {len(html) // 1024} KB")


def jpeg_size(path):
    """(width, height) of a JPEG, read from its frame header."""
    b = path.read_bytes()
    i = 2
    while i < len(b):
        if b[i] != 0xFF:
            i += 1
            continue
        m = b[i + 1]
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
        i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    raise ValueError(f"no size in {path}")


def guide(env, v):
    """The written guide: content/guide.py's steps, each with its pictures."""
    tpl = env.get_template("guide.html")
    pictures = {}
    for lang in LANGS:
        for _, _, steps in GUIDE[lang]["parts"]:
            for step in steps:
                for src, _ in step.get("img", []):
                    url = src if src.startswith("/") else f"/assets/img/guide/{src}.jpg"
                    w, h = jpeg_size(ROOT / url.lstrip("/"))
                    # shown no wider than the text column, and never larger than taken
                    pictures[src] = {"url": url, "w": w, "h": h}
    for lang in LANGS:
        html = tpl.render(t=GUIDE[lang], lang=lang, langs=LANGS, names={l: GUIDE[l]["lang_name"] for l in LANGS},
                          prefix=prefix, youtube=YOUTUBE, mail=MAIL, v=v, pictures=pictures, video=VIDEO)
        out = ROOT / prefix(lang).lstrip("/") / "raptordash" / "guide" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8", newline="\n")
        print(f"{out.relative_to(ROOT)}  {len(html) // 1024} KB")


def game_pages(env, v, cv, data):
    """A page a game, for whoever looks for their game and not for RaptorDash."""
    tpl = env.get_template("game.html")
    games = {g["id"]: g for g in data["games"]}
    listed = [i for p in GAME_PAGES for i in p["ids"]]
    problems = [f"{i} has no page" for i in games if i not in listed]
    problems += [f"{i} is not a game of the app's" for i in listed if i not in games]
    problems += [f"{i} is on two pages" for i in set(listed) if listed.count(i) > 1]
    problems += [f"{p['clips']}-dash is missing" for p in GAME_PAGES if p["clips"] and "dash" not in clips_of(p["clips"])]
    if problems:
        sys.exit("game pages: " + "; ".join(problems))

    for lang in LANGS:
        w = GAME_WORDS[lang]
        t = fill(PAGE[lang], n_games=len(games), shown="{shown}", total="{total}", price="{price}",
                 free="", small="", big="", pro="", packs_sum="")
        cards = [{"slug": p["slug"], "name": p.get("name") or games[p["ids"][0]]["name"]} for p in GAME_PAGES]
        for p, card in zip(GAME_PAGES, cards):
            gs = [games[i] for i in p["ids"]]
            flight = "_flight" if gs[0]["flight"] else ""
            caps = []
            for k, say in w["caps"].items():
                has = [g for g in gs if g["caps"].get(k)]
                if has:
                    # said of the page's games together only where it is true of them all
                    caps.append(say if len(has) == len(gs) else
                                w["only"].format(what=say, games=", ".join(g["name"] for g in has)))
            boxed = next((g for g in gs if g["box"]), None)
            tabs = []
            if boxed:
                for tab in data["boxes"][boxed["box"]]["tabs"]:
                    tabs.append({"label": tab["label"][lang], "knobs": [k["label"][lang] for k in tab["knobs"]],
                                 "groups": [(g["label"][lang], [a["label"][lang] for a in g["actions"]]) for g in tab["groups"]]})
            pack = PACKS.get(gs[0]["family"])
            g = {"title": w["title" + flight].format(short=p["short"]), "h1": w["h1" + flight].format(short=p["short"]),
                 "say": p["say"][lang], "setup": p["setup"][lang], "covers": w["covers"].format(name=card["name"]),
                 "clips": p["clips"], "accent": gs[0]["accent"], "caps": caps, "box": tabs,
                 "box_say": p.get("box_say", {}).get(lang),
                 "box_for": w["box_for"].format(name=boxed["name"]) if boxed and len(gs) > 1 else "",
                 "price": w["price_free"] if gs[0]["free"] else
                 w["price_paid"].format(pack=money(pack[0], lang), pro=money(PRO_PRICE, lang)),
                 "all": w["all"].format(n_games=len(games))}
            path = f"/raptordash/games/{p['slug']}/"
            html = tpl.render(t=t, w=w, g=g, lang=lang, langs=LANGS, names={l: GAME_WORDS[l]["lang_name"] for l in LANGS},
                              prefix=prefix, path=path, play=PLAY, v=v, cv=cv, others=[c for c in cards if c is not card])
            out = ROOT / (prefix(lang) + path).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(html, encoding="utf-8", newline="\n")
        print(f"{prefix(lang)}/raptordash/games/  {len(GAME_PAGES)} pages")


def sitemap():
    """Every page in both languages, each naming the other, and where to find the list."""
    paths = ["/", "/raptordash/", "/raptordash/guide/"] + [f"/raptordash/games/{p['slug']}/" for p in GAME_PAGES]
    paths += ["/privacy/", "/terms/"]
    site = "https://icszstudios.com"
    rows = []
    for path in paths:
        alt = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{site}{prefix(l)}{path}"/>' for l in LANGS)
        rows += [f"<url><loc>{site}{prefix(l)}{path}</loc>{alt}</url>" for l in LANGS]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n", encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {site}/sitemap.xml\n", encoding="utf-8", newline="\n")
    print(f"sitemap.xml  {len(rows)} addresses")


if __name__ == "__main__":
    main()
