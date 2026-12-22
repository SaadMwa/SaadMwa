"""Builds the static SVG artwork in assets/.  Run: python scripts/build_assets.py <simple-icons/icons dir>"""
import random, re, sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
BG, PANEL, LINE = "#070B17", "#0D1530", "#1E2A4A"
BLUE, CYAN, PURPLE, TEXT, MUTED = "#3B82F6", "#22D3EE", "#8B5CF6", "#F1F5F9", "#94A3B8"
SANS = "'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
ROLES = ["Full-Stack Software Engineer", "Backend Systems Developer",
         "AI Application Developer", "Software Product Builder"]

def svg(w, h, body, label, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<title>{label}</title><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset=".55" stop-color="{CYAN}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>'
            f'<radialGradient id="p"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".34"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="c"><stop offset="0" stop-color="{CYAN}" stop-opacity=".22"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>'
            f'</defs>{body}</svg>')

def text(x, y, s, size, fill=TEXT, weight=400, family=SANS, anchor="middle", extra=""):
    s = s.replace("&", "&amp;")
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'

def backdrop(w, h):
    random.seed(7)
    b = f'<clipPath id="f"><rect width="{w}" height="{h}" rx="20"/></clipPath><g clip-path="url(#f)"><rect width="{w}" height="{h}" fill="{BG}"/>'
    b += "".join(f'<path d="M{x} 0V{h}" stroke="{LINE}" stroke-opacity=".45"/>' for x in range(40, w, 40))
    b += "".join(f'<path d="M0 {y}H{w}" stroke="{LINE}" stroke-opacity=".45"/>' for y in range(40, h, 40))
    b += f'<ellipse cx="{w*.12}" cy="0" rx="{w*.42}" ry="{h*.8}" fill="url(#p)"/><ellipse cx="{w*.9}" cy="{h}" rx="{w*.42}" ry="{h*.8}" fill="url(#c)"/>'
    for i in range(14):
        y = random.choice([40, h-40, h-80] if h > 300 else [h//2]); d = random.uniform(7, 13)
        b += (f'<rect class="pk" x="-90" y="{y-1}" width="70" height="2" fill="url(#g)" '
              f'style="animation-duration:{d:.1f}s;animation-delay:-{random.uniform(0,d):.1f}s"/>')
    return b + "</g>"

def hero(w, h, name_size, role_size, tag_lines, typing_size, name):
    cx = w / 2
    css = (f".pk{{opacity:.55;animation:run linear infinite}}@keyframes run{{to{{transform:translateX({w+180}px)}}}}"
           ".r{opacity:0;animation:show 16s linear infinite}.r0{opacity:1}"
           "@keyframes show{0%{opacity:1}24%{opacity:1}25%,100%{opacity:0}}"
           ".w{animation:type 16s infinite}@keyframes type{0%{transform:scaleX(0);animation-timing-function:steps(28,end)}9%,22%{transform:scaleX(1)}25%,100%{transform:scaleX(0)}}"
           ".w{transform-box:fill-box;transform-origin:left}.cur{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}")
    y = h * .27
    b = backdrop(w, h)
    b += text(cx, y, "SAAD TARIQ", name_size, TEXT, 800, extra=f'letter-spacing="{name_size*.08:.0f}"')
    y += role_size * 2.1
    b += text(cx, y, "FULL-STACK SOFTWARE ENGINEER", role_size, "url(#g)", 700, extra='letter-spacing="3"') if False else \
         text(cx, y, "FULL-STACK SOFTWARE ENGINEER", role_size, CYAN, 700, extra='letter-spacing="3"')
    y += role_size * 1.1
    b += f'<rect x="{cx-60}" y="{y}" width="120" height="3" rx="2" fill="url(#g)"/>'
    y += role_size * 1.7
    for line in tag_lines:
        b += text(cx, y, line, role_size * .78, MUTED); y += role_size * 1.15
    y += typing_size * 1.4
    cw = typing_size * .6
    for i, r in enumerate(ROLES):
        s = "> " + r; tw = len(s) * cw; x = cx - tw / 2
        delay = f"animation-delay:{i*4 - 16 if i else 0}s"
        b += (f'<clipPath id="t{i}"><rect class="w" style="{delay}" x="{x}" y="{y-typing_size}" width="{tw+2}" height="{typing_size*1.5}"/></clipPath>'
              f'<g class="r r{i}" style="{delay}"><g clip-path="url(#t{i})">'
              + text(x, y, s, typing_size, TEXT, 500, MONO, "start", f'textLength="{tw}" lengthAdjust="spacingAndGlyphs"')
              + f'</g><rect class="cur" x="{x+tw+6}" y="{y-typing_size*.85}" width="{cw*.7}" height="{typing_size}" fill="{CYAN}"/></g>')
    b += f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="20" fill="none" stroke="{LINE}"/>'
    label = "Saad Tariq, Full-Stack Software Engineer. " + " ".join(tag_lines)
    (OUT / name).write_text(svg(w, h, b, label, css))

hero(1200, 440, 76, 24, ["Building scalable applications, intelligent systems, and software that solves real problems."], 22, "hero.svg")
hero(600, 440, 58, 22, ["Building scalable applications, intelligent", "systems, and software that solves", "real problems."], 21, "hero-mobile.svg")

(OUT / "divider.svg").write_text(svg(1200, 8,
    f'<rect y="3" width="1200" height="2" fill="url(#g)" opacity=".35"/><rect class="s" x="-220" y="2" width="220" height="4" rx="2" fill="url(#g)"/>',
    "divider", ".s{animation:s 6s ease-in-out infinite}@keyframes s{to{transform:translateX(1420px)}}"))

def card(file, title, kind, steps):
    w, h = 1200, 210
    b = f'<rect width="{w}" height="{h}" rx="18" fill="{PANEL}"/><ellipse cx="1080" cy="0" rx="380" ry="150" fill="url(#p)"/><rect x="34" y="34" width="6" height="42" rx="3" fill="url(#g)"/>'
    b += text(56, 68, title, 36, TEXT, 700, anchor="start") + text(1166, 66, kind, 19, CYAN, 600, anchor="end")
    n = len(steps); gap = 44; bw = (1132 - gap * (n - 1)) / n
    for i, (a, s) in enumerate(steps):
        x = 34 + i * (bw + gap)
        b += f'<rect x="{x}" y="108" width="{bw}" height="70" rx="12" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>'
        b += text(x + bw / 2, 139, a, 20, TEXT, 600) + text(x + bw / 2, 163, s, 15, MUTED)
        if i < n - 1:
            b += f'<path class="d" d="M{x+bw+4} 143H{x+bw+gap-4}" stroke="{CYAN}" stroke-width="3" stroke-dasharray="6 6"/>'
    (OUT / file).write_text(svg(w, h, b, f"{title}: " + " to ".join(a for a, _ in steps),
                                ".d{animation:d 1.2s linear infinite}@keyframes d{to{stroke-dashoffset:-24}}"))

card("card-clientmanager.svg", "Client Manager", "FULL-STACK · AUTH · DATA MODELING",
     [("React 19", "TanStack Query"), ("Security layer", "CORS · CSRF · rate limit"), ("Express + TS", "REST API"), ("MongoDB", "per-user data")])
card("card-vidaai.svg", "VidaAI", "AI · BACKGROUND JOBS · REAL-TIME",
     [("Next.js", "create request"), ("Express API", "enqueue job"), ("BullMQ + Redis", "worker process"), ("LLM", "OpenAI → Gemini"), ("Socket.IO", "live progress")])
card("card-business-ai.svg", "AI Business Management", "AI AGENT · ROLE CHECKS · ANALYTICS",
     [("Plain English", "user command"), ("Intent + plan", "structured steps"), ("Governor", "role · risk · confirm"), ("Executor", "tool registry"), ("MongoDB", "audit and data")])
card("card-smtp.svg", "SMTP Classifier", "EMAIL INFRASTRUCTURE · RESILIENCE",
     [("SMTP in", "Haraka server"), ("Plugin", "parse + cache"), ("Local LLM", "Ollama · breaker"), ("Tagged header", "X-Classification"), ("Relay", "upstream SMTP")])

ICONS = Path(sys.argv[1])
ROWS = [("Languages", [("javascript","JavaScript"),("typescript","TypeScript"),("python","Python")]),
        ("Frontend", [("react","React"),("nextdotjs","Next.js"),("html5","HTML"),("css3","CSS"),("tailwindcss","Tailwind CSS")]),
        ("Backend", [("nodedotjs","Node.js"),("express","Express.js"),(None,"REST APIs"),("jsonwebtokens","Auth / JWT"),("socketdotio","WebSockets")]),
        ("Data", [("mongodb","MongoDB"),("postgresql","PostgreSQL"),("redis","Redis"),(None,"BullMQ")]),
        ("Infra & tools", [("docker","Docker"),("git","Git")]),
        ("AI", [("googlegemini","Gemini API"),(None,"LLM integration")])]

def stack(file, w, per_row, label_w):
    cell = (w - label_w - 20) / per_row
    y = 18; b = ""
    for title, items in ROWS:
        lines = -(-len(items) // per_row); rh = lines * 92
        b += text(24, y + 46, title, 20, CYAN, 700, anchor="start")
        for i, (slug, name) in enumerate(items):
            x = label_w + (i % per_row) * cell + cell / 2; iy = y + (i // per_row) * 92 + 8
            b += f'<rect x="{x-cell/2+6}" y="{iy}" width="{cell-12}" height="78" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
            if slug:
                path = re.search(r'<path d="([^"]+)"', (ICONS / f"{slug}.svg").read_text()).group(1)
                b += f'<path transform="translate({x-15},{iy+10}) scale(1.25)" d="{path}" fill="{TEXT}"/>'
            else:
                b += text(x, iy + 34, "{ }", 22, CYAN, 700, MONO)
            b += text(x, iy + 65, name, 15, MUTED)
        y += rh + 8
    alt = "; ".join(f"{t}: " + ", ".join(n for _, n in i) for t, i in ROWS).replace("&", "and")
    (OUT / file).write_text(svg(w, y + 8, f'<rect width="{w}" height="{y+8}" rx="18" fill="{BG}"/>' + b, alt))

stack("stack.svg", 1200, 5, 210)
stack("stack-mobile.svg", 600, 3, 170)
