# Contributing — adding yourself to the roster

Welcome! If you're a student in this class, this short guide gets your name and
photo onto the site. For the full illustrated version, see the live page:
**[Add Yourself](../pages/contribute)** or `_pages/contribute.md`.

## The rule (what the bot checks)

Your Pull Request will be **auto-merged** only when it:

1. Adds **one new entry** to the `students:` list in `_data/students.yml`
   containing your `name`, `github`, and `photo`.
2. Adds a **PNG file exactly 256 × 256 px** named `<your-github-username>.png`
   to `assets/images/avatars/` (the `photo` value must match this file name).
3. Changes **only** those allowed paths (`_data/students.yml` and the avatars
   folder). Changes to any other file cause the PR to be rejected.

## Steps

1. Fork the repository.
2. On a branch (e.g. `add-{username}`), make the two changes above.
3. Open the Pull Request against `sifsuska/EIS-2026-Fall` `main`.
4. The bot validates and merges automatically (or comments what to fix).

## Example YAML entry

```yaml
students:
  - name: Aisyah Putri
    github: aisyahputri
    photo: aisyahputri.png
    nim: "1215001001"
```

## Why restricted paths?

This is a public repo where any GitHub account can open a PR. Restricting
changes to the roster YAML + avatar images keeps the auto-merge safe — no
student code or site source is ever executed or modified by a fork PR.
