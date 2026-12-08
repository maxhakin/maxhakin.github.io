#!/usr/bin/env python3
"""Build the Legacy dev blog pages from the Markdown posts in _devblog/legacy/.

The site itself stays plain HTML with no build step: this script is run by hand
when a new post is ready, and its output is committed like any other page.

    python3 _tools/build_devblog.py

Add --watch while editing: it rebuilds every time a post is saved, so reloading
the page in the browser shows the change.

It reads the posts listed in _tools/legacy_posts.txt from that folder (YAML-ish front matter, then Markdown),
copies the media the posts use into dev-blog/legacy/media/, and writes:

    dev-blog/index.html                  the dev blog's front page
    dev-blog/legacy/index.html           the Legacy series, newest first
    dev-blog/legacy/<post>/index.html    one page per post
    dev-blog/feed.xml                    an Atom feed of every post

Only the Markdown the posts use is supported: headings, paragraphs, bold, italic,
links, images with an italic caption line directly below, raw <video> blocks
(also captioned by the italic line below), bullet and numbered lists, block
quotes and pipe tables. Folders starting with "_" are not published by GitHub
Pages, so this script stays off the live site.
"""
import html
import re
import shutil
import sys
from datetime import date
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
BLOG = SITE / "dev-blog"
LEGACY = BLOG / "legacy"
GAME_PAGE = SITE / "legacy" / "index.html"
ORIGIN = "https://daxinteractive.com"

# Post slug in the source -> folder under /dev-blog/legacy/.
URL_NAMES = {
    "legacy-devlog-01-idea-and-prototype": "part-1-idea-and-prototype",
    "legacy-devlog-02-vertical-slice": "part-2-vertical-slice",
    "legacy-devlog-03-alpha-plan": "part-3-alpha-plan",
}


def url_name(slug):
    if slug in URL_NAMES:
        return URL_NAMES[slug]
    m = re.fullmatch(r"legacy-devlog-alpha-stage-(\d+)", slug)
    if m:
        return f"alpha-stage-{m.group(1)}"
    return slug.removeprefix("legacy-devlog-")


def post_url(slug):
    return f"/dev-blog/legacy/{url_name(slug)}/"


# ---------------------------------------------------------------- front matter

def parse_post(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(":")
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip() for v in value[1:-1].split(",")]
        elif value.startswith('"') and value.endswith('"'):
            value = value[1:-1]
        meta[key.strip()] = value
    # The page draws its own title, so drop the post's leading "# Title".
    heading = re.compile(r"\s*# .*\n").match(text, m.end())
    body_start = heading.end() if heading else m.end()
    body = text[body_start:]
    meta["path"] = path
    meta["body_start"] = body_start
    meta["series_part"] = int(meta["series_part"])
    meta["date"] = date.fromisoformat(meta["date"])
    meta["body"] = body
    meta["url"] = post_url(meta["slug"])
    meta["words"] = len(re.findall(r"\w+", re.sub(r"<[^>]+>|\([^)]*\)", "", body)))
    return meta


# ---------------------------------------------------------------- media

image_sizes = {}


def media_url(path):
    return "/dev-blog/legacy/" + path


def read_size(path):
    """Width and height of a PNG or JPEG, read from its header (no macOS-only tools,
    so the daily GitHub Action can build too)."""
    data = path.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data):
            while data[i] != 0xFF:
                i += 1
            marker = data[i + 1]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            length = int.from_bytes(data[i + 2:i + 4], "big")
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
            i += 2 + length
    raise ValueError(f"can't read the size of {path}")


def image_size(src_dir, rel):
    if rel not in image_sizes:
        image_sizes[rel] = read_size(src_dir / rel)
    return image_sizes[rel]


# ---------------------------------------------------------------- inline Markdown

def inline(text):
    text = html.escape(text, quote=False)

    def link(m):
        label, href = m.group(1), m.group(2)
        if href.startswith("legacy-devlog-"):
            href = post_url(href)
        elif href.startswith("media/"):
            href = media_url(href)
        return f'<a href="{html.escape(href)}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    return text


def is_caption(block):
    s = block.strip()
    return s.startswith("*") and s.endswith("*") and not s.startswith("**")


def caption_html(block):
    return inline(" ".join(l.strip() for l in block.strip()[1:-1].splitlines()))


# ---------------------------------------------------------------- block Markdown

def render_list(lines, ordered):
    items = []
    marker = r"\d+\.\s+" if ordered else r"[-*]\s+"
    for line in lines:
        if re.match(marker, line):
            items.append(re.sub("^" + marker, "", line))
        else:
            items[-1] += " " + line.strip()
    tag = "ol" if ordered else "ul"
    return f"<{tag}>\n" + "".join(f"\t<li>{inline(i)}</li>\n" for i in items) + f"</{tag}>"


def render_table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    head, body = rows[0], rows[2:]
    out = ['<div class="table-wrap"><table>', "<thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in head]
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def render_block(block):
    lines = block.splitlines()
    first = lines[0]
    if first.startswith("### "):
        return f"<h3>{inline(first[4:])}</h3>"
    if first.startswith("## "):
        title = first[3:]
        anchor = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        return f'<h2 id="{anchor}">{inline(title)}</h2>'
    if first.startswith(">"):
        return "<blockquote>" + inline(" ".join(l.lstrip("> ").strip() for l in lines)) + "</blockquote>"
    if first.startswith("|"):
        return render_table(lines)
    if re.match(r"[-*]\s", first):
        return render_list(lines, ordered=False)
    if re.match(r"\d+\.\s", first):
        return render_list(lines, ordered=True)
    # A paragraph that runs straight into a list with no blank line between.
    for i, line in enumerate(lines):
        if i and re.match(r"[-*]\s", line):
            return render_block("\n".join(lines[:i])) + "\n" + render_list(lines[i:], ordered=False)
    return "<p>" + inline(" ".join(l.strip() for l in lines)) + "</p>"


def split_units(body):
    """The post's blocks in page order, as (start, end) offsets into body.

    An image or video and the italic caption below it make one unit, so editing
    a figure on the page edits both together."""
    chunks = []
    for m in re.finditer(r"(?:(?!\n[ \t]*\n).)+", body, re.S):
        a, b = m.start(), m.end()
        while a < b and body[a].isspace():
            a += 1
        while b > a and body[b - 1].isspace():
            b -= 1
        if a < b:
            chunks.append([a, b])
    units = []
    for a, b in chunks:
        if units:
            prev = body[units[-1][0]:units[-1][1]]
            if (prev.startswith("<video") and "\n" not in prev[prev.index("</video>"):].strip()
                    and is_caption(body[a:b]) and not units[-1][2]):
                units[-1][1], units[-1][2] = b, True
                continue
            if prev.startswith("![") and "\n" not in prev and is_caption(body[a:b]) and not units[-1][2]:
                units[-1][1], units[-1][2] = b, True
                continue
        units.append([a, b, False])
    return [(a, b) for a, b, _ in units]


def tag_blocks(fragment, index):
    """Mark the top-level elements a unit renders as, for the local editor."""
    return re.sub(r"^<(p|ul|ol|h2|h3|blockquote|div|figure)\b", rf'<\1 data-b="{index}"', fragment, flags=re.M)


def render_unit(unit, src_dir, used_media, first_image):
    if unit.startswith("!["):
        line, _, rest = unit.partition("\n")
        alt, rel = re.fullmatch(r"!\[([^\]]*)\]\(([^)\s]+)\)", line.strip()).groups()
        caption = caption_html(rest) if rest.strip() else None
        used_media.add(rel)
        w, h = image_size(src_dir, rel)
        cls = ' class="natural"' if w < 760 else ""
        loading = "" if first_image else ' loading="lazy"'
        fig = [f"<figure{cls}>",
               f'\t<img src="{media_url(rel)}" width="{w}" height="{h}" alt="{html.escape(alt)}"{loading}>']
        if caption:
            fig.append(f"\t<figcaption>{caption}</figcaption>")
        fig.append("</figure>")
        return "\n".join(fig)
    if unit.startswith("<video"):
        video, _, rest = unit.partition("</video>")
        caption = caption_html(rest) if rest.strip() else None
        for rel in re.findall(r'(?:poster|src)="(media/[^"]+)"', video):
            used_media.add(rel)
        poster = re.search(r'poster="(media/[^"]+)"', video).group(1)
        src = re.search(r'src="(media/[^"]+)"', video).group(1)
        w, h = image_size(src_dir, poster)
        fig = ['<figure class="video">',
               f'\t<video controls muted playsinline preload="metadata" width="{w}" height="{h}" '
               f'poster="{media_url(poster)}">',
               f'\t\t<source src="{media_url(src)}" type="video/mp4">',
               "\t</video>"]
        if caption:
            fig.append(f"\t<figcaption>{caption}</figcaption>")
        fig.append("</figure>")
        return "\n".join(fig)
    for rel in re.findall(r"\]\((media/[^)\s]+)\)", unit):
        used_media.add(rel)
    return render_block(unit)


def render_body(body, src_dir, used_media):
    out = []
    first_image = True
    for i, (a, b) in enumerate(split_units(body)):
        unit = body[a:b]
        out.append(tag_blocks(render_unit(unit, src_dir, used_media, first_image), i))
        if unit.startswith("!["):
            first_image = False
    return "\n\n".join(out)


# ---------------------------------------------------------------- page shell

def nice_date(d):
    return f"{d.day} {d.strftime('%B %Y')}"


def page(title, description, body, canonical, image=None, kind="website", extra_head=""):
    og_image = f'\n\t<meta property="og:image" content="{ORIGIN}{image}">' if image else ""
    return f"""<!doctype html>
<html lang="en-GB">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<title>{html.escape(title)}</title>
	<link rel="icon" href="/favicon.ico" sizes="48x48">
	<link rel="icon" href="/favicon.svg" type="image/svg+xml">
	<link rel="apple-touch-icon" href="/apple-touch-icon.png">
	<meta name="description" content="{html.escape(description)}">
	<link rel="canonical" href="{ORIGIN}{canonical}">
	<meta property="og:type" content="{kind}">
	<meta property="og:title" content="{html.escape(title)}">
	<meta property="og:description" content="{html.escape(description)}">
	<meta property="og:url" content="{ORIGIN}{canonical}">{og_image}
	<meta name="twitter:card" content="summary_large_image">
	<link rel="alternate" type="application/atom+xml" title="DAX Interactive dev blog" href="/dev-blog/feed.xml">
	<link rel="stylesheet" href="/style.css">
	<link rel="stylesheet" href="/dev-blog/dev-blog.css">{extra_head}
</head>
<body class="devblog">
	<header>
		<a class="name" href="/">DAX Interactive</a>
		<nav>
			<a href="/dev-blog/">Dev blog</a>
			<a href="/dev-blog/legacy/">Legacy</a>
			<a href="/dev-blog/feed.xml">Feed</a>
		</nav>
	</header>
	<main>
{body}
	</main>
	<footer>© {date.today().year} DAX Interactive · <a href="/">Home</a> · <a href="/dev-blog/feed.xml">Subscribe to the feed</a></footer>
</body>
</html>
"""


def indent(text, tabs):
    pad = "\t" * tabs
    return "\n".join(pad + l if l.strip() else l for l in text.splitlines())


def reading_time(words):
    return f"{max(1, round(words / 230))} min read"


def post_card(p, heading="h3"):
    w, h = image_sizes[p["cover_image"]]
    return f"""<a class="post-card" href="{p['url']}">
	<img src="{media_url(p['cover_image'])}" width="{w}" height="{h}" alt="" loading="lazy">
	<div>
		<p class="meta">Part {p['series_part']} · {nice_date(p['date'])} · {reading_time(p['words'])}</p>
		<{heading}>{inline(p['title'])}</{heading}>
		<p>{inline(p['summary'])}</p>
	</div>
</a>"""


ABOUT = """<aside class="about-dev">
	<h2>About the developer</h2>
	<p>Legacy is being made by Max Hakin at DAX Interactive, an independent studio that also makes games and apps for iPhone. Max designs and builds it end to end: the rules, the C# simulation, the Godot client, the interface and the tools that test it.</p>
	<p>The game is built in Godot 4 with C#, around a deterministic rules library that is kept apart from the engine. These posts follow it from the first prototype towards an alpha and, later, a release on Steam.</p>
</aside>"""


def write_post(p, prev, nxt, src_dir, used_media):
    used_media.add(p["cover_image"])
    image_size(src_dir, p["cover_image"])
    body = render_body(p["body"], src_dir, used_media)
    tags = "".join(f"<li>{html.escape(t)}</li>" for t in p["tags"] if t not in ("legacy", "devlog"))
    pager = ['<nav class="pager" aria-label="More posts in this series">']
    pager.append(f'\t<a class="prev" href="{prev["url"]}"><span>Previous</span>{inline(prev["title"])}</a>'
                 if prev else "\t<span></span>")
    pager.append(f'\t<a class="next" href="{nxt["url"]}"><span>Next</span>{inline(nxt["title"])}</a>'
                 if nxt else '\t<a class="next" href="/dev-blog/legacy/"><span>Up to date</span>'
                             "Back to all Legacy posts</a>")
    pager.append("</nav>")
    content = f"""<article class="post">
	<p class="crumbs"><a href="/dev-blog/">Dev blog</a> / <a href="/dev-blog/legacy/">Legacy</a></p>
	<h1 data-title>{inline(p['title'])}</h1>
	<p class="meta">{nice_date(p['date'])} · {html.escape(p['author'])} · Part {p['series_part']} of the Legacy dev blog · {reading_time(p['words'])}</p>
	<ul class="tags">{tags}</ul>

{indent(body, 1)}
</article>

{chr(10).join(pager)}

{ABOUT}"""
    out = LEGACY / url_name(p["slug"]) / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(f"{p['title']} | DAX Interactive", p["summary"], indent(content, 2), p["url"],
                        image=media_url(p["cover_image"]), kind="article",
                        extra_head=f'\n\t<meta property="article:published_time" content="{p["date"].isoformat()}">'),
                   encoding="utf-8")


def write_legacy_index(posts):
    newest = sorted(posts, key=lambda p: (p["date"], p["series_part"]), reverse=True)
    cards = "\n".join(post_card(p) for p in newest)
    content = f"""<p class="crumbs"><a href="/dev-blog/">Dev blog</a> / Legacy</p>
<h1>Legacy dev blog</h1>
<p class="lead">Progress reports from Legacy, a turn-based 4X strategy game on a spherical hex planet, where the land decides the war and how you play decides who your civilisation becomes.</p>

<div class="facts">
	<div><span>Status</span>In development, on the road to alpha</div>
	<div><span>Platforms</span>Windows &amp; Mac, Steam planned</div>
	<div><span>Built with</span>Godot 4 and C#</div>
</div>

<p>Each post covers one finished stage of the work: what got built, what playtesting showed, and what I learned. They read best in order, starting with <a href="{posts[0]['url']}">part 1</a>. For an overview of the game itself, see the <a href="/legacy/">Legacy page</a>.</p>

<h2>All posts</h2>
<div class="posts">
{indent(cards, 1)}
</div>

{ABOUT}"""
    (LEGACY / "index.html").write_text(
        page("Legacy dev blog | DAX Interactive",
             "Development updates for Legacy, a turn-based 4X strategy game on a spherical hex planet, "
             "in development for Windows and Mac.",
             indent(content, 2), "/dev-blog/legacy/", image=media_url(newest[0]["cover_image"])),
        encoding="utf-8")


def write_blog_index(posts):
    newest = sorted(posts, key=lambda p: (p["date"], p["series_part"]), reverse=True)
    latest = newest[0]
    w, h = image_sizes[posts[0]["cover_image"]]
    content = f"""<h1>Dev blog</h1>
<p class="lead">Notes from inside the studio: how the games we're making are coming along, the decisions behind them and what we learn along the way. Written for players, fellow developers and anyone curious about how a game gets made.</p>

<h2>Projects</h2>
<a class="project" href="/dev-blog/legacy/">
	<img src="{media_url(posts[0]['cover_image'])}" width="{w}" height="{h}" alt="">
	<div>
		<ul class="chips"><li class="dev">In development</li><li>Windows &amp; Mac</li></ul>
		<h3>Legacy</h3>
		<p>A turn-based 4X on a spherical hex planet, with tactical terrain, an identity that grows out of how you play, and a dynasty that rules across the ages.</p>
		<p class="meta">{len(posts)} posts · latest {nice_date(latest['date'])}</p>
	</div>
</a>

<h2>Latest posts</h2>
<div class="posts">
{indent(chr(10).join(post_card(p) for p in newest[:6]), 1)}
</div>"""
    (BLOG / "index.html").write_text(
        page("Dev blog | DAX Interactive",
             "Development updates from DAX Interactive on the games in progress, starting with Legacy, "
             "a turn-based 4X strategy game.",
             indent(content, 2), "/dev-blog/", image=media_url(posts[0]["cover_image"])),
        encoding="utf-8")


def write_feed(posts):
    newest = sorted(posts, key=lambda p: (p["date"], p["series_part"]), reverse=True)
    entries = []
    for p in newest:
        entries.append(f"""	<entry>
		<title>{html.escape(p['title'])}</title>
		<link href="{ORIGIN}{p['url']}"/>
		<id>{ORIGIN}{p['url']}</id>
		<updated>{p['date'].isoformat()}T12:00:00Z</updated>
		<author><name>{html.escape(p['author'])}</name></author>
		<summary>{html.escape(p['summary'])}</summary>
	</entry>""")
    feed = f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
	<title>DAX Interactive dev blog</title>
	<subtitle>Development updates on the games in progress.</subtitle>
	<link href="{ORIGIN}/dev-blog/feed.xml" rel="self"/>
	<link href="{ORIGIN}/dev-blog/"/>
	<id>{ORIGIN}/dev-blog/</id>
	<updated>{newest[0]['date'].isoformat()}T12:00:00Z</updated>
{chr(10).join(entries)}
</feed>
"""
    (BLOG / "feed.xml").write_text(feed, encoding="utf-8")


def write_game_page_list(posts):
    """The list of posts on the game's own page, /legacy/, between its two marker comments."""
    page_path = GAME_PAGE
    text = page_path.read_text(encoding="utf-8")
    start, end = "<!-- devblog posts: start -->", "<!-- devblog posts: end -->"
    a, b = text.index(start) + len(start), text.index(end)
    indent_ = text[text.rindex("\n", 0, b) + 1:b]
    items = []
    for p in posts:
        label = re.sub(r"^Legacy(, part \d+)?: ", f"Part {p['series_part']}: ", p["title"])
        items.append(f'{indent_}\t<li><a href="{p["url"]}">{html.escape(label)}</a></li>')
    page_path.write_text(text[:a] + "\n" + "\n".join(items) + "\n" + indent_ + text[b:], encoding="utf-8")


def published_files(src_dir):
    """The posts listed in legacy_posts.txt; any other post in src_dir is a draft."""
    listed = Path(__file__).with_name("legacy_posts.txt").read_text(encoding="utf-8").splitlines()
    return [src_dir / name.strip() for name in listed if name.strip() and not name.startswith("#")]


def build(src_dir):
    # A post dated after today is scheduled: it's left out until its day comes, when
    # the daily GitHub Action (.github/workflows/devblog-daily.yml) rebuilds and publishes it.
    listed = [parse_post(f) for f in published_files(src_dir)]
    posts = sorted((p for p in listed if p["date"] <= date.today()), key=lambda p: p["series_part"])
    for p in sorted((p for p in listed if p["date"] > date.today()), key=lambda p: p["date"]):
        print(f"scheduled for {p['date']}: {p['title']}")
        shutil.rmtree(LEGACY / url_name(p["slug"]), ignore_errors=True)  # in case it was built early
    used_media = set()
    for i, p in enumerate(posts):
        write_post(p, posts[i - 1] if i else None, posts[i + 1] if i + 1 < len(posts) else None,
                   src_dir, used_media)
    write_legacy_index(posts)
    write_blog_index(posts)
    write_feed(posts)
    write_game_page_list(posts)
    for rel in sorted(used_media):
        src, dest = src_dir / rel, LEGACY / rel
        if dest.exists() and dest.stat().st_size == src.stat().st_size \
                and dest.stat().st_mtime >= src.stat().st_mtime:
            continue  # already copied and unchanged
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
    # The media folder is generated too: drop what no published post uses any more,
    # so a scheduled post's pictures don't go up before the post does.
    for f in sorted((LEGACY / "media").rglob("*")):
        if f.is_file() and f.relative_to(LEGACY).as_posix() not in used_media:
            f.unlink()
    for d in sorted((LEGACY / "media").glob("*/"), reverse=True):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    print(f"{len(posts)} posts, {len(used_media)} media files")


def build_preview(src_dir, root):
    """For the local editor only: build every listed post, scheduled ones included,
    into root (outside the published site), leaving the real pages alone. Media isn't
    copied; the editor serves it straight from src_dir."""
    global BLOG, LEGACY, GAME_PAGE
    shutil.rmtree(root, ignore_errors=True)
    (root / "legacy").mkdir(parents=True)
    shutil.copy2(GAME_PAGE, root / "legacy" / "index.html")
    saved = BLOG, LEGACY, GAME_PAGE
    BLOG, LEGACY, GAME_PAGE = root / "dev-blog", root / "dev-blog" / "legacy", root / "legacy" / "index.html"
    try:
        posts = sorted((parse_post(f) for f in published_files(src_dir)), key=lambda p: p["series_part"])
        used_media = set()
        for i, p in enumerate(posts):
            write_post(p, posts[i - 1] if i else None, posts[i + 1] if i + 1 < len(posts) else None,
                       src_dir, used_media)
        write_legacy_index(posts)
        write_blog_index(posts)
        write_feed(posts)
        write_game_page_list(posts)
    finally:
        BLOG, LEGACY, GAME_PAGE = saved
    return posts


def watch(src_dir):
    """Rebuild whenever a post is saved, so a browser reload shows the change."""
    import time
    print(f"Watching {src_dir} for changes to the posts. Press Ctrl+C to stop.")

    def stamp():
        return {f: f.stat().st_mtime for f in published_files(src_dir)}

    last = None
    while True:
        now = stamp()
        if now != last:
            last = now
            try:
                build(src_dir)
                print(time.strftime("%H:%M:%S"), "rebuilt; reload the page to see it")
            except Exception as e:  # a half-finished edit shouldn't stop the watcher
                print(time.strftime("%H:%M:%S"), "could not build:", e)
        time.sleep(1)


def main():
    args = [a for a in sys.argv[1:] if a != "--watch"]
    src_dir = Path(args[0] if args else str(Path(__file__).resolve().parent.parent / "_devblog" / "legacy")).expanduser()
    if "--watch" in sys.argv:
        try:
            watch(src_dir)
        except KeyboardInterrupt:
            pass
    else:
        build(src_dir)


if __name__ == "__main__":
    main()
