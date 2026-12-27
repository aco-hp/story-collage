# Baut die eigenständige Fassung: ../index.html, eine Datei mit allen Bibliotheken
import re, pathlib
d = pathlib.Path(__file__).parent
lib = lambda f: "<script>" + re.sub(r"</(script)", r"<\\/\1", (d / f).read_text(), flags=re.I) + "</script>"
s = (d / "index.html").read_text()
tag = '<script src="mediabunny.js"></script>'
assert s.count(tag) == 1
s = s.replace(tag, lib("mediabunny.js") + "\n" + lib("aac.js") + "\n" + lib("hevc.js"))
s = s.replace("<claude-share></claude-share>", "")
s = s.replace("<title>", '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Collage">\n<link rel="apple-touch-icon" href="icon.png">\n<link rel="icon" href="icon.png">\n<title>', 1)
(d.parent / "index.html").write_text(s)
