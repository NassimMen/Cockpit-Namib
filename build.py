import pathlib
body = pathlib.Path('src/page.html').read_text()
head = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><link rel="manifest" href="manifest.webmanifest"><style>:root{color-scheme:light;padding-block:env(safe-area-inset-top,0) env(safe-area-inset-bottom,0)}body{margin:0}[hidden]{display:none!important}</style></head><body>'
tail = '<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js").catch(()=>{})</script></body></html>'
pathlib.Path('index.html').write_text(head + body + tail)
