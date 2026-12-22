"""Writes assets/stats.svg from public GitHub data.  Standard library only."""
import datetime as dt, json, os, re, urllib.request
from pathlib import Path

USER = "SaadMwa"
# Language share is measured over source files in these repositories only.
REPOS = ["ClientManager-Backend", "ClientManager-frontend", "Vida_AI-",
         "AI-SaaS-Business-Management-Backend", "AI-SaaS-Business-Management-Frontend", "SMTP"]
EXT = {".ts": "TypeScript", ".tsx": "TypeScript", ".js": "JavaScript", ".jsx": "JavaScript",
       ".mjs": "JavaScript", ".css": "CSS", ".html": "HTML", ".py": "Python", ".sh": "Shell"}
SKIP = re.compile(r"(^|/)(node_modules|dist|build|\.next|coverage)/|\.min\.|\.d\.ts$")
COLORS = ["#3B82F6", "#22D3EE", "#8B5CF6", "#60A5FA", "#A78BFA", "#94A3B8"]
TOKEN = os.environ.get("GITHUB_TOKEN")

def get(url, data=None):
    headers = {"User-Agent": USER}
    if TOKEN and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=60) as r:
        return r.read().decode()

def calendar():
    if TOKEN and os.environ.get("GITHUB_ACTIONS"):
        q = ('{user(login:"%s"){contributionsCollection{contributionCalendar{'
             'weeks{contributionDays{date contributionCount}}}}}}' % USER)
        d = json.loads(get("https://api.github.com/graphql", json.dumps({"query": q}).encode()))
        weeks = d["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        return {x["date"]: x["contributionCount"] for w in weeks for x in w["contributionDays"]}
    html = get(f"https://github.com/users/{USER}/contributions")
    ids = {i: d for d, i in re.findall(r'data-date="([\d-]+)" id="([^"]+)"', html)}
    days = {}
    for i, tip in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html):
        if i in ids:
            m = re.match(r"\s*(\d+)", tip)
            days[ids[i]] = int(m.group(1)) if m else 0
    if not days:
        raise SystemExit("could not read the contribution calendar; keeping the old image")
    return days

def languages():
    size = {}
    for repo in REPOS:
        tree = json.loads(get(f"https://api.github.com/repos/{USER}/{repo}/git/trees/HEAD?recursive=1"))
        for f in tree["tree"]:
            lang = EXT.get(os.path.splitext(f["path"])[1].lower())
            if f["type"] == "blob" and lang and not SKIP.search(f["path"]):
                size[lang] = size.get(lang, 0) + f["size"]
    total = sum(size.values())
    top = sorted(size.items(), key=lambda kv: -kv[1])[:5]
    return [(k, v / total * 100) for k, v in top]

def main():
    days = calendar()
    dates = sorted(days)
    counts = [days[d] for d in dates]
    total, active = sum(counts), sum(c > 0 for c in counts)
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    weeks = [sum(counts[i:i + 7]) for i in range(0, len(counts), 7)]
    peak = max(weeks) or 1
    pts = [(40 + i * 1120 / (len(weeks) - 1), 330 - v / peak * 130) for i, v in enumerate(weeks)]
    line = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)

    def t(x, y, s, size, fill="#94A3B8", weight=400, anchor="middle"):
        return (f'<text x="{x}" y="{y}" font-family="\'Segoe UI\',Inter,Helvetica,Arial,sans-serif" font-size="{size}" '
                f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>')

    b = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 510" width="1200" height="510" role="img" '
         f'aria-label="{total} public contributions on {active} days in the last year">'
         '<defs><linearGradient id="a" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#22D3EE" stop-opacity=".35"/>'
         '<stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></linearGradient></defs>'
         '<rect width="1200" height="510" rx="18" fill="#070B17"/>')
    for x, n, label in ((220, total, "contributions, last 12 months"), (600, active, "active days"), (980, longest, "longest streak (days)")):
        b += t(x, 80, f"{n:,}", 54, "#F1F5F9", 800) + t(x, 115, label, 22)
    b += t(40, 170, "Weekly contribution activity", 20, "#22D3EE", 700, "start")
    b += f'<path d="{line}L1160 330L40 330Z" fill="url(#a)"/><path d="{line}" fill="none" stroke="#22D3EE" stroke-width="3" stroke-linejoin="round"/>'
    b += t(40, 358, dt.date.fromisoformat(dates[0]).strftime("%b %Y"), 16, anchor="start")
    b += t(1160, 358, dt.date.fromisoformat(dates[-1]).strftime("%b %Y"), 16, anchor="end")
    b += t(40, 405, "Source code by language · featured projects", 20, "#22D3EE", 700, "start")
    langs = languages()
    shown = sum(p for _, p in langs)
    x = 40
    for i, (name, p) in enumerate(langs):
        w = p / shown * 1120
        b += f'<rect x="{x:.1f}" y="424" width="{w:.1f}" height="16" fill="{COLORS[i]}"/>'
        x += w
        lx = 40 + i * 228
        b += f'<circle cx="{lx+8}" cy="473" r="8" fill="{COLORS[i]}"/>' + t(lx + 24, 480, f"{name} {p:.1f}%", 20, "#F1F5F9", anchor="start")
    out = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"
    out.write_text(b + "</svg>", encoding="utf-8")
    print(total, active, longest, langs)

if __name__ == "__main__":
    main()
