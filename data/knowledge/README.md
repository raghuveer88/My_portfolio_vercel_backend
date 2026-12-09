# Knowledge files for the chatbot

The chatbot (RaghuveerAI) reads these three files on every request and treats them as the only source of truth.

- `profile.json`: name, headline, location, links, contact routing and speaking style.
- `resume.txt`: the **public** version of the resume. Not a pasted PDF.
- `linkedin.txt`: the LinkedIn profile, kept consistent with `resume.txt`.

## Rules for editing

- Keep one public version. Every title, date and company name must be identical in `resume.txt`, `linkedin.txt`, the website and the LinkedIn profile.
- Experience stays high-level: company, title, dates, location and a few general lines per job. No metrics, no internal project names, no "who built which part". The bot only repeats what is written here.
- Don't paste a role-specific resume into `resume.txt`. If something new is true in every version of the resume, add it here in the same general style.
- Projects can be specific (stack, scale, results), as long as the details match the website.
- Keep the three files under `MAX_KNOWLEDGE_CHARS` (14,000 characters together by default).
