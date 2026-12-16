# English for Information Systems — 2026

**English for Information Systems (PSI221309)** — the public
classroom site for the Fall 2026 offering, built with **Jekyll** and published
on **GitHub Pages**.

:globe_with_meridians: **Live site:** https://sifsuska.github.io/EIS-2026-Fall/

| | |
|---|---|
| Course | English for Information Systems |
| Code | PSI221309 · 3 SKS |
| Semester | Ganjil (Fall) 2026 / 2027 |
| Lecturer | Muhammad Jazman, S.Kom., M.InfoSys. |
| Institution | UIN Sultan Syarif Kasim Riau — Sistem Informasi |

## What's here

- 📋 **Curriculum** — outcomes, topics, grading → `_pages/curriculum.md`
- 🗓️ **RPS** — week-by-week OBE learning plan → `_pages/rps.md`
- 🎯 **OBE** — CLO–PLO mapping & rubrics → `_pages/obe.md`
- 📅 **Class Schedule** — 16 weeks; **Week 8 = Midterm, Week 16 = Final**
  → `_pages/schedule.md`
- 📚 **Course Materials** — textbook & weekly readings → `_pages/course-materials.md`
- 👥 **Students** — auto-generated roster → `_pages/students.md` + `_data/students.yml`

## For students — add yourself to the roster

1. **Fork** this repo (it is public).
2. Add a **256×256 PNG** avatar named `<your-github-username>.png` in
   `assets/images/avatars/`.
3. Add your `name`, `github`, `photo` entry to `_data/students.yml`.
4. Open a **Pull Request** — a bot validates it and **auto-merges** when valid.

Full instructions: **Add Yourself** → `_pages/contribute.md` (and the live
page `/pages/contribute/`). Workflow logic lives in
`.github/workflows/validate-and-merge.yml` + `scripts/validate_student.py`.

## For maintainers

```bash
# local preview
bundle install            # uses github-pages gem
bundle exec jekyll serve
# open http://localhost:4000/EIS-2026-Fall/
```

The site is a plain GitHub Pages Jekyll build (no Actions build step needed):
push to `main` → Pages rebuilds automatically.

## License

Curriculum content © Muhammad Jazman. Reuse freely for teaching with
attribution.
