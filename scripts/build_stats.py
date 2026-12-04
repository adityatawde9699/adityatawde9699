#!/usr/bin/env python3
"""Build the profile's activity and language cards from the GitHub GraphQL API.

Runs inside GitHub Actions (see .github/workflows/profile-stats.yml). Standard library only.
Writes assets/generated/{activity,languages}-{dark,light}.svg.

Env:
  GH_TOKEN        token for the GraphQL API (the workflow's GITHUB_TOKEN works; a PAT in
                  the METRICS_TOKEN secret adds private-contribution counts)
  GH_LOGIN        GitHub username
  EXCLUDE_REPOS   comma-separated repo names to leave out of the language breakdown
  EXCLUDE_LANGS   comma-separated languages to leave out (e.g. "Jupyter Notebook,HTML")

  --sample        render with placeholder data for local design checks (stamped SAMPLE)
"""
from __future__ import annotations

import datetime as dt
import json
import os
import random
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(os.environ.get("OUT_DIR") or Path(__file__).resolve().parent.parent / "assets" / "generated")
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg="#0A0A0A", border="#1F1F1F", title="#FAFAFA", body="#A3A3A3", meta="#6B6B6B",
                 empty="#161616", accent="#B4D455", base="#0A0A0A",
                 lang_shades=["#B4D455", "#D4D4D4", "#A3A3A3", "#737373", "#525252", "#3A3A3A"]),
    "light": dict(bg="#FAFAFA", border="#E5E5E5", title="#0A0A0A", body="#525252", meta="#737373",
                  empty="#ECECEC", accent="#5B7F12", base="#FAFAFA",
                  lang_shades=["#5B7F12", "#262626", "#525252", "#7A7A7A", "#A3A3A3", "#C8C8C8"]),
}

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes { name stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}
"""


def fetch(login: str, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        payload = json.load(r)
    if payload.get("errors"):
        sys.exit(f"GraphQL error: {payload['errors']}")
    return payload["data"]["user"]


def sample() -> dict:
    rnd = random.Random(7)
    start = dt.date.today() - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)  # back to Sunday
    weeks, day = [], start
    while day <= dt.date.today():
        days = []
        for _ in range(7):
            if day > dt.date.today():
                break
            c = 0 if rnd.random() < 0.35 else int(rnd.expovariate(1 / 4))
            days.append({"date": day.isoformat(), "contributionCount": c})
            day += dt.timedelta(days=1)
        weeks.append({"contributionDays": days})
    total = sum(d["contributionCount"] for w in weeks for d in w["contributionDays"])
    langs = [("Python", 60), ("TypeScript", 18), ("JavaScript", 9), ("Rust", 7), ("CSS", 4), ("HTML", 2)]
    return {
        "contributionsCollection": {
            "totalCommitContributions": int(total * 0.8), "totalPullRequestContributions": 40,
            "totalIssueContributions": 12,
            "contributionCalendar": {"totalContributions": total, "weeks": weeks}},
        "repositories": {"totalCount": 30, "nodes": [
            {"name": "x", "stargazerCount": 5,
             "languages": {"edges": [{"size": s * 1000, "node": {"name": n}} for n, s in langs]}}]},
    }


def fmt(n: int) -> str:
    return f"{n/1000:.1f}k".replace(".0k", "k") if n >= 10000 else f"{n:,}"


def blend(hex_a: str, hex_b: str, a: float) -> str:
    pa = [int(hex_a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(hex_b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * a + y * (1 - a)):02X}" for x, y in zip(pa, pb))


def frame(t: dict, w: int, h: int) -> str:
    return (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{t["bg"]}" '
            f'stroke="{t["border"]}" stroke-width="2"/>')


def activity_svg(user: dict, mode: str, stamp: str) -> str:
    t = THEMES[mode]
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"][-53:]
    counts = sorted(d["contributionCount"] for w in weeks for d in w["contributionDays"] if d["contributionCount"])
    # quartile thresholds over active days, so one huge day doesn't flatten the map
    q = [counts[int(len(counts) * f)] if counts else 1 for f in (0.25, 0.5, 0.75)]
    levels = [t["empty"]] + [blend(t["accent"], t["base"], a) for a in (0.3, 0.5, 0.75, 1.0)]

    def level(c: int) -> str:
        if c == 0:
            return levels[0]
        return levels[1 + sum(c > x for x in q)]

    w, h = 1000, 330
    cell, step, gx, gy = 13, 17, 32, 172
    stats = [
        (fmt(cal["totalContributions"]), "CONTRIBUTIONS"),
        (fmt(cc["totalCommitContributions"]), "COMMITS"),
        (fmt(cc["totalPullRequestContributions"]), "PULL REQUESTS"),
        (fmt(user["repositories"]["totalCount"]), "PUBLIC REPOS"),
        (fmt(sum(r["stargazerCount"] for r in user["repositories"]["nodes"])), "STARS"),
    ]
    alt = ", ".join(f"{v} {k.lower()}" for v, k in stats) + " in the last 12 months"
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
         f'role="img" aria-label="{escape(alt)}"><title>GitHub activity</title>', frame(t, w, h),
         f'<text x="32" y="46" font-family="{MONO}" font-size="12" fill="{t["meta"]}" letter-spacing="1.5">'
         f'ACTIVITY · LAST 12 MONTHS</text>',
         f'<text x="{w-32}" y="46" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t["meta"]}">'
         f'{escape(stamp)}</text>']
    col = (w - 64) / len(stats)
    for i, (val, label) in enumerate(stats):
        x = 32 + i * col
        p.append(f'<text x="{x}" y="104" font-family="{SANS}" font-size="34" font-weight="600" '
                 f'letter-spacing="-1" fill="{t["accent"] if i == 0 else t["title"]}">{val}</text>')
        p.append(f'<text x="{x}" y="128" font-family="{MONO}" font-size="10.5" fill="{t["meta"]}" '
                 f'letter-spacing="1.2">{label}</text>')
    # month labels
    last_month = None
    for wi, wk in enumerate(weeks):
        if not wk["contributionDays"]:
            continue
        d = dt.date.fromisoformat(wk["contributionDays"][0]["date"])
        if d.month != last_month and d.day <= 7:
            if wi < len(weeks) - 2:
                p.append(f'<text x="{gx + wi*step}" y="{gy - 10}" font-family="{MONO}" font-size="10" '
                         f'fill="{t["meta"]}">{d.strftime("%b")}</text>')
            last_month = d.month
    for wi, wk in enumerate(weeks):
        for d in wk["contributionDays"]:
            wd = (dt.date.fromisoformat(d["date"]).weekday() + 1) % 7  # Sunday = 0
            p.append(f'<rect x="{gx + wi*step}" y="{gy + wd*step}" width="{cell}" height="{cell}" rx="3" '
                     f'fill="{level(d["contributionCount"])}"/>')
    # legend
    lx = w - 32 - 5 * step
    p.append(f'<text x="{lx - 8}" y="{h - 24}" text-anchor="end" font-family="{MONO}" font-size="10" '
             f'fill="{t["meta"]}">less</text>')
    for i, c in enumerate(levels):
        p.append(f'<rect x="{lx + i*step}" y="{h - 34}" width="{cell}" height="{cell}" rx="3" fill="{c}"/>')
    p.append(f'<text x="{lx + 5*step}" y="{h - 24}" font-family="{MONO}" font-size="10" fill="{t["meta"]}"> more</text>')
    p.append("</svg>")
    return "".join(p)


def languages_svg(user: dict, mode: str, skip_repos: set, skip_langs: set) -> str:
    t = THEMES[mode]
    totals: dict[str, int] = {}
    for r in user["repositories"]["nodes"]:
        if r["name"] in skip_repos:
            continue
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            if n not in skip_langs:
                totals[n] = totals.get(n, 0) + e["size"]
    grand = sum(totals.values()) or 1
    top = sorted(totals.items(), key=lambda kv: -kv[1])[:5]
    other = grand - sum(v for _, v in top)
    rows = top + ([("Other", other)] if other / grand >= 0.005 else [])
    w, h = 1000, 150
    bar_x, bar_y, bar_w = 32, 70, w - 64
    alt = "Languages by code size: " + ", ".join(f"{n} {v/grand:.0%}" for n, v in rows)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
         f'aria-label="{escape(alt)}"><title>Languages</title>', frame(t, w, h),
         f'<text x="32" y="46" font-family="{MONO}" font-size="12" fill="{t["meta"]}" letter-spacing="1.5">'
         f'LANGUAGES · BY CODE SIZE, PUBLIC REPOS</text>',
         f'<clipPath id="bar{mode}"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="10" rx="5"/></clipPath>',
         f'<g clip-path="url(#bar{mode})">']
    x = bar_x
    for i, (n, v) in enumerate(rows):
        seg = bar_w * v / grand
        p.append(f'<rect x="{x:.1f}" y="{bar_y}" width="{max(seg - 2, 1):.1f}" height="10" '
                 f'fill="{t["lang_shades"][min(i, 5)]}"/>')
        x += seg
    p.append("</g>")
    col = (w - 64) / max(len(rows), 1)
    for i, (n, v) in enumerate(rows):
        lx = 32 + i * col
        p.append(f'<rect x="{lx}" y="104" width="10" height="10" rx="2" fill="{t["lang_shades"][min(i, 5)]}"/>')
        p.append(f'<text x="{lx + 18}" y="113.5" font-family="{SANS}" font-size="13.5" fill="{t["title"]}">{escape(n)}'
                 f'<tspan dx="8" font-family="{MONO}" font-size="12" fill="{t["meta"]}">{v/grand*100:.1f}%</tspan></text>')
    p.append("</svg>")
    return "".join(p)


def main() -> None:
    is_sample = "--sample" in sys.argv
    if is_sample:
        user, stamp = sample(), "SAMPLE DATA"
    else:
        login, token = os.environ.get("GH_LOGIN"), os.environ.get("GH_TOKEN")
        if not (login and token):
            sys.exit("GH_LOGIN and GH_TOKEN must be set")
        user = fetch(login, token)
        stamp = "updated " + dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    skip_repos = {s.strip() for s in os.environ.get("EXCLUDE_REPOS", "").split(",") if s.strip()}
    skip_repos.add(os.environ.get("GH_LOGIN", ""))  # the profile repo itself
    skip_langs = {s.strip() for s in os.environ.get("EXCLUDE_LANGS", "").split(",") if s.strip()}
    OUT.mkdir(parents=True, exist_ok=True)
    for mode in THEMES:
        (OUT / f"activity-{mode}.svg").write_text(activity_svg(user, mode, stamp))
        (OUT / f"languages-{mode}.svg").write_text(languages_svg(user, mode, skip_repos, skip_langs))
    print(f"wrote cards to {OUT}")


if __name__ == "__main__":
    main()
