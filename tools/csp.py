"""Atualiza a Content Security Policy do site. Rode depois de mudar qualquer <script> de docs/index.html:
    python3 tools/csp.py
"""
import base64, hashlib, pathlib, re

page = pathlib.Path(__file__).resolve().parent.parent / 'docs' / 'index.html'
html = page.read_text(encoding='utf-8')
hashes = ' '.join(
    "'sha256-%s'" % base64.b64encode(hashlib.sha256(code.encode()).digest()).decode()
    for code in re.findall(r'<script>(.*?)</script>', html, re.S))
policy = ("default-src 'none'; script-src %s; style-src 'unsafe-inline' https://fonts.googleapis.com; "
          "font-src https://fonts.gstatic.com; img-src 'self' data:; base-uri 'none'; form-action 'none'") % hashes
tag = '<meta http-equiv="Content-Security-Policy" content="%s">' % policy
html = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?', '', html)
html = html.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">' + tag, 1)
page.write_text(html, encoding='utf-8')
