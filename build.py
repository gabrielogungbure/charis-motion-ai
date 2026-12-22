from pathlib import Path
root=Path(__file__).resolve().parent
src=root/'src'
out=root/'build';out.mkdir(exist_ok=True)
html=(src/'index.html').read_text()
for token,file in [('/*__CSS__*/','style.css'),('/*__ENGINE__*/','engine.js'),('/*__APP__*/','app.js')]:
    html=html.replace(token,(src/file).read_text())
(out/'Charis_Motion_AI.html').write_text(html)
print(out/'Charis_Motion_AI.html')
