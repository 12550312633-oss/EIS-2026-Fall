#!/usr/bin/env python3
"""
Validate a student roster Pull Request for sifsuska/EIS-2026-Fall.

SECURITY MODEL
--------------
This script NEVER checks out or executes code from the pull request. It runs
in a `pull_request_target` workflow (write token on the base repo) but only
READS the PR's `_data/students.yml` and avatar PNG files through the GitHub
contents API. Those files are validated as text/image bytes — nothing from
the fork is ever executed.

Rules enforced (all must hold; otherwise the PR is NOT merged):
  1. Only allowed paths may change:
       _data/students.yml
       assets/images/avatars/<user>.png   (additions allowed)
  2. The `students:` section in the PR-head `_data/students.yml` has entries
     with `name`, `github`, `photo`, no duplicate github usernames.
  3. Every `photo:` referenced must resolve to a real PNG that is exactly
     256x256 px, named `<github-username>.png`, and must exist at the PR head.

Requires the `gh` CLI authenticated in the runner.

Usage:
  validate_student.py --repo OWNER/REPO --pr N
Exit codes: 0 = VALID, 2 = INVALID (with human-readable reason), 3 = error.
"""
import argparse, base64, json, os, re, struct, subprocess, sys, tempfile

ALLOWED_DATA = "_data/students.yml"
ALLOWED_DIR = "assets/images/avatars/"

class Fail(Exception):
    pass

def out(cmd, cwd=None):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if r.returncode != 0:
        raise Fail(f"command failed: {' '.join(cmd)}\n{r.stderr.strip()}")
    return r.stdout.strip()

def pr_meta(repo, pr):
    """Return (head_repo_full_name, head_sha) for the PR via the REST API
    (fields head.repo.full_name and head.sha are always present there)."""
    j = json.loads(out(["gh", "api", f"repos/{repo}/pulls/{pr}",
                        "--jq", "{hr:.head.repo.full_name, sha:.head.sha, state:.state}"]))
    return j["hr"], j["sha"]

def changed_files(repo, pr):
    return [l for l in out(["gh", "pr", "diff", str(pr), "--repo", repo,
                            "--name-only"]).splitlines() if l.strip()]

def fetch_file(head_repo, sha, path, dest):
    """Download the raw content of `path` at `sha` from `head_repo` to `dest`.
    Returns True on success, False if the path does not exist at that ref."""
    r = subprocess.run(
        ["gh", "api", "-H", "Accept: application/vnd.github.raw",
         f"repos/{head_repo}/contents/{path}?ref={sha}"],
        capture_output=True)
    if r.returncode != 0:
        return False
    with open(dest, "wb") as f:
        f.write(r.stdout)
    return True

def png_size_256(path):
    try:
        with open(path, "rb") as f:
            sig = f.read(8)
            if sig != b"\x89PNG\r\n\x1a\n":
                return False, "not a PNG file (bad signature)"
            f.seek(0)
            data = f.read(33)
        if len(data) < 33:
            return False, "PNG too short / missing IHDR"
        if data[12:16] != b"IHDR":
            return False, "missing IHDR chunk"
        w, h = struct.unpack(">II", data[16:24])
        if (w, h) == (256, 256):
            return True, "PNG is 256x256"
        return False, f"image is {w}x{h}, must be exactly 256x256"
    except FileNotFoundError:
        return False, "file not found"

def parse_entries(yaml_text):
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
            im = re.match(r"^\s*-\s+([A-Za-z_]+)\s*:\s*(.*)$", line)
            if im:
                current[im.group(1).lower()] = im.group(2).strip().strip('"').strip("'")
            continue
        elif current is not None:
            km = re.match(r"^\s+([A-Za-z_]+)\s*:\s*(.*)$", line)
            if km:
                current[km.group(1).lower()] = km.group(2).strip().strip('"').strip("'")
    if current:
        entries.append(current)
    return entries

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--pr", required=True)
    args = ap.parse_args()

    tmp = tempfile.mkdtemp(prefix="eis-val-")
    try:
        head_repo, head_sha = pr_meta(args.repo, args.pr)

        # 1. Allowed paths
        files = changed_files(args.repo, args.pr)
        bad = [f for f in files
               if f != ALLOWED_DATA
               and not (f.startswith(ALLOWED_DIR) and f.endswith(".png"))]
        if bad:
            raise Fail(
                "Your PR changed files outside the allowed set. You may only "
                f"modify `{ALLOWED_DATA}` and add PNGs under `{ALLOWED_DIR}`. "
                f"Detected: {', '.join(bad)}")

        # 2. Fetch the PR-head version of the data file.
        yml_dest = os.path.join(tmp, "students.yml")
        if not fetch_file(head_repo, head_sha, ALLOWED_DATA, yml_dest):
            raise Fail(f"Could not fetch `{ALLOWED_DATA}` at the PR head.")

        with open(yml_dest, encoding="utf-8") as f:
            yaml_text = f.read()

        # Guard against duplicate top-level `students:` keys. YAML (and Jekyll)
        # keep only the LAST duplicate key, silently dropping earlier students.
        students_keys = re.findall(r"(?m)^students:\s*$", yaml_text)
        if len(students_keys) > 1:
            raise Fail(
                "The `students:` key appears more than once in "
                f"`{ALLOWED_DATA}`. Add your entry as a new `- name:` list item "
                "under the existing `students:` key — do NOT add another "
                "`students:` line (duplicate keys silently drop other students).")

        entries = parse_entries(yaml_text)
        # lecturer entries carry a `role`; the students list does not
        students = [e for e in entries if not e.get("role")]
        if not students:
            raise Fail("No student entries found under `students:` in "
                       f"`{ALLOWED_DATA}`.")

        # 3. Each entry must have name + github; github usernames unique.
        seen = set()
        for e in students:
            g = (e.get("github") or "").strip().lower()
            nm = (e.get("name") or "").strip()
            if not g:
                raise Fail("A student entry is missing the required `github` field.")
            if not nm:
                raise Fail(f"Entry for `{g}` is missing the required `name` field.")
            if g in seen:
                raise Fail(f"Duplicate entry for GitHub username `{g}`.")
            seen.add(g)

        # 4. Photos: must exist at PR head, be 256x256 PNG, named <github>.png
        photo_errors = []
        for e in students:
            g = (e.get("github") or "").strip().lower()
            ph = (e.get("photo") or "").strip()
            if not ph:
                photo_errors.append(f"`{g}`: missing `photo` field.")
                continue
            if os.path.basename(ph).lower() != f"{g}.png":
                photo_errors.append(
                    f"`{g}`: photo file `{ph}` must be named `{g}.png` to "
                    f"match the github username.")
                continue
            rel = ALLOWED_DIR + os.path.basename(ph)
            png_dest = os.path.join(tmp, os.path.basename(ph))
            if not fetch_file(head_repo, head_sha, rel, png_dest):
                photo_errors.append(
                    f"`{g}`: image `{rel}` not found at the PR head.")
                continue
            ok, msg = png_size_256(png_dest)
            if not ok:
                photo_errors.append(f"`{g}`: {msg} (path: {rel})")
        if photo_errors:
            raise Fail("Photo problems:\n- " + "\n- ".join(photo_errors))

        print("VALID")
        print(f"OK: {len(students)} student(s) validated against all rules.")
        for e in students:
            print(f"  - {e.get('name')} (github: {e.get('github')}, "
                  f"photo: {e.get('photo')})")
    except Fail as ex:
        print("INVALID")
        print(str(ex))
        sys.exit(2)
    except Exception as ex:
        print("INVALID")
        print(f"Internal validation error: {ex}")
        sys.exit(3)
    finally:
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    main()
