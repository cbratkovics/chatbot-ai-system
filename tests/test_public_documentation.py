"""Publication checks for the public static site and repository documentation."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OVERVIEW = "https://chatbot-ai-system.vercel.app/"
GUIDANCE = re.compile(
    r"\b(?:interview(?:er)?\s+(?:version|prep(?:aration)?|stories|script|answers?)"
    r"|(?:why it matters|worth explaining) in an interview"
    r"|r[ée]sum[ée]\s+bullets?|hiring manager)\b",
    re.IGNORECASE,
)


def test_project_summaries_identify_static_site_and_local_gateway():
    for path in ("README.md", "docs/portfolio/GITHUB_ABOUT.md", "docs/portfolio/PORTFOLIO_SHOWCASE.md"):
        text = (ROOT / path).read_text(encoding="utf-8").lower()
        assert OVERVIEW in text and OVERVIEW + "evals/" in text, path
        assert "static" in text and "local" in text, path


def test_public_documentation_stays_technical():
    pages = [ROOT / "README.md", ROOT / ".github/CONTRIBUTING.md", *(ROOT / "docs").rglob("*.md")]
    for path in pages:
        assert path.stem.casefold() not in {"resume", "résumé", "interview_prep"}, path
        text = path.read_text(encoding="utf-8")
        assert not GUIDANCE.search(text), path
