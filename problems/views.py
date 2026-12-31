import hashlib
import json
import re
from datetime import timedelta
from pathlib import Path

from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .models import DailyActivity, UserProblemProgress, UserProfile
from .ml_data import ML_MODULES
from .dl_data import DL_MODULES
from .sd_data import SD_MODULES
from .pattern_data import PATTERN_GUIDES
from .problem_meta import PROBLEM_META
from .sheet_data import PLACEMENT_SHEET

VALID_SLUG_RE = re.compile(r"^[-a-zA-Z0-9_]+$")
META_RE = re.compile(r"<!--\s*(.*?)\s*-->")
EXCLUDED_TEMPLATES = {
    "base.html",
    "home.html",
    "landing.html",
    "sheet.html",
    "login.html",
    "dashboard.html",
    "patterns.html",
    "ml_index.html",
    "dl_index.html",
    "sd_index.html",
}


def health(request):
    """Lightweight health-check endpoint for uptime pingers (no DB queries)."""
    return HttpResponse("ok", content_type="text/plain")


def ml_index(request):
    """Render the 7-module Machine Learning Mastery Index."""
    total_topics = sum(len(m["topics"]) for m in ML_MODULES)
    live_labs = sum(1 for m in ML_MODULES for t in m["topics"] if t.get("slug"))
    return render(
        request,
        "problems/ml_index.html",
        {
            "modules": ML_MODULES,
            "total_topics": total_topics,
            "live_labs": live_labs,
        },
    )


def ml_detail(request, slug: str):
    """Render an interactive Machine Learning lab template if it exists."""
    if not VALID_SLUG_RE.match(slug):
        raise Http404("Invalid ML lab slug.")
    target = _templates_dir() / "ml" / f"{slug}.html"
    if not target.is_file():
        raise Http404("ML lab not found.")
    return render(request, f"problems/ml/{slug}.html", {"ml_slug": slug})


def dl_index(request):
    """Render the 6-module Deep Learning Mastery Index."""
    total_topics = sum(len(m["topics"]) for m in DL_MODULES)
    live_labs = sum(1 for m in DL_MODULES for t in m["topics"] if t.get("slug"))
    return render(
        request,
        "problems/dl_index.html",
        {
            "modules": DL_MODULES,
            "total_topics": total_topics,
            "live_labs": live_labs,
        },
    )


def dl_detail(request, slug: str):
    """Render an interactive Deep Learning lab template if it exists."""
    if not VALID_SLUG_RE.match(slug):
        raise Http404("Invalid DL lab slug.")
    target = _templates_dir() / "dl" / f"{slug}.html"
    if not target.is_file():
        raise Http404("DL lab not found.")
    return render(request, f"problems/dl/{slug}.html", {"dl_slug": slug})


def sd_index(request):
    """Render the upcoming System Design Mastery Index (Coming Soon)."""
    total_topics = sum(len(m["topics"]) for m in SD_MODULES)
    return render(
        request,
        "problems/sd_index.html",
        {
            "modules": SD_MODULES,
            "total_topics": total_topics,
        },
    )


def _templates_dir() -> Path:
    return Path(settings.BASE_DIR) / "problems" / "templates" / "problems"


def _slugify_key(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _parse_metadata(file_path: Path) -> dict:
    meta = {
        "difficulty": "",
        "tags": "",
        "category": "",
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
        canonical = PROBLEM_META.get(slug, {})
        title = canonical.get("title") or slug.replace("_", " ").title()
        difficulty = canonical.get("difficulty") or meta["difficulty"]
        aliases = canonical.get("aliases", "")
        problems.append(
            {
                "slug": slug,
                "title": title,
                "difficulty": difficulty,
                "tags": meta["tags"],
                "aliases": aliases,
                "category": meta["category"],
            }
        )
    return problems


def _problem_lookup() -> dict[str, dict]:
    """Map problem key (slug or sheet key) -> metadata dict."""
    discovered = {p["slug"]: p for p in _discover_problems()}
    lookup: dict[str, dict] = {}
    for group in PLACEMENT_SHEET:
        for item in group["problems"]:
            slug = item.get("slug", "")
            has_viz = slug in discovered
            key = slug if has_viz else _slugify_key(item["title"])
            lookup[key] = {
                "key": key,
                "title": item["title"],
                "difficulty": item["difficulty"],
                "pattern": group["pattern"],
                "url": item["url"],
                "slug": slug if has_viz else "",
            }
    for slug, p in discovered.items():
        if slug not in lookup:
            lookup[slug] = {
                "key": slug,
                "title": p["title"],
                "difficulty": p["difficulty"] or "Medium",
                "pattern": p["category"] or "Other",
                "url": "",
                "slug": slug,
            }
    return lookup


def _get_daily_challenge(available_slugs: set[str]) -> dict:
    """Deterministic problem of the day based on current date."""
    today = timezone.localdate()
    candidates = []
    for group in PLACEMENT_SHEET:
        for item in group["problems"]:
            slug = item.get("slug", "")
            key = slug if slug in available_slugs else _slugify_key(item["title"])
            candidates.append(
                {
                    "key": key,
                    "title": item["title"],
                    "difficulty": item["difficulty"],
                    "pattern": group["pattern"],
                    "url": item["url"],
                    "slug": slug if slug in available_slugs else "",
                }
            )
    if not candidates:
        return {}
    digest = hashlib.sha256(today.isoformat().encode("utf-8")).hexdigest()
    idx = int(digest, 16) % len(candidates)
    return candidates[idx]


def _compute_streaks(activity_dates: set) -> tuple[int, int]:
    """Return (current_streak, longest_streak) in days."""
    if not activity_dates:
        return 0, 0
    today = timezone.localdate()
    # Current streak: allow streak to continue if user practiced today or yesterday
    current = 0
    cursor = today if today in activity_dates else today - timedelta(days=1)
    while cursor in activity_dates:
        current += 1
        cursor -= timedelta(days=1)

    sorted_dates = sorted(activity_dates)
    longest = 1
    run = 1
    for i in range(1, len(sorted_dates)):
        if (sorted_dates[i] - sorted_dates[i - 1]).days == 1:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 1
    return current, longest


def _record_activity(user) -> None:
    today = timezone.localdate()
    obj, _ = DailyActivity.objects.get_or_create(user=user, date=today)
    obj.count += 1
    obj.save(update_fields=["count"])


def landing(request):
    problems = _discover_problems()
    counts = {}
    for p in problems:
        cat = p["category"]
        if not cat or cat.lower() == "uncategorized":
            continue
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
        cat = p["category"]
        if not cat or cat.lower() == "uncategorized":
            continue
        grouped.setdefault(cat, []).append(p)

    initial_category = request.GET.get("category", "").strip()
    user_progress = {}
    if request.user.is_authenticated:
        for prog in UserProblemProgress.objects.filter(user=request.user):
            user_progress[prog.problem_key] = {
                "solved": prog.solved,
                "mode": prog.preferred_mode,
                "confidence": prog.confidence,
            }

    return render(
        request,
        "problems/home.html",
        {
            "grouped": grouped,
            "initial_category": initial_category,
            "user_progress_json": json.dumps(user_progress),
        },
    )


def sheet(request):
    available_slugs = {p["slug"] for p in _discover_problems()}
    sections = []
    total_count = 0

    for group in PLACEMENT_SHEET:
        items = []
        for item in group["problems"]:
            slug = item.get("slug", "")
            has_viz = slug in available_slugs
            items.append(
                {
                    "title": item["title"],
                    "difficulty": item["difficulty"],
                    "url": item["url"],
                    "slug": slug if has_viz else "",
                    "key": slug if has_viz else _slugify_key(item["title"]),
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

    user_progress = {}
    if request.user.is_authenticated:
        for prog in UserProblemProgress.objects.filter(user=request.user):
            user_progress[prog.problem_key] = {
                "solved": prog.solved,
                "confidence": prog.confidence,
                "next_review": prog.next_interval_label,
            }

    return render(
        request,
        "problems/sheet.html",
        {
            "sections": sections,
            "total_sheet_problems": total_count,
            "total_patterns": len(sections),
            "user_progress_json": json.dumps(user_progress),
        },
    )


def patterns(request):
    return render(request, "problems/patterns.html", {"guides": PATTERN_GUIDES})


@login_required
def dashboard(request):
    today = timezone.localdate()
    available_slugs = {p["slug"] for p in _discover_problems()}
    lookup = _problem_lookup()

    progress_qs = UserProblemProgress.objects.filter(user=request.user).order_by("-last_practiced_at")
    progress_map = {p.problem_key: p for p in progress_qs}

    # 1. Daily challenge + solved status
    daily = _get_daily_challenge(available_slugs)
    daily_prog = progress_map.get(daily.get("key", "")) if daily else None
    daily["solved"] = bool(daily_prog and daily_prog.solved) if daily else False

    # 2. Streaks & 12-week activity heatmap (84 days)
    activities = {
        a.date: a.count
        for a in DailyActivity.objects.filter(
            user=request.user,
            date__gte=today - timedelta(days=83),
        )
    }
    all_dates = set(
        DailyActivity.objects.filter(user=request.user, count__gt=0).values_list("date", flat=True)
    )
    current_streak, longest_streak = _compute_streaks(all_dates)

    heatmap = []
    for offset in range(83, -1, -1):
        day = today - timedelta(days=offset)
        cnt = activities.get(day, 0)
        if cnt == 0:
            level = 0
        elif cnt == 1:
            level = 1
        elif cnt <= 3:
            level = 2
        elif cnt <= 5:
            level = 3
        else:
            level = 4
        heatmap.append({"date": day.strftime("%b %d, %Y"), "count": cnt, "level": level})

    # 3. Revise today (spaced revision queue)
    revise_today = []
    for prog in progress_qs:
        if prog.next_review_date and prog.next_review_date <= today:
            meta = lookup.get(prog.problem_key)
            if not meta:
                continue
            revise_today.append(
                {
                    **meta,
                    "confidence": prog.confidence,
                    "stage": prog.revision_stage,
                    "notes": prog.notes,
                    "overdue_days": (today - prog.next_review_date).days,
                }
            )

    # 4. Continue where you left off (most recent 5)
    recent_items = []
    for prog in progress_qs[:5]:
        meta = lookup.get(prog.problem_key)
        if not meta:
            continue
        recent_items.append(
            {
                **meta,
                "solved": prog.solved,
                "mode": prog.preferred_mode,
                "confidence": prog.confidence,
                "next_review": prog.next_interval_label,
            }
        )

    # 5. Progress per topic + weak patterns
    topic_progress = []
    total_solved = 0
    total_sheet = 0
    for group in PLACEMENT_SHEET:
        done = 0
        hard_count = 0
        items = group["problems"]
        total_sheet += len(items)
        for item in items:
            slug = item.get("slug", "")
            key = slug if slug in available_slugs else _slugify_key(item["title"])
            prog = progress_map.get(key)
            if prog:
                if prog.solved:
                    done += 1
                    total_solved += 1
                if prog.confidence == "hard":
                    hard_count += 1
        pct = round((done / len(items)) * 100) if items else 0
        topic_progress.append(
            {
                "pattern": group["pattern"],
                "id": group["id"],
                "done": done,
                "total": len(items),
                "pct": pct,
                "hard_count": hard_count,
            }
        )

    weak_patterns = sorted(
        [t for t in topic_progress if t["pct"] < 100 or t["hard_count"] > 0],
        key=lambda t: (-t["hard_count"], t["pct"]),
    )[:3]

    return render(
        request,
        "problems/dashboard.html",
        {
            "daily": daily,
            "current_streak": current_streak,
            "longest_streak": longest_streak,
            "heatmap": heatmap,
            "revise_today": revise_today,
            "recent_items": recent_items,
            "topic_progress": topic_progress,
            "weak_patterns": weak_patterns,
            "total_solved": total_solved,
            "total_sheet": total_sheet,
            "overall_pct": round((total_solved / total_sheet) * 100) if total_sheet else 0,
        },
    )


def _safe_next_url(request, default_name: str = "dashboard") -> str:
    candidate = request.POST.get("next") or request.GET.get("next") or ""
    if candidate and url_has_allowed_host_and_scheme(
        url=candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return candidate
    return default_name


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    error = ""
    mode = "login"
    if request.method == "POST":
        identifier = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        if not identifier or not password:
            error = "Please enter both your email/username and password."
        else:
            user = authenticate(request, username=identifier, password=password)
            if user is None:
                user = authenticate(request, username=identifier.lower(), password=password)
            if user is None and "@" in identifier:
                matched = User.objects.filter(email__iexact=identifier).first()
                if matched:
                    user = authenticate(request, username=matched.username, password=password)
            if user is not None:
                login(request, user)
                return redirect(_safe_next_url(request, "dashboard"))
            error = "Invalid email/username or password."

    return render(request, "problems/login.html", {"error": error, "mode": mode})


def _normalize_phone(raw: str) -> str:
    """Validate and normalize a contact number (7-15 digits, optional leading +)."""
    cleaned = re.sub(r"[\s\-()]+", "", raw.strip())
    if not re.fullmatch(r"\+?\d{7,15}", cleaned):
        return ""
    return cleaned


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    error = ""
    mode = "signup"
    form_values = {"name": "", "email": "", "phone": ""}
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        phone_raw = request.POST.get("phone", "").strip()
        password = request.POST.get("password", "")
        form_values = {"name": name, "email": email, "phone": phone_raw}
        phone = _normalize_phone(phone_raw)

        if not email or not password or not phone_raw:
            error = "Email, contact number, and password are required."
        elif "@" not in email or "." not in email.split("@")[-1]:
            error = "Please enter a valid email address."
        elif not phone:
            error = "Please enter a valid contact number (7 to 15 digits)."
        elif len(password) < 6:
            error = "Password must be at least 6 characters."
        elif User.objects.filter(email__iexact=email).exists() or User.objects.filter(username__iexact=email).exists():
            error = "An account with this email already exists. Please sign in."
        else:
            parts = name.split()
            first_name = parts[0] if parts else ""
            last_name = " ".join(parts[1:]) if len(parts) > 1 else ""
            try:
                with transaction.atomic():
                    user = User.objects.create_user(
                        username=email,
                        email=email,
                        password=password,
                        first_name=first_name,
                        last_name=last_name,
                    )
                    UserProfile.objects.create(user=user, phone=phone)
            except IntegrityError:
                error = "An account with this email already exists. Please sign in."
            else:
                login(request, user)
                return redirect(_safe_next_url(request, "dashboard"))

    return render(
        request,
        "problems/login.html",
        {"error": error, "mode": mode, "form_values": form_values},
    )


@require_POST
def logout_view(request):
    logout(request)
    return redirect("landing")


@login_required
@require_POST
def update_progress(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"ok": False, "error": "Invalid JSON"}, status=400)

    key = str(payload.get("key", "")).strip()
    if not key or len(key) > 120:
        return JsonResponse({"ok": False, "error": "Invalid problem key"}, status=400)

    prog, _ = UserProblemProgress.objects.get_or_create(user=request.user, problem_key=key)
    record_hit = False

    if "solved" in payload:
        new_solved = bool(payload["solved"])
        if new_solved and not prog.solved:
            record_hit = True
        prog.solved = new_solved

    if payload.get("mode") in ("learn", "practice"):
        prog.preferred_mode = payload["mode"]

    rating = payload.get("confidence")
    if rating in ("easy", "hard"):
        prog.schedule_review(rating)
        record_hit = True

    if "notes" in payload:
        prog.notes = str(payload["notes"])[:4000]

    prog.save()
    if record_hit:
        _record_activity(request.user)

    return JsonResponse(
        {
            "ok": True,
            "key": prog.problem_key,
            "solved": prog.solved,
            "mode": prog.preferred_mode,
            "confidence": prog.confidence,
            "revision_stage": prog.revision_stage,
            "next_review": prog.next_interval_label,
            "notes": prog.notes,
        }
    )


def detail(request, slug: str):
    if not VALID_SLUG_RE.match(slug):
        raise Http404("Invalid problem slug.")

    template_name = f"problems/{slug}.html"
    target = _templates_dir() / f"{slug}.html"
    if not target.is_file():
        raise Http404("Problem visualization not found.")

    progress = None
    if request.user.is_authenticated:
        progress = UserProblemProgress.objects.filter(user=request.user, problem_key=slug).first()

    return render(
        request,
        template_name,
        {
            "slug": slug,
            "detail_progress": progress,
        },
    )
