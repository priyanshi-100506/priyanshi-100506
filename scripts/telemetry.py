"""Draw assets/telemetry.svg from the GitHub GraphQL API. Standard library only."""
import collections, datetime, json, os, urllib.request
from xml.sax.saxutils import escape

USER = "priyanshi-100506"
QUERY = """query($u:String!){user(login:$u){
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){nodes{name primaryLanguage{name}}}
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""

def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": USER})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]["user"]

def streaks(days):
    longest = run = 0
    for n in days:
        run = run + 1 if n else 0
        longest = max(longest, run)
    # an empty "today" does not end the current streak
    tail = days[:-1] if days and not days[-1] else days
    current = 0
    for n in reversed(tail):
        if not n:
            break
        current += 1
    return current, longest

def text(x, y, s, color="#c9d4e3", size=15, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{escape(str(s))}</text>'

def render(languages, calendar=None, stamp=None):
    """languages: Counter of primary language per repo. calendar: GraphQL calendar or None."""
    top = languages.most_common(5)
    other = sum(languages.values()) - sum(n for _, n in top)
    if other:
        top.append(("Other", other))
    total = sum(languages.values()) or 1
    out, y = [text(20, 34, "$ top --languages", "#8fc9a0")], 66
    for name, n in top:
        out.append(text(20, y, "Notebooks" if name == "Jupyter Notebook" else name))
        out.append(f'<rect x="130" y="{y-11}" width="210" height="12" fill="#1a2338"/>'
                   f'<rect x="130" y="{y-11}" width="{210*n/total:.0f}" height="12" fill="#b7a6e8"/>')
        out.append(text(400, y, n, anchor="end"))
        y += 24
    out.append(text(20, y, f"primary language, {total} public non-fork repos", "#7f8ba6", 13))
    y += 40
    out.append(text(20, y, "$ uptime --contributions", "#8fc9a0"))
    if calendar:
        days = [d["contributionCount"] for w in calendar["weeks"] for d in w["contributionDays"]]
        current, longest = streaks(days)
        for i, (v, label) in enumerate(((calendar["totalContributions"], "past year"),
                                        (current, "day streak"), (longest, "best streak"))):
            out.append(text(20 + i*135, y + 40, v, "#d9b36c", 26))
            out.append(text(20 + i*135, y + 60, label, "#7f8ba6", 13))
        weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in calendar["weeks"]][-52:]
        peak = max(weeks) or 1
        for i, n in enumerate(weeks):
            h = max(2, 60*n/peak)
            out.append(f'<rect x="{20+i*7.3:.1f}" y="{y+140-h:.1f}" width="5" height="{h:.1f}" fill="#8fc9a0"/>')
        out.append(text(20, y + 164, f"weekly contributions, updated {stamp}", "#7f8ba6", 13))
        height = y + 184
    else:
        out.append(text(20, y + 30, "waiting for the first workflow run", "#7f8ba6", 14))
        height = y + 52
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="{height}" viewBox="0 0 420 {height}" role="img">'
            '<title>Languages and contribution telemetry</title>'
            "<style>text{font-family:ui-monospace,Menlo,Consolas,'DejaVu Sans Mono',monospace}</style>"
            f'<rect x="1" y="1" width="418" height="{height-2}" rx="12" fill="#080b12" stroke="#26324d" stroke-width="2"/>'
            + "".join(out) + "</svg>")

def main():
    user = fetch()
    langs = collections.Counter(r["primaryLanguage"]["name"] for r in user["repositories"]["nodes"]
                                if r["primaryLanguage"] and r["name"] != USER)
    svg = render(langs, user["contributionsCollection"]["contributionCalendar"], datetime.date.today().isoformat())
    with open("assets/telemetry.svg", "w") as f:
        f.write(svg)

if __name__ == "__main__":
    main()
