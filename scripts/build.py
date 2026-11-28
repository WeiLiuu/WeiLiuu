"""Refresh the profile README from the account's pull requests.

Reads every pull request the account has opened (GitHub search API), then
writes assets/hero-{light,dark}.svg and the marked regions of README.md.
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
    """[(repo, [merged prs])], most merged first, then most recent merge first."""
    by_repo = {}
    for p in prs:
        if p["state"] == "merged":
            by_repo.setdefault(p["repo"], []).append(p)
    return sorted(by_repo.items(),
                  key=lambda kv: (len(kv[1]), max(p["merged_at"] for p in kv[1])), reverse=True)


def by_area(prs):
    """[(area name, [repos])] for every project with a merged or open pull request.

    Inside an area the order is the one written in profile.json; projects the
    config does not know yet land in the last group, alphabetically.
    """
    repos = {p["repo"].lower(): p["repo"] for p in prs if p["state"] in ("merged", "open")}
    out, known = [], set()
    for a in CFG["areas"]:
        known.update(r.lower() for r in a["repos"])
        hit = [repos[r.lower()] for r in a["repos"] if r.lower() in repos]
        if hit:
            out.append((a["name"], hit))
    rest = sorted((v for k, v in repos.items() if k not in known), key=lambda r: name(r).lower())
    if rest:
        out.append((CFG["other_area"], rest))
    return out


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


def md_merged(merged):
    if not merged:
        return ""
    links = []
    for repo, ps in merged:
        url = ps[0]["url"] if len(ps) == 1 else pulls_url(repo, " is:merged")
        links.append(f"[**{name(repo)}**]({url})" + (f" ({len(ps)} merged PRs)" if len(ps) > 1 else ""))
    listed = links[0] if len(links) == 1 else ", ".join(links[:-1]) + " and " + links[-1]
    return f"Contributor to {listed}."


def md_projects(areas):
    return "\n".join(
        f"- {area}: " + ", ".join(f"[{name(r)}]({pulls_url(r)})" for r in repos)
        for area, repos in areas
    )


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
    merged, areas = merged_projects(prs), by_area(prs)

    for theme in THEMES:
        (ROOT / "assets" / f"hero-{theme}.svg").write_text(hero(theme, merged), encoding="utf-8")

    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    text = replace_region(text, "merged", md_merged(merged))
    text = replace_region(text, "projects", md_projects(areas))
    readme.write_text(text, encoding="utf-8")
    print(f"merged in {len(merged)} projects; {sum(len(r) for _, r in areas)} projects in all")


if __name__ == "__main__":
    main()
