---
layout: default
title: Add Yourself
permalink: /pages/contribute/
---

# Add Yourself to the Class Roster

<p class="subtitle-line">How to put your name and photo on this site — it's easy and automatic.</p>

This page is a public GitHub repository, so **you fork it, edit two small
things, and open a Pull Request (PR)**. A bot checks your submission and, if it
is valid, **merges it automatically**. The website then rebuilds and your photo
appears on the [Students]({{ '/pages/students/' | relative_url }}) page.

## Requirements (what the bot checks)

Your pull request must satisfy every rule below, or it will **not** be merged:

1. ✅ A **single new entry** in `_data/students.yml` under the `students:` list —
   with your **name**, your **GitHub username**, and a `photo` field.
2. ✅ A **photo file** named `<your-github-username>.png` that is a **PNG image
   exactly 256 × 256 pixels**, placed in `assets/images/avatars/`.
3. ✅ The photo file name in your YAML entry must **match** the file you upload.
4. ✅ You may **only** modify the allowed files: `_data/students.yml` and files
   inside `assets/images/avatars/`. PRs that change anything else are rejected
   (this keeps the site safe).

## Step-by-step

### 1. Fork the repository

Click the **Fork** button at the top-right of
[github.com/sifsuska/EIS-2026-Fall](https://github.com/sifsuska/EIS-2026-Fall).
This makes your own copy under `your-username/EIS-2026-Fall`.

<!-- step divider -->
### 2. Prepare your photo

- Make a **square** photo (or cropped square) of your face.
- Resize it to **exactly 256 × 256 pixels**, save as **PNG**. Name it exactly: `<your-github-username>.png` — for example, if your GitHub
  username is `aisyahputri`, the file is `aisyahputri.png`.

*No image editor?* Use an online tool (many free resizers exist) or this
one-liner with Python:

```bash
python -m pip install pillow
python -c "from PIL import Image; im=Image.open('me.jpg').convert('RGB').resize((256,256)); im.save('aisyahputri.png')"
```

### 3. Edit `_data/students.yml`

On your fork, open `_data/students.yml` and add **one new list item** under the
existing `students:` key. Do **not** add another `students:` line — just append
a `- name:` block like the example. The allowed keys are `name`, `github`,
`photo` (all required) and `nim`, `note` (optional):

```yaml
students:
  # ---- existing students stay above ----
  - name: Aisyah Putri          # your full name as it should appear
    github: aisyahputri         # your GitHub username
    photo: aisyahputri.png      # must equal <github>.png
    nim: "1215001001"           # optional
    note: Class representative  # optional
```

- `name` → your full name as it should appear on the site.
- `github` → your GitHub username (used for the photo file name).
- `photo` → the exact file name you uploaded in step 2.

### 4. Open a Pull Request

Go back to your fork on GitHub and click **Contribute → Open Pull Request**.
Base: `sifsuska/EIS-2026-Fall` branch `main`, compare: your fork's `main`.

> Bonus: genuine, honest use of AI tools in assignments is welcome — but do not
> use them to bypass learning; see the academic-integrity note on the
> [Curriculum]({{ '/pages/curriculum/' | relative_url }}) page.

### 5. The bot does the rest

Within about a minute, a **bot** reviews your PR:

- If everything is correct → the PR is **merged automatically** ✅
- If something is wrong → the bot **comments** exactly what to fix; fix it, push
  to the same branch, and the PR will be re-checked.

Once merged, GitHub Pages rebuilds the site and your photo appears under
**Students**.

## What you need (at a glance)

| Item | Value |
|------|-------|
| Repo | https://github.com/sifsuska/EIS-2026-Fall |
| Gh-pages URL | https://sifsuska.github.io/EIS-2026-Fall/ |
| File to edit | `_data/students.yml` |
| Folder for photo | `assets/images/avatars/` |
| Photo size | 256 × 256 px, PNG |
| Allowed changes | only the YAML + your avatar PNG |

## Troubleshooting

- **PR not merging?** Read the bot's comment — it lists the exact rule that
  failed (usually a wrong file name or photo size).
- **Photo shows blurry?** Make sure the source is at least 256×256 before
  resizing.
- **Still stuck?** Ask the lecturer or a classmate — or open a GitHub
  *Issue* in the repository.
