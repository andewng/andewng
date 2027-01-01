#!/usr/bin/env python3
"""Builds the SVG cards in assets/ for the profile README.

    python3 tools/build_cards.py

Each SVG is self-contained (no external fonts, images or scripts) so GitHub
can show it through an <img> tag. Animations respect prefers-reduced-motion.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
STYLE = f"""
text{{font-family:{FONT}}}
.m{{font-family:{MONO}}}
@media (prefers-reduced-motion:no-preference){{
.blink{{animation:b 1.1s steps(2) infinite}}
.bob{{animation:f 3.4s ease-in-out infinite}}
.pulse{{animation:p 2.4s ease-in-out infinite}}
.wave rect{{animation:w 1.2s ease-in-out infinite;transform-origin:center;transform-box:fill-box}}
.d1{{animation-delay:-.4s}}.d2{{animation-delay:-.9s}}.d3{{animation-delay:-1.5s}}.d4{{animation-delay:-2.1s}}
}}
@keyframes b{{50%{{opacity:0}}}}
@keyframes f{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-5px)}}}}
@keyframes p{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
@keyframes w{{0%,100%{{transform:scaleY(.35)}}50%{{transform:scaleY(1)}}}}
"""

INK, DIM, FAINT, PANEL, LINE = "#f5f7fb", "#a7afbf", "#6b7386", "#171b24", "#2a3040"


# ------------------------------------------------------------ primitives
def T(x, y, s, size, fill=INK, w=400, anchor="start", cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}"{c} font-size="{size}" font-weight="{w}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def R(x, y, w, h, r=0, fill="none", stroke=None, sw=1.5, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st} {extra}/>'


def C(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def P(d, stroke, sw=2, fill="none", extra=""):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def G(x, y, body, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<g transform="translate({x},{y})"><g{c}>{body}</g></g>'


def window(x, y, w, h, title="", accent="#fff", body=""):
    """A dark app window with traffic lights."""
    s = R(x, y, w, h, 16, "#0f1219", LINE, 1.5, 'filter="url(#sh)"')
    s += C(x + 22, y + 22, 6, "#ff5f57") + C(x + 42, y + 22, 6, "#febc2e") + C(x + 62, y + 22, 6, "#28c840")
    if title:
        s += T(x + w / 2, y + 27, title, 15, DIM, 500, "middle")
    s += f'<line x1="{x}" y1="{y + 44}" x2="{x + w}" y2="{y + 44}" stroke="{LINE}"/>'
    return s + body


def svg(name, w, h, glow, body, label):
    doc = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
<defs>
<clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121621"/><stop offset="1" stop-color="#0a0c12"/></linearGradient>
<radialGradient id="glow" cx=".78" cy=".3" r=".8"><stop offset="0" stop-color="{glow}" stop-opacity=".32"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#000" flood-opacity=".55"/></filter>
</defs>
<style>{STYLE}</style>
<g clip-path="url(#card)">
<rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="{w}" height="{h}" fill="url(#glow)"/>
{body}
</g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="21.5" fill="none" stroke="#262c3a" stroke-width="1.5"/>
</svg>'''
    (OUT / f"{name}.svg").write_text(doc)


def footer(x, y, icon, color, title, tagline, stack, tsize=56, gsize=28):
    """App icon + name + tagline + stack, the same on every card."""
    s = R(x, y, 110, 110, 26, color, extra='filter="url(#sh)"') + G(x, y, icon)
    s += T(x + 140, y + 52, title, tsize, INK, 800, extra='letter-spacing="-1.5"')
    s += T(x + 142, y + 96, tagline, gsize, DIM, 400)
    s += T(x, y + 165, stack, 24, FAINT, 400)
    return s


# ------------------------------------------------------------ header
def header():
    b = T(90, 200, "Andrew", 120, INK, 800, extra='letter-spacing="-4"')
    # a small agent graph on the right
    nodes = [(830, 110, "#f97316"), (1000, 80, "#8b5cf6"), (1090, 200, "#10b981"), (900, 240, "#3b82f6")]
    hub = (960, 165)
    for i, (x, y, c) in enumerate(nodes):
        b += f'<line x1="{hub[0]}" y1="{hub[1]}" x2="{x}" y2="{y}" stroke="{c}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="4 6"/>'
    b += C(hub[0], hub[1], 34, "#1c2130", 'stroke="#3a4257" stroke-width="2"')
    b += T(hub[0], hub[1] + 7, "AI", 20, INK, 700, "middle")
    for i, (x, y, c) in enumerate(nodes):
        b += G(0, 0, C(x, y, 22, c) + C(x - 7, y - 2, 3.2, "#0b0d12") + C(x + 7, y - 2, 3.2, "#0b0d12"),
               f"bob d{i + 1}")
    svg("header", 1200, 320, "#4f5fd6", b, "Andrew")


# ------------------------------------------------------------ featured cards (1200 x 820)
def crew():
    bots = [("Researcher", "#3b82f6", "Looking up flights", True),
            ("Builder", "#a855f7", "Running the tests", True),
            ("Outreach", "#10b981", "Sent 5 emails", False),
            ("Designer", "#f59e0b", "Waiting for approval", False)]
    side = ""
    for i, (n, c, st, live) in enumerate(bots):
        y = 80 + i * 78
        side += R(70, y, 330, 64, 12, "#1a1f2b" if i == 1 else "none")
        side += C(106, y + 32, 20, c) + C(99, y + 29, 2.8, "#0b0d12") + C(113, y + 29, 2.8, "#0b0d12")
        side += T(140, y + 28, n, 20, INK, 600) + T(140, y + 52, st, 16, DIM)
        if live:
            side += C(378, y + 32, 6, "#22c55e", 'class="pulse"')
    chat = (R(460, 80, 420, 56, 14, "#1f2533") + T(482, 115, "Make the sign-in page pass its tests", 17, INK))
    chat += (R(560, 152, 320, 56, 14, "#2b1f47") + T(580, 187, "On it, working on my computer ▸", 17, "#d8c8ff"))
    vm = window(920, 70, 220, 330, "cloud VM", body=(
        T(938, 140, "$ npm test", 16, "#cbd5e1", cls="m")
        + "".join(T(938, 172 + i * 30, "✓ " + t, 16, "#4ade80", cls="m") for i, t in enumerate(["sign-in", "session", "reset"]))
        + T(938, 262, "$ git push", 16, "#cbd5e1", cls="m") + R(1052, 248, 10, 18, 1, "#e2e8f0", extra='class="blink"')
        + R(938, 300, 184, 80, 10, "#151a24", LINE) + T(1030, 347, "bot’s own screen", 14, FAINT, anchor="middle")))
    chat += R(460, 230, 420, 170, 14, "#141823", LINE) + T(482, 262, "Schedule", 15, FAINT, 600)
    for i, (d, t) in enumerate([("Mon 9:00", "Check new leads"), ("Daily 18:00", "Summarise inbox"), ("Fri 17:00", "Weekly report")]):
        chat += T(482, 296 + i * 34, d, 16, "#93c5fd", cls="m") + T(620, 296 + i * 34, t, 17, INK)
    icon = C(55, 58, 30, "#0b0d12", 'opacity=".25"') + C(44, 52, 6, "#fff") + C(66, 52, 6, "#fff") + P("M40 72 Q55 84 70 72", "#fff", 5)
    b = side + chat + vm + footer(70, 560, icon, "#f97316", "Crew", "A team of AI bots, each on its own computer.", "Electron · TypeScript · Swift · Claude Code")
    svg("crew", 1200, 780, "#f97316", b, "Crew: a desktop app for a team of AI agent bots. Private repository.")


def apexsocial():
    comp = window(70, 70, 470, 360, "Create content", body=(
        T(95, 150, "Source post", 15, FAINT, 600)
        + R(95, 165, 420, 110, 12, "#171b26", LINE)
        + T(115, 200, "Golden hour at the rooftop bar 🌇", 18, INK)
        + T(115, 230, "New menu drops Friday. Tag a friend!", 17, DIM)
        + R(95, 295, 130, 110, 12, "#2d1b4e") + P("M110 385 L150 335 L175 360 L195 340 L215 385 Z", "#a78bfa", 0, "#a78bfa")
        + C(200, 320, 10, "#fbbf24")
        + R(245, 355, 270, 50, 12, "#7c3aed") + T(380, 387, "Review & publish", 18, "#fff", 600, "middle")))
    ig = R(620, 70, 250, 360, 16, "#0f1219", LINE, extra='filter="url(#sh)"')
    ig += R(640, 90, 28, 28, 8, "#e1306c") + T(680, 111, "Instagram", 17, INK, 600)
    ig += R(640, 135, 210, 210, 10, "#2d1b4e") + P("M660 325 L720 250 L755 290 L785 262 L830 325 Z", "#c084fc", 0, "#c084fc")
    ig += T(640, 372, "Cropped to 4:5 for Instagram", 14, DIM) + C(648, 405, 6, "#22c55e") + T(662, 410, "Live", 14, "#86efac")
    fb = R(900, 70, 240, 360, 16, "#0f1219", LINE, extra='filter="url(#sh)"')
    fb += R(920, 90, 28, 28, 14, "#1877f2") + T(960, 111, "Facebook Page", 17, INK, 600)
    fb += R(920, 135, 200, 150, 10, "#2d1b4e") + P("M935 275 L990 205 L1020 240 L1050 215 L1105 275 Z", "#c084fc", 0, "#c084fc")
    fb += T(920, 315, "Original image kept", 14, DIM) + C(928, 405, 6, "#22c55e") + T(942, 410, "Live", 14, "#86efac")
    icon = P("M28 86 L55 28 L82 86 Z", "#fff", 0, "#fff") + P("M44 86 L55 62 L66 86 Z", "#7c3aed", 0, "#7c3aed")
    b = comp + ig + fb + footer(70, 560, icon, "#7c3aed", "ApexSocial", "Write one post, publish it everywhere.", "Python · FastAPI · SQLite · Meta Graph API · OpenAI")
    svg("apexsocial", 1200, 780, "#8b5cf6", b, "ApexSocial: a self-hosted social media manager. Private repository.")


def submerge():
    # a desktop with the listening pill, a waveform, pointer annotation and a mode switch
    d = R(70, 60, 1060, 400, 18, "#0e2a4a", extra='filter="url(#sh)"')
    d += P("M70 330 C 300 250 520 400 760 300 S 1050 240 1130 280 L1130 460 L70 460 Z", "#1d5fa8", 0, "#1d5fa8", 'opacity=".55"')
    d += P("M70 380 C 320 320 560 440 820 360 S 1060 330 1130 350 L1130 460 L70 460 Z", "#2b8fe0", 0, "#2b8fe0", 'opacity=".45"')
    d += R(70, 60, 1060, 32, 0, "#0b1f38", extra='opacity=".85"') + T(96, 82, "Finder   File   Edit   View", 14, "#cfe3ff")
    pill = R(490, 115, 220, 52, 26, "#0b0d12", extra='opacity=".92"') + C(522, 141, 14, "#38bdf8")
    bars = "".join(R(552 + i * 12, 128, 6, 26, 3, "#7dd3fc", extra=f'class="d{i % 5}"') for i in range(12))
    d += pill + f'<g class="wave">{bars}</g>'
    d += R(420, 190, 360, 56, 14, "#0b0d12", extra='opacity=".9"') + T(600, 226, "“Open my notes and add milk”", 19, INK, 500, "middle")
    # pointer annotation
    d += R(180, 290, 190, 100, 14, "#f8fafc", extra='opacity=".12"') + P("M160 280 C 150 330 230 410 400 360", "#f87171", 3, extra='stroke-dasharray="6 7"')
    d += P("M395 352 L404 361 L392 368", "#f87171", 3)
    d += G(0, 0, P("M860 300 L860 340 L870 330 L878 348 L884 345 L876 328 L890 328 Z", "#fff", 1.5, "#0b0d12"), "bob")
    # mode switch
    d += R(900, 380, 200, 50, 25, "#0b0d12", extra='opacity=".9"') + R(904, 384, 96, 42, 21, "#1e293b")
    d += T(952, 411, "Float", 17, DIM, 500, "middle") + R(1000, 384, 96, 42, 21, "#0ea5e9") + T(1048, 411, "Dive", 17, "#fff", 700, "middle")
    icon = C(55, 55, 30, "#fff", 'opacity=".2"') + P("M25 62 C 38 48 48 76 62 60 S 80 52 88 58", "#fff", 5) + C(55, 38, 8, "#fff")
    b = d + footer(70, 560, icon, "#0284c7", "Submerge", "A voice-and-screen agent for macOS.", "Swift · Accessibility · Speech · Claude")
    svg("submerge", 1200, 780, "#0ea5e9", b, "Submerge: a macOS agent you talk to. It sees the screen and acts. Private repository.")


def voyage():
    steps = ["Enquiry", "Quantities", "Prices", "Approval", "Send"]
    d = ""
    for i, s in enumerate(steps):
        x = 120 + i * 240
        done = i < 3
        if i:
            d += f'<line x1="{x - 218}" y1="110" x2="{x - 22}" y2="110" stroke="{"#3b82f6" if i <= 3 else LINE}" stroke-width="3"/>'
        d += C(x, 110, 18, "#3b82f6" if done else ("#0f1219" if i > 3 else "#1e3a8a"), f'stroke="#3b82f6" stroke-width="3"' + (' class="pulse"' if i == 3 else ""))
        if done:
            d += P(f"M{x - 7} 110 L{x - 2} 116 L{x + 8} 104", "#fff", 3)
        d += T(x, 158, s, 18, INK if i <= 3 else FAINT, 600, "middle")
    d += R(70, 200, 1060, 260, 16, "#0f1219", LINE, extra='filter="url(#sh)"')
    d += T(100, 242, "MV Ocean Pioneer · accommodation refit", 20, INK, 700) + T(1100, 242, "Q-2026-007", 16, FAINT, anchor="end", cls="m")
    rows = [("A60 bulkhead insulation", "180 sqm", "$80.00", "past quote"),
            ("Single leaf door, B15", "24 no.", "$1,050.00", "past quote"),
            ("Double berth bunk c/w drawers", "12 no.", "$1,650.00", "typed in"),
            ("Karaoke system", "1 set", "$2,500.00", "needs a look")]
    for i, (a, q, p, src) in enumerate(rows):
        y = 290 + i * 42
        d += f'<line x1="100" y1="{y - 24}" x2="1100" y2="{y - 24}" stroke="{LINE}"/>'
        d += T(100, y, a, 18, INK) + T(640, y, q, 18, DIM, cls="m") + T(860, y, p, 18, INK, 600, "end", cls="m")
        col = {"past quote": "#60a5fa", "typed in": "#a7afbf", "needs a look": "#fbbf24"}[src]
        d += R(900, y - 20, 180, 28, 14, col, extra='opacity=".14"') + T(990, y, src, 15, col, 600, "middle")
    icon = P("M55 24 L55 86 M35 40 L75 40 M25 66 C 30 88 80 88 85 66", "#fff", 6) + C(55, 24, 7, "#fff")
    b = d + footer(70, 560, icon, "#1d4ed8", "Voyage", "From a client’s enquiry to a priced quotation.", "Python · Swift · Excel automation")
    svg("voyage", 1200, 780, "#2563eb", b, "Voyage: turns a client's enquiry and Excel list into a priced quotation. Private repository.")


# ------------------------------------------------------------ grid cards (800 x 560)
def small(name, color, title, tagline, stack, art, label):
    b = art + T(50, 440, title, 44, INK, 800, extra='letter-spacing="-1"') + T(52, 480, tagline, 21, DIM) + T(52, 522, stack, 18, FAINT)
    svg(name, 800, 560, color, b, label)


def jarvis():
    a = R(310, 40, 180, 56, 28, "#1f2533", LINE) + T(400, 75, "“Hey Jarvis…”", 19, INK, 500, "middle")
    a += P("M400 96 L400 130", "#fbbf24", 2.5)
    a += R(320, 130, 160, 50, 12, "#3a2a06", "#fbbf24") + T(400, 162, "router", 18, "#fde68a", 600, "middle", cls="m")
    tiers = [("Rules", "instant, no AI"), ("Fast model", "quick answers"), ("Claude Code", "real work")]
    for i, (t, s) in enumerate(tiers):
        x = 60 + i * 240
        a += P(f"M400 180 C 400 205 {x + 100} 200 {x + 100} 225", "#fbbf24", 2, extra='stroke-opacity=".6"')
        a += R(x, 225, 200, 76, 12, "#151a24", LINE) + T(x + 100, 258, t, 19, INK, 600, "middle") + T(x + 100, 285, s, 15, DIM, anchor="middle")
    a += R(60, 325, 680, 50, 12, "#1b1430", "#7c3aed") + T(400, 357, "Obsidian vault · shared memory", 17, "#ddd6fe", 600, "middle")
    small("jarvis", "#f59e0b", "Jarvis", "A Claude agentic OS for the Mac.", "Python · FastAPI · Swift · Obsidian", a,
          "Jarvis: a voice-driven Claude assistant for the Mac with Obsidian memory. Private repository.")


def ultron():
    a = ""
    lanes = [("you", "#e2e8f0", ["Fix login bug"]), ("main", "#ef4444", ["Read LoginForm", "Changed LoginForm", "Ran the tests"]),
             ("helper", "#f97316", ["Searched repo", "Reported back"])]
    for r, (who, c, cards) in enumerate(lanes):
        y = 50 + r * 110
        a += C(70, y + 32, 18, c) + T(70, y + 80, who, 14, DIM, anchor="middle")
        for i, t in enumerate(cards):
            x = 120 + i * 215 + (110 if r == 2 else 0)
            a += R(x, y, 190, 64, 12, "#151a24", c if i == len(cards) - 1 and r == 1 else LINE)
            a += T(x + 16, y + 39, t, 17, INK, 500)
            if i:
                a += P(f"M{x - 22} {y + 32} L{x - 4} {y + 32}", c, 2) + P(f"M{x - 10} {y + 26} L{x - 4} {y + 32} L{x - 10} {y + 38}", c, 2)
    a += P("M335 224 C 335 250 420 240 440 260", "#f97316", 2, extra='stroke-dasharray="5 6"')
    a += R(560, 62, 190, 40, 20, "#3f1014") + C(582, 82, 6, "#ef4444", 'class="pulse"') + T(598, 88, "Live · step 6", 16, "#fecaca", 600)
    small("ultron", "#ef4444", "Ultron", "Its own agent harness, and it teaches itself.", "JavaScript · Electron · Claude · Codex", a,
          "Ultron: an agent harness that teaches itself, shown as a canvas of steps. Private repository.")


def quantme():
    import random
    random.seed(7)
    a = R(50, 40, 700, 330, 16, "#0f1219", LINE)
    a += T(80, 85, "NVDA", 24, INK, 800) + T(170, 85, "+2.1% today", 18, "#4ade80", 600, cls="m")
    a += R(600, 58, 120, 40, 20, "#14532d") + T(660, 85, "BUY", 18, "#86efac", 800, "middle")
    p = 285
    for i in range(26):
        o = p
        p = p + random.uniform(-16, 13)
        hi, lo = min(o, p) - random.uniform(3, 12), max(o, p) + random.uniform(3, 12)
        x = 85 + i * 24
        col = "#4ade80" if p < o else "#f87171"
        a += f'<line x1="{x + 6}" y1="{hi:.0f}" x2="{x + 6}" y2="{lo:.0f}" stroke="{col}" stroke-width="2"/>'
        a += R(x, round(min(o, p)), 12, max(3, round(abs(p - o))), 2, col)
    a += f'<line x1="80" y1="300" x2="720" y2="300" stroke="#60a5fa" stroke-dasharray="6 6"/>' + T(715, 292, "support", 14, "#93c5fd", anchor="end")
    a += T(80, 350, "Technicals ✓   Fundamentals ✓   News ✓", 16, DIM, cls="m")
    small("quantme", "#22c55e", "QuantMe", "Stock research made easy for beginners.", "Python · backtesting · Kronos forecasts", a,
          "QuantMe: a beginner-friendly stock research dashboard. Private repository.")


def apexbot():
    a = R(50, 40, 480, 56, 14, "#1f2533") + T(72, 75, "Post today’s photo to Instagram", 18, INK)
    a += R(150, 112, 380, 56, 14, "#102a4c") + T(170, 147, "Working on my cloud computer…", 18, "#bfdbfe")
    a += R(50, 188, 480, 180, 16, "#0f1219", "#f59e0b", 2, 'filter="url(#sh)"')
    a += T(74, 224, "Action needed", 18, "#fbbf24", 700) + T(74, 252, "Sign in to continue on instagram.com", 16, DIM)
    a += R(74, 270, 300, 80, 10, "#151a24", LINE) + T(224, 316, "live screen", 14, FAINT, anchor="middle")
    a += R(390, 290, 120, 44, 12, "#f59e0b") + T(450, 318, "Take over", 17, "#111", 700, "middle")
    for i, c in enumerate(["#3b82f6", "#a855f7", "#10b981"]):
        y = 80 + i * 96
        a += G(0, 0, R(590, y, 150, 76, 16, "#151a24", LINE) + C(630, y + 38, 20, c) + C(624, y + 34, 2.8, "#0b0d12") + C(636, y + 34, 2.8, "#0b0d12")
               + bar_(660, y + 30, 60) + bar_(660, y + 46, 40), f"bob d{i + 1}")
    small("apexbot", "#3b82f6", "ApexBot", "My take on OpenMausBot, the inspiration for Crew.", "TypeScript · React · Electron", a,
          "ApexBot: my take on the open-source OpenMausBot, and the inspiration for Crew. Private repository.")


def bar_(x, y, w):
    return R(x, y, w, 8, 4, "#2f3646")


def poster():
    a = ""
    cols = [("#f472b6", "#831843"), ("#fb923c", "#7c2d12"), ("#a78bfa", "#3b0764")]
    for i, (c1, c2) in enumerate(cols):
        x, y = 70 + i * 160, 60 + (i % 2) * 20
        a += R(x, y, 140, 196, 10, c2, extra='filter="url(#sh)"') + C(x + 70, y + 80, 38, c1, 'opacity=".9"')
        a += R(x + 18, y + 140, 104, 12, 6, "#fff", extra='opacity=".85"') + R(x + 34, y + 162, 72, 8, 4, "#fff", extra='opacity=".5"')
        a += T(x + 70, y + 230 - (i % 2) * 20 + 20, f"v{i + 1}", 15, DIM, 600, "middle", cls="m")
    a += R(560, 60, 190, 240, 14, "#0f1219", LINE) + T(580, 96, "Brief", 15, FAINT, 600)
    a += bar_(580, 112, 150) + bar_(580, 130, 120) + bar_(580, 148, 140)
    a += R(580, 180, 150, 40, 10, "#db2777") + T(655, 206, "Revise", 16, "#fff", 700, "middle")
    a += R(580, 234, 70, 40, 10, "#1f2533") + T(615, 260, "PNG", 14, INK, 600, "middle") + R(660, 234, 70, 40, 10, "#1f2533") + T(695, 260, "PDF", 14, INK, 600, "middle")
    small("poster-studio", "#ec4899", "Poster Studio", "Posters from a brief, designed by Claude Code.", "TypeScript · Prisma · Playwright", a,
          "Poster Studio: a poster design workspace driven by Claude Code. Private repository.")


def orientation():
    a = ""
    nodes = [(120, "Telegram", "#229ed9"), (320, "Chatwoot", "#1f93ff"), (520, "AI agent", "#10b981")]
    for i, (x, t, c) in enumerate(nodes):
        a += R(x - 80, 120, 160, 90, 16, "#151a24", c, 2) + C(x, 150, 12, c) + T(x, 188, t, 18, INK, 600, "middle")
        if i:
            a += P(f"M{x - 118} 165 L{x - 86} 165", c, 2.5) + P(f"M{x - 94} 158 L{x - 86} 165 L{x - 94} 172", c, 2.5)
    a += P("M520 210 C 520 290 320 290 320 214", "#64748b", 2, extra='stroke-dasharray="5 6"') + T(420, 300, "reply via Chatwoot API", 15, DIM, anchor="middle")
    a += R(630, 110, 130, 110, 14, "#0f1219", LINE) + T(695, 145, "Inbox", 15, FAINT, 600, "middle")
    a += bar_(648, 160, 94) + bar_(648, 178, 70) + bar_(648, 196, 84)
    small("orientation-bot", "#10b981", "Orientation Bot", "An AI agent inside a Chatwoot inbox.", "Python · OpenAI · Docker", a,
          "Orientation Bot: an OpenAI support agent for a self-hosted Chatwoot inbox. Private repository.")


# ------------------------------------------------------------ websites card (1200 x 560)
def websites():
    palettes = [("#f9a8d4", "#fdf2f8", "#9d174d"), ("#fcd34d", "#fffbeb", "#92400e"), ("#86efac", "#f0fdf4", "#166534"),
                ("#93c5fd", "#eff6ff", "#1e40af"), ("#c4b5fd", "#f5f3ff", "#5b21b6")]
    d = ""
    for i, (acc, bg, ink) in enumerate(palettes):
        x, y = 530 + i * 90, 60 + i * 40
        d += G(x, y, R(0, 0, 300, 220, 12, bg, extra='filter="url(#sh)"') + R(0, 0, 300, 28, 12, "#e5e7eb") + R(0, 16, 300, 12, 0, "#e5e7eb")
               + C(16, 14, 5, "#f87171") + C(32, 14, 5, "#fbbf24") + C(48, 14, 5, "#4ade80")
               + R(20, 48, 150, 18, 4, ink) + R(20, 76, 110, 10, 5, ink, extra='opacity=".45"') + R(20, 96, 130, 10, 5, ink, extra='opacity=".45"')
               + R(20, 122, 90, 30, 15, acc) + R(190, 48, 90, 104, 10, acc, extra='opacity=".7"')
               + R(20, 170, 80, 34, 8, ink, extra='opacity=".1"') + R(110, 170, 80, 34, 8, ink, extra='opacity=".1"') + R(200, 170, 80, 34, 8, ink, extra='opacity=".1"'))
    d += T(70, 180, "140+", 120, INK, 800, extra='letter-spacing="-4"')
    d += T(76, 240, "small-business websites", 34, DIM, 500)
    d += T(76, 320, "Salons · cafés · bakeries · florists", 22, FAINT)
    d += T(76, 354, "pet shops · tuition · aircon · engineering", 22, FAINT)
    d += T(76, 480, "HTML · CSS · JavaScript · responsive design", 22, FAINT)
    svg("websites", 1200, 560, "#ec4899", d, "Website development: 140+ small-business websites.")


# ------------------------------------------------------------ data & ML cards (800 x 560)
def cares():
    a = R(50, 40, 330, 330, 16, "#0f1219", LINE) + T(74, 78, "Predicted risk", 17, DIM, 600)
    # gauge
    a += P("M110 250 A 105 105 0 0 1 320 250", "#1f2937", 22)
    a += P("M110 250 A 105 105 0 0 1 250 158", "#f43f5e", 22)
    a += T(215, 240, "ICU", 18, DIM, 600, "middle") + T(215, 215, "12%", 44, INK, 800, "middle")
    a += T(74, 312, "Mortality", 16, DIM) + T(356, 312, "1.8%", 16, INK, 700, "end", cls="m")
    a += T(74, 344, "Unplanned ICU", 16, DIM) + T(356, 344, "12.0%", 16, "#fda4af", 700, "end", cls="m")
    # ROC curve
    a += R(410, 40, 340, 330, 16, "#0f1219", LINE) + T(434, 78, "ROC curve", 17, DIM, 600)
    a += f'<line x1="440" y1="340" x2="720" y2="110" stroke="{LINE}" stroke-dasharray="5 6"/>'
    a += P("M440 340 C 450 180 520 125 720 110", "#f43f5e", 3.5)
    a += R(590, 280, 140, 40, 20, "#4c0519") + T(660, 306, "model vs chance", 14, "#fecdd3", 700, "middle")
    small("cares", "#f43f5e", "CARES", "Surgical risk, reproduced and extended.", "Python · scikit-learn · Power BI", a,
          "CARES: predicting surgical risk outcomes. Public repository.")


def football():
    import random
    random.seed(3)
    a = R(50, 40, 700, 330, 16, "#0c2a1a", "#14532d")
    a += R(70, 60, 660, 290, 4, "none", "#1f6b3e", 2) + f'<line x1="400" y1="60" x2="400" y2="350" stroke="#1f6b3e" stroke-width="2"/>'
    a += C(400, 205, 50, "none", 'stroke="#1f6b3e" stroke-width="2"')
    a += R(70, 140, 70, 130, 2, "none", "#1f6b3e", 2) + R(660, 140, 70, 130, 2, "none", "#1f6b3e", 2)
    clusters = [((210, 130), "#f59e0b"), ((560, 125), "#38bdf8"), ((260, 285), "#a78bfa"), ((560, 280), "#f472b6")]
    for (cx, cy), c in clusters:
        a += C(cx, cy, 52, c, 'opacity=".1"')
        for _ in range(9):
            a += C(cx + random.gauss(0, 20), cy + random.gauss(0, 15), 5.5, c)
        a += P(f"M{cx - 8} {cy} L{cx + 8} {cy} M{cx} {cy - 8} L{cx} {cy + 8}", "#fff", 2.5)
    a += R(470, 190, 170, 34, 17, "#0b0d12", extra='opacity=".85"') + T(555, 213, "Similarity 92%", 15, "#bbf7d0", 700, "middle")
    small("football", "#22c55e", "Football Analysis", "Clustering players and finding look-alikes.", "Python · K-means · web scraping", a,
          "Football Analysis: K-means player clustering and player similarity. Public repository.")


def nasdaq():
    import random
    random.seed(11)
    a = R(50, 40, 700, 330, 16, "#0f1219", LINE) + T(80, 82, "Price simulation", 18, INK, 700) + T(720, 82, "Monte Carlo", 15, FAINT, anchor="end", cls="m")
    hist = [300 - i * 3 + random.uniform(-8, 8) for i in range(20)]
    d = "M80 %.0f " % hist[0] + " ".join("L%d %.0f" % (80 + i * 14, y) for i, y in enumerate(hist))
    start = (80 + 19 * 14, hist[-1])
    for k in range(14):
        y, pts = start[1], []
        for i in range(1, 22):
            y += random.gauss(-1.2, 7)
            pts.append("L%d %.0f" % (start[0] + i * 18, max(100, min(350, y))))
        a += P(f"M{start[0]} {start[1]:.0f} " + " ".join(pts), "#818cf8", 1.5, extra='stroke-opacity=".35"')
    a += P(d, "#e0e7ff", 3)
    a += f'<line x1="{start[0]}" y1="100" x2="{start[0]}" y2="350" stroke="{LINE}" stroke-dasharray="4 6"/>'
    a += T(start[0] - 10, 345, "today", 14, FAINT, anchor="end")
    small("nasdaq", "#6366f1", "NASDAQ Analysis", "Stock analysis and price simulation.", "Python · Streamlit · ML valuation", a,
          "NASDAQ Analysis: a Streamlit stock analysis and price simulation app. Public repository.")


def faceapp():
    a = R(50, 40, 700, 330, 16, "#0f1219", LINE)
    for i, (x, c, name, score) in enumerate([(210, "#22d3ee", "Match", "0.94"), (560, "#f97316", "No match", "0.41")]):
        a += C(x, 165, 52, "#1e293b") + P(f"M{x - 85} 330 C {x - 80} 240 {x + 80} 240 {x + 85} 330", "#1e293b", 0, "#1e293b")
        a += C(x - 18, 160, 4, "#64748b") + C(x + 18, 160, 4, "#64748b") + P(f"M{x - 14} 190 Q{x} 200 {x + 14} 190", "#64748b", 3)
        a += R(x - 80, 92, 160, 160, 8, "none", c, 3, f'class="pulse d{i + 1}"' if i == 0 else "")
        for dx, dy in [(-18, 160), (18, 160), (0, 176), (-14, 190), (14, 190)]:
            a += C(x + dx, dy, 2.5, c)
        a += R(x - 80, 262, 160, 34, 8, c) + T(x - 68, 285, name, 15, "#0b0d12", 700) + T(x + 70, 285, score, 15, "#0b0d12", 700, "end", cls="m")
    small("faceapp", "#06b6d4", "Facial Recognition", "Detect, recognise and verify faces.", "Python · dlib · face_recognition · Streamlit", a,
          "Facial Recognition App: face detection, recognition and verification on Streamlit. Public repository.")


def deeplearning():
    d = ""
    panels = [(50, "Food classifier", "CNN"), (420, "Review scores", "RNN"), (790, "Text generator", "LSTM")]
    for x, t, tag in panels:
        d += R(x, 50, 350, 300, 16, "#0f1219", LINE, extra='filter="url(#sh)"')
        d += T(x + 24, 88, t, 19, INK, 700) + R(x + 350 - 24 - 64, 68, 64, 28, 14, "#3b1d5e") + T(x + 350 - 24 - 32, 88, tag, 14, "#e9d5ff", 700, "middle", cls="m")
    # CNN: image -> stacked feature maps -> label
    x = 50
    d += R(x + 24, 130, 90, 90, 10, "#7c2d12") + C(x + 69, 182, 28, "#f59e0b") + P(f"M{x + 44} 180 Q{x + 69} 150 {x + 94} 180", "#84cc16", 6)
    for i in range(4):
        d += R(x + 140 + i * 14, 135 + i * 8, 56, 74 - i * 14, 6, "#a855f7", extra=f'opacity="{.25 + i * .18:.2f}"')
    d += P(f"M{x + 250} 175 L{x + 272} 175", "#c084fc", 2.5) + P(f"M{x + 265} 169 L{x + 272} 175 L{x + 265} 181", "#c084fc", 2.5)
    d += R(x + 280, 158, 50, 34, 8, "#1f2533") + T(x + 305, 181, "🌮", 20, INK, anchor="middle")
    for i, (lab, w) in enumerate([("tacos", 240), ("pizza", 70), ("sushi", 34)]):
        y = 250 + i * 30
        d += T(x + 24, y + 12, lab, 15, DIM) + R(x + 90, y, 236, 14, 7, "#1f2533") + R(x + 90, y, w * 236 / 240, 14, 7, "#a855f7" if i == 0 else "#4b5563")
    # RNN: words -> recurrent cells -> stars
    x = 420
    words = ["fast", "and", "private", "love", "it"]
    for i, wd in enumerate(words):
        cx = x + 50 + i * 62
        d += R(cx - 27, 130, 54, 30, 8, "#1f2533") + T(cx, 150, wd, 13, INK, 500, "middle")
        d += P(f"M{cx} 160 L{cx} 184", "#475569", 2)
        d += R(cx - 20, 184, 40, 40, 10, "#3b1d5e", "#a855f7", 2, f'class="pulse d{i % 4 + 1}"')
        if i:
            d += P(f"M{cx - 42} 204 L{cx - 22} 204", "#c084fc", 2)
    d += P(f"M{x + 298} 224 C {x + 298} 250 {x + 175} 240 {x + 175} 262", "#c084fc", 2)
    d += T(x + 175, 302, "★★★★★", 30, "#fbbf24", 400, "middle") + T(x + 175, 330, "predicted score", 14, FAINT, anchor="middle")
    # LSTM: character-by-character generation
    x = 790
    d += R(x + 24, 120, 302, 150, 10, "#0b0d12", LINE)
    lines = ["the night was quiet", "and the stars were", "falling over the se"]
    for i, ln in enumerate(lines):
        d += T(x + 42, 156 + i * 34, ln, 17, "#e2e8f0" if i < 2 else "#c084fc", cls="m")
    d += R(x + 42 + len(lines[2]) * 10.2, 211, 10, 20, 1, "#c084fc", extra='class="blink"')
    for i, (ch, p) in enumerate([("a", .62), ("e", .21), ("n", .09)]):
        y = 290 + i * 18
        d += T(x + 30, y + 10, ch, 14, DIM, cls="m") + R(x + 50, y, 270, 10, 5, "#1f2533") + R(x + 50, y, 270 * p, 10, 5, "#a855f7" if i == 0 else "#4b5563")
    d += T(70, 440, "Deep Learning", 48, INK, 800, extra='letter-spacing="-1.2"')
    d += T(72, 484, "Image classification, sentiment and text generation.", 24, DIM)
    d += T(72, 524, "TensorFlow · Keras · CNN · RNN · LSTM", 20, FAINT)
    svg("deeplearning", 1200, 560, "#a855f7", d,
        "Deep Learning: a CNN food classifier, an RNN review scorer and an LSTM text generator. Public repository.")


def textanalysis():
    d = ""
    panels = [(50, "Word cloud", "EDA"), (420, "Words that go together", "ARM"), (790, "Review sentiment", "NLP")]
    for x, t, tag in panels:
        d += R(x, 50, 350, 300, 16, "#0f1219", LINE, extra='filter="url(#sh)"')
        d += T(x + 24, 88, t, 19, INK, 700) + R(x + 350 - 24 - 64, 68, 64, 28, 14, "#083344") + T(x + 350 - 24 - 32, 88, tag, 14, "#a5f3fc", 700, "middle", cls="m")
    # word cloud
    x = 50
    words = [("shinjuku", 40, 70, 160, "#22d3ee", 800), ("room", 34, 230, 205, "#e2e8f0", 700), ("breakfast", 26, 80, 212, "#67e8f9", 600),
             ("station", 22, 90, 256, "#94a3b8", 600), ("staff", 28, 215, 258, "#a5f3fc", 700), ("view", 20, 290, 160, "#64748b", 600),
             ("tokyo", 24, 70, 300, "#e2e8f0", 700), ("clean", 18, 175, 300, "#64748b", 600), ("location", 18, 245, 300, "#94a3b8", 600),
             ("service", 16, 285, 232, "#475569", 600)]
    for w, sz, wx, wy, c, wt in words:
        d += T(x + wx - 40, wy, w, sz, c, wt)
    # association rules
    x = 420
    rules = [(("room", "clean"), "staff", .9), (("shinjuku",), "station", .75), (("breakfast",), "buffet", .6)]
    for i, (lhs, rhs, conf) in enumerate(rules):
        y = 120 + i * 74
        cx = x + 24
        for wd in lhs:
            w = len(wd) * 9 + 20
            d += R(cx, y, w, 30, 15, "#1f2533") + T(cx + w / 2, y + 20, wd, 14, INK, 600, "middle")
            cx += w + 6
        d += P(f"M{cx + 4} {y + 15} L{cx + 30} {y + 15}", "#22d3ee", 2.5) + P(f"M{cx + 23} {y + 9} L{cx + 30} {y + 15} L{cx + 23} {y + 21}", "#22d3ee", 2.5)
        w = len(rhs) * 9 + 20
        d += R(cx + 38, y, w, 30, 15, "#0e7490") + T(cx + 38 + w / 2, y + 20, rhs, 14, "#ecfeff", 700, "middle")
        d += R(x + 24, y + 42, 300, 8, 4, "#1f2533") + R(x + 24, y + 42, 300 * conf, 8, 4, "#22d3ee", extra='opacity=".7"')
    d += T(x + 24, 336, "bar = rule confidence", 13, FAINT)
    # sentiment
    x = 790
    review = ["“Great location next to", "Shinjuku station, and", "the staff were lovely.”"]
    d += R(x + 24, 112, 302, 104, 10, "#0b0d12", LINE)
    for i, ln in enumerate(review):
        d += T(x + 40, 140 + i * 26, ln, 15, "#e2e8f0")
    for i, (lab, c, w) in enumerate([("Positive", "#4ade80", 230), ("Neutral", "#94a3b8", 60), ("Negative", "#f87171", 40)]):
        y = 240 + i * 34
        d += T(x + 24, y + 12, lab, 15, DIM) + R(x + 110, y, 216, 14, 7, "#1f2533") + R(x + 110, y, w * 216 / 240, 14, 7, c)
    d += T(70, 440, "Text Analysis", 48, INK, 800, extra='letter-spacing="-1.2"')
    d += T(72, 484, "Cleaning, exploring and mining hotel reviews and news text.", 24, DIM)
    d += T(72, 524, "Python · NLTK · scikit-learn · association rule mining", 20, FAINT)
    svg("textanalysis", 1200, 560, "#06b6d4", d,
        "Text Analysis: word clouds, association rule mining and sentiment on hotel reviews and news text. Public repository.")


if __name__ == "__main__":
    for f in (header, crew, apexsocial, submerge, voyage, jarvis, ultron, quantme, apexbot, websites,
              cares, football, nasdaq, faceapp, deeplearning, textanalysis):
        f()
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))
