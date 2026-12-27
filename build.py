"""Draws the profile artwork. Run: python3 build.py (needs geist.woff2 next to it)."""
import base64
from pathlib import Path

HERE = Path(__file__).parent
FONT = base64.b64encode((HERE / "geist.woff2").read_bytes()).decode()

DARK = dict(bg="#11151d", edge="#2a313d", ink="#f2f4f8", soft="#9aa4b2", faint="#1c222d", line="#343d4b",
            coral="#ff7a59", mint="#3ddc97", amber="#ffc145", sky="#5aa9ff", side=.45)
LIGHT = dict(bg="#fbfaf7", edge="#dcd8ce", ink="#171a21", soft="#5c6470", faint="#f0ede5", line="#d3cec2",
             coral="#e8552f", mint="#0f9d63", amber="#d98e04", sky="#2474d6", side=.55)


def text(x, y, s, size, fill, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{s}</text>'


def frame(w, h, c, title, body, css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<style>@font-face{{font-family:G;src:url(data:font/woff2;base64,{FONT}) format("woff2");font-weight:100 900}}
text{{font-family:G,-apple-system,"Segoe UI",sans-serif}}{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect x="4.5" y="4.5" width="{w-9}" height="{h-9}" rx="16" fill="{c['bg']}" stroke="{c['edge']}"/>
{body}
</svg>
'''


def hero(c):
    cx = 564
    art = {
        "ui": f'<rect x="10" y="10" width="80" height="12" rx="3" fill="#fff" opacity=".9"/><rect x="10" y="30" width="24" height="60" rx="3" fill="#fff" opacity=".45"/><rect x="42" y="30" width="48" height="28" rx="3" fill="#fff" opacity=".75"/><rect x="42" y="66" width="20" height="24" rx="3" fill="#fff" opacity=".45"/><rect x="70" y="66" width="20" height="24" rx="3" fill="#fff" opacity=".45"/>',
        "api": '<g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".85"><path d="M14 26H62M14 50H86M14 74H48"/></g><g fill="#fff"><circle cx="78" cy="26" r="6"/><circle cx="66" cy="74" r="6"/></g>',
        "ai": '<g stroke="#fff" stroke-width="2.5" opacity=".6"><path d="M20 24L50 38M20 50L50 38M20 50L50 66M20 78L50 66M50 38L82 50M50 66L82 50M20 24L50 66M20 78L50 38"/></g><g fill="#fff"><circle cx="20" cy="24" r="6"/><circle cx="20" cy="50" r="6"/><circle cx="20" cy="78" r="6"/><circle cx="50" cy="38" r="7"/><circle cx="50" cy="66" r="7"/><circle cx="82" cy="50" r="8"/></g>',
        "db": '<g fill="none" stroke="#fff" stroke-width="2.5" opacity=".75"><rect x="12" y="12" width="76" height="76" rx="4"/><path d="M12 32H88M12 51H88M12 70H88M38 12V88M63 12V88"/></g><rect x="12" y="12" width="76" height="20" rx="4" fill="#fff" opacity=".55"/>',
    }
    layers = [("db", "Data", "PostgreSQL, pgvector", c["sky"], 262), ("ai", "Models", "RAG, LLM evals", c["amber"], 204),
              ("api", "API", "FastAPI, Django", c["mint"], 146), ("ui", "Interface", "React, Next.js", c["coral"], 88)]
    w, h, t = 118, 46, 11
    out = ""
    for i, (k, name, tech, col, y) in enumerate(layers):
        order = 3 - i
        out += f'''<g class="plate" style="animation-delay:{order*.45}s">
<path d="M{cx-w} {y}L{cx} {y+h}L{cx+w} {y}V{y+t}L{cx} {y+h+t}L{cx-w} {y+t}Z" fill="{col}"/><path d="M{cx-w} {y}L{cx} {y+h}L{cx+w} {y}V{y+t}L{cx} {y+h+t}L{cx-w} {y+t}Z" fill="#000" opacity="{c['side']}"/>
<path d="M{cx} {y-h}L{cx+w} {y}L{cx} {y+h}L{cx-w} {y}Z" fill="{col}"/>
<g transform="matrix({w/100} {h/100} {-w/100} {h/100} {cx} {y-h})">{art[k]}</g></g>
<path d="M{cx+w+5} {y+4}H{cx+w+19}" stroke="{c['line']}" stroke-width="1.5"/>
{text(cx+w+25, y+1, name, 15, c['ink'], 650)}{text(cx+w+25, y+18, tech, 11.5, c['soft'], 450)}'''
    body = f'''{text(40, 108, "Full stack engineer.", 41, c['ink'], 750, 'letter-spacing="-1.6"')}
{text(40, 156, "Interface to database,", 36, c['soft'], 600, 'letter-spacing="-1.3"')}
{text(40, 198, "with AI in between.", 36, c['coral'], 600, 'letter-spacing="-1.3"')}
{text(40, 254, "AI Engineering Intern at Seekho", 16, c['ink'], 500)}
{text(40, 279, "Computer Science at PES University, class of 2027", 16, c['soft'], 450)}
{out}'''
    css = ".plate{animation:p 5.4s ease-in-out infinite}@keyframes p{0%,22%,100%{transform:translateY(0)}10%{transform:translateY(-7px)}}"
    return frame(846, 344, c, "Full stack engineer. Interface to database, with AI in between.", body, css)


def card(c, title, lines, stack, accent, art, css=""):
    body = f'<path d="M5 20.500A15.500 15.500 0 0 1 20.500 5H389.500A15.500 15.500 0 0 1 405 20.500V164H5Z" fill="{c["faint"]}"/>{art}'
    body += text(26, 200, title, 21, c["ink"], 700, 'letter-spacing="-.5"')
    for i, l in enumerate(lines):
        body += text(26, 225 + i * 20, l, 14.5, c["soft"], 450)
    body += f'<circle cx="30" cy="277" r="4" fill="{accent}"/>' + text(42, 281.5, stack, 12.5, c["ink"], 550)
    return frame(410, 304, c, f"{title}. {' '.join(lines)}", body, css)


def labtrail(c):
    rows = [("LDL cholesterol", 0.80, c["amber"], "High"), ("Vitamin D", 0.17, c["amber"], "Low"), ("HbA1c", 0.50, c["mint"], "In range")]
    a = ""
    for i, (n, p, col, tag) in enumerate(rows):
        y = 46 + i * 40
        a += text(28, y + 5, n, 14, c["ink"], 550) + f'<rect x="154" y="{y-3}" width="150" height="7" rx="3.500" fill="{c["line"]}"/><rect x="199" y="{y-3}" width="60" height="7" fill="{c["mint"]}" opacity=".55"/><circle class="d" cx="{154+150*p}" cy="{y+.5}" r="8" fill="{col}" stroke="{c["faint"]}" stroke-width="3" style="--f:{75-150*p}px"/>'
        a += text(322, y + 5, tag, 13, col, 650)
    return card(c, "LabTrail", ["Turns scattered lab report PDFs into one health", "timeline, and answers questions about it."], "Next.js, FastAPI, PostgreSQL, Gemini", c["amber"], a,
                ".d{animation:d 1.2s cubic-bezier(.2,.8,.2,1) both}@keyframes d{from{transform:translateX(var(--f))}}")


def learncode(c):
    m = 'style="font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'
    a = f'''<g {m}>{text(28, 46, "for attempt in range(retries):", 13.5, c['soft'], 400, m)}{text(60, 70, "call(timeout=deadline)", 13.5, c['soft'], 400, m)}</g>
<rect x="42" y="54" width="3" height="22" fill="{c['coral']}"/>
<rect x="26" y="92" width="228" height="48" rx="10" fill="{c['sky']}"/>{text(40, 112, "Predict first:", 13, "#fff", 700)}{text(40, 130, "what happens on the third retry?", 13, "#fff", 500)}
<g class="y"><rect x="268" y="92" width="116" height="48" rx="10" fill="{c['bg']}" stroke="{c['line']}"/><path d="M283 116l6 6 11-12" fill="none" stroke="{c['mint']}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>{text(310, 121, "Checked", 14, c['ink'], 650)}</g>'''
    return card(c, "learn-code", ["An agent skill that teaches you the codebase", "you work in, with real bugs as practice."], "Node.js, Claude Code, Codex", c["sky"], a,
                ".y{animation:y .6s .9s ease-out both}@keyframes y{from{opacity:0;transform:translateX(-10px)}}")


def rag(c):
    a = ""
    for i, (dx, dy) in enumerate([(0, 0), (12, 10), (24, 20)]):
        a += f'<rect x="{34+dx}" y="{26+dy}" width="88" height="100" rx="7" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
    for i, wd in enumerate([60, 66, 52, 64, 44]):
        hot = i in (1, 2)
        a += f'<rect x="69" y="{61+i*15}" width="{wd}" height="{8 if hot else 6}" rx="3" fill="{c["mint"] if hot else c["line"]}"/>'
    a += f'<path class="f" d="M152 86C178 86 178 82 200 82" fill="none" stroke="{c["mint"]}" stroke-width="2.500" stroke-dasharray="5 5" stroke-linecap="round"/>'
    a += f'<rect x="206" y="28" width="150" height="30" rx="10" fill="{c["mint"]}"/>{text(219, 48, "Explain this chapter", 13, "#06281a" if c is DARK else "#fff", 650)}'
    a += f'<rect x="206" y="68" width="178" height="70" rx="10" fill="{c["bg"]}" stroke="{c["line"]}"/><rect x="220" y="83" width="146" height="6" rx="3" fill="{c["line"]}"/><rect x="220" y="97" width="118" height="6" rx="3" fill="{c["line"]}"/>{text(220, 126, "From your notes", 12.5, c["mint"], 650)}'
    return card(c, "RAG Education System", ["Upload your course files and study with a", "tutor that shows its sources."], "React, FastAPI, PostgreSQL, Gemini", c["mint"], a,
                ".f{animation:f 1.4s linear infinite}@keyframes f{to{stroke-dashoffset:-20}}")


def finance(c):
    a = ""
    heads = ["Read", "Edit", "Delete"]
    for i, h in enumerate(heads):
        a += text(178 + i * 78, 38, h, 13, c["soft"], 550, 'text-anchor="middle"')
    for r, (role, n) in enumerate([("Viewer", 1), ("Analyst", 2), ("Admin", 3)]):
        y = 64 + r * 35
        a += text(28, y + 5, role, 14.5, c["ink"], 600)
        for i in range(3):
            x = 178 + i * 78
            if i < n:
                a += f'<rect x="{x-29}" y="{y-13}" width="58" height="26" rx="8" fill="{c["coral"]}"/><path d="M{x-6} {y}l4.500 4.500 8-9" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/>'
            else:
                a += f'<rect x="{x-29}" y="{y-13}" width="58" height="26" rx="8" fill="none" stroke="{c["line"]}" stroke-width="1.5"/>'
    return card(c, "Finance Dashboard", ["Shared finance records where each role sees", "and changes only what it should."], "Next.js, FastAPI, PostgreSQL, Firebase", c["coral"], a)


if __name__ == "__main__":
    out = HERE / "assets"
    out.mkdir(exist_ok=True)
    for name, fn in dict(hero=hero, labtrail=labtrail, learncode=learncode, rag=rag, finance=finance).items():
        for mode, c in (("dark", DARK), ("light", LIGHT)):
            (out / f"{name}-{mode}.svg").write_text(fn(c))
