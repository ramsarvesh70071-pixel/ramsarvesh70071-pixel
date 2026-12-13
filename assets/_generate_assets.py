import random, math
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Courier New',monospace"
BG1, BG2, BG3 = "#07040f", "#120a33", "#0b0720"
PUR, CYA, MAG, LAV = "#a855f7", "#22d3ee", "#d946ef", "#c4b5fd"

def save(name, body):
    open(f"assets/{name}", "w", encoding="utf-8").write(body)

def defs_common():
    return f'''<defs>
<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PUR}"/><stop offset=".55" stop-color="{CYA}"/><stop offset="1" stop-color="{MAG}"/></linearGradient>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>text{{font-family:{FONT}}}</style>'''

# ---------------- HEADER ----------------
def header():
    W, H = 1200, 440
    r = random.Random(11)
    nodes = [(r.randint(20, W-20), r.randint(20, H-20)) for _ in range(62)]
    edges = []
    for i, (x1, y1) in enumerate(nodes):
        c = 0
        for j, (x2, y2) in enumerate(nodes):
            if j > i and math.hypot(x1-x2, y1-y2) < 165 and c < 3:
                edges.append((x1, y1, x2, y2)); c += 1
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs_common()]
    s.append(f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset=".5" stop-color="{BG2}"/><stop offset="1" stop-color="{BG1}"/></linearGradient>
<radialGradient id="gp" cx=".85" cy=".2" r=".6"><stop offset="0" stop-color="{PUR}" stop-opacity=".45"/><stop offset="1" stop-color="{PUR}" stop-opacity="0"/></radialGradient>
<radialGradient id="gc" cx=".12" cy=".85" r=".55"><stop offset="0" stop-color="{CYA}" stop-opacity=".35"/><stop offset="1" stop-color="{CYA}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{PUR}" stroke-opacity=".10"/></pattern>
<clipPath id="ty"><rect x="290" y="316" height="30"><animate attributeName="width" values="0;540;540;0;0" keyTimes="0;.45;.85;.95;1" dur="9s" repeatCount="indefinite"/></rect></clipPath>
<clipPath id="rnd"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>''')
    s.append(f'<g clip-path="url(#rnd)"><rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#gp)"/><rect width="{W}" height="{H}" fill="url(#gc)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>')
    # matrix rain
    chars = "01ABCDEF{}/;#$%"
    for k in range(26):
        x = 22 + k*46 + r.randint(-8, 8)
        n = r.randint(8, 14)
        t = "".join(f'<tspan x="{x}" dy="17">{r.choice(chars)}</tspan>' for _ in range(n))
        dur = r.uniform(7, 15); begin = -r.uniform(0, 14)
        col = CYA if k % 3 else PUR
        s.append(f'<text font-size="14" fill="{col}" opacity=".22" y="0"><animateTransform attributeName="transform" type="translate" values="0,-260;0,{H+40}" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>{t}</text>')
    # network
    for (x1, y1, x2, y2) in edges:
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="url(#bd)" stroke-opacity=".38"/>')
    for (x, y) in nodes:
        rr = r.choice([2, 2.5, 3, 4]); col = r.choice([CYA, PUR, MAG, "#ffffff"])
        d = r.uniform(2, 5); b = -r.uniform(0, 5)
        s.append(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{col}" filter="url(#glow)"><animate attributeName="opacity" values=".25;1;.25" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')
    # glass panel
    s.append(f'<rect x="60" y="92" width="1080" height="270" rx="22" fill="{BG3}" fill-opacity=".72" stroke="url(#bd)" stroke-width="1.6"/>')
    s.append(f'<rect x="60" y="92" width="1080" height="270" rx="22" fill="none" stroke="{CYA}" stroke-width="2.4" stroke-dasharray="220 2400" filter="url(#glow)"><animate attributeName="stroke-dashoffset" from="0" to="-2620" dur="7s" repeatCount="indefinite"/></rect>')
    # top bar
    s.append(f'<text x="64" y="52" font-size="26" font-weight="700" fill="url(#tg)" filter="url(#glow)">RS<tspan fill="{LAV}"> / DEV</tspan></text>')
    nav = ["Portfolio", "Projects", "Skills", "Connect"]
    x = 1136
    for i, n in enumerate(reversed(nav)):
        w = len(n)*9.2 + 30; x -= w
        act = (n == "Portfolio")
        s.append(f'<rect x="{x:.0f}" y="30" width="{w:.0f}" height="30" rx="15" fill="{PUR if act else BG3}" fill-opacity="{.28 if act else .6}" stroke="{PUR if act else "#3b2a6b"}"/>')
        s.append(f'<text x="{x+w/2:.0f}" y="50" font-size="14" text-anchor="middle" fill="{"#ffffff" if act else LAV}">{n}</text>')
        x -= 10
    # avatar
    s.append(f'<circle cx="185" cy="227" r="74" fill="none" stroke="url(#bd)" stroke-width="2" stroke-dasharray="10 8" opacity=".8"><animateTransform attributeName="transform" type="rotate" from="0 185 227" to="360 185 227" dur="14s" repeatCount="indefinite"/></circle>')
    s.append(f'<circle cx="185" cy="227" r="58" fill="{BG1}" stroke="{PUR}" stroke-width="2.5" filter="url(#glow)"/>')
    s.append(f'<text x="185" y="243" font-size="44" font-weight="800" text-anchor="middle" fill="url(#tg)" filter="url(#glow)">RS</text>')
    s.append(f'<circle cx="236" cy="278" r="9" fill="#22c55e" stroke="{BG1}" stroke-width="3"><animate attributeName="opacity" values="1;.4;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    # text
    s.append(f'<text x="290" y="205" font-size="58" font-weight="800" fill="url(#tg)" filter="url(#glow2)" letter-spacing="1">RAM SARVESH <tspan fill="{MAG}">//</tspan></text>')
    s.append(f'<text x="290" y="248" font-size="25" font-weight="700" fill="#ffffff" letter-spacing="2">FULL-STACK SOFTWARE ENGINEER</text>')
    s.append(f'<text x="290" y="282" font-size="16" fill="{LAV}" letter-spacing="1">AI  •  GENERATIVE AI  •  LLM  •  MOBILE  •  DESKTOP</text>')
    s.append(f'<text x="290" y="336" font-size="17" fill="{CYA}"><tspan fill="#22c55e">root@ramsarvesh</tspan><tspan fill="{LAV}">:~# </tspan>building the future with code</text>' .replace('<text ', '<text clip-path="url(#ty)" ', 1))
    s.append(f'<rect x="290" y="320" width="10" height="20" fill="{CYA}"><animate attributeName="x" values="290;830;830;290;290" keyTimes="0;.45;.85;.95;1" dur="9s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0;1" dur=".9s" repeatCount="indefinite"/></rect>')
    s.append(f'<text x="64" y="405" font-size="13" fill="{LAV}" opacity=".7">[ SYSTEM ONLINE ]  ::  ENCRYPTION: ENABLED  ::  CLEARANCE: ROOT</text>')
    s.append('</g></svg>')
    save("header.svg", "\n".join(s))

# ---------------- SECTION TITLES ----------------
def title(num, text, sub):
    W, H = 1200, 80
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs_common()]
    s.append(f'<defs><clipPath id="c"><rect x="40" y="62" width="1120" height="3"/></clipPath></defs>')
    s.append(f'<text x="40" y="42" font-size="30" font-weight="800" fill="{CYA}" filter="url(#glow)">[ {num} ]</text>')
    s.append(f'<text x="150" y="42" font-size="30" font-weight="800" fill="{MAG}">//</text>')
    s.append(f'<text x="195" y="42" font-size="30" font-weight="800" fill="url(#tg)" filter="url(#glow)" letter-spacing="3">{text}</text>')
    s.append(f'<text x="1160" y="40" font-size="14" fill="{LAV}" text-anchor="end" opacity=".8">{sub}</text>')
    s.append(f'<rect x="40" y="62" width="1120" height="2" fill="{PUR}" fill-opacity=".35"/>')
    s.append(f'<g clip-path="url(#c)"><rect x="-300" y="60" width="300" height="5" fill="url(#tg)" filter="url(#glow)"><animate attributeName="x" from="-300" to="1200" dur="3.2s" repeatCount="indefinite"/></rect></g>')
    s.append('</svg>')
    save(f"title-{num}.svg", "\n".join(s))

# ---------------- DIVIDER / FOOTER ----------------
def divider():
    W, H = 1200, 30
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs_common()]
    s.append(f'<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{PUR}" stop-opacity="0"/><stop offset=".5" stop-color="{CYA}"/><stop offset="1" stop-color="{PUR}" stop-opacity="0"/></linearGradient></defs>')
    s.append(f'<rect x="0" y="14" width="{W}" height="2" fill="url(#fade)"/>')
    s.append(f'<rect x="590" y="9" width="12" height="12" fill="{BG1}" stroke="{MAG}" stroke-width="2" transform="rotate(45 596 15)" filter="url(#glow)"/>')
    s.append(f'<circle r="3.5" cy="15" fill="#fff" filter="url(#glow)"><animate attributeName="cx" values="0;1200" dur="4s" repeatCount="indefinite"/></circle>')
    s.append('</svg>')
    save("divider.svg", "\n".join(s))

def footer():
    W, H = 1200, 220
    r = random.Random(5)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs_common()]
    s.append(f'<defs><linearGradient id="fbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG1}" stop-opacity="0"/><stop offset="1" stop-color="{PUR}" stop-opacity=".35"/></linearGradient><clipPath id="rr"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>')
    s.append(f'<g clip-path="url(#rr)"><rect width="{W}" height="{H}" fill="{BG1}"/><rect width="{W}" height="{H}" fill="url(#fbg)"/>')
    for i, (amp, col, dur) in enumerate([(26, PUR, 7), (20, CYA, 9), (14, MAG, 11)]):
        y = 150 + i*14
        p1 = f"M0 {y} " + " ".join(f"Q{x+150} {y-amp} {x+300} {y} T{x+600} {y}" for x in range(0, 1800, 600))
        s.append(f'<path d="{p1}" fill="none" stroke="{col}" stroke-width="2" opacity=".7" filter="url(#glow)"><animateTransform attributeName="transform" type="translate" values="0,0;-300,0;0,0" dur="{dur}s" repeatCount="indefinite"/></path>')
    for _ in range(26):
        x, y = r.randint(10, W-10), r.randint(8, 48)
        s.append(f'<circle cx="{x}" cy="{y}" r="{r.choice([1.5,2,3])}" fill="{r.choice([CYA,PUR,"#fff"])}"><animate attributeName="opacity" values=".2;1;.2" dur="{r.uniform(2,5):.1f}s" repeatCount="indefinite"/></circle>')
    s.append(f'<text x="600" y="78" font-size="30" font-weight="800" text-anchor="middle" fill="url(#tg)" filter="url(#glow2)" letter-spacing="4">CODE  •  CREATE  •  INNOVATE  •  REPEAT</text>')
    s.append(f'<text x="600" y="110" font-size="15" text-anchor="middle" fill="{LAV}">$ exit 0   // connection closed. see you in the next commit.</text>')
    s.append('</g></svg>')
    save("footer.svg", "\n".join(s))

# ---------------- CARDS ----------------
def card_frame(w, h, path):
    return f'''<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="16" fill="{BG3}" stroke="url(#bd)" stroke-width="1.4"/>
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="16" fill="none" stroke="{CYA}" stroke-width="2.4" stroke-dasharray="170 {2*(w+h)}" filter="url(#glow)"><animate attributeName="stroke-dashoffset" from="0" to="-{2*(w+h)+170}" dur="6s" repeatCount="indefinite"/></rect>
<rect x="1.5" y="1.5" width="{w-3}" height="38" rx="16" fill="{PUR}" fill-opacity=".14"/>
<circle cx="26" cy="21" r="5" fill="#ff5f56"/><circle cx="46" cy="21" r="5" fill="#ffbd2e"/><circle cx="66" cy="21" r="5" fill="#27c93f"/>
<text x="88" y="26" font-size="13" fill="{LAV}">{path}</text>'''

def project_card(fname, path, name, tag, lines, tech):
    w, h = 560, 310
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">', defs_common(), card_frame(w, h, path)]
    s.append(f'<text x="28" y="86" font-size="30" font-weight="800" fill="url(#tg)" filter="url(#glow)" letter-spacing="1">{name}</text>')
    tw = len(tag)*8.4 + 26
    s.append(f'<rect x="28" y="100" width="{tw:.0f}" height="24" rx="12" fill="{PUR}" fill-opacity=".22" stroke="{PUR}"/><text x="{28+tw/2:.0f}" y="117" font-size="12" text-anchor="middle" fill="#fff">{tag}</text>')
    for i, l in enumerate(lines):
        s.append(f'<text x="30" y="{152+i*24}" font-size="15" fill="#e9e3ff"><tspan fill="{CYA}">&gt; </tspan>{l}</text>')
    s.append(f'<line x1="28" y1="262" x2="{w-28}" y2="262" stroke="{PUR}" stroke-opacity=".4"/>')
    s.append(f'<text x="30" y="288" font-size="13" fill="{LAV}">TECH_STACK:<tspan fill="{CYA}"> {tech}</tspan></text>')
    s.append('</svg>')
    save(fname, "\n".join(s))

def profile_card():
    w, h = 560, 310
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">', defs_common(), card_frame(w, h, "~/system/profile.conf")]
    s.append(f'<text x="28" y="74" font-size="20" font-weight="800" fill="url(#tg)" filter="url(#glow)" letter-spacing="2">SYSTEM://PROFILE</text>')
    rows = [("name", "Ram Sarvesh"), ("role", "Full Stack Software Engineer"), ("focus", "AI  •  GenAI  •  LLM Apps"), ("builds", "Web  •  Android  •  Windows EXE"), ("motto", "Code. Create. Innovate.")]
    for i, (k, v) in enumerate(rows):
        y = 118 + i*34
        s.append(f'<text x="30" y="{y}" font-size="15" fill="{PUR}">{k:<7}</text><text x="112" y="{y}" font-size="15" fill="{LAV}">:</text><text x="130" y="{y}" font-size="15" fill="#ffffff">{v}</text>')
    s.append(f'<circle cx="34" cy="283" r="6" fill="#22c55e" filter="url(#glow)"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    s.append(f'<text x="50" y="288" font-size="14" fill="#22c55e">STATUS: ONLINE</text><text x="{w-28}" y="288" font-size="12" text-anchor="end" fill="{LAV}" opacity=".7">uid=0(root)</text>')
    s.append('</svg>')
    save("card-profile.svg", "\n".join(s))

def modules_card():
    w, h = 560, 310
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">', defs_common(), card_frame(w, h, "~/system/modules.lst")]
    s.append(f'<text x="28" y="74" font-size="20" font-weight="800" fill="url(#tg)" filter="url(#glow)" letter-spacing="2">LOADED_MODULES</text>')
    chips = ["Python", "React", "Node.js", "Express", "MongoDB", "LangChain", "LangGraph", "RAG", "AI Agents", "Gemini", "OpenAI", "Android", "Firebase", "TypeScript", "Tailwind"]
    x, y = 28, 100
    for i, c in enumerate(chips):
        cw = len(c)*8.6 + 24
        if x + cw > w - 24: x = 28; y += 40
        col = CYA if i % 2 else PUR
        s.append(f'<rect x="{x:.0f}" y="{y}" width="{cw:.0f}" height="28" rx="14" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".8"/><text x="{x+cw/2:.0f}" y="{y+19}" font-size="13" text-anchor="middle" fill="#fff">{c}</text>')
        x += cw + 10
    s.append(f'<text x="30" y="288" font-size="13" fill="{LAV}">$ lsmod | wc -l  <tspan fill="{CYA}">→ 15+ modules active</tspan></text>')
    s.append('</svg>')
    save("card-modules.svg", "\n".join(s))

header(); divider(); footer()
for n, t, sub in [("01", "ABOUT", "> cat identity.conf"), ("02", "ARSENAL", "> loading modules ..."), ("03", "PROJECTS", "> ls -la ~/projects"), ("04", "ANALYTICS", "> sudo ./scan --user"), ("05", "ACHIEVEMENTS", "> unlocked"), ("06", "CONNECT", "> ping ideas.world")]:
    title(n, t, sub)
project_card("card-rsmessenger.svg", "~/projects/rs-messenger", "RS MESSENGER", "REAL-TIME MESSAGING", ["Real-time messaging app", "Android application", "Firebase Cloud Messaging", "Push notifications", "Backend APIs"], "Android • FCM • REST APIs")
project_card("card-rsnotify.svg", "~/projects/rsnotify", "RSNOTIFY", "PUSH NOTIFICATION BACKEND", ["Custom push notification backend", "Web Push + Firebase Cloud Messaging", "VAPID key management", "Notification APIs", "Multi-platform architecture"], "Web Push • FCM • VAPID")
profile_card(); modules_card()
print("ok")
