# 追加2番ベースの磨き込み5案 → ヘッドレスChromeで1200x630 PNG → 見比べボード index.html
# 各案は V の数字だけ違う（画面の幅・左端・傾き / ロゴ・名前・チェックの大きさ / 文字の列幅）
import subprocess, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
LOGO, SHOT = (R/'src/logo.png').as_uri(), (R/'src/pc-1440x900.png').as_uri()
TITLE = 'よみきき | ポッドキャストの確認ツール'
DESC = '公開待ちの音源を聴いて、書き起こしを読んで、公開前に最終確認するポッドキャストの確認ツール。'
RED = '#B12117'
CHK = lambda s: f'<svg viewBox="0 0 24 24" width="{s}" height="{s}"><circle cx="12" cy="12" r="12" fill="{RED}"/><path d="M7 12.6l3.2 3.2L17 9.2" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ITEMS = ['公開待ちの音源を聴く', '書き起こしを読む', '公開前に最終確認']
# n: 名前, メモ, 左余白, 列幅, ロゴ, 名前px, サブpx, チェックpx, 画面left, 画面top, 画面幅, 傾き
V = {
1: ('ひと回り大きく', '追加2番の文字を1割だけ縮め、画面を1割大きく左へ。いちばん元に近い', 64, 420, 150, 52, 21, 23, 540, 80, 1000, -5),
2: ('画面と文字を半々', '画面の左端を画面幅の4割の位置まで寄せる。文字は名前を一回り小さく', 60, 360, 128, 46, 19, 21, 460, 70, 1100, -5),
3: ('画面が6割', '画面を大きくして傾きを浅く（-3°）。文字列は細く、チェックも小さく', 56, 320, 116, 42, 18, 20, 400, 64, 1200, -3),
4: ('ロゴを名前の横へ', 'ロゴを小さくして名前と横並び1段に。縦が空いた分、画面を大きく上から入れる', 56, 360, 84, 44, 18, 21, 450, 48, 1240, -4),
5: ('画面が主役', '画面を最大まで左へ。文字はロゴ・名前・チェックを残したまま最小（チェック19px）', 52, 280, 100, 38, 16, 19, 340, 56, 1320, -3),
}
BASE = '''*{margin:0;padding:0;box-sizing:border-box}html,body{width:1200px;height:630px;overflow:hidden}
body{font-family:"Hiragino Kaku Gothic ProN","Hiragino Sans",sans-serif;color:#111;-webkit-font-smoothing:antialiased;background:#F7F5F3;position:relative}
.l{position:absolute;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;z-index:2}
.name{font-weight:800;letter-spacing:.04em}.sub{font-weight:700;color:#B12117;letter-spacing:.04em;margin-top:8px;white-space:nowrap}
.f{list-style:none;display:flex;flex-direction:column;gap:.55em;margin-top:1.1em}.f li{display:flex;align-items:center;gap:.5em;font-weight:700;white-space:nowrap}
.hd{display:flex;align-items:center;gap:18px}
.shot{position:absolute;display:block;border-radius:12px;transform-origin:left bottom;box-shadow:0 0 0 1px rgba(0,0,0,.12),0 24px 60px rgba(0,0,0,.18)}'''
cards = ''
for n, (name, note, lx, lw, logo, fn, fs, fc, sx, sy, sw, rot) in V.items():
    nm = f'<div class="name" style="font-size:{fn}px">よみきき</div><div class="sub" style="font-size:{fs}px">ポッドキャストの確認ツール</div>'
    head = (f'<div class="hd"><img src="{LOGO}" style="width:{logo}px"><div>{nm}</div></div>' if n == 4
            else f'<img src="{LOGO}" style="width:{logo}px;margin-bottom:{logo//6}px">{nm}')
    lis = ''.join(f'<li>{CHK(round(fc*1.05))}{t}</li>' for t in ITEMS)
    body = (f'<div class="l" style="left:{lx}px;width:{lw}px">{head}<ul class="f" style="font-size:{fc}px">{lis}</ul></div>'
            f'<img class="shot" src="{SHOT}" style="left:{sx}px;top:{sy}px;width:{sw}px;transform:rotate({rot}deg)">')
    h = R/f'src/b{n}.html'
    h.write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{BASE}</style></head><body>{body}</body></html>')
    subprocess.run([CHROME, '--headless=new', '--hide-scrollbars', '--force-device-scale-factor=1', '--window-size=1200,630',
                    f'--screenshot={R}/out/b{n}.png', h.as_uri()], check=True, capture_output=True)
    small = round(fc * 400 / 1200, 1)
    cards += f'''<section class="c"><h2><b>{n}</b>{name}</h2><p>{note}</p>
<p class="num">画面 幅{sw}px・左端{sx}px（元 900px・610px）／名前{fn}px・チェック{fc}px（元 56px・25px）→ SNSの400px表示でチェックは約{small}px相当</p>
<img src="out/b{n}.png" width="1200" height="630" alt="案{n}">
<div class="share">{''.join(f'<div class="sheet" style="width:{w}px"><img src="out/b{n}.png" alt=""><div class="meta"><span>yukitchy.github.io</span><strong>{TITLE}</strong><em>{DESC}</em></div></div>' for w in (400, 260))}<small>SNSで流れたときの大きさ（400px／260px）</small></div></section>'''

(R/'index.html').write_text(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>よみきき OGP 追加2番の磨き込み5案</title><meta property="og:title" content="よみきき OGP 追加2番の磨き込み5案">
<meta property="og:image" content="https://yukitchy.github.io/mina-yomikiki-ogp-02/out/b3.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="src/logo.png">
<style>body{{margin:0;background:#F7F5F3;color:#111;font-family:"Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif}}
.top,.c{{max-width:1240px;margin:0 auto;padding:32px}}.top h1{{font-size:26px;margin:0 0 8px}}.top p{{margin:4px 0;color:#555;font-size:14px}}
.c{{border-top:2px solid #111}}.c h2{{display:flex;align-items:center;gap:14px;font-size:22px;margin:0 0 6px}}
.c h2 b{{background:#B12117;color:#fff;min-width:40px;padding:0 10px;height:40px;display:grid;place-items:center;font-size:20px}}.c p{{margin:0 0 8px;color:#555;font-size:14px}}.c p.num{{font-size:13px;color:#888;margin-bottom:16px}}
.c>img,.top>img{{width:100%;height:auto;display:block;box-shadow:0 0 0 1px #ddd}}.top>img{{max-width:600px;margin-top:12px}}
.share{{margin-top:16px;display:flex;align-items:flex-end;gap:16px;flex-wrap:wrap}}.sheet{{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px #ddd}}
.sheet img{{width:100%;display:block}}.meta{{padding:10px 14px 12px;display:grid;gap:3px}}.meta span{{font-size:12px;color:#888}}.meta strong{{font-size:15px}}
.meta em{{font-style:normal;font-size:12px;color:#666;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}.share small{{color:#888;font-size:13px}}
@media(max-width:600px){{.top,.c{{padding:20px 16px}}.sheet:first-child{{width:100%!important}}}}</style></head><body>
<div class="top"><h1>よみきき OGP：追加2番の磨き込み5案</h1>
<p>追加2番（生成り地・左に文字・傾けた本番画面）の構図はそのまま、画面を大きく左へ寄せる度合いと、文字の大きさのバランスだけを5段階で振りました。1→5の順に画面が大きくなります。</p>
<p>各案の下に、SNSで流れたときの大きさ（幅400px・260px）を並べています。番号で選んでください。本番の og:image はまだ触っていません。</p>
<p style="margin-top:16px">元の追加2番</p><img src="out/base.png" alt="追加2番"></div>
{cards}</body></html>''')
