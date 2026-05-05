#!/usr/bin/env python3
"""Write a GitHub profile README from normalized profile JSON."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def text_list(value: Any) -> list[str]:
    return [str(item).strip() for item in as_list(value) if str(item).strip()]


def link_line(label: str, url: str) -> str:
    return f"- [{label}]({url})"


def section(title: str, body: list[str]) -> list[str]:
    if not body:
        return []
    return [f"## {title}", "", *body, ""]


def render_links(profile: dict[str, Any]) -> list[str]:
    links: list[str] = []
    github_username = str(profile.get("github_username") or "").strip()
    linkedin_url = str(profile.get("linkedin_url") or "").strip()
    portfolio_url = str(profile.get("portfolio_url") or "").strip()
    email = str(profile.get("email") or "").strip()

    if github_username:
        links.append(link_line("GitHub", f"https://github.com/{github_username}"))
    if linkedin_url:
        links.append(link_line("LinkedIn", linkedin_url))
    if portfolio_url:
        links.append(link_line("Portfolio", portfolio_url))
    if email:
        links.append(link_line("Email", f"mailto:{email}"))

    for link in as_list(profile.get("links")):
        if not isinstance(link, dict):
            continue
        url = str(link.get("url") or "").strip()
        if not url:
            continue
        label = str(link.get("name") or "Website").strip()
        links.append(link_line(label, url))

    return links


def render_experience(profile: dict[str, Any]) -> list[str]:
    lines: list[str] = []
    for job in as_list(profile.get("experience")):
        if not isinstance(job, dict):
            continue
        role = str(job.get("role") or "Role").strip()
        company = str(job.get("company") or "Company").strip()
        date = str(job.get("date") or "").strip()
        suffix = f" ({date})" if date else ""
        lines.append(f"- **{role}, {company}**{suffix}")
        for highlight in text_list(job.get("highlights") or job.get("responsibilities"))[:3]:
            lines.append(f"  - {highlight}")
    return lines


def render_projects(profile: dict[str, Any]) -> list[str]:
    lines: list[str] = []
    for project in as_list(profile.get("projects")):
        if not isinstance(project, dict):
            continue
        name = str(project.get("name") or "Project").strip()
        url = str(project.get("url") or project.get("link") or "").strip()
        title = f"[{name}]({url})" if url else name
        lines.append(f"- **{title}**")
        for item in text_list(project.get("description"))[:2]:
            lines.append(f"  - {item}")
    return lines


def render_stats(profile: dict[str, Any]) -> list[str]:
    github_username = str(profile.get("github_username") or "").strip()
    if not github_username:
        return []

    stats_url = (
        "https://github-readme-stats.vercel.app/api"
        f"?username={github_username}&show_icons=true&theme=default&hide_border=true"
    )
    langs_url = (
        "https://github-readme-stats.vercel.app/api/top-langs/"
        f"?username={github_username}&layout=compact&theme=default&hide_border=true"
    )

    return [
        f"![{github_username}'s GitHub stats]({stats_url})",
        "",
        f"![Top languages for {github_username}]({langs_url})",
        "",
        "Stats cards are powered by [GitHub Readme Stats](https://github.com/anuraghazra/github-readme-stats).",
    ]


def build_readme(profile: dict[str, Any]) -> str:
    name = str(profile.get("name") or "Hello").strip()
    headline = str(profile.get("headline") or "Developer and creator").strip()
    location = str(profile.get("location") or "").strip()
    intro = f"# Hi, I'm {name}"

    lines: list[str] = [intro, "", headline, ""]
    if location:
        lines.extend([f"Based in {location}.", ""])

    lines.extend(section("Connect", render_links(profile)))
    lines.extend(section("About", text_list(profile.get("summary"))))
    lines.extend(section("Experience Highlights", render_experience(profile)))

    skills = text_list(profile.get("skills"))
    if skills:
        lines.extend(section("Skills", [", ".join(skills)]))

    certifications = []
    for cert in as_list(profile.get("certifications")):
        if isinstance(cert, dict):
            label = str(cert.get("name") or "Certification").strip()
            issuer = str(cert.get("issuer") or "").strip()
            date = str(cert.get("date") or "").strip()
            meta = ", ".join(item for item in [issuer, date] if item)
            certifications.append(f"- {label}" + (f" - {meta}" if meta else ""))
        elif cert:
            certifications.append(f"- {cert}")
    lines.extend(section("Certifications", certifications))
    lines.extend(section("Featured Projects", render_projects(profile)))
    lines.extend(section("GitHub", render_stats(profile)))

    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True, help="normalized-profile.json path")
    parser.add_argument("--out", required=True, help="Output README.md path")
    args = parser.parse_args()

    profile_path = Path(args.profile).expanduser().resolve()
    out_path = Path(args.out).expanduser().resolve()
    profile = json.loads(profile_path.read_text(encoding="utf-8"))
    readme = build_readme(profile)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(readme, encoding="utf-8")
    print(f"Wrote profile README to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
