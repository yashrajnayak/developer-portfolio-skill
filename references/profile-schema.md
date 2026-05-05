# Normalized Profile Schema

Create `normalized-profile.json` from the LinkedIn PDF/export text before generating portfolio files.

## Required Shape

```json
{
  "name": "Full Name",
  "headline": "Current role or professional tagline",
  "location": "City, Country",
  "github_username": "octocat",
  "linkedin_url": "https://www.linkedin.com/in/example/",
  "portfolio_url": "https://octocat.github.io",
  "summary": [
    "Short first-person or neutral summary paragraph.",
    "Optional second paragraph."
  ],
  "experience": [
    {
      "company": "Company",
      "role": "Role",
      "date": "Jan 2024 - Present",
      "location": "Optional",
      "highlights": [
        "Impact-focused bullet from the source."
      ]
    }
  ],
  "education": [
    {
      "school": "School",
      "degree": "Degree",
      "date": "2018 - 2022"
    }
  ],
  "skills": [
    "JavaScript",
    "Developer Relations"
  ],
  "certifications": [
    {
      "name": "Certification",
      "issuer": "Issuer",
      "date": "2025",
      "url": ""
    }
  ],
  "projects": [
    {
      "name": "Project",
      "date": "2025",
      "description": [
        "What it does.",
        "Impact or stack."
      ],
      "url": ""
    }
  ],
  "links": [
    {
      "name": "Website",
      "url": "https://example.com",
      "icon": "website"
    }
  ]
}
```

## Mapping Rules

- Keep facts faithful to the LinkedIn source. Do not invent dates, employers, skills, degrees, or metrics.
- Prefer concise impact bullets over full LinkedIn paragraphs.
- Use `"Present"` exactly when the source indicates the current role.
- Put LinkedIn "About" text into `summary`, lightly edited for clarity.
- Put LinkedIn "Experience" entries into `experience`, newest first.
- Put LinkedIn "Licenses & certifications" into `certifications`.
- Put LinkedIn "Featured", "Projects", or clear portfolio links into `projects`.
- Use `links` for non-GitHub/LinkedIn links such as personal website, X/Twitter, YouTube, Medium, or email.
- If a field is unknown, omit it or use an empty array. Do not use placeholder facts.

## Portfolio Config Mapping

- `name` -> `header.greeting`, `site.title`, SEO author.
- `headline` -> `header.tagline`.
- `summary` -> `about.paragraphs`.
- `experience` -> `experience.jobs`.
- `skills` and `certifications` -> `skills.categories`.
- `projects` -> `projects.items`.
- `github_username` -> `github_username`, GitHub social link, GitHub projects.
- `linkedin_url` -> LinkedIn social link.
- `portfolio_url` -> `site.seo.base_url`.
