import json
from pathlib import Path

def _read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="ignore").strip()

def load_knowledge(project_root: Path, max_chars: int) -> dict:
    """Load chatbot knowledge from /data/knowledge in the project root."""
    knowledge_dir = project_root / "data" / "knowledge"

    profile_path = knowledge_dir / "profile.json"
    resume_path = knowledge_dir / "resume.txt"
    linkedin_path = knowledge_dir / "linkedin.txt"

    profile = {}
    if profile_path.exists():
        try:
            profile = json.loads(profile_path.read_text(encoding="utf-8"))
        except Exception:
            profile = {}

    resume_text = _read_text(resume_path)
    linkedin_text = _read_text(linkedin_path)

    combined = f"""
[PROFILE_JSON]
{json.dumps(profile, ensure_ascii=False, indent=2)}

[RESUME_TEXT]
{resume_text}

[LINKEDIN_TEXT]
{linkedin_text}
""".strip()

    if len(combined) > max_chars:
        combined = combined[:max_chars] + "\n\n[TRUNCATED]\n"

    return {
        "profile": profile,
        "resume_text": resume_text,
        "linkedin_text": linkedin_text,
        "combined_context": combined,
    }
