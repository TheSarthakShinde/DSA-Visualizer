import re
from pathlib import Path
from django.conf import settings
from django.http import Http404
from django.shortcuts import render

VALID_SLUG_RE = re.compile(r"^[-a-zA-Z0-9_]+$")
META_RE = re.compile(r"<!--\s*(.*?)\s*-->")


def _templates_dir() -> Path:
    return Path(settings.BASE_DIR) / "problems" / "templates" / "problems"


def _parse_metadata(file_path: Path) -> dict:
    meta = {
        "difficulty": "",
        "tags": "",
        "category": "Uncategorized",
    }
    try:
        first_line = file_path.read_text(encoding="utf-8").splitlines()[0]
    except (OSError, IndexError):
        return meta

    match = META_RE.search(first_line)
    if not match:
        return meta

    for part in match.group(1).split("|"):
        if ":" not in part:
            continue
        key, val = part.split(":", 1)
        key = key.strip().lower()
        val = val.strip()
        if key in meta:
            meta[key] = val
    return meta


def _discover_problems() -> list[dict]:
    folder = _templates_dir()
    if not folder.exists():
        return []

    excluded = {"base.html", "home.html", "landing.html"}
    problems = []

    for path in sorted(folder.glob("*.html")):
        if path.name in excluded:
            continue
        slug = path.stem
        if not VALID_SLUG_RE.match(slug):
            continue

        meta = _parse_metadata(path)
        title = slug.replace("_", " ").title()
        problems.append(
            {
                "slug": slug,
                "title": title,
                "difficulty": meta["difficulty"],
                "tags": meta["tags"],
                "category": meta["category"],
            }
        )
    return problems


def landing(request):
    problems = _discover_problems()
    counts = {}
    for p in problems:
        cat = p["category"]
        counts[cat] = counts.get(cat, 0) + 1

    category_chips = [
        {"name": cat, "count": count}
        for cat, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    ]

    return render(
        request,
        "problems/landing.html",
        {
            "total_problems": len(problems),
            "category_chips": category_chips,
        },
    )


def home(request):
    problems = _discover_problems()
    grouped = {}
    for p in problems:
        grouped.setdefault(p["category"], []).append(p)

    return render(request, "problems/home.html", {"grouped": grouped})


def detail(request, slug: str):
    if not VALID_SLUG_RE.match(slug):
        raise Http404("Invalid problem slug.")

    template_name = f"problems/{slug}.html"
    target = _templates_dir() / f"{slug}.html"
    if not target.is_file():
        raise Http404("Problem visualization not found.")

    return render(request, template_name, {"slug": slug})