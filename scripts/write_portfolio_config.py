#!/usr/bin/env python3
"""Write developer-portfolio config.json from normalized profile JSON."""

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


def social_links(profile: dict[str, Any]) -> list[dict[str, Any]]:
    links: list[dict[str, Any]] = []
    github_username = profile.get("github_username")
    linkedin_url = profile.get("linkedin_url")

    if github_username:
        links.append(
            {
                "name": "GitHub",
                "url": f"https://github.com/{github_username}",
                "icon": "github",
                "required": True,
            }
        )

    if linkedin_url:
        links.append({"name": "LinkedIn", "url": linkedin_url, "icon": "linkedin"})

    for link in as_list(profile.get("links")):
        if not isinstance(link, dict) or not link.get("url"):
            continue
        links.append(
            {
                "name": link.get("name") or "Website",
                "url": link["url"],
                "icon": link.get("icon") or "website",
            }
        )

    return links


def project_link(project: dict[str, Any]) -> dict[str, str] | None:
    url = project.get("url") or project.get("link")
    if not url:
        return None
    return {"url": url, "title": project.get("link_title") or "View Project"}


def build_config(
    profile: dict[str, Any],
    *,
    github_username_override: str | None = None,
    portfolio_url_override: str | None = None,
) -> dict[str, Any]:
    name = profile.get("name") or "Your Name"
    headline = profile.get("headline") or "Developer and Creator."
    github_username = github_username_override or profile.get("github_username") or ""
    portfolio_url = portfolio_url_override or profile.get("portfolio_url") or (
        f"https://{github_username}.github.io" if github_username else "https://your-website.com"
    )
    og_image = profile.get("og_image") or (
        f"https://avatars.githubusercontent.com/{github_username}?s=512" if github_username else ""
    )

    experience = []
    for job in as_list(profile.get("experience")):
        if not isinstance(job, dict):
            continue
        experience.append(
            {
                "company": job.get("company") or "Company",
                "role": job.get("role") or "Role",
                "date": job.get("date") or "",
                "responsibilities": text_list(job.get("highlights") or job.get("responsibilities")),
            }
        )

    projects = []
    for project in as_list(profile.get("projects")):
        if not isinstance(project, dict):
            continue
        item = {
            "name": project.get("name") or "Project",
            "date": project.get("date") or "",
            "description": text_list(project.get("description")),
        }
        link = project_link(project)
        if link:
            item["link"] = link
        projects.append(item)

    certifications = []
    for cert in as_list(profile.get("certifications")):
        if isinstance(cert, dict):
            item = {"name": cert.get("name") or "Certification"}
            if cert.get("url"):
                item["url"] = cert["url"]
            certifications.append(item)
        elif cert:
            certifications.append(str(cert))

    skill_items = text_list(profile.get("skills"))
    categories = []
    if skill_items:
        categories.append({"name": "Skills", "items": skill_items})
    if certifications:
        categories.append({"name": "Certifications", "items": certifications})

    if not categories:
        categories.append({"name": "Skills", "items": ["Add your skills to config.json"]})

    return {
        "features": {
            "about": True,
            "projects": True,
            "experience": True,
            "skills": True,
            "github_projects": bool(github_username),
        },
        "site": {
            "title": name,
            "description": "Developer Portfolio",
            "seo": {
                "title": f"{name} - Developer Portfolio",
                "description": f"Developer portfolio of {name} - {headline}",
                "keywords": ", ".join(skill_items[:8]) or "developer, portfolio",
                "author": name,
                "og_image": og_image,
                "og_image_alt": f"Profile photo of {name}",
                "twitter_card": "summary_large_image",
                "base_url": portfolio_url,
            },
        },
        "header": {"greeting": name, "tagline": headline},
        "social_links": social_links(profile),
        "github_username": github_username,
        "about": {"paragraphs": text_list(profile.get("summary")) or [f"Welcome to {name}'s portfolio."]},
        "projects": {"title": "Featured Projects", "items": projects},
        "experience": {"title": "Professional Experience", "jobs": experience},
        "skills": {"title": "Skills & Certifications", "categories": categories},
        "github_projects": {
            "title": "Projects on GitHub",
            "mode": "featured",
            "topic": "featured",
            "max_repos": 6,
            "excluded_repos": [],
        },
        "footer": {
            "show_social_links": True,
            "show_built_with": True,
            "built_with_text": "Built with vanilla JavaScript",
            "tagline": "Let's connect and build something useful together.",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True, help="normalized-profile.json path")
    parser.add_argument("--out", required=True, help="Output config.json path")
    parser.add_argument("--github-username", help="Override profile github_username")
    parser.add_argument("--portfolio-url", help="Override profile portfolio_url")
    args = parser.parse_args()

    profile_path = Path(args.profile).expanduser().resolve()
    out_path = Path(args.out).expanduser().resolve()
    profile = json.loads(profile_path.read_text(encoding="utf-8"))
    config = build_config(
        profile,
        github_username_override=args.github_username,
        portfolio_url_override=args.portfolio_url,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote portfolio config to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
