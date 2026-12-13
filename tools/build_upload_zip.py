"""Build dist/adhd-notes.zip, the upload version of the skill for claude.ai.

claude.ai accepts a skill description of at most 200 characters. The ZIP holds
the folder adhd-notes/ with every file of skills/adhd-notes/ that git tracks,
unchanged, except that SKILL.md's frontmatter description line is replaced by
the one line in tools/short-description.txt. A file git does not track, such as
a local draft, never goes in. Run from anywhere in a git clone of the repo:
python3 tools/build_upload_zip.py (python on Windows)
"""
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "adhd-notes"
SHORT = ROOT / "tools" / "short-description.txt"
DEFAULT_OUT = ROOT / "dist" / "adhd-notes.zip"


def upload_skill_md() -> bytes:
    """SKILL.md with its frontmatter description line swapped for the short text."""
    short = SHORT.read_bytes().decode("utf-8").strip()
    if len(short.splitlines()) != 1 or len(short) > 200:
        raise ValueError("short-description.txt must hold one line of at most 200 characters")
    # Keep each line's own ending, so the file's line endings are preserved.
    lines = (SKILL / "SKILL.md").read_bytes().decode("utf-8").splitlines(keepends=True)
    fences = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == "---"]
    if len(fences) < 2 or fences[0] != 0:
        raise ValueError("SKILL.md must start with a --- frontmatter block")
    hits = [i for i in range(1, fences[1]) if lines[i].startswith("description:")]
    if len(hits) != 1:
        raise ValueError("SKILL.md frontmatter must have exactly one description line")
    old = lines[hits[0]]
    lines[hits[0]] = "description: " + short + old[len(old.rstrip("\r\n")):]
    return "".join(lines).encode("utf-8")


def tracked_files() -> list[Path]:
    """The files under SKILL that git tracks. Run inside SKILL, git lists them relative to it."""
    listed = subprocess.run(["git", "ls-files", "-z"], cwd=SKILL, capture_output=True, check=True).stdout
    return sorted(SKILL / name for name in listed.decode("utf-8").split("\0") if name)


def build(out_path: Path = DEFAULT_OUT) -> Path:
    files = tracked_files()
    if SKILL / "SKILL.md" not in files:
        raise ValueError(f"git tracks no SKILL.md in {SKILL}: build from a git clone of the repo")
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            name = f"{SKILL.name}/{f.relative_to(SKILL).as_posix()}"
            if f == SKILL / "SKILL.md":
                z.writestr(name, upload_skill_md())
            else:
                z.write(f, name)
    return out_path


if __name__ == "__main__":
    print(f"Wrote {build()}")
