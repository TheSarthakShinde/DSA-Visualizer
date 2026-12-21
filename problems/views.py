import re
from pathlib import Path
from django.conf import settings
from django.http import Http404
from django.shortcuts import render
from .sheet_data import PLACEMENT_SHEET

VALID_SLUG_RE = re.compile(r"^[-a-zA-Z0-9_]+$")
META_RE = re.compile(r"<!--\s*(.*?)\s*-->")
EXCLUDED_TEMPLATES = {"base.html", "home.html", "landing.html", "sheet.html", "login.html"}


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

    problems = []

    for path in sorted(folder.glob("*.html")):
        if path.name in EXCLUDED_TEMPLATES or path.name.startswith("_"):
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


def sheet(request):
    available_slugs = {p["slug"] for p in _discover_problems()}
    sections = []
    total_count = 0

    for group in PLACEMENT_SHEET:
        items = []
        for item in group["problems"]:
            slug = item.get("slug", "")
            items.append(
                {
                    "title": item["title"],
                    "difficulty": item["difficulty"],
                    "url": item["url"],
                    "slug": slug if slug in available_slugs else "",
                    "key": re.sub(r"[^a-z0-9]+", "-", item["title"].lower()).strip("-"),
                }
            )
        total_count += len(items)
        sections.append(
            {
                "pattern": group["pattern"],
                "id": group["id"],
                "description": group["description"],
                "problems": items,
            }
        )

    return render(
        request,
        "problems/sheet.html",
        {
            "sections": sections,
            "total_sheet_problems": total_count,
            "total_patterns": len(sections),
        },
    )


def login_view(request):
    return render(request, "problems/login.html")


def detail(request, slug: str):
    if not VALID_SLUG_RE.match(slug):
        raise Http404("Invalid problem slug.")

    template_name = f"problems/{slug}.html"
    target = _templates_dir() / f"{slug}.html"
    if not target.is_file():
        raise Http404("Problem visualization not found.")

    return render(request, template_name, {"slug": slug})
