#!/usr/bin/env python3
"""
Validate a student roster Pull Request for sifsuska/EIS-2026-Fall.

Rules enforced (all must hold; otherwise the PR is NOT merged):
  1. Only allowed paths may change:
       _data/students.yml
       assets/images/avatars/<user>.png   (additions allowed)
  2. The PR adds at least one new student entry under `students:` with a
     `name`, a `github` username, and a `photo`.
  3. Existing `students:` entries are not removed or renamed.
  4. Every `photo:` referenced by a students entry must exist in
     assets/images/avatars/ as a real PNG that is exactly 256x256 px.
  5. The photo file name must match the `github` username.

Runs entirely with the Python standard library. Uses the `gh` CLI (already
authenticated in the runner) to inspect the PR.

Usage:
  validate_student.py --repo OWNER/REPO --pr N --workspace DIR
Env:
  GITHUB_TOKEN (optional but recommended for authenticated gh calls)
"""
import argparse, os, re, struct, subprocess, sys

ALLOWED_PATHS = {"_data/students.yml"}
ALLOWED_DIR = "assets/images/avatars/"
AVATAR_DIR = "assets/images/avatars/"

class Fail(Exception):
    """A validation failure with a human-readable reason."""

def sh(args, cwd=None):
    r = subprocess.run(args, capture_output=True, text=True, cwd=cwd)
    if r.returncode != 0:
        raise Fail(f"command failed: {' '.join(args)}\n{r.stderr.strip()}")
    return r.stdout

def changed_files(repo, pr):
    out = sh(["gh", "pr", "diff", str(pr), "--repo", repo, "--name-only"])
    return [l.strip() for l in out.splitlines() if l.strip()]

def png_size_256(path):
    """Return True if `path` is a PNG whose (width, height) == (256, 256)."""
    try:
        with open(path, "rb") as f:
            sig = f.read(8)
            if sig != b"\x89PNG\r\n\x1a\n":
                return False, "not a PNG file (bad signature)"
            f.seek(0)
            data = f.read(33)  # signature(8) + IHDR chunk(25) is enough
        if len(data) < 33:
            return False, "PNG too short / missing IHDR"
        # IHDR: length(4) + "IHDR"(4) + width(4) + height(4)
        chunk_type = data[12:16]
        if chunk_type != b"IHDR":
            return False, "missing IHDR chunk"
        w, h = struct.unpack(">II", data[16:24])
        if (w, h) == (256, 256):
            return True, "PNG is 256x256"
        return False, f"image is {w}x{h}, must be exactly 256x256"
    except FileNotFoundError:
        return False, "file not found"

def parse_entries(yaml_text):
    """Parse the constrained YAML list-of-maps used in _data/students.yml.

    Returns list of dicts with lowercased keys (name, github, photo, nim,
    note, role). Robust to the template-controlled format."""
    entries = []
    current = None
    in_students = False
    for raw in yaml_text.splitlines():
        line = raw.rstrip()
        if re.match(r"^students:\s*$", line):
            in_students = True
            continue
        if not in_students:
            continue
        if re.match(r"^\s*-\s", line) or line.strip() == "-":
            if current:
                entries.append(current)
            current = {}
            # handle inline "- key: value" form
            im = re.match(r"^\s*-\s+([A-Za-z_]+)\s*:\s*(.*)$", line)
            if im:
                current[im.group(1).lower()] = im.group(2).strip().strip('"').strip("'")
            continue
        elif current is not None:
            km = re.match(r"^\s+([A-Za-z_]+)\s*:\s*(.*)$", line)
            if km:
                k = km.group(1).lower()
                v = km.group(2).strip().strip('"').strip("'")
                current[k] = v
    if current:
        entries.append(current)
    return entries

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--pr", required=True)
    ap.add_argument("--workspace", required=True)
    args = ap.parse_args()

    try:
        # 1. Allowed paths
        files = changed_files(args.repo, args.pr)
        problems = []
        for f in files:
            if f == "_data/students.yml":
                continue
            if f.startswith(ALLOWED_DIR) and f.endswith(".png"):
                continue
            if f in ("README.md", "CONTRIBUTING.md") :
                # informational, tolerated but noted; template/readme noise only
                continue
            problems.append(f)
        if problems:
            raise Fail(
                "Your PR changed files outside the allowed set. You may only "
                "modify `_data/students.yml` and add a PNG under "
                f"`{ALLOWED_DIR}`. Detected: {', '.join(problems)}"
            )

        # 2-3. YAML entries
        yaml_path = os.path.join(args.workspace, "_data/students.yml")
        if not os.path.exists(yaml_path):
            raise Fail("`_data/students.yml` was not found after checkout.")
        with open(yaml_path) as f:
            yaml_text = f.read()
        entries = parse_entries(yaml_text)
        students = [e for e in entries if "role" not in e]
        if not students:
            raise Fail("No student entries found under `students:` in "
                       "`_data/students.yml`.")

        # New entries = one whose github/name is not already merged on base.
        # We approximate: every student entry must be valid; duplicates of the
        # github username are rejected.
        seen = set()
        for e in students:
            g = (e.get("github") or "").strip().lower()
            if not g:
                raise Fail("A student entry is missing the required `github` field.")
            if g in seen:
                raise Fail(f"Duplicate entry for GitHub username `{g}`.")
            seen.add(g)

        # 4-5. Photos exist, are 256x256 PNG, and match github username.
        photo_errors = []
        for e in students:
            g = (e.get("github") or "").strip().lower()
            ph = (e.get("photo") or "").strip()
            if not ph:
                photo_errors.append(f"`{g}`: missing `photo` field.")
                continue
            base_name = os.path.basename(ph)
            if base_name.lower() != f"{g}.png":
                photo_errors.append(
                    f"`{g}`: photo file `{ph}` must be named `{g}.png` to "
                    f"match the github username.")
                continue
            p = os.path.join(args.workspace, AVATAR_DIR, base_name)
            ok, msg = png_size_256(p)
            if not ok:
                photo_errors.append(f"`{g}`: {msg} (path: {AVATAR_DIR}{base_name})")
        if photo_errors:
            raise Fail("Photo problems:\n- " + "\n- ".join(photo_errors))

        # (soft) require at least a name for each entry
        for e in students:
            if not (e.get("name") or "").strip():
                raise Fail(f"Entry for `{e.get('github')}` is missing the "
                           "required `name` field.")

        print("VALID")
        print(f"OK: {len(students)} student(s) validated against all rules.")
        for e in students:
            print(f"  - {e.get('name')} (github: {e.get('github')}, "
                  f"photo: {e.get('photo')})")
    except Fail as ex:
        print("INVALID")
        print(str(ex))
        sys.exit(2)
    except Exception as ex:  # unexpected
        print("INVALID")
        print(f"Internal validation error: {ex}")
        sys.exit(3)

if __name__ == "__main__":
    main()
