"""Draws the profile artwork. Run: python3 build.py (needs geist.woff2 next to it).

GitHub removes styling from READMEs, so every block is an image. Each comes in four
versions: a wide and a narrow layout, for the dark and the light theme.
"""
import base64
from pathlib import Path

HERE = Path(__file__).parent
FONT = base64.b64encode((HERE / "geist.woff2").read_bytes()).decode()
MONO = 'style="font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" letter-spacing=".6"'

WIDE, NARROW = 820, 358

DARK = dict(bg="#0f141b", edge="#30363d", ink="#eef3f8", soft="#afb5bc", faint="#1c222d", line="#30363d",
            label="#71dfb9", mint="#3ddc97", coral="#fd8968", field="#659e91", route="#38bc95", player="#42cea1")
LIGHT = dict(bg="#fbfcfb", edge="#d1d9e0", ink="#172232", soft="#57606c", faint="#eef2f0", line="#d1d9e0",
             label="#087451", mint="#0f9d63", coral="#d9532c", field="#5d8f83", route="#0f9d74", player="#0b8a63")

ICONS = {
    "learncode": ("#739cff", "M14 12L6 20 14 28M26 12L34 20 26 28M23 8L17 32"),
    "rag": ("#b184f5", "M6 9Q13 7 20 12Q27 7 34 9V30Q27 28 20 33Q13 28 6 30ZM20 12V33"),
    "finance": ("#f08a55", "M8 30V21M19 30V14M30 30V7"),
}


def text(x, y, s, size, fill, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{s}</text>'


def svg(w, h, title, body, css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<style>@font-face{{font-family:G;src:url(data:font/woff2;base64,{FONT}) format("woff2");font-weight:100 900}}
text{{font-family:G,-apple-system,"Segoe UI",sans-serif}}{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
{body}
</svg>
'''


def arrow(x, y, size, color, width=1.6):
    """Points up and to the right, with its corner at x, y."""
    return (f'<path d="M{x - size} {y + size}L{x} {y}M{x - size * .72:.1f} {y}H{x}V{y + size * .72:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def tactics(c, x, y, scale):
    """A tactics board: three passes around the defenders and into the box."""
    return f'''<g transform="translate({x} {y}) scale({scale}) rotate(-10 115 90)" fill="none" stroke="{c['field']}" stroke-width="1.4">
<rect x="22" y="25" width="186" height="130" rx="5"/><path d="M115 25V155M22 58H50V122H22M208 58H180V122H208M22 75H32V105H22M208 75H198V105H208"/><circle cx="115" cy="90" r="22"/>
<path d="M43 95Q60 53 88 55L128 122Q152 63 192 87" stroke="{c['route']}" stroke-width="2.2" stroke-dasharray="5 4"/>
<g fill="{c['player']}" stroke="none"><circle cx="43" cy="95" r="5"/><circle cx="88" cy="55" r="5"/><circle cx="128" cy="122" r="5"/></g>
<path d="M65 111l10 10m-10 0 10-10M140 53l10 10m-10 0 10-10M164 104l10 10m-10 0 10-10" stroke="{c['coral']}" stroke-width="3" stroke-linecap="round"/>
<g transform="translate(192 87)" stroke="#132a24"><circle r="12" fill="#fff"/><path fill="#132a24" d="M0-5L5-1 3 4H-3L-5-1ZM0-5V-12M5-1L11-4M3 4L7 10M-3 4L-7 10M-5-1L-11-4"/></g></g>'''


def intro(c, narrow):
    w, h = (NARROW, 184) if narrow else (WIDE, 262)
    size, label, small, top = (28, 10, 14.5, 20) if narrow else (43, 12, 16.5, 38)
    tight = f'letter-spacing="{-size * .05:.2f}"'
    body = text(0, top, "NISSCHAY KHANDELWAL / BLR", label, c["label"], 500, MONO)
    y = top + size * 1.17
    for line in ("Full stack engineer.", "AI intern at Seekho."):
        body += text(-1, f"{y:.1f}", line, size, c["ink"], 700, tight)
        y += size * 1.08
    y += small * -.15
    for line in ("I build tools for studying, writing code", "and making sense of lab reports."):
        body += text(0, f"{y:.1f}", line, small, c["soft"])
        y += small * 1.45
    body += tactics(c, 262, 32, .43) if narrow else tactics(c, 550, 2, 1.16)
    body += text(0, h - 9, "Selected projects", 14, c["ink"], 600) + f'<path d="M126 {h - 14}H{w}" stroke="{c["line"]}"/>'
    return svg(w, h, "Nisschay Khandelwal, Bengaluru. Full stack engineer. AI intern at Seekho.", body)


def chart(x, y, scale):
    """One made-up test over six months."""
    points = [(20 + 45 * i, value) for i, value in enumerate((104, 89, 94, 64, 70, 44))]
    line = "M" + "L".join(f"{px} {py}" for px, py in points)
    dots = "".join(f'<circle cx="{px}" cy="{py}" r="4.2" fill="#60ecc0" stroke="#0a1919" stroke-width="2"/>' for px, py in points)
    months = "".join(text(points[i][0], 131, name, 10, "#94b8ae", 400, f'text-anchor="{anchor}"')
                     for i, name, anchor in ((0, "Jan", "middle"), (2, "Mar", "middle"), (5, "Jun", "middle")))
    return f'''<g transform="translate({x} {y}) scale({scale})"><rect x=".5" y=".5" width="265" height="145" rx="11" fill="#0a1919" stroke="#2b4642"/>
{text(16, 26, "Vitamin D", 12.5, "#dcefea", 500)}{text(250, 26, "ng/mL, sample data", 10, "#90b4ab", 400, 'text-anchor="end"')}
<path d="M16 49H250M16 79H250M16 109H250" stroke="#24403c" stroke-dasharray="3 3"/>
<path d="{line}" fill="none" stroke="#60ecc0" stroke-width="2.5" stroke-linejoin="round"/>{dots}{months}</g>'''


def labtrail(c, narrow):
    lines = ("Turn a folder of lab reports into one timeline.", "Track changes and ask questions about", "your results.")
    if narrow:
        w, h, x, top, body_size = NARROW, 394, 20, 34, 14.5
        graph = chart(20, 199, 1.195)
    else:
        w, h, x, top, body_size = WIDE, 234, 28, 69, 15.5
        graph = chart(462, 27, 1.24)
        lines = ("Turn a folder of lab reports into one timeline.", "Track changes and ask questions about your results.")
    body = f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="15" fill="#102421" stroke="#255149" stroke-width="1.5"/>'
    body += text(x, top, "01 / FEATURED", 11, "#72e3b7", 500, MONO)
    body += text(x - 1, top + 34, "LabTrail", 29, "#f2fff9", 700, 'letter-spacing="-1.1"')
    for i, line in enumerate(lines):
        body += text(x, top + 61 + i * 21, line, body_size, "#bcd2cc")
    y = top + 73 + len(lines) * 21
    body += text(x, y, "Try the demo", 14.5, "#87efc9", 650) + arrow(x + 106, y - 9, 8, "#87efc9", 1.8)
    return svg(w, h, f"LabTrail. {' '.join(lines)} Try the demo.", body + graph)


def project(icon, name, wide_line, narrow_lines):
    color, path = ICONS[icon]

    def draw(c, narrow):
        w, h = (NARROW, 96) if narrow else (WIDE, 80)
        lines = narrow_lines if narrow else (wide_line,)
        size, tx = (32, 46) if narrow else (40, 58)
        top = (h - size) / 2
        body = f'<g transform="translate(2 {top}) scale({size / 40})"><rect width="40" height="40" rx="10" fill="{color}" opacity=".15"/><path d="{path}" stroke="{color}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
        y = 32 if narrow else 36
        body += text(tx, y, name, 17.5, c["ink"], 650, 'letter-spacing="-.4"')
        for i, line in enumerate(lines):
            body += text(tx, y + 21 + i * 19, line, 14, c["soft"])
        body += arrow(w - 5, h / 2 - 6, 12, c["soft"]) + f'<path d="M0 {h - .5}H{w}" stroke="{c["line"]}"/>'
        return svg(w, h, f"{name}. {wide_line}", body)

    return draw


BLOCKS = {
    "intro": intro,
    "labtrail": labtrail,
    "learncode": project("learncode", "learn-code", "Practice debugging with real issues from your own codebase.",
                         ("Practice debugging with real issues", "from your own codebase.")),
    "rag": project("rag", "RAG Education System", "Ask a question and jump to the page in your notes that answers it.",
                   ("Ask a question and jump to the page", "in your notes that answers it.")),
    "finance": project("finance", "Finance Dashboard", "Track income and expenses, export records and manage team access.",
                       ("Track income and expenses, export", "records and manage team access.")),
}


if __name__ == "__main__":
    out = HERE / "assets"
    out.mkdir(exist_ok=True)
    for name, block in BLOCKS.items():
        for theme, colors in (("dark", DARK), ("light", LIGHT)):
            for layout, narrow in (("wide", False), ("narrow", True)):
                (out / f"{name}-{layout}-{theme}.svg").write_text(block(colors, narrow))
