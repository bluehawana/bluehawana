#!/usr/bin/env python3
"""Build the profile README images (light + dark) as SVG, then PNG via rsvg-convert.

Edit the data below and run:  python3 scripts/build_assets.py
Needs rsvg-convert (brew install librsvg). Uses the Avenir Next font (macOS).
"""
import os
import subprocess
import textwrap
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
SRC = os.path.join(ROOT, "assets", "_svg")
FONT = "Avenir Next, Helvetica Neue, Helvetica, Arial, sans-serif"

THEMES = {
    "light": dict(bg="#ffffff", card="#f6f8fa", border="#d0d7de", text="#1f2328",
                  muted="#59636e", accent="#0969da", accent2="#8250df", accent3="#1a7f37",
                  glow="#ddf4ff"),
    "dark": dict(bg="#0d1117", card="#161b22", border="#30363d", text="#e6edf3",
                 muted="#9198a1", accent="#4493f8", accent2="#a371f7", accent3="#3fb950",
                 glow="#0c2d6b"),
}

LANG_COLORS = {"Python": "#3572A5", "Kotlin": "#A97BFF", "C#": "#178600", "HTML": "#e34c26",
               "TypeScript": "#3178c6", "Swift": "#F05138", "Shell": "#89e051", "PowerShell": "#012456"}

REPOS = [
    ("supportbot", "SupportChatBot-RAG-LLM-Demo",
     "Self-hosted RAG assistant for an IT support line: grounded answers with sources and "
     "honest confidence. Used daily by two teams, ticket time down 35%.",
     "C# · .NET 10", ["RAG", "Production", "Local LLM"]),
    ("devbot", "DevBot-Teams-LLM-Demo",
     "Teams bot doing the first pass of every Azure DevOps pull request review on local "
     "LLMs. Senior review time from about 6 hours to 60 minutes.",
     "Python", ["Code review", "Teams", "Azure DevOps"]),
    ("claimai", "ClaimAI-Agent-Hackathon-Demo",
     "Agent that drafts and pre-checks warranty claims for truck workshop invoicers: an "
     "orchestrator and six sub-agents. HackDay 2026, 2nd of 16 teams.",
     "C# · .NET 10", ["Agents", "Vision", "Automotive"]),
    ("cvbricks", "CV-Bricks-ATS-Generator-Demo",
     "Tailored CVs and cover letters from 56 reusable LaTeX bricks, checked the way an ATS "
     "reads them, with an LLM web app. Used for my own job applications.",
     "Python · TypeScript", ["LLM", "LaTeX", "ATS"]),
    ("qwen4-eval", "qwen4-35b-a3b-m5max-eval",
     "Day-one measurements of Qwen4-35B-A3B on a MacBook Pro M5 Max: llama.cpp vs MLX, "
     "speed, memory and coding-agent tasks. Every number is a real run.",
     "Python", ["Evals", "Benchmarks"]),
    ("portfolio-toolkit", "github-portfolio-toolkit",
     "Make a GitHub account recruiter-ready: generated profile cards, a full-history secret "
     "scan of 214 repos, agent-driven README polish and a CI repair playbook.",
     "Python · Shell", ["Claude Code", "gitleaks", "Actions"]),
    ("ops", "Ops-Monitoring-Prometheus-Grafana-Demo",
     "Ops toolkit for an enterprise .NET/IIS app: Prometheus and Grafana, uptime probes, a "
     "Windows service watchdog and a credential-expiry monitor.",
     "Python · PowerShell", ["Prometheus", "Grafana", "Azure"]),
    ("codriver", "CoDriver-LLM-TTS-Demo",
     "Three AI agents on one truck record: a voice co-driver in the cab, a service-desk agent "
     "and a fleet-office agent. Local LLM with 30+ tools, about 1 s per voice turn.",
     "Kotlin · Python", ["Agents", "Voice", "Automotive"]),
    ("qwen-gateway", "Qwen3.827B-SGLang-mpbm5max",
     "Serve a 27B model to many clients at once on one Mac: OpenAI- and Anthropic-compatible "
     "gateway with admission control, queueing and metrics. 16/16 concurrent requests.",
     "Python", ["Inference", "Gateway", "MLX"]),
    ("nim-switch", "nvidia-nim-switch-python",
     "A model gateway for Claude Code and other clients: switch between 180+ NVIDIA NIM "
     "models in under a second, with a compatibility report for all 182.",
     "Python", ["LLM gateway", "Tooling"]),
    ("invoice", "python-next-invoice-processer",
     "Built for a restaurant in Gothenburg that uses it every month: Stripe API and email "
     "invoices, a vision model reads handwritten amounts. 32 of 32 matched.",
     "Python · TypeScript", ["FastAPI", "Next.js", "Vision"]),
    ("fleet", "FleetManagement-DotNet-React-SQLServer",
     "Fleet management on real US DOT data: .NET 8 API, Next.js front end, PostgreSQL "
     "and Docker. Maintenance, fuel and cost analytics for transport companies.",
     "C# · TypeScript", [".NET 8", "Next.js", "PostgreSQL"]),
    ("hybrid-lb", "hybrid-loadbalancer-azure-onprem",
     "Failover load balancer outside the server room: on-prem primary, Azure VM backup, "
     "automatic switch back. HAProxy, a .NET controller and Grafana.",
     "C# · Shell", ["Azure", "SRE", "HAProxy"]),
]


BUTTONS = [
    ("website", "Website", "globe"),
    ("linkedin", "LinkedIn", "in"),
    ("huggingface", "Hugging Face", "hf"),
    ("x", "X", "x"),
    ("demo", "Watch the CoDriver demo", "play"),
    ("all-repos", "All repositories", "arrow"),
    ("appstore", "App Store", "phone"),
    ("googleplay", "Google Play", "phone"),
    ("realtv", "realtvplayer.app", "globe"),
]

SECTIONS = ["work", "repos", "shipped", "facts", "roles", "apps"]
THEME_ICONS = ["platform", "agents", "cloud"]


def write(name, svg):
    os.makedirs(os.path.dirname(os.path.join(SRC, name)), exist_ok=True)
    path = os.path.join(SRC, name + ".svg")
    with open(path, "w") as f:
        f.write(svg)
    png = os.path.join(OUT, name + ".png")
    os.makedirs(os.path.dirname(png), exist_ok=True)
    subprocess.run(["rsvg-convert", "-z", "2", "-o", png, path], check=True)


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" font-family="{FONT}">{body}</svg>')


# ---------- banner ----------
def banner(t):
    nodes = [(1100, 120, "cab"), (1330, 90, "fleet"), (1240, 270, "service")]
    lines = "".join(
        f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{t["border"]}" stroke-width="3"/>'
        for a, b in [(nodes[0], nodes[1]), (nodes[1], nodes[2]), (nodes[2], nodes[0])])
    dots = ""
    for (x, y, label), col in zip(nodes, [t["accent"], t["accent2"], t["accent3"]]):
        dots += (f'<circle cx="{x}" cy="{y}" r="46" fill="{t["card"]}" stroke="{col}" stroke-width="4"/>'
                 f'<circle cx="{x}" cy="{y}" r="12" fill="{col}"/>'
                 f'<text x="{x}" y="{y + 76}" font-size="20" fill="{t["muted"]}" text-anchor="middle">{label}</text>')
    grid = "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{t["border"]}"/>'
                   for x in range(940, 1560, 28) for y in range(24, 380, 28))
    body = (f'<rect width="1600" height="400" rx="24" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2"/>'
            f'{grid}{lines}{dots}'
            f'<rect x="80" y="92" width="64" height="8" rx="4" fill="{t["accent"]}"/>'
            f'<text x="80" y="178" font-size="68" font-weight="700" fill="{t["text"]}">Harvad Li</text>'
            f'<text x="80" y="232" font-size="32" font-weight="600" fill="{t["accent"]}">AI Platform · Full-Stack · Forward Deployed Engineer</text>'
            f'<text x="80" y="278" font-size="26" fill="{t["muted"]}">I ship AI to real users: agents, LLM platforms, cars, web and mobile apps</text>'
            f'<text x="80" y="330" font-size="22" fill="{t["muted"]}">Gothenburg, Sweden  ·  bluehawana.com</text>')
    return svg(1600, 400, body)


# ---------- small glyphs ----------
def glyph(kind, x, y, s, col):
    """Simple line icons in a s*s box at (x, y)."""
    sw = max(1.6, s / 12)
    g = f'<g fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" transform="translate({x},{y}) scale({s / 24})">'
    paths = {
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
        "in": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
        "hf": '<circle cx="12" cy="12" r="9"/><path d="M8.5 10v.01M15.5 10v.01M8 14.5c1 1.5 2.4 2.2 4 2.2s3-.7 4-2.2"/>',
        "x": '<path d="M5 4l14 16M19 4L5 20"/>',
        "play": '<circle cx="12" cy="12" r="9"/><path d="M10 8.5l5 3.5-5 3.5z"/>',
        "phone": '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "work": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2"/>',
        "repos": '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>',
        "shipped": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
        "facts": '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
        "apps": '<rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2"/>',
        "agents": '<circle cx="6" cy="7" r="2.5"/><circle cx="18" cy="7" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8.3 8.2l2.4 7.6M15.7 8.2l-2.4 7.6M8.5 7h7"/>',
        "platform": '<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M8 7h.01M8 17h.01M12 10v4"/>',
        "roles": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.8-3.6 3.6-5.5 7-5.5s6.2 1.9 7 5.5"/>',
        "cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9 4.5 4.5 0 0 0 7 18z"/>',
    }
    return g + paths[kind] + "</g>"


def button(label, icon, t, primary=False):
    w = 56 + int(len(label) * 9.2)
    fill = t["accent"] if primary else t["card"]
    txt = "#ffffff" if primary else t["text"]
    icol = "#ffffff" if primary else t["accent"]
    body = (f'<rect x="1" y="1" width="{w - 2}" height="32" rx="16" fill="{fill}" stroke="{t["accent"] if primary else t["border"]}" stroke-width="1.5"/>'
            + glyph(icon, 14, 8, 18, icol)
            + f'<text x="40" y="22.5" font-size="15" font-weight="600" fill="{txt}">{escape(label)}</text>')
    return svg(w, 34, body)


def section_icon(kind, t):
    body = f'<rect width="24" height="24" rx="6" fill="{t["glow"]}"/>' + glyph(kind, 4, 4, 16, t["accent"])
    return svg(24, 24, body)


def theme_icon(kind, t, col):
    body = f'<rect width="48" height="48" rx="12" fill="{t["card"]}" stroke="{t["border"]}"/>' + glyph(kind, 10, 10, 28, col)
    return svg(48, 48, body)


def repo_card(name, desc, lang, tags, t):
    w, h = 600, 210
    lines = textwrap.wrap(desc, 58)[:3]
    body = (f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.5"/>'
            + glyph("repos", 24, 24, 22, t["muted"])
            + f'<text x="56" y="42" font-size="21" font-weight="700" fill="{t["accent"]}">{escape(name)}</text>')
    for i, line in enumerate(lines):
        body += f'<text x="26" y="{86 + i * 28}" font-size="18.5" fill="{t["muted"]}">{escape(line)}</text>'
    x = 26
    main_lang = lang.split(" · ")[0]
    body += f'<circle cx="{x + 6}" cy="182" r="6" fill="{LANG_COLORS.get(main_lang, t["muted"])}"/>'
    body += f'<text x="{x + 18}" y="187.5" font-size="15" fill="{t["text"]}">{escape(lang)}</text>'
    x += 40 + int(len(lang) * 7.4)
    for tag in tags:
        tw = 22 + int(len(tag) * 8)
        body += (f'<rect x="{x}" y="168" width="{tw}" height="28" rx="14" fill="{t["glow"]}"/>'
                 f'<text x="{x + tw / 2}" y="187" font-size="14" font-weight="600" fill="{t["accent"]}" text-anchor="middle">{escape(tag)}</text>')
        x += tw + 8
    return svg(w, h, body)


def main():
    for mode, t in THEMES.items():
        write(f"banner-{mode}", banner(t))
        for key, label, icon in BUTTONS:
            write(f"buttons/{key}-{mode}", button(label, icon, t, primary=(key == "demo")))
        for kind in SECTIONS:
            write(f"icons/head-{kind}-{mode}", section_icon(kind, t))
        for kind, col in zip(THEME_ICONS, [t["accent"], t["accent2"], t["accent3"]]):
            write(f"icons/theme-{kind}-{mode}", theme_icon(kind, t, col))
        for key, name, desc, lang, tags in REPOS:
            write(f"repos/{key}-{mode}", repo_card(name, desc, lang, tags, t))
    print("assets built in", OUT)


if __name__ == "__main__":
    main()
