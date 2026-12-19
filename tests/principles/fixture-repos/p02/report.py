SECTIONS = [
    ("Deployments", "deployments"),
    ("Incidents resolved", "resolved"),
    ("Error budget", "budget"),
]


def render(data):
    lines = [f"# Weekly operations report, week {data['week']}", ""]
    for title, key in SECTIONS:
        items = data.get(key) or []
        if not items:
            continue
        lines.append(f"## {title}")
        lines += [f"- {item}" for item in items]
        lines.append("")
    return "\n".join(lines)
