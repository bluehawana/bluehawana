#!/usr/bin/env python3
"""Fill the RECENT-REPOS block in README.md with my latest public repos.

Only public, non-fork, non-archived repos that have a description are listed,
so half-finished experiments stay off the page. Add names to SKIP to hide one.
"""
import json
import os
import re
import urllib.request

USER = "bluehawana"
COUNT = 8
SKIP = {
    USER, "bluehawana.github.io", "AnyNewsBot-Python-Epub-TTS-Podcast", "kindle-koreader-mcp-dropbox",
    "python-js-polymarket-tradingbot-ec2", "StockBot-Finviz-Python-Heroku", "smrtmart-go-postgresql",
    "newapp", "cv-workshop-participant-smoke", "skills-introduction-to-github",
    "skills-resolve-merge-conflicts", "https-github.com-bluehawana-StylingGuide-2-man-js-nanobanana",
    "StylingGuide-2-man-js-nanobanana",
}
# Already shown as cards in the Featured repos section. The four work demos
# (SupportChatBot, DevBot, ClaimAI, Ops monitoring) are cards too but are
# deliberately left in the recent list.
FEATURED = {
    "CoDriver-LLM-TTS-Demo", "Qwen3.827B-SGLang-mpbm5max", "nvidia-nim-switch-python",
    "python-next-invoice-processer", "FleetManagement-DotNet-React-SQLServer",
    "hybrid-loadbalancer-azure-onprem",
    "CV-Bricks-ATS-Generator-Demo", "qwen4-35b-a3b-m5max-eval", "github-portfolio-toolkit",
    "realtvplayer-site",  # shown under "Apps I've built and shipped"
}
README = os.path.join(os.path.dirname(__file__), "..", "..", "README.md")


def fetch():
    req = urllib.request.Request(
        f"https://api.github.com/users/{USER}/repos?type=owner&sort=created&direction=desc&per_page=100",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def main():
    repos = [r for r in fetch()
             if not r["fork"] and not r["archived"] and not r["private"]
             and r.get("description") and r["name"] not in SKIP | FEATURED
             and not r["name"].lower().startswith("skills-")]
    # Newest projects first. Sorting by creation, not by last push, keeps
    # README touch-ups on old repos from showing up as "recently shipped".
    repos.sort(key=lambda r: r["created_at"], reverse=True)
    lines = []
    for r in repos[:COUNT]:
        desc = r["description"].strip().replace("|", "/")
        lines.append(f"- **[{r['name']}]({r['html_url']})**: {desc}")
    block = "<!-- RECENT-REPOS:START -->\n" + "\n".join(lines) + "\n<!-- RECENT-REPOS:END -->"
    text = open(README).read()
    new = re.sub(r"<!-- RECENT-REPOS:START -->.*?<!-- RECENT-REPOS:END -->", block, text, flags=re.S)
    if new != text:
        open(README, "w").write(new)
        print("README updated")
    else:
        print("no change")


if __name__ == "__main__":
    main()
