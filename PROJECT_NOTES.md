# AlgoSketch — Project Notes & Roadmap

## Done
- **Landing page (`problems/templates/problems/landing.html`)**: Minimalist matte dev-tool design (`#0B0F14` dark / `#F6F8FB` light), hero with shimmer, Two Sum live trace strip, 4 feature cards, category chips, CTAs (`Let's Begin`, `View Sheet`, `Browse Problems`).
- **Shared interactive Living Graph (`problems/templates/problems/partials/living_graph.html`)**: Always-live DPR-scaled `<canvas>` background on every page (landing, catalog `/problems/`, placement sheet `/sheet/`, login `/login/`, and problem detail pages). Adapts automatically to Dark/Light theme, interacts with `pointermove`/`mousemove` (repel, swirl, cyan links), and triggers shockwave + BFS wave on click.
- **Professional Navbar (`problems/templates/problems/base.html`)**: Brand mark, center navigation (`Problems`, `Placement Sheet`, `Patterns`), Dark/Light theme toggle (saved in `localStorage`), `Login` button (`/login/`), and responsive mobile drawer.
- **Global Footer (`problems/templates/problems/base.html`)**: Placeholders with icons for Email, GitHub, LinkedIn, Instagram, and YouTube.
- **Pattern-wise Placement Sheet (`problems/sheet_data.py`, `problems/templates/problems/sheet.html`)**: 9 core interview patterns (44 problems), external LeetCode links right next to problem statements, links to internal AlgoSketch visualizers where available, collapsible pattern sections, pattern filter chips, and progress tracking.
- **Learn / Practice Mode Radios**:
  - On every problem card in `/problems/` (`home.html`) with a `Done` checkbox.
  - On every individual problem visualization page (`base.html` auto-renders the mode bar whenever `slug` is present). `Practice` mode hides solution code behind a **Reveal Solution** button.
- **Login / Signup UI (`problems/templates/problems/login.html`)**: Clean Sign In / Create Account interface ready for database wiring.

## Next Phase (Database & Auth)
1. Enable SQLite (or Postgres) in `dsa_visualizer/settings.py` and add `django.contrib.auth`, `django.contrib.sessions`, `django.contrib.messages`, `django.contrib.contenttypes`, `django.contrib.admin`.
2. Run initial migrations (`python manage.py migrate`).
3. Wire `/login/` and signup/logout to real Django Auth views with CSRF protection.
4. Create a `UserProblemProgress` model (`user`, `slug`, `solved`, `preferred_mode`, `updated_at`) to replace `localStorage` persistence for signed-in users.
5. Update navbar links and footer social URLs (Email, GitHub, LinkedIn, Instagram, YouTube) once finalized.
