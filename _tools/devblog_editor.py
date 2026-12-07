#!/usr/bin/env python3
"""Edit the dev blog posts on the page itself, on this computer only.

    python3 _tools/devblog_editor.py

then open http://localhost:8767/dev-blog/legacy/ and pick a post. It serves the
site like `python3 -m http.server`, and adds an "Edit text" button to each post.
In edit mode, click a paragraph, heading, list, quote or picture caption to edit
its Markdown; Save writes it back into the post's .md file in _devblog/legacy/,
rebuilds the pages with build_devblog.py and reloads. Click the title to rename
the post.

It listens on 127.0.0.1 only and changes nothing but the post files and the
generated pages. The live site never gets the editor: it is injected here.
"""
import functools
import http.server
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_devblog as blog  # noqa: E402

PORT = 8767
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).resolve().parent.parent / "_devblog" / "legacy")).expanduser()


def find_post(name):
    for f in blog.published_files(SRC):
        p = blog.parse_post(f)
        if blog.url_name(p["slug"]) == name:
            return p
    raise LookupError(f"no post called {name}")


def unit_span(post, index):
    a, b = blog.split_units(post["body"])[index]
    return post["body_start"] + a, post["body_start"] + b


def read_block(name, index):
    post = find_post(name)
    if index == "title":
        return post["title"]
    a, b = unit_span(post, int(index))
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
        a, b = unit_span(post, int(index))
        if text[a:b] != old:
            raise ValueError("This part of the post changed in the file since you opened it. Reload and try again.")
        if new:
            text = text[:a] + new + text[b:]
        else:  # deleting a block also removes the blank line after it
            text = text[:a] + text[b:].lstrip("\n")
    path.write_text(text, encoding="utf-8")
    blog.build(SRC)


EDITOR_JS = r"""
(() => {
	const post = location.pathname.split('/').filter(Boolean)[2];
	const css = document.createElement('style');
	css.textContent = `
		.ed-toggle { position: fixed; right: 18px; bottom: 18px; z-index: 10; font: 600 15px system-ui; padding: 10px 16px; border-radius: 999px; border: 0; background: var(--accent); color: #fff; cursor: pointer; box-shadow: 0 8px 24px -8px rgba(0,0,0,.4); }
		body.ed-on [data-b], body.ed-on [data-title] { cursor: text; border-radius: 6px; transition: background .15s, outline-color .15s; outline: 2px dashed transparent; outline-offset: 4px; }
		body.ed-on [data-b]:hover, body.ed-on [data-title]:hover { outline-color: var(--accent); background: color-mix(in srgb, var(--accent) 7%, transparent); }
		.ed-box { margin: 20px 0; padding: 12px; border: 2px solid var(--accent); border-radius: 12px; background: var(--surface); }
		.ed-box textarea { width: 100%; min-height: 80px; resize: vertical; border: 0; outline: 0; background: transparent; color: var(--text); font: 16px/1.6 ui-monospace, SFMono-Regular, Menlo, monospace; }
		.ed-bar { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-top: 8px; font: 13px system-ui; color: var(--muted); }
		.ed-bar button { font: 600 14px system-ui; padding: 6px 14px; border-radius: 8px; border: 1px solid var(--border); background: var(--background); color: var(--text); cursor: pointer; }
		.ed-bar button.save { background: var(--accent); border-color: var(--accent); color: #fff; }
		.ed-bar .hint { margin-left: auto; }
		.ed-err { color: #c0392b; font-weight: 600; }
		.ed-note { position: fixed; left: 50%; top: 18px; transform: translateX(-50%); z-index: 10; font: 600 14px system-ui; padding: 8px 14px; border-radius: 999px; background: #1e8e3e; color: #fff; }
	`;
	document.head.append(css);

	const toggle = document.createElement('button');
	toggle.className = 'ed-toggle';
	document.body.append(toggle);
	const setMode = on => {
		document.body.classList.toggle('ed-on', on);
		toggle.textContent = on ? 'Done editing' : 'Edit text';
		sessionStorage.setItem('ed-on', on ? '1' : '');
	};
	toggle.onclick = () => setMode(!document.body.classList.contains('ed-on'));
	setMode(sessionStorage.getItem('ed-on') === '1');

	const saved = sessionStorage.getItem('ed-saved');
	if (saved) {
		sessionStorage.removeItem('ed-saved');
		window.scrollTo(0, +sessionStorage.getItem('ed-scroll') || 0);
		const n = document.createElement('div');
		n.className = 'ed-note'; n.textContent = 'Saved to ' + saved;
		document.body.append(n); setTimeout(() => n.remove(), 2500);
	}

	let open = null;
	document.addEventListener('click', async e => {
		if (!document.body.classList.contains('ed-on') || open) return;
		const el = e.target.closest('[data-b], [data-title]');
		if (!el || e.target.closest('video')) return;
		e.preventDefault();
		const index = el.hasAttribute('data-title') ? 'title' : el.dataset.b;
		const parts = index === 'title' ? [el] : [...document.querySelectorAll(`[data-b="${index}"]`)];
		const r = await fetch(`/__block?post=${post}&b=${index}`);
		const data = await r.json();
		if (!r.ok) return alert(data.error);

		const box = document.createElement('div');
		box.className = 'ed-box';
		box.innerHTML = `<textarea spellcheck="true"></textarea>
			<div class="ed-bar"><button class="save">Save</button><button class="cancel">Cancel</button>
			<span class="ed-err"></span><span class="hint">⌘↩ save · Esc cancel · **bold** *italic* [link](url) · blank line = new paragraph · empty = delete</span></div>`;
		const ta = box.querySelector('textarea');
		ta.value = data.text;
		const fit = () => { ta.style.height = 'auto'; ta.style.height = ta.scrollHeight + 'px'; };
		ta.addEventListener('input', fit);
		parts[0].before(box);
		parts.forEach(p => p.hidden = true);
		open = box; fit(); ta.focus();

		const close = () => { box.remove(); parts.forEach(p => p.hidden = false); open = null; };
		const save = async () => {
			if (ta.value === data.text) return close();
			box.querySelector('.save').disabled = true;
			const res = await fetch('/__block', { method: 'POST', headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ post, b: index, old: data.text, text: ta.value }) });
			const out = await res.json();
			if (!res.ok) { box.querySelector('.ed-err').textContent = out.error; box.querySelector('.save').disabled = false; return; }
			sessionStorage.setItem('ed-scroll', scrollY);
			sessionStorage.setItem('ed-saved', out.file);
			location.reload();
		};
		box.querySelector('.save').onclick = save;
		box.querySelector('.cancel').onclick = close;
		ta.addEventListener('keydown', k => {
			if (k.key === 'Enter' && (k.metaKey || k.ctrlKey)) { k.preventDefault(); save(); }
			if (k.key === 'Escape') close();
		});
	});
})();
"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def send_json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/__editor.js":
            body = EDITOR_JS.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/javascript")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if url.path == "/__block":
            q = parse_qs(url.query)
            try:
                self.send_json(200, {"text": read_block(q["post"][0], q["b"][0])})
            except Exception as e:
                self.send_json(400, {"error": str(e)})
            return
        # A post page: serve it with the editor script added.
        if re.fullmatch(r"/dev-blog/legacy/[^/]+/(index\.html)?", url.path):
            page = blog.LEGACY / url.path.split("/")[3] / "index.html"
            if page.exists():
                html = page.read_text(encoding="utf-8").replace(
                    "</body>", '<script src="/__editor.js"></script>\n</body>')
                body = html.encode()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
        super().do_GET()

    def do_POST(self):
        if urlparse(self.path).path != "/__block":
            return self.send_json(404, {"error": "not found"})
        try:
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            write_block(data["post"], data["b"], data["old"], data["text"])
            self.send_json(200, {"file": find_post(data["post"])["path"].name})
        except Exception as e:
            self.send_json(400, {"error": str(e)})

    def log_message(self, fmt, *args):
        if self.command == "POST":
            sys.stderr.write("saved: " + (fmt % args) + "\n")


def main():
    blog.build(SRC)
    handler = functools.partial(Handler, directory=str(blog.SITE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    print(f"Editing {SRC}\nOpen http://localhost:{PORT}/dev-blog/legacy/ and pick a post. Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
