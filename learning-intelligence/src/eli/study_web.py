"""Loopback-only study reader. Completion is deliberately a CLI action."""
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from .core import connect
from .study import LESSONS, today, progress

from .event_curriculum import DETAILS

def lesson_visual(slug):
    if slug not in DETAILS:
        return ""
    nodes, question, answer = DETAILS[slug]
    diagram = '<div class="flow">' + '<span aria-hidden="true"> → </span>'.join(
        '<strong>'+escape(node)+'</strong>' for node in nodes
    ) + '</div>'
    return (diagram + '<h3>Knowledge check</h3><p>'+escape(question)
            +'</p><details><summary>Reveal explanation</summary><p>'
            +escape(answer)+'</p></details>')

def serve(path, port=8765):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            route = urlsplit(self.path).path
            with connect(path) as db:
                current = today(db)
                state = progress(db)
            if route == "/":
                lesson = current
            elif route.startswith("/lesson/"):
                row = next((x for x in LESSONS if x[0] == route[8:]), None)
                lesson = dict(zip(("slug","title","concept","exercise","reference"),row)) if row else None
            else:
                lesson = None
            if lesson is None:
                self.send_error(404)
                return
            nav = "".join('<li><a href="/lesson/'+escape(x["slug"])+'">'+escape(x["title"])+'</a> '+("✓" if x["completed"] else "")+'</li>' for x in state)
            content = f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ELI Study</title><style>
.flow{{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin:20px 0}} .flow strong{{padding:12px;border:1px solid #7894b5;border-radius:8px;background:#edf4ff}} details{{padding:12px;background:#edf4ff;border-radius:8px}} body{{font:18px system-ui;max-width:1050px;margin:auto;padding:24px;color:#203047;background:#f5f7fa}} main{{display:grid;grid-template-columns:260px 1fr;gap:24px}} article,aside{{background:white;padding:24px;border-radius:12px}} a{{color:#2458a6}} li{{margin:12px 0}} code{{overflow-wrap:anywhere}} @media(max-width:700px){{main{{display:block}} aside{{margin-bottom:16px}}}}
</style><h1>ELI · Engineering Learning</h1><p>Concept → Experiment → Evidence</p><main><aside><a href="/">Today's study</a><p>{sum(x["completed"] for x in state)} / {len(state)} completed</p><ul>{nav}</ul></aside><article><p>20-minute discovery session</p><h2>{escape(lesson["title"])}</h2><h3>Understand</h3><p>{escape(lesson["concept"])}</p>{lesson_visual(lesson["slug"])}<h3>Experiment</h3><p>{escape(lesson["exercise"])}</p><p><a href="{escape(lesson["reference"],quote=True)}">Reference / lab</a></p><h3>Record progress</h3><p>After reviewing your evidence, run:</p><code>eli complete {escape(lesson["slug"])}</code></article></main></html>"""
            body = content.encode()
            self.send_response(200)
            self.send_header("Content-Type","text/html; charset=utf-8")
            self.send_header("Content-Length",str(len(body)))
            self.send_header("Cache-Control","no-store")
            self.end_headers()
            self.wfile.write(body)
    server = ThreadingHTTPServer(("127.0.0.1",port),Handler)
    try:
        print(f"ELI study: http://127.0.0.1:{server.server_port}",flush=True)
        server.serve_forever()
    finally:
        server.server_close()
