"""Render the self-contained read-only display. No network or third-party code."""
import html
import json
from pathlib import Path
import re


_TABS = (
    ("live", "今日", "予想と結果"), ("returns", "収支", "仮想収支"),
    ("friday", "育成", "研究ラボ"),
)
_ASSETS = Path(__file__).with_name("dashboard_assets")


def embed_json(payload):
    return (json.dumps(payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
            .replace("&", r"\u0026").replace("<", r"\u003c").replace(">", r"\u003e")
            .replace("\u2028", r"\u2028").replace("\u2029", r"\u2029"))


def training_screens():
    return (
        '<nav class="lab-rooms" aria-label="研究室を選ぶ">'
        '<a href="#friday">F.R.I.D.A.Y.<small>中央・地方の予想と学習</small></a>'
        '<a href="#kairi">K.A.I.R.I.<small>中央の人気と実力の差</small></a></nav>'
        '<nav class="friday-sections" aria-label="F.R.I.D.A.Y.の表示">'
        '<a href="#friday">いまの判断</a><a href="#brain">予想の成績</a>'
        '<a href="#study">学習ノート・改善</a></nav>'
        '<section id="panel-brain" hidden><h3>予想の成績</h3><div class="body"></div></section>'
        '<section id="panel-study" hidden><h3>学習ノート・改善</h3><div class="body"></div></section>'
        '<section id="panel-kairi" aria-label="K.A.I.R.I.の部屋" hidden><div class="body"></div></section>'
    )


def render(payload, *, fallback_html=""):
    """fallback_html is a trusted, server-escaped fragment from the legacy renderer."""
    # Remove only S6 display rows; the trusted fallback and embedded data remain otherwise unchanged.
    fallback_html = re.sub(
        r"<tr\b[^>]*>(?:(?!</tr>).)*<td>S6_equalized_win</td>(?:(?!</tr>).)*</tr>",
        "", fallback_html, flags=re.DOTALL,
    )
    title = "競馬研究ダッシュボード"
    buttons, panels = [], []
    for i, (id_, label, heading) in enumerate(_TABS):
        selected = str(i == 0).lower()
        buttons.append(
            f'<button type="button" id="tab-{id_}" role="tab" aria-controls="panel-{id_}" '
            f'aria-selected="{selected}" tabindex="{0 if i == 0 else -1}">{label}</button>'
        )
        panels.append(f'<section id="panel-{id_}" role="tabpanel" aria-labelledby="tab-{id_}" '
                      f'tabindex="0"{"" if i == 0 else " hidden"}>'
                      f'<h2>{heading}</h2><div class="body"></div>'
                      + (training_screens() if id_ == "friday" else "") + '</section>')
    panels.append('<section id="panel-ops" aria-labelledby="ops-title" hidden>'
                  '<h2 id="ops-title">稼働状況</h2><div class="body"></div></section>')
    css = (_ASSETS / "app.css").read_text(encoding="utf-8")
    js = (_ASSETS / "app.js").read_text(encoding="utf-8")
    theme_js = (_ASSETS / "theme.js").read_text(encoding="utf-8")
    pet = (_ASSETS / "friday.webp.b64").read_text(encoding="ascii").strip()
    kairi_path = _ASSETS / "kairi.webp.b64"
    kairi = kairi_path.read_text(encoding="ascii").strip() if kairi_path.is_file() else ""
    avatar = (f'<img src="data:image/webp;base64,{kairi}" width="144" height="144" '
              'alt="K.A.I.R.I.の正面アバター">' if kairi else "")
    main = (f'<header class="mast"><div><span class="brand">JRA / NAR · 研究専用</span>'
            f'<h1>{title}</h1><p>発走前に固定した予想と、公式結果による仮想精算</p></div>'
            f'<div class="mast-actions"><a href="#ops" id="ops-link" class="ops-pill" hidden>稼働</a>'
            f'<a href="#" id="dash-refresh" class="dash-refresh" hidden>'
            f'<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'<path d="M20 8a8 8 0 0 0-13.4-2.6L4 8m0-4v4h4m-4 8a8 8 0 0 0 13.4 2.6L20 16m0 4v-4h-4"/></svg>情報更新</a>'
            f'<details class="display-settings"><summary>表示設定</summary>'
            f'<label class="theme-control" id="theme-control" hidden>画面の配色 <select id="theme-mode">'
            f'<option value="auto">端末設定に合わせる</option><option value="light">ライト</option>'
            f'<option value="dark">ダーク</option></select></label>'
            f'<span class="receipt" id="source"></span></details></div>'
            f'<p id="refresh-status" role="status" hidden></p></header><main id="dashboard" hidden>'
            f'{"".join(panels)}<footer><a href="#archive">互換テーブルを表示</a>・'
            f'<a href="unified_monitor.html" id="ops-document">統合研究モニター</a>・実購入なし</footer></main>'
            f'<main id="archive"><h2>互換テーブル</h2>{fallback_html or "<p>互換データはありません。</p>"}</main>'
            f'<nav id="navigation" hidden><div role="tablist" aria-label="ダッシュボード">{"".join(buttons)}</div></nav>')
    return (f'<!doctype html>\n<html lang="ja"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<meta name="theme-color" content="#f4f6f8" id="theme-light" media="(prefers-color-scheme: light)">'
            f'<meta name="theme-color" content="#0f1724" id="theme-dark" media="(prefers-color-scheme: dark)">'
            f'<title>{title}</title><style>{css}</style><script id="theme-script">{theme_js}</script>'
            f'</head><body>{main}<template id="friday-pet"><img src="data:image/webp;base64,{pet}" width="144" height="156" alt="F.R.I.D.A.Y.のペットアバター"></template><template id="kairi-avatar">{avatar}</template><script type="application/json" id="dashboard-data">{embed_json(payload)}</script>'
            f'<script>{js}</script></body></html>\n')


def enhance(page, dashboard):
    """Embed the app alongside the previous report, which works without JavaScript."""
    m = re.search(r"<main\b[^>]*>(.*?)</main\s*>", page, re.DOTALL | re.IGNORECASE)
    fallback = m[1] if m else f'<pre>{html.escape(page)}</pre>'
    return render(dashboard, fallback_html=fallback)
