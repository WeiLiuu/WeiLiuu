"""Refresh the profile README from the account's pull requests.

Reads every pull request the account has opened (GitHub search API), then
writes assets/hero-{light,dark}.svg and the marked region of README.md.
Standard library only.

    python3 scripts/build.py                 # live data
    python3 scripts/build.py --from prs.json # saved search response, for local runs
"""

import argparse
import html
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
LOGIN = CFG["login"]

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "light": dict(fg="#1f2328", muted="#59636e", accent="#cf4a16"),
    "dark": dict(fg="#f0f6fc", muted="#9198a1", accent="#ff8a5c"),
}


def fetch():
    items, page = [], 1
    while True:
        q = urllib.parse.urlencode({"q": f"author:{LOGIN} type:pr", "per_page": 100, "page": page})
        req = urllib.request.Request(
            f"https://api.github.com/search/issues?{q}",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"},
        )
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"]:
            return items
        page += 1


def normalise(items):
    prs = []
    for it in items:
        repo = it["repository_url"].split("/repos/")[1]
        if repo.split("/")[0].lower() == LOGIN.lower():
            continue  # pull requests inside the account's own repositories
        merged_at = (it.get("pull_request") or {}).get("merged_at") or ""
        state = "merged" if merged_at else ("open" if it["state"] == "open" else "closed")
        prs.append(dict(repo=repo, number=it["number"], state=state, url=it["html_url"],
                        merged_at=merged_at))
    return prs


def name(repo):
    return CFG["display"].get(repo, repo.split("/")[1])


def merged_projects(prs):
    """[(repo, [merged prs])]: projects listed in profile.json "featured" first, in that order;
    the rest by most merged, then most recent merge."""
    by_repo = {}
    for p in prs:
        if p["state"] == "merged":
            by_repo.setdefault(p["repo"], []).append(p)
    featured = CFG.get("featured", [])
    rank = lambda kv: (featured.index(kv[0]) if kv[0] in featured else len(featured),
                       -len(kv[1]), -max(int(re.sub(r"\D", "", p["merged_at"])) for p in kv[1]))
    return sorted(by_repo.items(), key=rank)




# ---------- header image ----------

def hero(theme, merged):
    c = THEMES[theme]
    W, H, ADV = 840, 126, 7.8          # ADV: advance of one 13px monospace character
    out = [f'<text x="0" y="46" class="n">{html.escape(CFG["name"])}</text>',
           f'<text x="1" y="78" class="s">{html.escape(CFG["tagline"])}</text>']
    names = [name(repo) for repo, _ in merged]
    if names:
        label = "contributor to"
        x = 1.0
        out.append(f'<text x="{x}" y="114" class="m" textLength="{len(label) * ADV:.1f}">{label}</text>')
        x += len(label) * ADV + 22
        shown = 0
        for n in names:
            width = len(n) * ADV
            if x + 14 + width > W - 90 and shown:      # leave room for "+N more"
                break
            out.append(f'<circle cx="{x + 4:.1f}" cy="109.5" r="4" fill="{c["accent"]}"/>')
            out.append(f'<text x="{x + 14:.1f}" y="114" class="p" textLength="{width:.1f}">{html.escape(n)}</text>')
            x += 14 + width + 26
            shown += 1
        if shown < len(names):
            more = f"+{len(names) - shown} more"
            out.append(f'<text x="{x:.1f}" y="114" class="m" textLength="{len(more) * ADV:.1f}">{more}</text>')
    label = f'{CFG["name"]}. {CFG["tagline"]}'
    if names:
        label += " Contributor to " + ", ".join(names) + "."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="{html.escape(label)}">\n<style>\n'
            f'.n{{font:600 44px {SANS};letter-spacing:-.9px;fill:{c["fg"]}}}\n'
            f'.s{{font:400 17px {SANS};fill:{c["muted"]}}}\n'
            f'.m{{font:400 13px {MONO};fill:{c["muted"]}}}\n'
            f'.p{{font:400 13px {MONO};fill:{c["fg"]}}}\n</style>\n' + "\n".join(out) + "\n</svg>\n")


# ---------- Markdown ----------

def pulls_url(repo, extra=""):
    q = urllib.parse.quote(f"is:pr author:{LOGIN}{extra}")
    return f"https://github.com/{repo}/pulls?q={q}"


def project_url(repo, ps):
    return ps[0]["url"] if len(ps) == 1 else pulls_url(repo, " is:merged")


def join(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def md_merged(merged):
    """Featured projects one per line with what the project is; the rest in one sentence. No PR counts."""
    if not merged:
        return ""
    featured = [(r, ps) for r, ps in merged if r in CFG.get("featured", [])]
    rest = [(r, ps) for r, ps in merged if r not in CFG.get("featured", [])]
    rest_links = [f"[{name(r)}]({project_url(r, ps)})" for r, ps in rest]
    if not featured:
        return f"Contributor to {join(rest_links)}."
    lines = ["Contributor to:", ""]
    for repo, ps in featured:
        note = CFG.get("notes", {}).get(repo)
        lines.append(f"- [**{name(repo)}**]({project_url(repo, ps)})" + (f", {note}" if note else ""))
    if rest_links:
        lines += ["", f"Also contributed to {join(rest_links)}."]
    return "\n".join(lines)




def replace_region(text, key, body):
    pattern = re.compile(rf"(<!-- {key}:start -->).*?(<!-- {key}:end -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"README.md has no {key} region")
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(2)}", text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="src", help="saved search response instead of the live API")
    args = ap.parse_args()
    items = json.loads(Path(args.src).read_text(encoding="utf-8"))["items"] if args.src else fetch()
    prs = normalise(items)
    merged = merged_projects(prs)

    for theme in THEMES:
        (ROOT / "assets" / f"hero-{theme}.svg").write_text(hero(theme, merged), encoding="utf-8")

    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    text = replace_region(text, "merged", md_merged(merged))
    readme.write_text(text, encoding="utf-8")
    print(f"merged in {len(merged)} projects: " + ", ".join(f"{name(r)} {len(ps)}" for r, ps in merged))


if __name__ == "__main__":
    main()
