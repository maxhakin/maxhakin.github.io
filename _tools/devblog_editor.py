#!/usr/bin/env python3
"""Edit the dev blog posts on the page itself, on this computer only.

    python3 _tools/devblog_editor.py

then open http://localhost:8767/dev-blog/legacy/ and pick a post.

What it adds, here only (the live site never gets any of it):

- Every listed post is shown, scheduled ones included, built into _tools/.preview/
  rather than the real pages, so nothing scheduled can be committed by accident.
- Tags on the post lists and on each post: "Scheduled" with its release day, and
  "Edited" or "Not edited". A post becomes Edited the first time you save a change to
  it here; the button under a post's title marks it either way. The marks are kept in
  _devblog/legacy/edited.json.
- "Edit text" mode: click a paragraph, heading, list, quote or picture caption to edit
  its Markdown, or the title to rename the post. Hover over a block for buttons to move
  it up or down, add a new block below it (text, heading, list, quote or picture) or
  delete it. A new picture can be one already in media/ or a PNG or JPEG uploaded from
  this computer, which is saved into the post's own media folder.

Every change is written into the post's .md file in _devblog/legacy/, then both the
real pages (published posts only) and the preview are rebuilt and the page reloads.
It listens on 127.0.0.1 only.
"""
import functools
import hashlib
import http.server
import json
import mimetypes
import re
import sys
import threading
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_devblog as blog  # noqa: E402

PORT = 8767
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else str(blog.SITE / "_devblog" / "legacy")).expanduser()
PREVIEW = Path(__file__).resolve().parent / ".preview"
EDITED = SRC / "edited.json"
LOCK = threading.Lock()


def rebuild():
    blog.build(SRC)
    blog.build_preview(SRC, PREVIEW)


def find_post(name):
    for f in blog.published_files(SRC):
        p = blog.parse_post(f)
        if blog.url_name(p["slug"]) == name:
            return p
    raise LookupError(f"no post called {name}")


def version(post):
    return hashlib.sha1(post["path"].read_bytes()).hexdigest()


def units(post):
    """The post's blocks as (start, end) offsets into the whole file."""
    return [(post["body_start"] + a, post["body_start"] + b) for a, b in blog.split_units(post["body"])]


# ---------------------------------------------------------------- edited marks

def edited_marks():
    try:
        return json.loads(EDITED.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


def mark_edited(post, on=True):
    marks = edited_marks()
    if on:
        marks.setdefault(post["path"].name, date.today().isoformat())
    else:
        marks.pop(post["path"].name, None)
    EDITED.write_text(json.dumps(dict(sorted(marks.items())), indent=2) + "\n", encoding="utf-8")


def status(name=None):
    marks = edited_marks()
    posts = {}
    for f in blog.published_files(SRC):
        p = blog.parse_post(f)
        edited = marks.get(f.name)
        posts[blog.url_name(p["slug"])] = {
            "file": f.name,
            "scheduled": blog.nice_date(p["date"]) if p["date"] > date.today() else None,
            "edited": blog.nice_date(date.fromisoformat(edited)) if edited else None,
        }
    out = {"posts": posts}
    if name:
        out["version"] = version(find_post(name))
    return out


# ---------------------------------------------------------------- changes to a post

def read_block(name, index):
    post = find_post(name)
    if index == "title":
        return post["title"]
    a, b = units(post)[int(index)]
    return post["path"].read_text(encoding="utf-8")[a:b]


def write_block(name, index, old, new):
    post = find_post(name)
    path = post["path"]
    text = path.read_text(encoding="utf-8")
    new = new.replace("\r\n", "\n").strip()
    if index == "title":
        if post["title"] != old:
            raise ValueError("The title changed in the file since you opened it. Reload and try again.")
        if not new or "\n" in new:
            raise ValueError("The title must be one line.")
        quoted = new.replace('"', '\\"')
        text = re.sub(r'^title: .*$', lambda m: f'title: "{quoted}"', text, count=1, flags=re.M)
        text = re.sub(r"^# .*$", lambda m: f"# {new}", text, count=1, flags=re.M)
    else:
        a, b = units(post)[int(index)]
        if text[a:b] != old:
            raise ValueError("This part of the post changed in the file since you opened it. Reload and try again.")
        if new:
            text = text[:a] + new + text[b:]
        else:  # deleting a block also removes the blank line after it
            text = text[:a] + text[b:].lstrip("\n")
    path.write_text(text.rstrip("\n") + "\n", encoding="utf-8")
    mark_edited(post)


def apply_op(name, op, ver, b, text=None, direction=0):
    """Move, add or delete a whole block. Returns the block's index afterwards."""
    post = find_post(name)
    path = post["path"]
    src = path.read_text(encoding="utf-8")
    if version(post) != ver:
        raise ValueError("The post changed in the file since this page loaded. Reload and try again.")
    spans = units(post)
    if op == "move":
        j = b + direction
        if not (0 <= b < len(spans) and 0 <= j < len(spans)):
            raise ValueError("That block can't move any further.")
        (a1, b1), (a2, b2) = spans[min(b, j)], spans[max(b, j)]
        src = src[:a1] + src[a2:b2] + src[b1:a2] + src[a1:b1] + src[b2:]
        result = j
    elif op == "insert":
        text = (text or "").replace("\r\n", "\n").strip()
        if not text:
            raise ValueError("There's nothing to add yet.")
        if not spans:
            src, result = src.rstrip("\n") + "\n\n" + text, 0
        elif b < 0:  # at the start of the post
            a0 = spans[0][0]
            src, result = src[:a0] + text + "\n\n" + src[a0:], 0
        else:
            end = spans[b][1]
            src, result = src[:end] + "\n\n" + text + src[end:], b + 1
    elif op == "delete":
        a, c = spans[b]
        src, result = src[:a] + src[c:].lstrip("\n"), max(b - 1, 0)
    else:
        raise ValueError(f"unknown change {op}")
    path.write_text(src.rstrip("\n") + "\n", encoding="utf-8")
    mark_edited(post)
    return result


def media_list(name):
    own = find_post(name)["path"].stem
    files = sorted(f.relative_to(SRC).as_posix() for f in (SRC / "media").rglob("*")
                   if f.suffix.lower() in (".png", ".jpg", ".jpeg"))
    return {"own": f"media/{own}/", "files": files}


def save_upload(name, filename, data):
    folder = SRC / "media" / find_post(name)["path"].stem
    stem, dot, ext = filename.rpartition(".")
    ext = ext.lower()
    if not dot or ext not in ("png", "jpg", "jpeg"):
        raise ValueError("Pictures must be PNG or JPEG.")
    stem = re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-") or "picture"
    folder.mkdir(parents=True, exist_ok=True)
    target, n = folder / f"{stem}.{ext}", 2
    while target.exists():
        target, n = folder / f"{stem}-{n}.{ext}", n + 1
    target.write_bytes(data)
    try:
        blog.read_size(target)
    except Exception:
        target.unlink()
        raise ValueError("That file doesn't look like a PNG or JPEG.")
    return target.relative_to(SRC).as_posix()


# ---------------------------------------------------------------- the page script

EDITOR_JS = r"""
(() => {
	const seg = location.pathname.split('/').filter(Boolean);
	const post = seg[0] === 'dev-blog' && seg[1] === 'legacy' && seg[2] && seg[2] !== 'media' ? seg[2] : null;
	const css = document.createElement('style');
	css.textContent = `
		.ed-tag { display: inline-block; margin: 0 0 0 8px; padding: 2px 9px; border-radius: 999px; font: 600 12px/1.6 system-ui; vertical-align: middle; white-space: nowrap; }
		.ed-tag.sched { background: #1a5fb4; color: #fff; }
		.ed-tag.done { background: #1e8e3e; color: #fff; }
		.ed-tag.todo { background: #e5a50a; color: #241f00; }
		.ed-tags { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: 10px 0 0; }
		.ed-tags .ed-tag { margin: 0; }
		.ed-tags button { font: 600 13px system-ui; padding: 3px 10px; border-radius: 8px; border: 1px solid var(--border); background: var(--background); color: var(--text); cursor: pointer; }
		.ed-toggle { position: fixed; right: 18px; bottom: 18px; z-index: 10; font: 600 15px system-ui; padding: 10px 16px; border-radius: 999px; border: 0; background: var(--accent); color: #fff; cursor: pointer; box-shadow: 0 8px 24px -8px rgba(0,0,0,.4); }
		body.ed-on [data-b], body.ed-on [data-title] { cursor: text; border-radius: 6px; transition: background .15s, outline-color .15s; outline: 2px dashed transparent; outline-offset: 4px; }
		body.ed-on [data-b].ed-hover, body.ed-on [data-title]:hover { outline-color: var(--accent); background: color-mix(in srgb, var(--accent) 7%, transparent); }
		.ed-flash { animation: ed-flash 1.6s ease-out; }
		@keyframes ed-flash { from { background: color-mix(in srgb, var(--accent) 25%, transparent); } to { background: transparent; } }
		.ed-tools { position: absolute; z-index: 9; display: none; gap: 2px; padding: 3px; border-radius: 10px; background: var(--surface); border: 1px solid var(--border); box-shadow: 0 6px 18px -8px rgba(0,0,0,.35); }
		.ed-tools.show { display: flex; }
		.ed-tools button, .ed-add-start { font: 600 14px system-ui; min-width: 30px; height: 28px; padding: 0 8px; border-radius: 7px; border: 0; background: transparent; color: var(--text); cursor: pointer; }
		.ed-tools button:hover { background: color-mix(in srgb, var(--accent) 14%, transparent); }
		.ed-tools button:disabled { opacity: .3; cursor: default; background: transparent; }
		.ed-tools .del:hover { background: #c0392b; color: #fff; }
		.ed-menu { position: absolute; z-index: 11; display: grid; min-width: 180px; padding: 5px; border-radius: 10px; background: var(--surface); border: 1px solid var(--border); box-shadow: 0 10px 28px -10px rgba(0,0,0,.4); }
		.ed-menu button { text-align: left; font: 15px system-ui; padding: 7px 10px; border: 0; border-radius: 7px; background: transparent; color: var(--text); cursor: pointer; }
		.ed-menu button:hover { background: color-mix(in srgb, var(--accent) 14%, transparent); }
		.ed-add-start { display: none; width: 100%; height: 34px; margin: 6px 0 14px; border: 2px dashed var(--border); color: var(--muted); }
		body.ed-on .ed-add-start { display: block; }
		.ed-add-start:hover { border-color: var(--accent); color: var(--accent); }
		.ed-box { margin: 20px 0; padding: 12px; border: 2px solid var(--accent); border-radius: 12px; background: var(--surface); }
		.ed-box .what { font: 600 13px system-ui; color: var(--muted); margin-bottom: 6px; }
		.ed-box textarea { width: 100%; min-height: 80px; resize: vertical; border: 0; outline: 0; background: transparent; color: var(--text); font: 16px/1.6 ui-monospace, SFMono-Regular, Menlo, monospace; }
		.ed-box label { display: grid; gap: 4px; margin: 0 0 10px; font: 600 13px system-ui; color: var(--muted); }
		.ed-box input[type=text], .ed-box select { font: 15px system-ui; padding: 7px 9px; border-radius: 8px; border: 1px solid var(--border); background: var(--background); color: var(--text); }
		.ed-box .pic { max-width: 100%; max-height: 260px; border-radius: 8px; display: block; margin: 4px 0 10px; }
		.ed-bar { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-top: 8px; font: 13px system-ui; color: var(--muted); }
		.ed-bar button { font: 600 14px system-ui; padding: 6px 14px; border-radius: 8px; border: 1px solid var(--border); background: var(--background); color: var(--text); cursor: pointer; }
		.ed-bar button.save { background: var(--accent); border-color: var(--accent); color: #fff; }
		.ed-bar .hint { margin-left: auto; }
		.ed-err { color: #c0392b; font-weight: 600; }
		.ed-note { position: fixed; left: 50%; top: 18px; transform: translateX(-50%); z-index: 12; font: 600 14px system-ui; padding: 8px 14px; border-radius: 999px; background: #1e8e3e; color: #fff; }
	`;
	document.head.append(css);

	const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
	const tag = (cls, text) => el('span', 'ed-tag ' + cls, text);
	const postJSON = async (url, obj) => {
		const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(obj) });
		const out = await r.json();
		if (!r.ok) throw new Error(out.error);
		return out;
	};
	const reloadAfter = (msg, focus) => {
		sessionStorage.setItem('ed-scroll', scrollY);
		sessionStorage.setItem('ed-saved', msg);
		if (focus != null) sessionStorage.setItem('ed-focus', focus);
		location.reload();
	};

	const saved = sessionStorage.getItem('ed-saved');
	if (saved) {
		sessionStorage.removeItem('ed-saved');
		window.scrollTo(0, +sessionStorage.getItem('ed-scroll') || 0);
		const focus = sessionStorage.getItem('ed-focus');
		sessionStorage.removeItem('ed-focus');
		if (focus != null) {
			const f = document.querySelector(`[data-b="${focus}"]`);
			if (f) { f.scrollIntoView({ block: 'center' }); f.classList.add('ed-flash'); }
		}
		const n = el('div', 'ed-note', saved);
		document.body.append(n); setTimeout(() => n.remove(), 2500);
	}

	// ---- tags on every list of posts, and on the post itself
	(async () => {
		const st = await (await fetch('/__status' + (post ? `?post=${post}` : ''))).json();
		window.__edStatus = st;
		const tagsFor = s => [s.scheduled && tag('sched', 'Scheduled · ' + s.scheduled),
			s.edited ? tag('done', 'Edited') : tag('todo', 'Not edited')].filter(Boolean);
		document.querySelectorAll('a[href^="/dev-blog/legacy/"]').forEach(a => {
			const name = a.getAttribute('href').split('/')[3];
			const s = st.posts[name];
			if (!s || a.closest('.pager, .crumbs, article')) return;
			if (a.matches('.post-card')) a.querySelector('.meta')?.append(...tagsFor(s));
			else if (a.closest('li')) a.after(...tagsFor(s));
		});
		if (!post || !st.posts[post]) return;
		const s = st.posts[post];
		const row = el('div', 'ed-tags');
		row.append(...tagsFor(s));
		const mark = el('button', '', s.edited ? 'Mark as not edited' : 'Mark as edited');
		mark.onclick = async () => {
			try { await postJSON('/__edited', { post, edited: !s.edited }); reloadAfter(s.edited ? 'Marked as not edited' : 'Marked as edited'); }
			catch (e) { alert(e.message); }
		};
		row.append(mark);
		document.querySelector('article.post .meta')?.after(row);
	})();

	if (!post || !document.querySelector('article.post')) return;

	// ---- edit mode
	const toggle = el('button', 'ed-toggle');
	document.body.append(toggle);
	const setMode = on => {
		document.body.classList.toggle('ed-on', on);
		toggle.textContent = on ? 'Done editing' : 'Edit text';
		sessionStorage.setItem('ed-on', on ? '1' : '');
		if (!on) hideTools();
	};
	toggle.onclick = () => setMode(!document.body.classList.contains('ed-on'));

	const blocks = i => [...document.querySelectorAll(`[data-b="${i}"]`)];
	const count = () => Math.max(-1, ...[...document.querySelectorAll('[data-b]')].map(e => +e.dataset.b)) + 1;
	let open = null;

	// Opens an editing box before `anchor` (hiding `hide`), with a textarea or a picture form.
	const openBox = ({ anchor, after = false, hide = [], label, text = '', picture = false, onSave }) => {
		hideTools();
		const box = el('div', 'ed-box');
		if (label) box.append(el('div', 'what', label));
		let ta, pic;
		if (picture) {
			pic = pictureForm(box);
		} else {
			ta = el('textarea');
			ta.spellcheck = true;
			ta.value = text;
			box.append(ta);
		}
		const bar = el('div', 'ed-bar');
		const save = el('button', 'save', 'Save'), cancel = el('button', 'cancel', 'Cancel'), err = el('span', 'ed-err');
		bar.append(save, cancel, err, el('span', 'hint', picture ? 'PNG or JPEG · alt text is read out by screen readers'
			: '⌘↩ save · Esc cancel · **bold** *italic* [link](url) · blank line = new paragraph'));
		box.append(bar);
		after ? anchor.after(box) : anchor.before(box);
		hide.forEach(p => p.hidden = true);
		open = box;
		const close = () => { box.remove(); hide.forEach(p => p.hidden = false); open = null; };
		const doSave = async () => {
			save.disabled = true; err.textContent = '';
			try { await onSave(picture ? await pic() : ta.value, close); }
			catch (e) { err.textContent = e.message; save.disabled = false; }
		};
		save.onclick = doSave;
		cancel.onclick = close;
		box.addEventListener('keydown', k => {
			if (k.key === 'Enter' && (k.metaKey || k.ctrlKey)) { k.preventDefault(); doSave(); }
			if (k.key === 'Escape') close();
		});
		if (ta) {
			const fit = () => { ta.style.height = 'auto'; ta.style.height = ta.scrollHeight + 'px'; };
			ta.addEventListener('input', fit); fit(); ta.focus();
			const caret = ta.value.indexOf('\n') > 0 && /^(- |1\. )/.test(ta.value) ? ta.value.indexOf('\n') : ta.value.length;
			ta.setSelectionRange(caret, caret);
		}
	};

	// The picture form: pick a file already in media/ or upload one. Resolves to the Markdown.
	const pictureForm = box => {
		const src = el('select'), file = el('input'), alt = el('input'), cap = el('input'), img = el('img', 'pic');
		file.type = 'file'; file.accept = 'image/png,image/jpeg';
		alt.type = cap.type = 'text';
		alt.placeholder = 'What the picture shows, for screen readers';
		cap.placeholder = 'Shown under the picture (optional)';
		const lab = (t, input) => { const l = el('label', '', t); l.append(input); return l; };
		box.append(lab('Upload a picture from this computer', file), lab('or use one already in the post folders', src),
			img, lab('Alt text', alt), lab('Caption', cap));
		img.hidden = true;
		src.append(new Option('Choose…', ''));
		fetch(`/__media?post=${post}`).then(r => r.json()).then(m => {
			const groups = {};
			m.files.forEach(f => { const g = f.split('/')[1]; (groups[g] ||= []).push(f); });
			const order = Object.keys(groups).sort((a, b) => (('media/' + b + '/') === m.own) - (('media/' + a + '/') === m.own) || b.localeCompare(a));
			order.forEach(g => { const og = document.createElement('optgroup'); og.label = g; groups[g].forEach(f => og.append(new Option(f.split('/').pop(), f))); src.append(og); });
		});
		src.onchange = () => { file.value = ''; img.hidden = !src.value; img.src = '/dev-blog/legacy/' + src.value; };
		file.onchange = () => { src.value = ''; img.hidden = !file.files[0]; if (file.files[0]) img.src = URL.createObjectURL(file.files[0]); };
		setTimeout(() => file.focus());
		return async () => {
			let rel = src.value;
			if (file.files[0]) {
				const r = await fetch(`/__upload?post=${post}&name=${encodeURIComponent(file.files[0].name)}`, { method: 'POST', body: file.files[0] });
				const out = await r.json();
				if (!r.ok) throw new Error(out.error);
				rel = out.rel;
			}
			if (!rel) throw new Error('Choose or upload a picture first.');
			if (!alt.value.trim()) throw new Error('Add alt text, so screen readers can describe it.');
			const md = `![${alt.value.trim().replace(/[\[\]]/g, '')}](${rel})`;
			return cap.value.trim() ? md + '\n*' + cap.value.trim() + '*' : md;
		};
	};

	const op = async (body, msg) => {
		const out = await postJSON('/__op', { post, version: window.__edStatus?.version, ...body });
		reloadAfter(msg, out.b);
	};

	// What "Add" offers, with the Markdown each starts from.
	const KINDS = [
		['Paragraph', ''], ['Heading', '## '], ['Subheading', '### '],
		['Bullet list', '- \n- '], ['Numbered list', '1. \n2. '], ['Quote', '> '], ['Picture', null],
	];
	const addMenu = (button, b, anchor) => {
		document.querySelector('.ed-menu')?.remove();
		const menu = el('div', 'ed-menu');
		KINDS.forEach(([name, start]) => {
			const item = el('button', '', name);
			item.onclick = () => {
				menu.remove();
				openBox({ anchor, after: b >= 0, label: 'New ' + name.toLowerCase(), text: start, picture: start === null,
					onSave: async text => op({ op: 'insert', b, text }, 'Added') });
			};
			menu.append(item);
		});
		const r = button.getBoundingClientRect();
		menu.style.left = (r.left + scrollX) + 'px';
		menu.style.top = (r.bottom + scrollY + 4) + 'px';
		document.body.append(menu);
		setTimeout(() => document.addEventListener('click', function off(e) {
			if (!menu.contains(e.target)) { menu.remove(); document.removeEventListener('click', off); }
		}));
	};

	// ---- the hover toolbar: move up, move down, add below, delete
	const tools = el('div', 'ed-tools');
	const up = el('button', '', '↑'), down = el('button', '', '↓'), add = el('button', '', '＋'), del = el('button', 'del', '✕');
	up.title = 'Move up'; down.title = 'Move down'; add.title = 'Add a block below'; del.title = 'Delete this block';
	tools.append(up, down, add, del);
	document.body.append(tools);
	let current = null;
	function hideTools() {
		tools.classList.remove('show');
		document.querySelectorAll('.ed-hover').forEach(e => e.classList.remove('ed-hover'));
		current = null;
	}
	const showTools = i => {
		if (current === i) return;
		hideTools();
		current = i;
		const parts = blocks(i);
		parts.forEach(p => p.classList.add('ed-hover'));
		const r = parts[0].getBoundingClientRect(), last = parts[parts.length - 1].getBoundingClientRect();
		tools.classList.add('show');
		// Straddle the block's top edge, so the pointer reaches the buttons without leaving the block.
		tools.style.top = Math.max(0, r.top + scrollY - tools.offsetHeight / 2) + 'px';
		tools.style.left = (Math.max(r.right, last.right) + scrollX - tools.offsetWidth) + 'px';
		up.disabled = i === 0;
		down.disabled = i === count() - 1;
	};
	// Leaving a block only hides the toolbar after a moment, so crossing a gap or a margin
	// on the way to the buttons doesn't lose it; reaching the toolbar or the block keeps it.
	let hideTimer = null;
	const keep = () => { clearTimeout(hideTimer); hideTimer = null; };
	const hideSoon = () => { if (current !== null && !hideTimer) hideTimer = setTimeout(() => { hideTimer = null; hideTools(); }, 700); };
	document.addEventListener('mouseover', e => {
		if (!document.body.classList.contains('ed-on') || open || document.querySelector('.ed-menu')) return;
		if (tools.contains(e.target)) return keep();
		const b = e.target.closest('[data-b]');
		if (b) { keep(); showTools(+b.dataset.b); } else hideSoon();
	});
	const guard = fn => async e => {
		e.stopPropagation();
		const i = current;
		try { await fn(i, e); } catch (err) { alert(err.message); }
	};
	up.onclick = guard(i => op({ op: 'move', b: i, dir: -1 }, 'Moved up'));
	down.onclick = guard(i => op({ op: 'move', b: i, dir: 1 }, 'Moved down'));
	del.onclick = guard(async i => {
		const text = blocks(i).map(p => p.textContent.trim()).join(' ').slice(0, 120);
		if (confirm('Delete this block?\n\n' + (text || '(a picture or video)'))) await op({ op: 'delete', b: i }, 'Deleted');
	});
	add.onclick = guard((i, e) => { const parts = blocks(i); addMenu(add, i, parts[parts.length - 1]); });

	// ---- add at the very start of the post
	const first = blocks(0)[0];
	const addStart = el('button', 'ed-add-start', '＋ Add a block at the start');
	(first || document.querySelector('article.post .tags')).before(addStart);
	addStart.onclick = e => { e.stopPropagation(); addMenu(addStart, -1, addStart); };

	setMode(sessionStorage.getItem('ed-on') === '1');

	// ---- click a block (or the title) to edit its Markdown
	document.addEventListener('click', async e => {
		if (!document.body.classList.contains('ed-on') || open) return;
		if (e.target.closest('.ed-tools, .ed-menu, .ed-tags, .ed-add-start, .ed-toggle')) return;
		const target = e.target.closest('[data-b], [data-title]');
		if (!target || e.target.closest('video')) return;
		e.preventDefault();
		const index = target.hasAttribute('data-title') ? 'title' : target.dataset.b;
		const parts = index === 'title' ? [target] : blocks(index);
		const r = await fetch(`/__block?post=${post}&b=${index}`);
		const data = await r.json();
		if (!r.ok) return alert(data.error);
		openBox({ anchor: parts[0], hide: parts, text: data.text, onSave: async (text, close) => {
			if (text === data.text) return close();
			const out = await postJSON('/__block', { post, b: index, old: data.text, text });
			reloadAfter('Saved to ' + out.file, index === 'title' ? null : index);
		} });
	});
})();
"""


# ---------------------------------------------------------------- the server

class Handler(http.server.SimpleHTTPRequestHandler):
    def send_body(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, code, obj):
        self.send_body(code, json.dumps(obj).encode(), "application/json")

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def local_file(self, path):
        """The file a URL path maps to: the preview first, then the real site. A post's
        media comes straight from _devblog/legacy/media/, scheduled posts' included."""
        rel = unquote(path).lstrip("/")
        if rel.startswith("dev-blog/legacy/media/"):
            bases = [(SRC / "media", rel.removeprefix("dev-blog/legacy/media/"))]
        else:
            bases = [(PREVIEW, rel), (blog.SITE, rel)]
        for base, r in bases:
            f = (base / r).resolve()
            if f.is_dir():
                f = f / "index.html"
            if f.is_file() and f.is_relative_to(base.resolve()):
                return f
        return None

    def do_GET(self):
        url = urlparse(self.path)
        q = parse_qs(url.query)
        try:
            if url.path == "/__editor.js":
                return self.send_body(200, EDITOR_JS.encode(), "text/javascript")
            if url.path == "/__status":
                return self.send_json(200, status(q.get("post", [None])[0]))
            if url.path == "/__block":
                return self.send_json(200, {"text": read_block(q["post"][0], q["b"][0])})
            if url.path == "/__media":
                return self.send_json(200, media_list(q["post"][0]))
        except Exception as e:
            return self.send_json(400, {"error": str(e)})
        if not url.path.endswith("/") and "." not in url.path.rsplit("/", 1)[-1]:
            return super().do_GET()  # a folder without its slash: let it redirect
        f = self.local_file(url.path)
        if f is None:
            return super().do_GET()
        if f.suffix == ".html":
            page = f.read_text(encoding="utf-8").replace("</body>", '<script src="/__editor.js"></script>\n</body>')
            return self.send_body(200, page.encode(), "text/html; charset=utf-8")
        return self.send_body(200, f.read_bytes(), mimetypes.guess_type(f.name)[0] or "application/octet-stream")

    def do_POST(self):
        url = urlparse(self.path)
        q = parse_qs(url.query)
        try:
            raw = self.rfile.read(int(self.headers["Content-Length"]))
            with LOCK:
                if url.path == "/__upload":
                    return self.send_json(200, {"rel": save_upload(q["post"][0], q["name"][0], raw)})
                data = json.loads(raw)
                if url.path == "/__block":
                    write_block(data["post"], data["b"], data["old"], data["text"])
                    out = {"file": find_post(data["post"])["path"].name}
                elif url.path == "/__op":
                    out = {"b": apply_op(data["post"], data["op"], data["version"], int(data["b"]),
                                         data.get("text"), int(data.get("dir", 0)))}
                elif url.path == "/__edited":
                    mark_edited(find_post(data["post"]), bool(data["edited"]))
                    out = {}
                else:
                    return self.send_json(404, {"error": "not found"})
                rebuild()
            self.send_json(200, out)
        except Exception as e:
            self.send_json(400, {"error": str(e)})

    def log_message(self, fmt, *args):
        if self.command == "POST":
            sys.stderr.write("saved: " + (fmt % args) + "\n")


def main():
    rebuild()
    handler = functools.partial(Handler, directory=str(blog.SITE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    print(f"Editing {SRC}\nOpen http://localhost:{PORT}/dev-blog/legacy/ and pick a post. Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
